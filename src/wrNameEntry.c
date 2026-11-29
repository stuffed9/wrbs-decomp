#include <dolphin.h>
#include <charPipeline/texPalette.h>
#include <stdio.h>
#include <string.h>
#include <placeholder.h>
#include <wr/jetski.h>
#include <wr/waveBG.h>
#include <wr/wrMemCard.h>
#include <wr/wrSaveData.h>
#include <wr/wrSound.h>

// The record name entry screen and the password entry screen: both load namEntry.tpl and share their state.

extern s32 NextGameState;
extern s16 GameKind_80690fe6;
extern JetSki JetSkis[];
extern char lbl_80690C48[3]; // the initials of the player
extern u8 lbl_80691B20[6];
extern s32 PasswordBestLapIndex;
extern s32 PasswordBestLapTimeMs;
extern s32 PasswordScore;
extern s32 PasswordTotalTimeMs;

// A sprite tile of the name entry and result screens, drawn with a ripple
typedef struct NameEntryTile {
    s16 targetX; // 0x0, where the tile rests
    s16 targetY; // 0x2
    s16 startX; // 0x4, where it flies in from
    s16 startY; // 0x6
    s16 x; // 0x8
    s16 y; // 0xA
    s16 phase; // 0xC
    s16 timer; // 0xE
    s16 glyphIndex; // 0x10, sprite of the TPL, negative when the tile is not used
    s16 baseIndex; // 0x12
} NameEntryTile;

// .bss, declared in reverse order of address
NameEntryTile lbl_80656D1C[80]; // TODO: the object is 0x644 bytes in symbols.txt
char ResultPasswordCode[16]; // lbl_80656CA8, 0 when the player does not qualify
char ResultTextLines[5][20]; // lbl_80656CB8
char lbl_80656C9C[12]; // the name or the password being entered
NameEntryTile lbl_80656BFC[8]; // the tiles of its letters
NameEntryTile lbl_806568B4[42];
DVDFileInfo NameEntryTPLDVDFileInfo;
extern s32 lbl_80691B34;
extern s8 lbl_80691B38;
extern s16 lbl_80691B3A;
extern TEXPalettePtr NameEntryTexPalette;
extern s16 lbl_80691B0C;
extern s32 lbl_80691B10;
extern s16 lbl_80691B14;
extern s16 lbl_80691B18;
extern s16 lbl_80691B30;
extern f32 SinTable[];
extern u32 ButtonDownBitfield[];
extern s16 lbl_80691B26;
extern s16 lbl_80691B28;
extern s16 lbl_80691B2A;
extern s16 lbl_80691B58;
extern s16 lbl_80691B16;
extern s16 lbl_80691B54;
extern s16 lbl_80691B56;
extern s32 lbl_80691B2C;
extern s16 NormalChampionshipCleared[4];
void UnpackTexPalette(TEXPalettePtr pal);
extern s16 lbl_80691B5A;
extern s16 PasswordAcceptedOrDolphinMode;
extern Mtx44 lbl_806567A4;
extern Mtx lbl_806567E4;
extern s16 lbl_80691B3C;
extern s16 lbl_80691B50;
extern u32 ButtonPressedBitfield[];
extern PADStatus PadStatus[PAD_MAX_CONTROLLERS];
extern s32 GameStateFrameCounter;
extern s16 lbl_80691B1A;
extern s16 lbl_80691B1C;
extern s16 lbl_80691B1E;

#define MENU_STATE 4
#define MAX_ZERO(x) ((x) & ~((x) >> 31))
#define BIT(x, n) (((x) >> (n)) & 1)

void NameEntryInit(void) {
    PAD_STACK(16);

    lbl_80691B10 = 0;
    if (!DVDOpen("LoadScr/namEntry.tpl", &NameEntryTPLDVDFileInfo)) {
        OSPanic(__FILE__, 254, "NameEntryInit: error, cannot find namEntry.TPL\n");
    }
    if ((NameEntryTexPalette = OSAllocFromHeap(__OSCurrHeap, OSRoundUp32B(NameEntryTPLDVDFileInfo.length))) == NULL) {
        OSPanic(__FILE__, 259, "NameEntryInit: error, cannot allocate memory for TPL\n");
    }
    if (!DVDReadAsyncPrio(&NameEntryTPLDVDFileInfo, NameEntryTexPalette, NameEntryTPLDVDFileInfo.length, 0, NULL, 2)) {
        OSPanic(__FILE__, 263, "NameEntryInit: error, cannot initiate asynchronous read\n");
    }
    lbl_80691B0C = 0;
    lbl_80691B3C = 1;
    lbl_80691B14 = (NextGameState == MENU_STATE) ? 8 : 3;
}

void NameEntryEnd(void) {
    DVDCancel(&NameEntryTPLDVDFileInfo.cb);
    DVDClose(&NameEntryTPLDVDFileInfo);
    if (NameEntryTexPalette != NULL) {
        OSFreeToHeap(__OSCurrHeap, NameEntryTexPalette);
    }
    NameEntryTexPalette = NULL;
}

