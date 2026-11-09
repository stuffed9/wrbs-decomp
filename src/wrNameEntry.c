#include <dolphin.h>
#include <charPipeline/texPalette.h>
#include <stdio.h>
#include <string.h>
#include <placeholder.h>
#include <wr/jetski.h>
#include <wr/waveBG.h>
#include <wr/wrMemCard.h>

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

typedef struct NameEntryBuf {
    u8 unk0[0xA0];
    char name[8]; // 0xA0
    u8 unkA8[4]; // 0xA8
} NameEntryBuf;

// .bss, declared in reverse order of address
u8 lbl_80656D1C[0x640]; // TODO: the object is 0x644 bytes in symbols.txt
char ResultPasswordCode[16]; // lbl_80656CA8, 0 when the player does not qualify
char ResultTextLines[5][20]; // lbl_80656CB8
NameEntryBuf lbl_80656BFC;
u8 lbl_806568B4[0x348];
DVDFileInfo NameEntryTPLDVDFileInfo;
extern s32 lbl_80691B34;
extern s8 lbl_80691B38;
extern s16 lbl_80691B3A;
extern TEXPalettePtr NameEntryTexPalette;
extern s16 lbl_80691B0C;
extern s32 lbl_80691B10;
extern s16 lbl_80691B14;
extern s16 lbl_80691B26;
extern s16 lbl_80691B28;
extern s16 lbl_80691B2A;
extern s16 lbl_80691B3C;
extern s16 lbl_80691B50;

#define MENU_STATE 4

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

// Draws sprite `index` of the TPL at (x, y) on the screen plane, tinted from `color0` (black of the texture) to `color1` (white)
void DrawNameEntrySpriteDuotone(s32 index, s32 x, s32 y, GXColor* color0, GXColor* color1) {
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
    GXSetTevColor(GX_TEVREG0, *color0);
    GXSetTevColor(GX_TEVREG1, *color1);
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
        sprintf(ResultTextLines[4], "%c%c%c%c-%c%c%c%c", lbl_80656BFC.name[0], lbl_80656BFC.name[1],
                lbl_80656BFC.name[2], lbl_80656BFC.name[3], lbl_80656BFC.name[4], lbl_80656BFC.name[5],
                lbl_80656BFC.name[6], lbl_80656BFC.name[7]);
        lbl_80691B38 = 0x1C;
    }
    lbl_80691B3A = 0;
}

// TODO: only registers differ, in the three unrolled copies of the initials loop (digit in r8, the sum in r6 then r7).
// The password for the result of a race: the initials and the result packed in 10 bytes, scrambled and written as text
void GenerateResultPasswordCode(void) {
    union {
        u8 b[10];
        s32 w[3];
    } data;
    s32 initials;
    s32 i;

    memset(data.b, 0, sizeof(data.b));
    initials = 0;
    for (i = 0; i < 3; i++) {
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
