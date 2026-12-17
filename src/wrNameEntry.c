#include <dolphin.h>
#include <charPipeline/texPalette.h>
#include <stdio.h>
#include <string.h>
#include <placeholder.h>
#include <wr/jetski.h>
#include <wr/quickview.h>
#include <wr/waveBG.h>
#include <wr/wrjetski.h>
#include <wr/wrMain.h>
#include <wr/wrMainMenu.h>
#include <wr/wrMath.h>
#include <wr/wrMemCard.h>
#include <wr/wrNameEntry.h>
#include <wr/wrResult.h>
#include <wr/wrSaveData.h>
#include <wr/wrSound.h>
#include <version.h>

// The record name entry screen and the password entry screen: both load namEntry.tpl and share their state.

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
NameEntryTile EndOfChallengeTiles[80];
char ResultPasswordCode[16]; // lbl_80656CA8, 0 when the player does not qualify
char ResultTextLines[5][20]; // lbl_80656CB8
char EnteredPassword[12];
NameEntryTile NameEntryLetterTiles[8]; // the tiles of the entered letters
NameEntryTile NameEntryKeyTiles[42];
DVDFileInfo NameEntryTPLDVDFileInfo;

// .sbss, declared in reverse order of address
s16 PasswordGameKindBits; // 0x40 championship, 0x80 time attack, 0xC0 stunt mode, 0 free roam (DLPHNMOD)
s16 PasswordDifficultyBits; // 0x10 normal, 0x20 hard, 0x30 expert
s16 PasswordCourse;
s16 PasswordWeather; // for championship, the forecast index
s16 PasswordAcceptedOrDolphinMode;
s16 PasswordScreenActive;
s32 PasswordScore;
s32 PasswordTotalTimeMs;
s32 PasswordBestLapTimeMs;
s32 PasswordBestLapIndex;
s16 NameEntryActive;
s16 EndOfChallengeHeaderAlpha;
s8 EndOfChallengeHighlightRows;
s32 EndOfChallengeState;
s16 NameEntryRipplePhase;
s32 PlayerInitialsEntered;
s16 PasswordVerdictAlpha;
s16 PasswordVerdictState; // the accepted or rejected message: 0 fades in, 2 shown, 1 fades out, 3 gone
s16 PasswordScreenAlpha;
s8 PasswordData[6];
s16 NameEntryBackspaceCooldown;
s16 NameEntryStickRepeatDelay;
s16 NameEntryStickRepeatTimer;
s16 NameEntryCursor;
s16 NameEntryLength;
s16 NameEntryMaxLength;
s32 NameEntryState;
s16 NameEntryTPLLoaded;
TEXPalettePtr NameEntryTexPalette;

#define MENU_STATE 4
#define MAX_ZERO(x) ((x) & ~((x) >> 31))
#define BIT(x, n) (((x) >> (n)) & 1)