// The record name entry screen: a keyboard of 42 keys flies in, the player picks the letters of the name, then it flies out
void NameEntryUpdate(void) {
    s32 moved;
    s32 row;
    s32 idx;
    s32 i;
    s32 busy;
    char c;
    s32 glyph;
    NameEntryTile* tile;
    PAD_STACK(0x14);

    moved = 0;
    if (lbl_80691B0C == 0) {
        if (DVDGetCommandBlockStatus(&NameEntryTPLDVDFileInfo.cb) != 0) {
            return;
        }
        lbl_80691B0C = 1;
        UnpackTexPalette(NameEntryTexPalette);
        if (NameEntryTexPalette->numDescriptors < 0x2A) {
            OSReport("NameEntryUpdate: %d < %d\n", NameEntryTexPalette->numDescriptors, 0x2A);
            OSPanic(__FILE__, 314, "NameEntryUpdate: number of texture in TPL is invalid\n");
        }
        for (i = 0; i < NameEntryTexPalette->numDescriptors; i++) {
            NameEntryTexPalette->descriptorArray[i].textureHeader->wrapS = GX_CLAMP;
            NameEntryTexPalette->descriptorArray[i].textureHeader->wrapT = GX_CLAMP;
        }
    }
    if (ButtonPressedBitfield[0] & 8) {
        PadStatus[0].stickY = 50;
    }
    if (ButtonPressedBitfield[0] & 4) {
        PadStatus[0].stickY = -50;
    }
    if (ButtonPressedBitfield[0] & 1) {
        PadStatus[0].stickX = -50;
    }
    if (ButtonPressedBitfield[0] & 2) {
        PadStatus[0].stickX = 50;
    }
    if (PadStatus[0].stickX > -40 && PadStatus[0].stickX < 40) {
        PadStatus[0].stickX = 0;
    }
    if (PadStatus[0].stickY > -40 && PadStatus[0].stickY < 40) {
        PadStatus[0].stickY = 0;
    }
    if (PadStatus[0].stickX != 0 || PadStatus[0].stickY != 0) {
        if (lbl_80691B1C != 0) {
            lbl_80691B1C--;
        } else if (lbl_80691B1A > 5) {
            lbl_80691B1A = 5;
        }
        if (lbl_80691B1A != 0) {
            lbl_80691B1A--;
            PadStatus[0].stickX = PadStatus[0].stickY = 0;
        } else {
            lbl_80691B1A = 20;
        }
    } else {
        lbl_80691B1C = 20;
        lbl_80691B1A = 0;
    }
    ButtonDownBitfield[0] &= ~0xF;
    if (PadStatus[0].stickX < 0) {
        ButtonDownBitfield[0] |= 1;
    }
    if (PadStatus[0].stickX > 0) {
        ButtonDownBitfield[0] |= 2;
    }
    if (PadStatus[0].stickY < 0) {
        ButtonDownBitfield[0] |= 4;
    }
    if (PadStatus[0].stickY > 0) {
        ButtonDownBitfield[0] |= 8;
    }
    switch (lbl_80691B10) {
    case 0:
        for (row = idx = 0; row < 4; row++) {
            for (i = 0; i < (row & 1) + 10; i++, idx++) {
                lbl_806568B4[idx].targetX = (f32)(i * 50 + 95) - 25.0f * (row & 1);
                lbl_806568B4[idx].targetY = row * 56 + 131;
                lbl_806568B4[idx].x = lbl_806568B4[idx].startX = lbl_806568B4[idx].targetX + 640;
                lbl_806568B4[idx].y = lbl_806568B4[idx].startY = lbl_806568B4[idx].targetY;
                lbl_806568B4[idx].phase = 30;
                lbl_806568B4[idx].timer = idx - row * 5;
                lbl_806568B4[idx].glyphIndex = idx;
            }
        }
        lbl_80691B16 = 0;
        lbl_80691B18 = 10;
        lbl_80691B1C = 30;
        lbl_80691B1A = 0;
        lbl_80691B1E = 0;
        for (i = 0; i < lbl_80691B14; i++) {
            lbl_80656BFC[i].timer = 0;
        }
        if (NextGameState == MENU_STATE) {
            if (lbl_80656C9C[0] != 0) {
                for (i = 0; i < lbl_80691B14 && lbl_80656C9C[i] != 0; i++) {
                    c = lbl_80656C9C[i];
                    if (c >= '0' && c <= '9') {
                        glyph = c - '0';
                    } else if (c >= 'A' && c <= 'Z') {
                        glyph = c - 'A' + 10;
                    } else if (c == '-') {
                        glyph = 36;
                    } else if (c == '.') {
                        glyph = 37;
                    } else if (c == '\'') {
                        glyph = 38;
                    } else {
                        glyph = 39;
                    }
                    lbl_80656BFC[lbl_80691B16].x = lbl_806568B4[glyph].targetX;
                    lbl_80656BFC[lbl_80691B16].y = lbl_806568B4[glyph].targetY;
                    lbl_80656BFC[lbl_80691B16].targetX = lbl_806568B4[glyph].targetX;
                    lbl_80656BFC[lbl_80691B16].targetY = lbl_806568B4[glyph].targetY;
                    lbl_80656BFC[lbl_80691B16].startX = 320 - (lbl_80691B14 - 1) * 50 / 2 + lbl_80691B16 * 50;
                    lbl_80656BFC[lbl_80691B16].startY = 400;
                    lbl_80656BFC[lbl_80691B16].glyphIndex = lbl_806568B4[glyph].glyphIndex;
                    lbl_80656BFC[lbl_80691B16].phase = 0;
                    lbl_80656BFC[lbl_80691B16].timer = 0;
                    lbl_80691B16++;
                }
            }
        } else if (lbl_80691B2C != 0) {
            for (i = 0; i < lbl_80691B14; i++) {
                c = lbl_80690C48[i];
                if (c >= '0' && c <= '9') {
                    glyph = c - '0';
                } else if (c >= 'A' && c <= 'Z') {
                    glyph = c - 'A' + 10;
                } else if (c == '-') {
                    glyph = 36;
                } else if (c == '.') {
                    glyph = 37;
                } else if (c == '\'') {
                    glyph = 38;
                } else {
                    glyph = 39;
                }
                lbl_80656BFC[lbl_80691B16].x = lbl_806568B4[glyph].targetX;
                lbl_80656BFC[lbl_80691B16].y = lbl_806568B4[glyph].targetY;
                lbl_80656BFC[lbl_80691B16].targetX = lbl_806568B4[glyph].targetX;
                lbl_80656BFC[lbl_80691B16].targetY = lbl_806568B4[glyph].targetY;
                lbl_80656BFC[lbl_80691B16].startX = 320 - (lbl_80691B14 - 1) * 50 / 2 + lbl_80691B16 * 50;
                lbl_80656BFC[lbl_80691B16].startY = 400;
                lbl_80656BFC[lbl_80691B16].glyphIndex = lbl_806568B4[glyph].glyphIndex;
                lbl_80656BFC[lbl_80691B16].phase = 0;
                lbl_80656BFC[lbl_80691B16].timer = 0;
                lbl_80691B16++;
            }
        }
        lbl_80691B10 = 1;
        PlaySfx(0x27, 0x7F, 0x40);
        // fall through
    case 1:
        for (i = busy = 0; i < 42; i++) {
            tile = &lbl_806568B4[i];
            if (tile->timer != 0) {
                tile->timer--;
                busy++;
            } else if (tile->phase >= 0) {
                f32 t = tile->phase / 30.0f;
                f32 inv;

                t = t * (t * (t * (t * t)));
                inv = 1.0f - t;

                busy++;
                tile->x = inv * tile->targetX + t * tile->startX;
                tile->y = inv * tile->targetY + t * tile->startY;
                tile->phase--;
            }
        }
        if (busy == 0) {
            lbl_80691B10 = 2;
            if (lbl_80691B16 == lbl_80691B14) {
                PlaySfx(0xC0, 0x7F, 0x40);
            }
        }
        break;
    case 2:
        if (lbl_80691B16 == lbl_80691B14) {
            // The name is full: move the cursor to the end key by itself
            if (lbl_80691B18 == 9 || lbl_80691B18 == 20 || lbl_80691B18 == 30) {
                lbl_80691B18--;
            }
            if (lbl_80691B18 == 41) {
                if (ButtonDownBitfield[0] & 2) {
                    ButtonDownBitfield[0] |= 1;
                }
                ButtonDownBitfield[0] &= ~0xE;
            } else if (lbl_80691B18 == 40) {
                if (ButtonDownBitfield[0] & 1) {
                    ButtonDownBitfield[0] |= 2;
                }
                ButtonDownBitfield[0] &= ~0xD;
            } else if (lbl_80691B18 == 39) {
                lbl_80691B18++;
                ButtonDownBitfield[0] &= ~0xF;
                ButtonDownBitfield[0] = 2;
            } else {
                ButtonDownBitfield[0] &= ~0xF;
                if (GameStateFrameCounter & 1) {
                    if (lbl_80691B18 < 31) {
                        ButtonDownBitfield[0] = 4;
                    } else {
                        ButtonDownBitfield[0] = 2;
                    }
                }
            }
        }
        if (ButtonDownBitfield[0] & 1) {
            if (lbl_80691B18 == 0) {
                lbl_80691B18 = 9;
            } else if (lbl_80691B18 == 10) {
                lbl_80691B18 = 20;
            } else if (lbl_80691B18 == 21) {
                lbl_80691B18 = 30;
            } else if (lbl_80691B18 == 31) {
                lbl_80691B18 = 41;
            } else {
                lbl_80691B18 = (lbl_80691B18 + 41) % 42;
            }
            PlaySfx(0x20, 0x7F, 0x40);
            moved = 1;
        } else if (ButtonDownBitfield[0] & 2) {
            if (lbl_80691B18 == 9) {
                lbl_80691B18 = 0;
            } else if (lbl_80691B18 == 20) {
                lbl_80691B18 = 10;
            } else if (lbl_80691B18 == 30) {
                lbl_80691B18 = 21;
            } else if (lbl_80691B18 == 41) {
                lbl_80691B18 = 31;
            } else {
                lbl_80691B18 = (lbl_80691B18 + 1) % 42;
            }
            if (lbl_80691B16 != lbl_80691B14) {
                PlaySfx(0x21, 0x7F, 0x40);
                moved = 1;
            }
        }
        if (ButtonDownBitfield[0] & 4) {
            if (lbl_80691B18 == 41) {
                lbl_80691B18 = 9;
            } else if (lbl_80691B18 == 20) {
                lbl_80691B18 = 30;
            } else if ((lbl_80691B18 >= 0 && lbl_80691B18 <= 9) || (lbl_80691B18 >= 21 && lbl_80691B18 <= 30)) {
                lbl_80691B18 = (lbl_80691B18 + 10) % 42;
            } else {
                lbl_80691B18 = (lbl_80691B18 + 11) % 42;
            }
            if (moved == 0) {
                PlaySfx(0x20, 0x7F, 0x40);
            }
        } else if (ButtonDownBitfield[0] & 8) {
            if (lbl_80691B18 == 41) {
                lbl_80691B18 = 30;
            } else if (lbl_80691B18 == 20) {
                lbl_80691B18 = 9;
            } else if ((lbl_80691B18 >= 0 && lbl_80691B18 <= 9) || (lbl_80691B18 >= 21 && lbl_80691B18 <= 30)) {
                lbl_80691B18 = (lbl_80691B18 + 31) % 42;
            } else {
                lbl_80691B18 = (lbl_80691B18 + 32) % 42;
            }
            if (moved == 0) {
                PlaySfx(0x21, 0x7F, 0x40);
            }
        }
        if (lbl_80691B1E != 0) {
            lbl_80691B1E--;
        } else if (ButtonDownBitfield[0] & 0x100) {
            if (lbl_80691B18 == 40) {
                if (lbl_80691B16 != 0) {
                    lbl_80691B16--;
                    PlaySfx(0x1E, 0x7F, 0x40);
                }
            } else if (lbl_80691B16 < lbl_80691B14 && lbl_80691B18 != 41) {
                lbl_80656BFC[lbl_80691B16].x = lbl_806568B4[lbl_80691B18].x;
                lbl_80656BFC[lbl_80691B16].y = lbl_806568B4[lbl_80691B18].y;
                lbl_80656BFC[lbl_80691B16].targetX = lbl_806568B4[lbl_80691B18].x;
                lbl_80656BFC[lbl_80691B16].targetY = lbl_806568B4[lbl_80691B18].y;
                lbl_80656BFC[lbl_80691B16].startX = 320 - (lbl_80691B14 - 1) * 50 / 2 + lbl_80691B16 * 50;
                lbl_80656BFC[lbl_80691B16].startY = 400;
                lbl_80656BFC[lbl_80691B16].glyphIndex = lbl_806568B4[lbl_80691B18].glyphIndex;
                lbl_80656BFC[lbl_80691B16].phase = 0;
                lbl_80656BFC[lbl_80691B16].timer = 0;
                lbl_80691B16++;
                if (lbl_80691B16 == lbl_80691B14) {
                    PlaySfx(0xC0, 0x7F, 0x40);
                } else {
                    PlaySfx(0x22, 0x7F, 0x40);
                }
            } else if (lbl_80691B18 == 41) {
                lbl_80691B10 = 3;
                if (NextGameState != MENU_STATE || lbl_80691B16 == 0) {
                    PlaySfx(0x1F, 0x7F, 0x40);
                } else {
                    PlaySfx(0x22, 0x7F, 0x40);
                }
            }
        } else if (ButtonDownBitfield[0] & 0x200) {
            if (lbl_80691B16 != 0) {
                lbl_80691B16--;
                PlaySfx(0x1E, 0x7F, 0x40);
            }
            lbl_80691B1E = 4;
        }
        for (i = 0; i < 42; i++) {
            tile = &lbl_806568B4[i];
            if (i == lbl_80691B18) {
                tile->phase += 0x40;
            } else {
                tile->phase -= 0x20;
            }
            tile->phase = MAX_ZERO(tile->phase);
            tile->phase = 0x100 - MAX_ZERO(0x100 - tile->phase);
        }
        for (i = 0; i < lbl_80691B14; i++) {
            tile = &lbl_80656BFC[i];
            if (tile->phase == 0) {
                if (tile->x < tile->startX) {
                    tile->x += 16;
                    tile->x = tile->startX - MAX_ZERO(tile->startX - tile->x);
                } else if (tile->x > tile->startX) {
                    tile->x -= 16;
                    tile->x = tile->startX + MAX_ZERO(tile->x - tile->startX);
                } else {
                    tile->phase = 1;
                }
            }
            if (tile->phase == 1) {
                if (tile->y < tile->startY) {
                    tile->y += 16;
                    tile->y = tile->startY - MAX_ZERO(tile->startY - tile->y);
                } else {
                    tile->phase = 2;
                }
            }
            if (i < lbl_80691B16) {
                tile->timer += 0x20;
                tile->timer = 0xFF - MAX_ZERO(0xFF - tile->timer);
            } else {
                tile->timer -= 0x40;
                tile->timer = MAX_ZERO(tile->timer);
            }
        }
        break;
    case 3:
        for (i = busy = 0; i < lbl_80691B14; i++) {
            tile = &lbl_80656BFC[i];
            if (tile->phase == 0) {
                if (tile->x < tile->startX) {
                    tile->x += 16;
                    busy |= 1;
                    tile->x = tile->startX - MAX_ZERO(tile->startX - tile->x);
                } else if (tile->x > tile->startX) {
                    tile->x -= 16;
                    busy |= 1;
                    tile->x = tile->startX + MAX_ZERO(tile->x - tile->startX);
                } else {
                    tile->phase = 1;
                }
            }
            if (tile->phase == 1) {
                if (tile->y < tile->startY) {
                    tile->y += 16;
                    busy |= 1;
                    tile->y = tile->startY - MAX_ZERO(tile->startY - tile->y);
                } else {
                    tile->phase = 2;
                }
            }
            if (i < lbl_80691B16) {
                tile->timer += 0x20;
                tile->timer = 0xFF - MAX_ZERO(0xFF - tile->timer);
                busy |= tile->timer != 0xFF;
            } else {
                tile->timer -= 0x40;
                tile->timer = MAX_ZERO(tile->timer);
                busy |= tile->timer != 0;
            }
        }
        if (busy == 0) {
            lbl_80691B10 = 4;
        }
        break;
    case 4:
        for (row = idx = 0; row < 4; row++) {
            for (i = 0; i < (row & 1) + 10; i++, idx++) {
                lbl_806568B4[idx].targetX = (f32)(i * 50 + 95) - 25.0f * (row & 1);
                lbl_806568B4[idx].targetY = row * 56 + 131;
                lbl_806568B4[idx].startX = lbl_806568B4[idx].targetX - 640;
                lbl_806568B4[idx].startY = lbl_806568B4[idx].targetY;
                lbl_806568B4[idx].phase = 0;
                lbl_806568B4[idx].timer = idx - row * 5;
                lbl_806568B4[idx].glyphIndex = idx;
            }
        }
        if (NextGameState == MENU_STATE) {
            for (i = 0; i < lbl_80691B14; i++) {
                if (i >= lbl_80691B16) {
                    lbl_80656C9C[i] = 0;
                } else {
                    tile = &lbl_80656BFC[i];
                    if (tile->glyphIndex < 10) {
                        lbl_80656C9C[i] = tile->glyphIndex + '0';
                    } else if (tile->glyphIndex < 36) {
                        lbl_80656C9C[i] = tile->glyphIndex - 10 + 'A';
                    } else if (tile->glyphIndex == 36) {
                        lbl_80656C9C[i] = '-';
                    } else if (tile->glyphIndex == 37) {
                        lbl_80656C9C[i] = '.';
                    } else if (tile->glyphIndex == 38) {
                        lbl_80656C9C[i] = '\'';
                    } else {
                        lbl_80656C9C[i] = ' ';
                    }
                }
            }
            lbl_80691B10 = 5;
            break;
        }
        if (lbl_80691B16 == 0) {
            lbl_80690C48[0] = 'N';
            lbl_80690C48[1] = 'S';
            lbl_80690C48[2] = 'T';
            lbl_80691B2C = 0;
        } else {
            for (i = 0; i < lbl_80691B14; i++) {
                if (i >= lbl_80691B16) {
                    lbl_80690C48[i] = ' ';
                } else {
                    tile = &lbl_80656BFC[i];
                    if (tile->glyphIndex < 10) {
                        lbl_80690C48[i] = tile->glyphIndex + '0';
                    } else if (tile->glyphIndex < 36) {
                        lbl_80690C48[i] = tile->glyphIndex - 10 + 'A';
                    } else if (tile->glyphIndex == 36) {
                        lbl_80690C48[i] = '-';
                    } else if (tile->glyphIndex == 37) {
                        lbl_80690C48[i] = '.';
                    } else if (tile->glyphIndex == 38) {
                        lbl_80690C48[i] = '\'';
                    } else {
                        lbl_80690C48[i] = ' ';
                    }
                }
            }
            lbl_80691B2C = 1;
        }
        lbl_80691B10 = 6;
        break;
    case 6:
        for (i = busy = 0; i < 42; i++) {
            tile = &lbl_806568B4[i];
            if (tile->timer != 0) {
                tile->timer--;
                busy |= 1;
            } else if (tile->phase <= 30) {
                f32 t = tile->phase / 30.0f;
                f32 inv;

                t = t * (t * (t * (t * t)));
                inv = 1.0f - t;

                busy |= 1;
                tile->x = inv * tile->targetX + t * tile->startX;
                tile->y = inv * tile->targetY + t * tile->startY;
                tile->phase++;
            }
        }
        for (i = 0; i < lbl_80691B14; i++) {
            tile = &lbl_80656BFC[i];
            tile->timer -= 0x10;
            tile->timer = MAX_ZERO(tile->timer);
            busy |= tile->timer != 0;
        }
        if (busy == 0) {
            lbl_80691B3C = 0;
        }
        break;
    }
}

// TODO: 5 lines, registers only: in the second loop the conversion of 0xFF - timer and the load of tile->y swap r0 and
// r5. A timer or ripple local, a (f32) cast, color.a set earlier, an `if` block instead of `continue`, the halfW/halfH
// declaration order, rewrite_search and the permuter (noise) were worse or the same.
void NameEntryDraw(void) {
    GXColor color = {0x80, 0xC4, 0xFF, 0x00};
    GXTexObj glyphTex;
    GXTexObj baseTex;
    GXTexObj glyphTex2;
    GXTexObj baseTex2;
    NameEntryTile* tile;
    s32 i;

    if (lbl_80691B0C != 0 && lbl_80691B3C != 0) {
        SetupWaveBGPerspective();
        lbl_80691B30 = (lbl_80691B30 + 0x80) & 0xFFF;
        for (i = 0; i < 42; i++) {
            s32 halfW;
            s32 h;
            s32 halfH;
            s32 alpha;
            f32 ripple;

            tile = &lbl_806568B4[i];
            TEXGetGXTexObjFromPalette(NameEntryTexPalette, &baseTex, (tile->glyphIndex & (NextGameState == MENU_STATE)) + 0x2A);
            TEXGetGXTexObjFromPalette(NameEntryTexPalette, &glyphTex, tile->glyphIndex);
            halfW = GXGetTexObjWidth(&glyphTex) / 2;
            h = GXGetTexObjHeight(&glyphTex) / 2;
            if (lbl_80691B10 == 2) {
                halfW = halfW * (tile->phase + 0x300) / 1024;
                halfH = h * (tile->phase + 0x300) / 1024;
                color.a = 0x80 - (tile->phase >> 1);
                alpha = (tile->phase << 6 >> 8) + 0xBF;
                ripple = (0x100 - tile->phase) / 512.0f;
            } else {
                halfW = halfW * 3 / 4;
                halfH = h * 3 / 4;
                color.a = 0x80;
                alpha = 0xBF;
                ripple = 0.5f;
            }
            ripple *= 0.5f;
            DrawRippledTileOverlay(ripple, &glyphTex, tile->x - halfW, tile->y - halfH, halfW * 2, halfH * 2, alpha,
                                   color, &baseTex);
            if (lbl_80691B10 == 2) {
                if (i == lbl_80691B18) {
                    WaveBG_AddRippleCircle(tile->x, tile->y, halfW, 32.0f * SinTable[lbl_80691B30 & 0xFFF]);
                    if (ButtonDownBitfield[0] & 0xF) {
                        WaveBG_SpawnSplashParticlesMaybe(tile->x, tile->y, halfW, halfW * 3, 12, 5, 12, 60, 8);
                    }
                }
            } else if (lbl_80691B10 == 1 || lbl_80691B10 == 6) {
                WaveBG_AddRippleCircle(tile->x, tile->y, halfW, 80.0f * tile->phase / 30.0f);
            }
        }
        for (i = 0; i < lbl_80691B14; i++) {
            s32 halfW;
            s32 halfH;

            tile = &lbl_80656BFC[i];
            if (tile->timer <= 0) {
                continue;
            }
            TEXGetGXTexObjFromPalette(NameEntryTexPalette, &baseTex2, (tile->glyphIndex & (NextGameState == MENU_STATE)) + 0x2A);
            TEXGetGXTexObjFromPalette(NameEntryTexPalette, &glyphTex2, tile->glyphIndex);
            halfW = GXGetTexObjWidth(&glyphTex2) / 2;
            halfH = GXGetTexObjHeight(&glyphTex2) / 2;
            color.a = 0;
            DrawRippledTileOverlay((0xFF - tile->timer) / 255.0f, &glyphTex2, tile->x - halfW, tile->y - halfH, halfW * 2,
                                   halfH * 2, tile->timer, color, &baseTex2);
            if (tile->phase != 2) {
                WaveBG_AddRippleCircle(tile->x, tile->y, halfW, 0x60);
                WaveBG_SpawnSplashParticlesMaybe(tile->x, tile->y, halfW, halfW * 2, 4, 5, 10, 40, 8);
            }
        }
        if (lbl_80691B10 == 4) {
            WaveBG_AddRippleRect(0x134 - (lbl_80691B14 - 1) * 0x32 / 2, 0x184, (lbl_80691B14 * 2 - 1) * 0x32 / 2, 0x19,
                                 0x80);
        } else if (lbl_80691B10 != 6) {
            WaveBG_AddRippleRect(0x134 - (lbl_80691B14 - 1) * 0x32 / 2, 0x184, (lbl_80691B14 * 2 - 1) * 0x32 / 2, 0x19,
                                 32.0f * SinTable[lbl_80691B30 & 0xFFF]);
        }
    }
}