void NameEntryInit(void) {
    PAD_STACK(16);

    NameEntryState = 0;
    if (!DVDOpen(LOADSCR_DIR "/namEntry.tpl", &NameEntryTPLDVDFileInfo)) {
#if VERSION >= VERSION_USA
        OSPanic(__FILE__, 254, "NameEntryInit: error, cannot find namEntry.TPL\n");
#else
        OSPanic(__FILE__, 248, "NameEntryInit: error, cannot find namEntry.TPL\n");
#endif
    }
    if ((NameEntryTexPalette = OSAllocFromHeap(__OSCurrHeap, OSRoundUp32B(NameEntryTPLDVDFileInfo.length))) == NULL) {
#if VERSION >= VERSION_USA
        OSPanic(__FILE__, 259, "NameEntryInit: error, cannot allocate memory for TPL\n");
#else
        OSPanic(__FILE__, 256, "NameEntryInit: error, cannot allocate memory for TPL\n");
#endif
    }
    if (!DVDReadAsyncPrio(&NameEntryTPLDVDFileInfo, NameEntryTexPalette, NameEntryTPLDVDFileInfo.length, 0, NULL, 2)) {
#if VERSION >= VERSION_USA
        OSPanic(__FILE__, 263, "NameEntryInit: error, cannot initiate asynchronous read\n");
#else
        OSPanic(__FILE__, 260, "NameEntryInit: error, cannot initiate asynchronous read\n");
#endif
    }
    NameEntryTPLLoaded = 0;
    NameEntryActive = 1;
    NameEntryMaxLength = (NextGameState == MENU_STATE) ? 8 : 3;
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
    if (NameEntryTPLLoaded == 0) {
        if (DVDGetCommandBlockStatus(&NameEntryTPLDVDFileInfo.cb) != 0) {
            return;
        }
        NameEntryTPLLoaded = 1;
        UnpackTexPalette(NameEntryTexPalette);
        if (NameEntryTexPalette->numDescriptors < 0x2A) {
            OSReport("NameEntryUpdate: %d < %d\n", NameEntryTexPalette->numDescriptors, 0x2A);
#if VERSION >= VERSION_USA
            OSPanic(__FILE__, 314, "NameEntryUpdate: number of texture in TPL is invalid\n");
#else
            OSPanic(__FILE__, 311, "NameEntryUpdate: number of texture in TPL is invalid\n");
#endif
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
        if (NameEntryStickRepeatDelay != 0) {
            NameEntryStickRepeatDelay--;
        } else if (NameEntryStickRepeatTimer > 5) {
            NameEntryStickRepeatTimer = 5;
        }
        if (NameEntryStickRepeatTimer != 0) {
            NameEntryStickRepeatTimer--;
            PadStatus[0].stickX = PadStatus[0].stickY = 0;
        } else {
            NameEntryStickRepeatTimer = 20;
        }
    } else {
        NameEntryStickRepeatDelay = 20;
        NameEntryStickRepeatTimer = 0;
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
    switch (NameEntryState) {
    case 0:
        for (row = idx = 0; row < 4; row++) {
            for (i = 0; i < (row & 1) + 10; i++, idx++) {
                NameEntryKeyTiles[idx].targetX = (f32)(i * 50 + 95) - 25.0f * (row & 1);
                NameEntryKeyTiles[idx].targetY = row * 56 + 131;
                NameEntryKeyTiles[idx].x = NameEntryKeyTiles[idx].startX = NameEntryKeyTiles[idx].targetX + 640;
                NameEntryKeyTiles[idx].y = NameEntryKeyTiles[idx].startY = NameEntryKeyTiles[idx].targetY;
                NameEntryKeyTiles[idx].phase = 30;
                NameEntryKeyTiles[idx].timer = idx - row * 5;
                NameEntryKeyTiles[idx].glyphIndex = idx;
            }
        }
        NameEntryLength = 0;
        NameEntryCursor = 10;
        NameEntryStickRepeatDelay = 30;
        NameEntryStickRepeatTimer = 0;
        NameEntryBackspaceCooldown = 0;
        for (i = 0; i < NameEntryMaxLength; i++) {
            NameEntryLetterTiles[i].timer = 0;
        }
        if (NextGameState == MENU_STATE) {
            if (EnteredPassword[0] != 0) {
                for (i = 0; i < NameEntryMaxLength && EnteredPassword[i] != 0; i++) {
                    c = EnteredPassword[i];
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
                    NameEntryLetterTiles[NameEntryLength].x = NameEntryKeyTiles[glyph].targetX;
                    NameEntryLetterTiles[NameEntryLength].y = NameEntryKeyTiles[glyph].targetY;
                    NameEntryLetterTiles[NameEntryLength].targetX = NameEntryKeyTiles[glyph].targetX;
                    NameEntryLetterTiles[NameEntryLength].targetY = NameEntryKeyTiles[glyph].targetY;
                    NameEntryLetterTiles[NameEntryLength].startX = 320 - (NameEntryMaxLength - 1) * 50 / 2 + NameEntryLength * 50;
                    NameEntryLetterTiles[NameEntryLength].startY = 400;
                    NameEntryLetterTiles[NameEntryLength].glyphIndex = NameEntryKeyTiles[glyph].glyphIndex;
                    NameEntryLetterTiles[NameEntryLength].phase = 0;
                    NameEntryLetterTiles[NameEntryLength].timer = 0;
                    NameEntryLength++;
                }
            }
        } else if (PlayerInitialsEntered != 0) {
            for (i = 0; i < NameEntryMaxLength; i++) {
                c = PlayerInitials[i];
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
                NameEntryLetterTiles[NameEntryLength].x = NameEntryKeyTiles[glyph].targetX;
                NameEntryLetterTiles[NameEntryLength].y = NameEntryKeyTiles[glyph].targetY;
                NameEntryLetterTiles[NameEntryLength].targetX = NameEntryKeyTiles[glyph].targetX;
                NameEntryLetterTiles[NameEntryLength].targetY = NameEntryKeyTiles[glyph].targetY;
                NameEntryLetterTiles[NameEntryLength].startX = 320 - (NameEntryMaxLength - 1) * 50 / 2 + NameEntryLength * 50;
                NameEntryLetterTiles[NameEntryLength].startY = 400;
                NameEntryLetterTiles[NameEntryLength].glyphIndex = NameEntryKeyTiles[glyph].glyphIndex;
                NameEntryLetterTiles[NameEntryLength].phase = 0;
                NameEntryLetterTiles[NameEntryLength].timer = 0;
                NameEntryLength++;
            }
        }
        NameEntryState = 1;
        PlaySfx(0x27, 0x7F, 0x40);
        // fall through
    case 1:
        for (i = busy = 0; i < 42; i++) {
            tile = &NameEntryKeyTiles[i];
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
            NameEntryState = 2;
            if (NameEntryLength == NameEntryMaxLength) {
                PlaySfx(0xC0, 0x7F, 0x40);
            }
        }
        break;
    case 2:
        if (NameEntryLength == NameEntryMaxLength) {
            // The name is full: move the cursor to the end key by itself
            if (NameEntryCursor == 9 || NameEntryCursor == 20 || NameEntryCursor == 30) {
                NameEntryCursor--;
            }
            if (NameEntryCursor == 41) {
                if (ButtonDownBitfield[0] & 2) {
                    ButtonDownBitfield[0] |= 1;
                }
                ButtonDownBitfield[0] &= ~0xE;
            } else if (NameEntryCursor == 40) {
                if (ButtonDownBitfield[0] & 1) {
                    ButtonDownBitfield[0] |= 2;
                }
                ButtonDownBitfield[0] &= ~0xD;
            } else if (NameEntryCursor == 39) {
                NameEntryCursor++;
                ButtonDownBitfield[0] &= ~0xF;
                ButtonDownBitfield[0] = 2;
            } else {
                ButtonDownBitfield[0] &= ~0xF;
                if (GameStateFrameCounter & 1) {
                    if (NameEntryCursor < 31) {
                        ButtonDownBitfield[0] = 4;
                    } else {
                        ButtonDownBitfield[0] = 2;
                    }
                }
            }
        }
        if (ButtonDownBitfield[0] & 1) {
            if (NameEntryCursor == 0) {
                NameEntryCursor = 9;
            } else if (NameEntryCursor == 10) {
                NameEntryCursor = 20;
            } else if (NameEntryCursor == 21) {
                NameEntryCursor = 30;
            } else if (NameEntryCursor == 31) {
                NameEntryCursor = 41;
            } else {
                NameEntryCursor = (NameEntryCursor + 41) % 42;
            }
            PlaySfx(0x20, 0x7F, 0x40);
            moved = 1;
        } else if (ButtonDownBitfield[0] & 2) {
            if (NameEntryCursor == 9) {
                NameEntryCursor = 0;
            } else if (NameEntryCursor == 20) {
                NameEntryCursor = 10;
            } else if (NameEntryCursor == 30) {
                NameEntryCursor = 21;
            } else if (NameEntryCursor == 41) {
                NameEntryCursor = 31;
            } else {
                NameEntryCursor = (NameEntryCursor + 1) % 42;
            }
            if (NameEntryLength != NameEntryMaxLength) {
                PlaySfx(0x21, 0x7F, 0x40);
                moved = 1;
            }
        }
        if (ButtonDownBitfield[0] & 4) {
            if (NameEntryCursor == 41) {
                NameEntryCursor = 9;
            } else if (NameEntryCursor == 20) {
                NameEntryCursor = 30;
            } else if ((NameEntryCursor >= 0 && NameEntryCursor <= 9) || (NameEntryCursor >= 21 && NameEntryCursor <= 30)) {
                NameEntryCursor = (NameEntryCursor + 10) % 42;
            } else {
                NameEntryCursor = (NameEntryCursor + 11) % 42;
            }
            if (moved == 0) {
                PlaySfx(0x20, 0x7F, 0x40);
            }
        } else if (ButtonDownBitfield[0] & 8) {
            if (NameEntryCursor == 41) {
                NameEntryCursor = 30;
            } else if (NameEntryCursor == 20) {
                NameEntryCursor = 9;
            } else if ((NameEntryCursor >= 0 && NameEntryCursor <= 9) || (NameEntryCursor >= 21 && NameEntryCursor <= 30)) {
                NameEntryCursor = (NameEntryCursor + 31) % 42;
            } else {
                NameEntryCursor = (NameEntryCursor + 32) % 42;
            }
            if (moved == 0) {
                PlaySfx(0x21, 0x7F, 0x40);
            }
        }
        if (NameEntryBackspaceCooldown != 0) {
            NameEntryBackspaceCooldown--;
        } else if (ButtonDownBitfield[0] & 0x100) {
            if (NameEntryCursor == 40) {
                if (NameEntryLength != 0) {
                    NameEntryLength--;
                    PlaySfx(0x1E, 0x7F, 0x40);
                }
            } else if (NameEntryLength < NameEntryMaxLength && NameEntryCursor != 41) {
                NameEntryLetterTiles[NameEntryLength].x = NameEntryKeyTiles[NameEntryCursor].x;
                NameEntryLetterTiles[NameEntryLength].y = NameEntryKeyTiles[NameEntryCursor].y;
                NameEntryLetterTiles[NameEntryLength].targetX = NameEntryKeyTiles[NameEntryCursor].x;
                NameEntryLetterTiles[NameEntryLength].targetY = NameEntryKeyTiles[NameEntryCursor].y;
                NameEntryLetterTiles[NameEntryLength].startX = 320 - (NameEntryMaxLength - 1) * 50 / 2 + NameEntryLength * 50;
                NameEntryLetterTiles[NameEntryLength].startY = 400;
                NameEntryLetterTiles[NameEntryLength].glyphIndex = NameEntryKeyTiles[NameEntryCursor].glyphIndex;
                NameEntryLetterTiles[NameEntryLength].phase = 0;
                NameEntryLetterTiles[NameEntryLength].timer = 0;
                NameEntryLength++;
                if (NameEntryLength == NameEntryMaxLength) {
                    PlaySfx(0xC0, 0x7F, 0x40);
                } else {
                    PlaySfx(0x22, 0x7F, 0x40);
                }
            } else if (NameEntryCursor == 41) {
                NameEntryState = 3;
                if (NextGameState != MENU_STATE || NameEntryLength == 0) {
                    PlaySfx(0x1F, 0x7F, 0x40);
                } else {
                    PlaySfx(0x22, 0x7F, 0x40);
                }
            }
        } else if (ButtonDownBitfield[0] & 0x200) {
            if (NameEntryLength != 0) {
                NameEntryLength--;
                PlaySfx(0x1E, 0x7F, 0x40);
            }
            NameEntryBackspaceCooldown = 4;
        }
        for (i = 0; i < 42; i++) {
            tile = &NameEntryKeyTiles[i];
            if (i == NameEntryCursor) {
                tile->phase += 0x40;
            } else {
                tile->phase -= 0x20;
            }
            tile->phase = MAX_ZERO(tile->phase);
            tile->phase = 0x100 - MAX_ZERO(0x100 - tile->phase);
        }
        for (i = 0; i < NameEntryMaxLength; i++) {
            tile = &NameEntryLetterTiles[i];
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
            if (i < NameEntryLength) {
                tile->timer += 0x20;
                tile->timer = 0xFF - MAX_ZERO(0xFF - tile->timer);
            } else {
                tile->timer -= 0x40;
                tile->timer = MAX_ZERO(tile->timer);
            }
        }
        break;
    case 3:
        for (i = busy = 0; i < NameEntryMaxLength; i++) {
            tile = &NameEntryLetterTiles[i];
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
            if (i < NameEntryLength) {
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
            NameEntryState = 4;
        }
        break;
    case 4:
        for (row = idx = 0; row < 4; row++) {
            for (i = 0; i < (row & 1) + 10; i++, idx++) {
                NameEntryKeyTiles[idx].targetX = (f32)(i * 50 + 95) - 25.0f * (row & 1);
                NameEntryKeyTiles[idx].targetY = row * 56 + 131;
                NameEntryKeyTiles[idx].startX = NameEntryKeyTiles[idx].targetX - 640;
                NameEntryKeyTiles[idx].startY = NameEntryKeyTiles[idx].targetY;
                NameEntryKeyTiles[idx].phase = 0;
                NameEntryKeyTiles[idx].timer = idx - row * 5;
                NameEntryKeyTiles[idx].glyphIndex = idx;
            }
        }
        if (NextGameState == MENU_STATE) {
            for (i = 0; i < NameEntryMaxLength; i++) {
                if (i >= NameEntryLength) {
                    EnteredPassword[i] = 0;
                } else {
                    tile = &NameEntryLetterTiles[i];
                    if (tile->glyphIndex < 10) {
                        EnteredPassword[i] = tile->glyphIndex + '0';
                    } else if (tile->glyphIndex < 36) {
                        EnteredPassword[i] = tile->glyphIndex - 10 + 'A';
                    } else if (tile->glyphIndex == 36) {
                        EnteredPassword[i] = '-';
                    } else if (tile->glyphIndex == 37) {
                        EnteredPassword[i] = '.';
                    } else if (tile->glyphIndex == 38) {
                        EnteredPassword[i] = '\'';
                    } else {
                        EnteredPassword[i] = ' ';
                    }
                }
            }
            NameEntryState = 5;
            break;
        }
        if (NameEntryLength == 0) {
            PlayerInitials[0] = 'N';
            PlayerInitials[1] = 'S';
            PlayerInitials[2] = 'T';
            PlayerInitialsEntered = 0;
        } else {
            for (i = 0; i < NameEntryMaxLength; i++) {
                if (i >= NameEntryLength) {
                    PlayerInitials[i] = ' ';
                } else {
                    tile = &NameEntryLetterTiles[i];
                    if (tile->glyphIndex < 10) {
                        PlayerInitials[i] = tile->glyphIndex + '0';
                    } else if (tile->glyphIndex < 36) {
                        PlayerInitials[i] = tile->glyphIndex - 10 + 'A';
                    } else if (tile->glyphIndex == 36) {
                        PlayerInitials[i] = '-';
                    } else if (tile->glyphIndex == 37) {
                        PlayerInitials[i] = '.';
                    } else if (tile->glyphIndex == 38) {
                        PlayerInitials[i] = '\'';
                    } else {
                        PlayerInitials[i] = ' ';
                    }
                }
            }
            PlayerInitialsEntered = 1;
        }
        NameEntryState = 6;
        break;
    case 6:
        for (i = busy = 0; i < 42; i++) {
            tile = &NameEntryKeyTiles[i];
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
        for (i = 0; i < NameEntryMaxLength; i++) {
            tile = &NameEntryLetterTiles[i];
            tile->timer -= 0x10;
            tile->timer = MAX_ZERO(tile->timer);
            busy |= tile->timer != 0;
        }
        if (busy == 0) {
            NameEntryActive = 0;
        }
        break;
    }
}

void NameEntryDraw(void) {
    GXColor color = {0x80, 0xC4, 0xFF, 0x00};
    GXTexObj glyphTex;
    GXTexObj baseTex;
    GXTexObj glyphTex2;
    GXTexObj baseTex2;
    NameEntryTile* tile;
    s32 i;

    if (NameEntryTPLLoaded != 0 && NameEntryActive != 0) {
        SetupWaveBGPerspective();
        NameEntryRipplePhase = (NameEntryRipplePhase + 0x80) & 0xFFF;
        for (i = 0; i < 42; i++) {
            s32 halfW;
            s32 h;
            s32 halfH;
            s32 alpha;
            f32 ripple;

            tile = &NameEntryKeyTiles[i];
            TEXGetGXTexObjFromPalette(NameEntryTexPalette, &baseTex, (tile->glyphIndex & (NextGameState == MENU_STATE)) + 0x2A);
            TEXGetGXTexObjFromPalette(NameEntryTexPalette, &glyphTex, tile->glyphIndex);
            halfW = GXGetTexObjWidth(&glyphTex) / 2;
            h = GXGetTexObjHeight(&glyphTex) / 2;
            if (NameEntryState == 2) {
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
            DrawRippledTileOverlay(&glyphTex, tile->x - halfW, tile->y - halfH, halfW * 2, halfH * 2, alpha, color,
                                   &baseTex, ripple);
            if (NameEntryState == 2) {
                if (i == NameEntryCursor) {
                    WaveBG_AddRippleCircle(tile->x, tile->y, halfW, 32.0f * SinTable[NameEntryRipplePhase & 0xFFF]);
                    if (ButtonDownBitfield[0] & 0xF) {
                        WaveBG_SpawnSplashParticlesMaybe(tile->x, tile->y, halfW, halfW * 3, 12, 5, 12, 60, 8);
                    }
                }
            } else if (NameEntryState == 1 || NameEntryState == 6) {
                WaveBG_AddRippleCircle(tile->x, tile->y, halfW, 80.0f * tile->phase / 30.0f);
            }
        }
        for (i = 0; i < NameEntryMaxLength; i++) {
            s32 halfW;
            s32 halfH;

            tile = &NameEntryLetterTiles[i];
            if (tile->timer <= 0) {
                continue;
            }
            TEXGetGXTexObjFromPalette(NameEntryTexPalette, &baseTex2, (tile->glyphIndex & (NextGameState == MENU_STATE)) + 0x2A);
            TEXGetGXTexObjFromPalette(NameEntryTexPalette, &glyphTex2, tile->glyphIndex);
            halfW = GXGetTexObjWidth(&glyphTex2) / 2;
            halfH = GXGetTexObjHeight(&glyphTex2) / 2;
            color.a = 0;
            DrawRippledTileOverlay(&glyphTex2, tile->x - halfW, tile->y - halfH, halfW * 2, halfH * 2, tile->timer,
                                   color, &baseTex2, (0xFF - tile->timer) / 255.0f);
            if (tile->phase != 2) {
                WaveBG_AddRippleCircle(tile->x, tile->y, halfW, 0x60);
                WaveBG_SpawnSplashParticlesMaybe(tile->x, tile->y, halfW, halfW * 2, 4, 5, 10, 40, 8);
            }
        }
        if (NameEntryState == 4) {
            WaveBG_AddRippleRect(0x134 - (NameEntryMaxLength - 1) * 0x32 / 2, 0x184, (NameEntryMaxLength * 2 - 1) * 0x32 / 2, 0x19,
                                 0x80);
        } else if (NameEntryState != 6) {
            WaveBG_AddRippleRect(0x134 - (NameEntryMaxLength - 1) * 0x32 / 2, 0x184, (NameEntryMaxLength * 2 - 1) * 0x32 / 2, 0x19,
                                 32.0f * SinTable[NameEntryRipplePhase & 0xFFF]);
        }
    }
}

void PasswordEntryInit(void) {
    NameEntryState = 0;
    if (!DVDOpen(LOADSCR_DIR "/namEntry.tpl", &NameEntryTPLDVDFileInfo)) {
#if VERSION >= VERSION_USA
        OSPanic(__FILE__, 254, "NameEntryInit: error, cannot find namEntry.TPL\n");
#else
        OSPanic(__FILE__, 248, "NameEntryInit: error, cannot find namEntry.TPL\n");
#endif
    }
    if ((NameEntryTexPalette = OSAllocFromHeap(__OSCurrHeap, OSRoundUp32B(NameEntryTPLDVDFileInfo.length))) == NULL) {
#if VERSION >= VERSION_USA
        OSPanic(__FILE__, 259, "NameEntryInit: error, cannot allocate memory for TPL\n");
#else
        OSPanic(__FILE__, 256, "NameEntryInit: error, cannot allocate memory for TPL\n");
#endif
    }
    if (!DVDReadAsyncPrio(&NameEntryTPLDVDFileInfo, NameEntryTexPalette, NameEntryTPLDVDFileInfo.length, 0, NULL, 2)) {
#if VERSION >= VERSION_USA
        OSPanic(__FILE__, 263, "NameEntryInit: error, cannot initiate asynchronous read\n");
#else
        OSPanic(__FILE__, 260, "NameEntryInit: error, cannot initiate asynchronous read\n");
#endif
    }
    NameEntryTPLLoaded = 0;
    NameEntryActive = 1;
    NameEntryMaxLength = (NextGameState == MENU_STATE) ? 8 : 3;
    PasswordScreenAlpha = 0;
    PasswordVerdictState = 2;
    PasswordVerdictAlpha = 0;
    PasswordScreenActive = 1;
}

void PasswordEntryEnd(void) {
    DVDCancel(&NameEntryTPLDVDFileInfo.cb);
    DVDClose(&NameEntryTPLDVDFileInfo);
    if (NameEntryTexPalette != NULL) {
        OSFreeToHeap(__OSCurrHeap, NameEntryTexPalette);
    }
    NameEntryTexPalette = NULL;
}

void PasswordEntryUpdate(void) {
    s32 prevState;
    s32 prevFlag;
    s32 d;
    s32 parity;

    prevState = NameEntryState;
    if (PasswordScreenActive == 0) {
        return;
    }
    if (NameEntryActive != 0) {
        prevFlag = NameEntryLength;
        NameEntryUpdate();
        if (NameEntryTPLLoaded == 0) {
            return;
        }
        if (prevFlag == 0 && NameEntryState == 2 && (ButtonDownBitfield[0] & 0x200)) {
            PlaySfx(0x27, 0x7F, 0x40);
            NameEntryState = 3;
        }
        PasswordScreenAlpha += 0x20;
        d = 0xFF - PasswordScreenAlpha;
        PasswordScreenAlpha = 0xFF - MAX_ZERO(d);
    } else {
        PasswordScreenAlpha -= 0x20;
        if (PasswordScreenAlpha < -0x40) {
            PasswordScreenActive = 0;
        }
    }
    if (prevState != 5 && NameEntryState == 5 && NameEntryLength != 0) {
        PasswordAcceptedOrDolphinMode = 0;
        PasswordCourse = -1;
        PasswordWeather = -1;
        PasswordDifficultyBits = -1;
        PasswordGameKindBits = -1;
        PasswordScore = 0;
        PasswordBestLapIndex = 0;
        PasswordBestLapTimeMs = 0;
        PasswordTotalTimeMs = 0;
        memset(ResultPasswordCode, 0, sizeof(ResultPasswordCode));
        PlayerInitials[2] = ' ';
        PlayerInitials[1] = ' ';
        PlayerInitials[0] = ' ';
        PlayerInitialsEntered = 0;
#if VERSION >= VERSION_USA
        if (strcmp(EnteredPassword, "DLPHNMOD") == 0) {
            PasswordGameKindBits = 0;
            PasswordDifficultyBits = 0x10;
            PasswordWeather = 0;
            PasswordCourse = 0;
            PasswordAcceptedOrDolphinMode = 1;
        } else if (DecryptData((char*)PasswordData, strToData(EnteredPassword, (char*)PasswordData, 8)) == 0) {
#else
        if (DecryptData((char*)PasswordData, strToData(EnteredPassword, (char*)PasswordData, 8)) == 0) {
#endif
            PasswordAcceptedOrDolphinMode = PasswordData[0];
            PasswordGameKindBits = PasswordData[2] & 0xC0;
            PasswordDifficultyBits = PasswordData[2] & 0x30;
            if (PasswordGameKindBits == 0x40) {
                PasswordWeather = PasswordData[1] & 0xFF;
                PasswordCourse = 0;
            } else {
                PasswordWeather = PasswordData[1] & 0xF;
                PasswordCourse = (PasswordData[1] >> 4) & 0xF;
            }
            parity = BIT(PasswordAcceptedOrDolphinMode, 0) + BIT(PasswordAcceptedOrDolphinMode, 1) + BIT(PasswordAcceptedOrDolphinMode, 2) + BIT(PasswordAcceptedOrDolphinMode, 3)
                     + BIT(PasswordAcceptedOrDolphinMode, 4) + BIT(PasswordAcceptedOrDolphinMode, 5) + BIT(PasswordAcceptedOrDolphinMode, 6) + BIT(PasswordAcceptedOrDolphinMode, 7);
            if (!(parity & 1)
                || PasswordGameKindBits == 0 || PasswordDifficultyBits == 0 || PasswordWeather < 0
                || (PasswordGameKindBits == 0x40 && PasswordWeather >= 0xC0)
                || (PasswordGameKindBits == 0xC0 && PasswordWeather != 0)
                || (PasswordGameKindBits == 0xC0 && PasswordDifficultyBits == 0x10 && PasswordCourse == 6)
                || (PasswordGameKindBits == 0xC0 && PasswordDifficultyBits == 0x10 && PasswordCourse == 3)
                || (PasswordGameKindBits == 0xC0 && PasswordDifficultyBits == 0x20 && PasswordCourse == 0)
                || (PasswordGameKindBits == 0xC0 && PasswordDifficultyBits == 0x20 && PasswordCourse == 3)
                || (PasswordGameKindBits == 0xC0 && PasswordDifficultyBits == 0x30 && PasswordCourse == 0)
                || (PasswordGameKindBits == 0x80 && PasswordDifficultyBits == 0x10 && PasswordWeather >= 5)
                || (PasswordGameKindBits == 0x80 && PasswordDifficultyBits == 0x20 && PasswordWeather >= 7)
                || (PasswordGameKindBits == 0x80 && PasswordDifficultyBits == 0x30 && PasswordWeather >= 8)
                || (PasswordGameKindBits == 0x80 && PasswordDifficultyBits == 0x10 && PasswordCourse == 6)
                || (PasswordGameKindBits == 0x80 && PasswordDifficultyBits == 0x10 && PasswordCourse == 3)
                || (PasswordGameKindBits == 0x80 && PasswordDifficultyBits == 0x20 && PasswordCourse == 3)
                || (PasswordGameKindBits == 0x80 && PasswordCourse == 0)
                || PasswordCourse < 0 || PasswordCourse >= 10 || PasswordCourse == 9 || PasswordCourse == 5) {
                PasswordCourse = -1;
                PasswordWeather = -1;
                PasswordDifficultyBits = -1;
                PasswordGameKindBits = -1;
                PasswordAcceptedOrDolphinMode = 0;
            }
        }
#if VERSION >= VERSION_USA
        if (PasswordAcceptedOrDolphinMode != 0) {
            s16 savedCleared[4];

            memcpy(savedCleared, ChampionshipCleared, 8);
            ClearCardSaveFileBuffers();
            ResetGameDataToDefaults();
            if (PasswordGameKindBits == 0) {
                memcpy(ChampionshipCleared, savedCleared, 8);
            }
        }
#else
        if (PasswordAcceptedOrDolphinMode != 0) {
            ClearCardSaveFileBuffers();
            ResetGameDataToDefaults();
        }
#endif
        PasswordVerdictState = 0;
        PasswordVerdictAlpha = 0;
    }
    if (NameEntryState == 5 && NameEntryLength == 0) {
        NameEntryState = 6;
    }
    if (prevState == 5) {
        if (ButtonDownBitfield[0] & 0x100) {
            PasswordVerdictState = 1;
            PlaySfx(0x18, 0x7F, 0x40);
        }
        switch (PasswordVerdictState) {
        case 0:
            PasswordVerdictAlpha += 0x20;
            if (PasswordVerdictAlpha >= 0xFF) {
                PasswordVerdictState = 2;
                PasswordVerdictAlpha = 0xFF;
            }
            break;
        case 1:
            PasswordVerdictAlpha -= 0x20;
            if (PasswordVerdictAlpha < -0x20) {
                PasswordVerdictState = 3;
                PasswordVerdictAlpha = 0;
                NameEntryState = (PasswordAcceptedOrDolphinMode != 0) ? 6 : 2;
                if (NameEntryState == 6) {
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

    if (NameEntryTPLLoaded == 0 || PasswordScreenActive == 0 || PasswordScreenAlpha <= 0) {
        return;
    }
    SetupWaveBGPerspective();
    GXSetZMode(GX_FALSE, GX_LESS, GX_FALSE);
    NameEntryDraw();
    GXSetProjection(ScreenPlaneProjMtx, GX_PERSPECTIVE);
    GXLoadPosMtxImm(ScreenPlaneViewMtx, GX_PNMTX0);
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
    white.a = PasswordScreenAlpha * 0x49 / 100;
    DrawNameEntrySpriteDuotone(0x2C, 0, 0, black, white);
    white.r = white.g = white.b = 0xFF;
    white.a = PasswordScreenAlpha;
    DrawNameEntrySpriteDuotone(0x2D, 0, 0x18, black, white);
    DrawNameEntrySpriteDuotone(0x2E, 0, 0x20, black, white);
    if (PasswordVerdictAlpha > 0) {
        white.a = PasswordVerdictAlpha;
        DrawNameEntrySpriteDuotone(0x2F, 0x50, 0xA0, black, white);
        t = VIGetRetraceCount() % 40 - 20;
        t = (t ^ (t >> 31)) + ((t >> 31) & 1);
        white.r = ((20 - t) * 0xFF + t * 128) / 20;
        white.g = ((20 - t) * 0xDC + t * 128) / 20;
        white.b = t * 128 / 20;
        white.a = PasswordVerdictAlpha;
        DrawNameEntrySpriteDuotone(0x30, 0x64, 0x104, black, white);
        if (PasswordAcceptedOrDolphinMode != 0) {
            white.r = white.g = white.b = 0xFF;
            DrawNameEntrySpriteDuotone(0x32, 0x64, 0xB4, black, white);
            if (PasswordGameKindBits == 0x40) {
                row = 0;
            } else if (PasswordGameKindBits == 0x80) {
                row = 3;
#if VERSION >= VERSION_USA
            } else if (PasswordGameKindBits == 0xC0) {
                row = 6;
            } else {
                row = 9;
            }
#else
            } else {
                row = 6;
            }
#endif
            if (PasswordDifficultyBits == 0x10) {
                col = 0;
            } else if (PasswordDifficultyBits == 0x20) {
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
        char c = PlayerInitials[i];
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
            data.b[i] ^= PasswordData[i % 5];
        }
        dataToStr((char*)data.b, ResultPasswordCode, 10);
    }
}

// The end of the challenge screen: either a code that the player can enter on the password screen, or a "sorry" message
void PrepareEndOfChallengeStrings(void) {
    PasswordScreenActive = 1;
    EndOfChallengeState = 0;
    memset(ResultTextLines, 0, sizeof(ResultTextLines));
    memset(EndOfChallengeTiles, -1, sizeof(EndOfChallengeTiles));
    if (ResultPasswordCode[0] == 0) {
        sprintf(ResultTextLines[0], "SORRY... YOU");
        sprintf(ResultTextLines[1], "DON'T QUALIFY");
        sprintf(ResultTextLines[2], "TO GET THE CODE");
        sprintf(ResultTextLines[3], "PLEASE TRY AGAIN");
        EndOfChallengeHighlightRows = 0;
    } else {
#if VERSION >= VERSION_USA
        sprintf(ResultTextLines[0], "CONGRATULATIONS");
#else
        sprintf(ResultTextLines[0], "CONGRATULATION");
#endif
        sprintf(ResultTextLines[1], "YOUR CODE IS");
        sprintf(ResultTextLines[2], "%c%c%c%c-%c%c%c%c", ResultPasswordCode[0], ResultPasswordCode[1],
                ResultPasswordCode[2], ResultPasswordCode[3], ResultPasswordCode[4], ResultPasswordCode[5],
                ResultPasswordCode[6], ResultPasswordCode[7]);
        sprintf(ResultTextLines[3], "%c%c%c%c-%c%c%c%c", ResultPasswordCode[8], ResultPasswordCode[9],
                ResultPasswordCode[10], ResultPasswordCode[11], ResultPasswordCode[12], ResultPasswordCode[13],
                ResultPasswordCode[14], ResultPasswordCode[15]);
        sprintf(ResultTextLines[4], "%c%c%c%c-%c%c%c%c", EnteredPassword[0], EnteredPassword[1],
                EnteredPassword[2], EnteredPassword[3], EnteredPassword[4], EnteredPassword[5],
                EnteredPassword[6], EnteredPassword[7]);
        EndOfChallengeHighlightRows = 0x1C;
    }
    EndOfChallengeHeaderAlpha = 0;
}

// The result screen: the tiles of the text fly in, wait for A, then fly out
void EndOfChallengeScreenUpdate(void) {
    volatile s32 i;
    volatile s32 j;
    volatile s32 k;
    s32 len;
    s32 firstX;
    NameEntryTile* tile;

    if (NameEntryTPLLoaded == 0) {
        if (DVDGetCommandBlockStatus(&NameEntryTPLDVDFileInfo.cb) != 0) {
            return;
        }
        NameEntryTPLLoaded = 1;
        UnpackTexPalette(NameEntryTexPalette);
        if (NameEntryTexPalette->numDescriptors < 0x2A) {
            OSReport("NameEntryUpdate: %d < %d\n", NameEntryTexPalette->numDescriptors, 0x2A);
#if VERSION >= VERSION_USA
            OSPanic(__FILE__, 0x718, "NameEntryUpdate: number of texture in TPL is invalid\n");
#else
            OSPanic(__FILE__, 0x6FC, "NameEntryUpdate: number of texture in TPL is invalid\n");
#endif
        }
        for (i = 0; i < NameEntryTexPalette->numDescriptors; i++) {
            NameEntryTexPalette->descriptorArray[i].textureHeader->wrapS = GX_CLAMP;
            NameEntryTexPalette->descriptorArray[i].textureHeader->wrapT = GX_CLAMP;
        }
    }
    switch (EndOfChallengeState) {
    case 0:
        // j is the row, k the tile
        for (j = 0, k = 0; j < 5; j++) {
            len = strlen(ResultTextLines[j]);
            firstX = 0x140 - (len - 1) * 0x28 / 2;
            for (i = 0; i < len; i++, k++) {
                EndOfChallengeTiles[k].targetX = firstX + i * 0x28;
                EndOfChallengeTiles[k].targetY = j * 0x30 + 0xA8;
                EndOfChallengeTiles[k].x = EndOfChallengeTiles[k].startX = EndOfChallengeTiles[k].targetX + 0x280;
                EndOfChallengeTiles[k].y = EndOfChallengeTiles[k].startY = EndOfChallengeTiles[k].targetY;
                EndOfChallengeTiles[k].phase = 0x1E;
                EndOfChallengeTiles[k].timer = k;
                EndOfChallengeTiles[k].baseIndex = ((EndOfChallengeHighlightRows >> j) & 1) + 0x2A;
                if (ResultTextLines[j][i] >= '0' && ResultTextLines[j][i] <= '9') {
                    EndOfChallengeTiles[k].glyphIndex = ResultTextLines[j][i] - '0';
                } else if (ResultTextLines[j][i] >= 'A' && ResultTextLines[j][i] <= 'Z') {
                    EndOfChallengeTiles[k].glyphIndex = ResultTextLines[j][i] - 'A' + 10;
                } else if (ResultTextLines[j][i] == '-') {
                    EndOfChallengeTiles[k].glyphIndex = 36;
                } else if (ResultTextLines[j][i] == '.') {
                    EndOfChallengeTiles[k].glyphIndex = 37;
                } else if (ResultTextLines[j][i] == '\'') {
                    EndOfChallengeTiles[k].glyphIndex = 38;
                } else {
                    EndOfChallengeTiles[k].glyphIndex = -1;
                }
                if (ResultPasswordCode[0] != 0 && j > 1) {
                    EndOfChallengeTiles[k].y += 0x18;
                    EndOfChallengeTiles[k].targetY += 0x18;
                    EndOfChallengeTiles[k].startY += 0x18;
                }
            }
        }
        EndOfChallengeState = 1;
        PlaySfx(0x27, 0x7F, 0x40);
        break;
    case 1:
        // j counts the tiles that still move
        j = 0;
        for (i = 0; i < 80; i++) {
            tile = &EndOfChallengeTiles[i];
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
            EndOfChallengeState = 2;
        }
        break;
    case 2:
        if (ButtonDownBitfield[0] & 0x100) {
            EndOfChallengeState = 4;
            PlaySfx(0x1F, 0x7F, 0x40);
        }
        break;
    case 4:
        for (j = 0, k = 0; j < 5; j++) {
            len = strlen(ResultTextLines[j]);
            firstX = 0x140 - (len - 1) * 0x28 / 2;
            for (i = 0; i < len; i++, k++) {
                EndOfChallengeTiles[k].x = EndOfChallengeTiles[k].targetX = firstX + i * 0x28;
                EndOfChallengeTiles[k].y = EndOfChallengeTiles[k].targetY = j * 0x30 + 0xA8;
                EndOfChallengeTiles[k].startX = EndOfChallengeTiles[k].targetX - 0x280;
                EndOfChallengeTiles[k].startY = EndOfChallengeTiles[k].targetY;
                EndOfChallengeTiles[k].phase = -0x100;
                EndOfChallengeTiles[k].timer = k;
                EndOfChallengeTiles[k].baseIndex = ((EndOfChallengeHighlightRows >> j) & 1) + 0x2A;
                if (ResultTextLines[j][i] >= '0' && ResultTextLines[j][i] <= '9') {
                    EndOfChallengeTiles[k].glyphIndex = ResultTextLines[j][i] - '0';
                } else if (ResultTextLines[j][i] >= 'A' && ResultTextLines[j][i] <= 'Z') {
                    EndOfChallengeTiles[k].glyphIndex = ResultTextLines[j][i] - 'A' + 10;
                } else if (ResultTextLines[j][i] == '-') {
                    EndOfChallengeTiles[k].glyphIndex = 36;
                } else if (ResultTextLines[j][i] == '.') {
                    EndOfChallengeTiles[k].glyphIndex = 37;
                } else if (ResultTextLines[j][i] == '\'') {
                    EndOfChallengeTiles[k].glyphIndex = 38;
                } else {
                    EndOfChallengeTiles[k].glyphIndex = -1;
                }
                if (ResultPasswordCode[0] != 0 && j > 1) {
                    EndOfChallengeTiles[k].y += 0x18;
                    EndOfChallengeTiles[k].targetY += 0x18;
                    EndOfChallengeTiles[k].startY += 0x18;
                }
            }
        }
        EndOfChallengeState = 6;
        break;
    case 6:
        j = 0;
        for (i = 0; i < 80; i++) {
            tile = &EndOfChallengeTiles[i];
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
    if (EndOfChallengeState != 6) {
        EndOfChallengeHeaderAlpha += 0x10;
        if (EndOfChallengeHeaderAlpha > 0xFF) {
            EndOfChallengeHeaderAlpha = 0xFF;
        }
    } else if (GameKind_80690fe6 == 0 && ResultPasswordCode[0] == 0) {
        EndOfChallengeHeaderAlpha -= 0x10;
        if (EndOfChallengeHeaderAlpha < 0) {
            EndOfChallengeHeaderAlpha = 0;
        }
        if (j == 0 && EndOfChallengeHeaderAlpha == 0) {
            PasswordScreenActive = 0;
        }
    } else if (j == 0) {
        PasswordScreenActive = 0;
    }
}

void DrawEndOfChallengeScreen(void) {
    GXTexObj glyphTex;
    GXColor color = {0x80, 0xC4, 0xFF, 0x00};
    GXTexObj baseTex;
    s32 height;
    NameEntryTile* tile;
    s32 i;

    if (NameEntryTPLLoaded == 0) {
        return;
    }
    SetupWaveBGPerspective();
    TEXGetGXTexObjFromPalette(NameEntryTexPalette, &glyphTex, 0x2E);
    height = GXGetTexObjHeight(&glyphTex);
    DrawScreenSpaceWaterOverlay(&glyphTex, 0, 0x20, GXGetTexObjWidth(&glyphTex), height, EndOfChallengeHeaderAlpha, 0.0f);
    if (PasswordScreenActive == 0) {
        return;
    }
    for (i = 0; i < 80; i++) {
        s32 radius;
        s32 radiusY;
        s32 alpha;
        f32 ripple;

        tile = &EndOfChallengeTiles[i];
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
        DrawRippledTileOverlay(&glyphTex, tile->x - radius, tile->y - radiusY, radius * 2, radiusY * 2, alpha, color,
                               &baseTex, ripple);
        if (EndOfChallengeState == 1 || EndOfChallengeState == 6) {
            WaveBG_AddRippleCircle(tile->x, tile->y, radius, 80.0f * tile->phase / 30.0f);
        }
    }
}