void PasswordEntryInit(void) {
    lbl_80691B10 = 0;
    if (!DVDOpen("LoadScr/namEntry.tpl", &NameEntryTPLDVDFileInfo)) {
        OSPanic(__FILE__, 254, "NameEntryInit: error, cannot find namEntry.TPL\n");
    }
    if ((NameEntryTexPalette = OSAllocFromHeap(__OSCurrHeap, OSRoundUp32B(NameEntryTPLDVDFileInfo.length))) == NULL) {
        OSPanic(__FILE__, 259, "NameEntryInit: error, cannot allocate memory for TPL\n");
    }
    if (!DVDReadAsyncPrio(&NameEntryTPLDVDFileInfo, NameEntryTexPalette, NameEntryTPLDVDFileInfo.length, 0, NULL, 2)) {
        OSPanic(__FILE__, 263, "NameEntryInit: error, cannot initiate asynchronous read\n");
    }
    lbl_80691B0C = 0;
    lbl_80691B3C = 1;
    lbl_80691B14 = (NextGameState == MENU_STATE) ? 8 : 3;
    lbl_80691B26 = 0;
    lbl_80691B28 = 2;
    lbl_80691B2A = 0;
    lbl_80691B50 = 1;
}

void PasswordEntryEnd(void) {
    DVDCancel(&NameEntryTPLDVDFileInfo.cb);
    DVDClose(&NameEntryTPLDVDFileInfo);
    if (NameEntryTexPalette != NULL) {
        OSFreeToHeap(__OSCurrHeap, NameEntryTexPalette);
    }
    NameEntryTexPalette = NULL;
}

// Turns the 8 letters of a password back into its data bytes; 0 when the code is valid
static inline s32 DecodePassword(char* code, u8* data) { // fabricated
    s32 size = strToData(code, (char*)data, 8);

    return DecryptData((char*)data, size);
}

// TODO: 4 lines: savedCleared is at 0xC(r1), above the slot of DecodePassword at 0x8, where the original has it at 0x8;
// and the original stores lbl_80691B56 = 0 before lbl_80691B54. lbl_80691B54 is assigned first because the original
// loads lbl_80691B20[1] before the store to lbl_80691B56, and a load through a register can't move above a store to
// a global (the other order is 4 lines too). savedCleared at the top or in an inline of its own, and a `size` local
// in the caller instead of the inline, did not move it.
// Without DecodePassword (the calls nested in the `if`), savedCleared is at 0x8 and the registers match, but the frame
// is 8 bytes short; every 4 bytes added back (PAD_STACK, an unused local, a parity local, `code`/`data` pointer
// locals, the reset block as an inline) rotate r29-r31 again.
void PasswordEntryUpdate(void) {
    s32 prevState;
    s32 prevFlag;
    s32 d;

    prevState = lbl_80691B10;
    if (lbl_80691B50 == 0) {
        return;
    }
    if (lbl_80691B3C != 0) {
        prevFlag = lbl_80691B16;
        NameEntryUpdate();
        if (lbl_80691B0C == 0) {
            return;
        }
        if (prevFlag == 0 && lbl_80691B10 == 2 && (ButtonDownBitfield[0] & 0x200)) {
            PlaySfx(0x27, 0x7F, 0x40);
            lbl_80691B10 = 3;
        }
        lbl_80691B26 += 0x20;
        d = 0xFF - lbl_80691B26;
        lbl_80691B26 = 0xFF - MAX_ZERO(d);
    } else {
        lbl_80691B26 -= 0x20;
        if (lbl_80691B26 < -0x40) {
            lbl_80691B50 = 0;
        }
    }
    if (prevState != 5 && lbl_80691B10 == 5 && lbl_80691B16 != 0) {
        PasswordAcceptedOrDolphinMode = 0;
        lbl_80691B56 = -1;
        lbl_80691B54 = -1;
        lbl_80691B58 = -1;
        lbl_80691B5A = -1;
        PasswordScore = 0;
        PasswordBestLapIndex = 0;
        PasswordBestLapTimeMs = 0;
        PasswordTotalTimeMs = 0;
        memset(ResultPasswordCode, 0, sizeof(ResultPasswordCode));
        lbl_80690C48[2] = ' ';
        lbl_80690C48[1] = ' ';
        lbl_80690C48[0] = ' ';
        lbl_80691B2C = 0;
        if (strcmp(lbl_80656C9C, "DLPHNMOD") == 0) {
            lbl_80691B5A = 0;
            lbl_80691B58 = 0x10;
            lbl_80691B54 = 0;
            lbl_80691B56 = 0;
            PasswordAcceptedOrDolphinMode = 1;
        } else if (DecodePassword(lbl_80656C9C, lbl_80691B20) == 0) {
            PasswordAcceptedOrDolphinMode = (s8)lbl_80691B20[0];
            lbl_80691B5A = (s8)lbl_80691B20[2] & 0xC0;
            lbl_80691B58 = (s8)lbl_80691B20[2] & 0x30;
            if (lbl_80691B5A == 0x40) {
                lbl_80691B54 = lbl_80691B20[1];
                lbl_80691B56 = 0;
            } else {
                lbl_80691B54 = (s8)lbl_80691B20[1] & 0xF;
                lbl_80691B56 = ((s8)lbl_80691B20[1] >> 4) & 0xF;
            }
            if (!((BIT(PasswordAcceptedOrDolphinMode, 0) + BIT(PasswordAcceptedOrDolphinMode, 1) + BIT(PasswordAcceptedOrDolphinMode, 2) + BIT(PasswordAcceptedOrDolphinMode, 3) + BIT(PasswordAcceptedOrDolphinMode, 4) + BIT(PasswordAcceptedOrDolphinMode, 5) + BIT(PasswordAcceptedOrDolphinMode, 6) + BIT(PasswordAcceptedOrDolphinMode, 7)) & 1)
                || lbl_80691B5A == 0 || lbl_80691B58 == 0 || lbl_80691B54 < 0
                || (lbl_80691B5A == 0x40 && lbl_80691B54 >= 0xC0)
                || (lbl_80691B5A == 0xC0 && lbl_80691B54 != 0)
                || (lbl_80691B5A == 0xC0 && lbl_80691B58 == 0x10 && lbl_80691B56 == 6)
                || (lbl_80691B5A == 0xC0 && lbl_80691B58 == 0x10 && lbl_80691B56 == 3)
                || (lbl_80691B5A == 0xC0 && lbl_80691B58 == 0x20 && lbl_80691B56 == 0)
                || (lbl_80691B5A == 0xC0 && lbl_80691B58 == 0x20 && lbl_80691B56 == 3)
                || (lbl_80691B5A == 0xC0 && lbl_80691B58 == 0x30 && lbl_80691B56 == 0)
                || (lbl_80691B5A == 0x80 && lbl_80691B58 == 0x10 && lbl_80691B54 >= 5)
                || (lbl_80691B5A == 0x80 && lbl_80691B58 == 0x20 && lbl_80691B54 >= 7)
                || (lbl_80691B5A == 0x80 && lbl_80691B58 == 0x30 && lbl_80691B54 >= 8)
                || (lbl_80691B5A == 0x80 && lbl_80691B58 == 0x10 && lbl_80691B56 == 6)
                || (lbl_80691B5A == 0x80 && lbl_80691B58 == 0x10 && lbl_80691B56 == 3)
                || (lbl_80691B5A == 0x80 && lbl_80691B58 == 0x20 && lbl_80691B56 == 3)
                || (lbl_80691B5A == 0x80 && lbl_80691B56 == 0)
                || lbl_80691B56 < 0 || lbl_80691B56 >= 10 || lbl_80691B56 == 9 || lbl_80691B56 == 5) {
                lbl_80691B56 = -1;
                lbl_80691B54 = -1;
                lbl_80691B58 = -1;
                lbl_80691B5A = -1;
                PasswordAcceptedOrDolphinMode = 0;
            }
        }
        if (PasswordAcceptedOrDolphinMode != 0) {
            s16 savedCleared[4];

            memcpy(savedCleared, NormalChampionshipCleared, 8);
            ClearCardSaveFileBuffers();
            ResetGameDataToDefaults();
            if (lbl_80691B5A == 0) {
                memcpy(NormalChampionshipCleared, savedCleared, 8);
            }
        }
        lbl_80691B28 = 0;
        lbl_80691B2A = 0;
    }
    if (lbl_80691B10 == 5 && lbl_80691B16 == 0) {
        lbl_80691B10 = 6;
    }
    if (prevState == 5) {
        if (ButtonDownBitfield[0] & 0x100) {
            lbl_80691B28 = 1;
            PlaySfx(0x18, 0x7F, 0x40);
        }
        switch (lbl_80691B28) {
        case 0:
            lbl_80691B2A += 0x20;
            if (lbl_80691B2A >= 0xFF) {
                lbl_80691B28 = 2;
                lbl_80691B2A = 0xFF;
            }
            break;
        case 1:
            lbl_80691B2A -= 0x20;
            if (lbl_80691B2A < -0x20) {
                lbl_80691B28 = 3;
                lbl_80691B2A = 0;
                lbl_80691B10 = (PasswordAcceptedOrDolphinMode != 0) ? 6 : 2;
                if (lbl_80691B10 == 6) {
                    PlaySfx(0x1F, 0x7F, 0x40);
                }
            }
            break;
        }
    }
}

// Draws sprite `index` of the TPL at (x, y) on the screen plane, tinted from `color0` (black of the texture) to `color1` (white)
void DrawNameEntrySpriteDuotone(s32 index, s32 x, s32 y, GXColor color0, GXColor color1) {
    GXTexObj texObj;
    s32 width;
    s32 height;

    if (index < 0 || index >= NameEntryTexPalette->numDescriptors) {
        return;
    }
    TEXGetGXTexObjFromPalette(NameEntryTexPalette, &texObj, index);
    width = GXGetTexObjWidth(&texObj);
    height = GXGetTexObjHeight(&texObj);
    if (x < -width || x >= 640 || y < -height || y >= 480) {
        return;
    }
    GXInitTexObjWrapMode(&texObj, GX_CLAMP, GX_CLAMP);
    GXSetTevColor(GX_TEVREG0, color0);
    GXSetTevColor(GX_TEVREG1, color1);
    GXSetTevColorIn(GX_TEVSTAGE0, GX_CC_C0, GX_CC_C1, GX_CC_TEXC, GX_CC_ZERO);
    GXSetTevAlphaIn(GX_TEVSTAGE0, GX_CA_A0, GX_CA_A1, GX_CA_TEXA, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXLoadTexObj(&texObj, GX_TEXMAP0);
    GXSetTexCoordGen2(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY, GX_FALSE, GX_PTIDENTITY);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
    GXPosition3s16(x, 0, y);
    GXTexCoord2s16(0, 0);
    GXPosition3s16(x, 0, y + height);
    GXTexCoord2s16(0, 0x100);
    GXPosition3s16(x + width, 0, y + height);
    GXTexCoord2s16(0x100, 0x100);
    GXPosition3s16(x + width, 0, y);
    GXTexCoord2s16(0x100, 0);
    GXEnd();
}

void PasswordEntryDraw(void) {
    GXColor black = {0, 0, 0, 0};
    GXColor white = {0xFF, 0xFF, 0xFF, 0xFF};
    s32 t;
    s32 row;
    s32 col;
    PAD_STACK(0x28);

    if (lbl_80691B0C == 0 || lbl_80691B50 == 0 || lbl_80691B26 <= 0) {
        return;
    }
    SetupWaveBGPerspective();
    GXSetZMode(GX_FALSE, GX_LESS, GX_FALSE);
    NameEntryDraw();
    GXSetProjection(lbl_806567A4, GX_PERSPECTIVE);
    GXLoadPosMtxImm(lbl_806567E4, GX_PNMTX0);
    GXSetCurrentMtx(GX_PNMTX0);
    GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
    GXSetTevOrder(GX_TEVSTAGE1, GX_TEXCOORD1, GX_TEXMAP1, GX_COLOR0A0);
    GXSetTevOrder(GX_TEVSTAGE2, GX_TEXCOORD2, GX_TEXMAP2, GX_COLOR0A0);
    GXSetNumTexGens(1);
    GXSetNumTevStages(1);
    GXSetNumChans(1);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_CLEAR);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_S16, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_CLR0, GX_CLR_RGBA, GX_RGBA8, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_S16, 8);
    white.r = 8;
    white.g = 0x13;
    white.b = 0x75;
    white.a = lbl_80691B26 * 0x49 / 100;
    DrawNameEntrySpriteDuotone(0x2C, 0, 0, black, white);
    white.r = white.g = white.b = 0xFF;
    white.a = lbl_80691B26;
    DrawNameEntrySpriteDuotone(0x2D, 0, 0x18, black, white);
    DrawNameEntrySpriteDuotone(0x2E, 0, 0x20, black, white);
    if (lbl_80691B2A > 0) {
        white.a = lbl_80691B2A;
        DrawNameEntrySpriteDuotone(0x2F, 0x50, 0xA0, black, white);
        t = VIGetRetraceCount() % 40 - 20;
        t = (t ^ (t >> 31)) + ((t >> 31) & 1);
        white.r = ((20 - t) * 0xFF + t * 128) / 20;
        white.g = ((20 - t) * 0xDC + t * 128) / 20;
        white.b = t * 128 / 20;
        white.a = lbl_80691B2A;
        DrawNameEntrySpriteDuotone(0x30, 0x64, 0x104, black, white);
        if (PasswordAcceptedOrDolphinMode != 0) {
            white.r = white.g = white.b = 0xFF;
            DrawNameEntrySpriteDuotone(0x32, 0x64, 0xB4, black, white);
            if (lbl_80691B5A == 0x40) {
                row = 0;
            } else if (lbl_80691B5A == 0x80) {
                row = 3;
            } else if (lbl_80691B5A == 0xC0) {
                row = 6;
            } else {
                row = 9;
            }
            if (lbl_80691B58 == 0x10) {
                col = 0;
            } else if (lbl_80691B58 == 0x20) {
                col = 1;
            } else {
                col = 2;
            }
            white.r = 0xFF;
            white.g = 0xFF;
            white.b = 0;
            row += col;
            DrawNameEntrySpriteDuotone(0x33 + row, 0x64, 0xC8, black, white);
        } else {
            white.r = white.g = white.b = 0xFF;
            DrawNameEntrySpriteDuotone(0x31, 0x64, 0xB4, black, white);
        }
    }
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
}

// The password for the result of a race: the initials and the result packed in 10 bytes, scrambled and written as text
void GenerateResultPasswordCode(void) {
    union {
        u8 b[10];
        s32 w[3];
    } data;
    s32 initials;
    s32 i;

    memset(data.b, 0, sizeof(data.b));
    for (initials = i = 0; i < 3; i++) {
        char c = lbl_80690C48[i];
        s32 digit;

        if (c >= '0' && c <= '9') {
            digit = c - '0';
        } else if (c >= 'A' && c <= 'Z') {
            digit = c - 'A' + 10;
        } else if (c == '-') {
            digit = 36;
        } else if (c == '.') {
            digit = 37;
        } else if (c == '\'') {
            digit = 38;
        } else {
            digit = 39;
        }
        initials = digit + initials * 40;
    }
    switch (GameKind_80690fe6) {
    case 0:
        if (PasswordBestLapTimeMs != 0) {
            data.b[0] = (initials >> 8) & 0xFF;
            data.b[1] = initials & 0xFF;
            data.b[2] = (s8)JetSkis[0].character;
            data.b[3] = (s8)PasswordScore;
            data.b[4] = (PasswordTotalTimeMs >> 16) & 0x3F;
            data.b[5] = (PasswordTotalTimeMs >> 8) & 0xFF;
            data.b[6] = PasswordTotalTimeMs & 0xFF;
            data.w[0] |= RngStateRand() & 0xF880;
            data.w[1] |= RngStateRand() & 0xC00000FF;
        }
        break;
    case 1:
        if (PasswordTotalTimeMs != 0 && PasswordTotalTimeMs <= 240000) {
            data.b[0] = (initials >> 8) & 0xFF;
            data.b[1] = initials & 0xFF;
            data.b[2] = (s8)JetSkis[0].character;
            data.b[2] |= PasswordBestLapIndex << 4;
            data.b[3] = (PasswordBestLapTimeMs >> 12) & 0x1F;
            data.b[4] = (PasswordBestLapTimeMs >> 4) & 0xFF;
            data.b[5] = (PasswordBestLapTimeMs << 4) & 0xF0;
            data.b[5] |= (PasswordTotalTimeMs >> 16) & 3;
            data.b[6] = (PasswordTotalTimeMs >> 8) & 0xFF;
            data.b[7] = PasswordTotalTimeMs & 0xFF;
            data.w[0] |= RngStateRand() & 0xC8E0;
            data.w[1] |= RngStateRand() & 0xC0000;
        }
        break;
    case 2:
        if (PasswordScore != 0) {
            data.b[0] = (initials >> 8) & 0xFF;
            data.b[1] = initials & 0xFF;
            data.b[2] = (s8)JetSkis[0].character;
            data.b[3] = (PasswordScore >> 16) & 0xF;
            data.b[4] = (PasswordScore >> 8) & 0xFF;
            data.b[5] = PasswordScore & 0xFF;
            data.w[0] |= RngStateRand() & 0xF8F0;
            data.w[1] |= RngStateRand() & 0xFFFF;
        }
        break;
    }
    if (data.w[0] != 0 || data.w[1] != 0) {
        encryptData((char*)data.b, 10);
        for (i = 0; i < 10; i++) {
            data.b[i] ^= lbl_80691B20[i % 5];
        }
        dataToStr((char*)data.b, ResultPasswordCode, 10);
    }
}

// The end of the challenge screen: either a code that the player can enter on the password screen, or a "sorry" message
void PrepareEndOfChallengeStrings(void) {
    lbl_80691B50 = 1;
    lbl_80691B34 = 0;
    memset(ResultTextLines, 0, sizeof(ResultTextLines));
    memset(lbl_80656D1C, -1, sizeof(lbl_80656D1C));
    if (ResultPasswordCode[0] == 0) {
        sprintf(ResultTextLines[0], "SORRY... YOU");
        sprintf(ResultTextLines[1], "DON'T QUALIFY");
        sprintf(ResultTextLines[2], "TO GET THE CODE");
        sprintf(ResultTextLines[3], "PLEASE TRY AGAIN");
        lbl_80691B38 = 0;
    } else {
        sprintf(ResultTextLines[0], "CONGRATULATIONS");
        sprintf(ResultTextLines[1], "YOUR CODE IS");
        sprintf(ResultTextLines[2], "%c%c%c%c-%c%c%c%c", ResultPasswordCode[0], ResultPasswordCode[1],
                ResultPasswordCode[2], ResultPasswordCode[3], ResultPasswordCode[4], ResultPasswordCode[5],
                ResultPasswordCode[6], ResultPasswordCode[7]);
        sprintf(ResultTextLines[3], "%c%c%c%c-%c%c%c%c", ResultPasswordCode[8], ResultPasswordCode[9],
                ResultPasswordCode[10], ResultPasswordCode[11], ResultPasswordCode[12], ResultPasswordCode[13],
                ResultPasswordCode[14], ResultPasswordCode[15]);
        sprintf(ResultTextLines[4], "%c%c%c%c-%c%c%c%c", lbl_80656C9C[0], lbl_80656C9C[1],
                lbl_80656C9C[2], lbl_80656C9C[3], lbl_80656C9C[4], lbl_80656C9C[5],
                lbl_80656C9C[6], lbl_80656C9C[7]);
        lbl_80691B38 = 0x1C;
    }
    lbl_80691B3A = 0;
}

// The result screen: the tiles of the text fly in, wait for A, then fly out
void EndOfChallengeScreenUpdate(void) {
    volatile s32 i;
    volatile s32 j;
    volatile s32 k;
    s32 len;
    s32 firstX;
    NameEntryTile* tile;

    if (lbl_80691B0C == 0) {
        if (DVDGetCommandBlockStatus(&NameEntryTPLDVDFileInfo.cb) != 0) {
            return;
        }
        lbl_80691B0C = 1;
        UnpackTexPalette(NameEntryTexPalette);
        if (NameEntryTexPalette->numDescriptors < 0x2A) {
            OSReport("NameEntryUpdate: %d < %d\n", NameEntryTexPalette->numDescriptors, 0x2A);
            OSPanic(__FILE__, 0x718, "NameEntryUpdate: number of texture in TPL is invalid\n");
        }
        for (i = 0; i < NameEntryTexPalette->numDescriptors; i++) {
            NameEntryTexPalette->descriptorArray[i].textureHeader->wrapS = GX_CLAMP;
            NameEntryTexPalette->descriptorArray[i].textureHeader->wrapT = GX_CLAMP;
        }
    }
    switch (lbl_80691B34) {
    case 0:
        // j is the row, k the tile
        for (j = 0, k = 0; j < 5; j++) {
            len = strlen(ResultTextLines[j]);
            firstX = 0x140 - (len - 1) * 0x28 / 2;
            for (i = 0; i < len; i++, k++) {
                lbl_80656D1C[k].targetX = firstX + i * 0x28;
                lbl_80656D1C[k].targetY = j * 0x30 + 0xA8;
                lbl_80656D1C[k].x = lbl_80656D1C[k].startX = lbl_80656D1C[k].targetX + 0x280;
                lbl_80656D1C[k].y = lbl_80656D1C[k].startY = lbl_80656D1C[k].targetY;
                lbl_80656D1C[k].phase = 0x1E;
                lbl_80656D1C[k].timer = k;
                lbl_80656D1C[k].baseIndex = ((lbl_80691B38 >> j) & 1) + 0x2A;
                if (ResultTextLines[j][i] >= '0' && ResultTextLines[j][i] <= '9') {
                    lbl_80656D1C[k].glyphIndex = ResultTextLines[j][i] - '0';
                } else if (ResultTextLines[j][i] >= 'A' && ResultTextLines[j][i] <= 'Z') {
                    lbl_80656D1C[k].glyphIndex = ResultTextLines[j][i] - 'A' + 10;
                } else if (ResultTextLines[j][i] == '-') {
                    lbl_80656D1C[k].glyphIndex = 36;
                } else if (ResultTextLines[j][i] == '.') {
                    lbl_80656D1C[k].glyphIndex = 37;
                } else if (ResultTextLines[j][i] == '\'') {
                    lbl_80656D1C[k].glyphIndex = 38;
                } else {
                    lbl_80656D1C[k].glyphIndex = -1;
                }
                if (ResultPasswordCode[0] != 0 && j > 1) {
                    lbl_80656D1C[k].y += 0x18;
                    lbl_80656D1C[k].targetY += 0x18;
                    lbl_80656D1C[k].startY += 0x18;
                }
            }
        }
        lbl_80691B34 = 1;
        PlaySfx(0x27, 0x7F, 0x40);
        break;
    case 1:
        // j counts the tiles that still move
        j = 0;
        for (i = 0; i < 80; i++) {
            tile = &lbl_80656D1C[i];
            if (tile->glyphIndex < 0) {
                continue;
            }
            if (tile->timer != 0) {
                tile->timer--;
                j++;
            } else if (tile->phase >= 0) {
                f32 t = (f32)tile->phase / 30.0f;
                f32 inv;

                t = t * (t * t);
                inv = 1.0f - t;
                tile->x = inv * tile->targetX + t * tile->startX;
                tile->y = inv * tile->targetY + t * tile->startY;
                tile->phase--;
                j++;
            } else if (tile->phase > -0x100) {
                tile->phase -= 0x40;
                tile->phase = MAX_ZERO(tile->phase + 0x100) - 0x100;
                j++;
            }
        }
        if (j == 0) {
            lbl_80691B34 = 2;
        }
        break;
    case 2:
        if (ButtonDownBitfield[0] & 0x100) {
            lbl_80691B34 = 4;
            PlaySfx(0x1F, 0x7F, 0x40);
        }
        break;
    case 4:
        for (j = 0, k = 0; j < 5; j++) {
            len = strlen(ResultTextLines[j]);
            firstX = 0x140 - (len - 1) * 0x28 / 2;
            for (i = 0; i < len; i++, k++) {
                lbl_80656D1C[k].x = lbl_80656D1C[k].targetX = firstX + i * 0x28;
                lbl_80656D1C[k].y = lbl_80656D1C[k].targetY = j * 0x30 + 0xA8;
                lbl_80656D1C[k].startX = lbl_80656D1C[k].targetX - 0x280;
                lbl_80656D1C[k].startY = lbl_80656D1C[k].targetY;
                lbl_80656D1C[k].phase = -0x100;
                lbl_80656D1C[k].timer = k;
                lbl_80656D1C[k].baseIndex = ((lbl_80691B38 >> j) & 1) + 0x2A;
                if (ResultTextLines[j][i] >= '0' && ResultTextLines[j][i] <= '9') {
                    lbl_80656D1C[k].glyphIndex = ResultTextLines[j][i] - '0';
                } else if (ResultTextLines[j][i] >= 'A' && ResultTextLines[j][i] <= 'Z') {
                    lbl_80656D1C[k].glyphIndex = ResultTextLines[j][i] - 'A' + 10;
                } else if (ResultTextLines[j][i] == '-') {
                    lbl_80656D1C[k].glyphIndex = 36;
                } else if (ResultTextLines[j][i] == '.') {
                    lbl_80656D1C[k].glyphIndex = 37;
                } else if (ResultTextLines[j][i] == '\'') {
                    lbl_80656D1C[k].glyphIndex = 38;
                } else {
                    lbl_80656D1C[k].glyphIndex = -1;
                }
                if (ResultPasswordCode[0] != 0 && j > 1) {
                    lbl_80656D1C[k].y += 0x18;
                    lbl_80656D1C[k].targetY += 0x18;
                    lbl_80656D1C[k].startY += 0x18;
                }
            }
        }
        lbl_80691B34 = 6;
        break;
    case 6:
        j = 0;
        for (i = 0; i < 80; i++) {
            tile = &lbl_80656D1C[i];
            if (tile->glyphIndex < 0) {
                continue;
            }
            if (tile->timer != 0) {
                tile->timer--;
                j++;
            } else if (tile->phase < 0) {
                tile->phase += 0x64;
                tile->phase = -MAX_ZERO(-tile->phase);
                j++;
            } else if (tile->phase <= 0x1E) {
                f32 t = (f32)tile->phase / 30.0f;
                f32 inv;

                t = t * (t * t);
                inv = 1.0f - t;
                tile->x = inv * tile->targetX + t * tile->startX;
                tile->y = inv * tile->targetY + t * tile->startY;
                tile->phase++;
                j++;
            }
        }
        break;
    }
    if (lbl_80691B34 != 6) {
        lbl_80691B3A += 0x10;
        if (lbl_80691B3A > 0xFF) {
            lbl_80691B3A = 0xFF;
        }
    } else if (GameKind_80690fe6 == 0 && ResultPasswordCode[0] == 0) {
        lbl_80691B3A -= 0x10;
        if (lbl_80691B3A < 0) {
            lbl_80691B3A = 0;
        }
        if (j == 0 && lbl_80691B3A == 0) {
            lbl_80691B50 = 0;
        }
    } else if (j == 0) {
        lbl_80691B50 = 0;
    }
}

void DrawEndOfChallengeScreen(void) {
    GXTexObj glyphTex;
    GXColor color = {0x80, 0xC4, 0xFF, 0x00};
    GXTexObj baseTex;
    s32 height;
    NameEntryTile* tile;
    s32 i;

    if (lbl_80691B0C == 0) {
        return;
    }
    SetupWaveBGPerspective();
    TEXGetGXTexObjFromPalette(NameEntryTexPalette, &glyphTex, 0x2E);
    height = GXGetTexObjHeight(&glyphTex);
    DrawScreenSpaceWaterOverlay(&glyphTex, 0, 0x20, GXGetTexObjWidth(&glyphTex), height, lbl_80691B3A, 0.0f);
    if (lbl_80691B50 == 0) {
        return;
    }
    for (i = 0; i < 80; i++) {
        s32 radius;
        s32 radiusY;
        s32 alpha;
        f32 ripple;

        tile = &lbl_80656D1C[i];
        if (tile->glyphIndex < 0) {
            continue;
        }
        TEXGetGXTexObjFromPalette(NameEntryTexPalette, &baseTex, tile->baseIndex);
        TEXGetGXTexObjFromPalette(NameEntryTexPalette, &glyphTex, tile->glyphIndex);
        if (tile->phase < 0) {
            s32 t = -tile->phase;

            radius = ((t + 0x300) * 20) / 1024;
            radiusY = radius;
            color.a = 0x80 - (t >> 1);
            alpha = (t * 64 >> 8) + 0xBF;
            ripple = (0x100 - t) / 256.0f;
        } else {
            ripple = 1.0f;
            color.a = 0x80;
            radius = 15;
            radiusY = 15;
            alpha = 0xBF;
        }
        DrawRippledTileOverlay(ripple, &glyphTex, tile->x - radius, tile->y - radiusY, radius * 2, radiusY * 2, alpha,
                               color, &baseTex);
        if (lbl_80691B34 == 1 || lbl_80691B34 == 6) {
            WaveBG_AddRippleCircle(tile->x, tile->y, radius, 80.0f * tile->phase / 30.0f);
        }
    }
}
