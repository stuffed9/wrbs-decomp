#include <dolphin.h>
#include <dolphin/si.h>
#include <string.h>
#include <charPipeline/texPalette.h>
#include "placeholder.h"

// The memory card: the save file buffers, the password cipher and the memory card screens.

#define SAVE_FILE_SIZE 0x4000
#define SAVE_FILE_COUNT 3

#define MAX_ZERO(x) ((x) & ~((x) >> 31))
#define CLAMP_BYTE(x) (0xFF - MAX_ZERO(0xFF - MAX_ZERO(x)))
#define CLAMP_256(x) (0x100 - MAX_ZERO(0x100 - MAX_ZERO(x)))

extern s32 NextGameState;
extern s32 ChampionshipCareerPoints[4];
extern s32 SavedChampionshipCareerPoints[4];
extern u32 ButtonPressedBitfield[PAD_MAX_CONTROLLERS];
extern u32 ButtonDownBitfield[PAD_MAX_CONTROLLERS];
extern PADStatus PadStatus[PAD_MAX_CONTROLLERS];
extern s16 SmthDvdCheckDiskFailed;

u32 PlaySfx(u16 fxId, s16 volume, u8 pan);
void WaveBGInit(void);
void WaveBGEnd(void);
void WaveBGUpdate(void);
void WaveBGDraw(void);
void SetupWaveBGPerspective(void);
void DrawScreenSpaceWaterOverlay(GXTexObj* tex, s32 x, s32 y, s32 width, s32 height, s32 alpha, f32 refraction);
void SndQuit(void);
void ShutdownMusicStreamBlocking(void);
void LCDisable(void);
s32 CARDFormatAsync(s32 chan, void (*callback)(s32, s32));
void WaveLoadTPLAdd(void* dst, const char* path);
void CancelDVDReadByFilename(const char* path);
void LoadGameDataFromSaveSlot(void);
void ResetGameDataToDefaults(void);
void ResetCharacterAndControllerMenuSettings(void);
void StoreGameDataToSaveSlot(void);
s32 PollAsyncTexPaletteLoadsMaybe_80011350(void);

char* CardFileName = "WAVERACE BLUESTORM";

static u8 CardFileBuffer[0x22000] ATTRIBUTE_ALIGN(32);
static s32 CardSaveFileBackupChecksums[3];
static s32* CardSaveFileBuffers[4];
static s32 CardSaveFileChecksums[3];
static u8 lbl_80656768[0x3C]; // TODO: unknown
static Mtx44 lbl_806567A4;
static Mtx lbl_806567E4;
static CARDFileInfo lbl_80656814;
static CARDFileInfo lbl_80656828;
static CARDFileInfo lbl_8065683C;
static CARDFileInfo lbl_80656850;
static CARDFileInfo lbl_80656864;

s16 MemCardScreenActive;
s16 lbl_80691A9A;
s32 lbl_80691A9C;
s32 MemCardState;
s32 MemCardNextState;
s32 MemCardSubState;
s32 MemCardNextSubState;
s16 lbl_80691AB0;
s16 MemCardScreenAlpha;
s16 lbl_80691AB4;
s16 lbl_80691AB6;
s16 lbl_80691AB8;
s16 lbl_80691ABA;
s16 lbl_80691ABC;
s16 lbl_80691ABE;
s16 lbl_80691AC0;
s16 MemCardChannel;
s32 lbl_80691AC4;
s32 lbl_80691AC8;
void* lbl_80691ACC;
s16 lbl_80691AD0;
s16 SelectedSaveSlot;
s16 NewlyCreatedSaveSlotsMask;
s16 lbl_80691AD6;
s32 lbl_80691AD8;
s32 lbl_80691ADC;
s32 MemCardProgress;
s16 MemCardMenuCursor;
s16 lbl_80691AE6;
s16 lbl_80691AE8;
s16 MemCardHighlightPulse;
TEXPalettePtr lbl_80691AEC;
s16 lbl_80691AF0;
s16 SaveSlotPanelBrightness[3];
s8 lbl_80691AFA;
s32 lbl_80691AFC;
s16 lbl_80691B00[4];

void InitCardSaveFile(s32 index);
void ReadCardSaveFile(void);
void WriteSaveSlotToCard(void);
void CreateCardSaveFile(void);
void VerifyAndRepairCardSaveFile(void);
void CreateNewSaveInSlot(void);
void LoadSelectedSaveSlot(void);
void BeginSaveSlotSelect(void);
void UpdateSaveSlotSelect(void);
void DrawFullscreenColorQuad(s32 red, s32 green, s32 blue, s32 alpha);
void DrawTintedTextureAt(s32 index, s32 x, s32 y, GXColor color0, GXColor color1);
void DrawTexturedPanelWithOverlayMaybe_800d5574(s32 x, s32 y, s32 width, s32 height, s32 fadeAlpha, s32 progress);
void DrawMemCardMessageBox(s32* lines, s32 highlighted, s32 fadeAlpha);
void DrawSaveSlotSelect(void);

// CRC-32, with a nonstandard initial value and with the bits fed in at the bottom
// TODO: 3 lines left: the original has a dead `b` after the return, like the cipher functions below.
u32 ComputeSaveChecksum(char* data, s32 size) {
    s32 i;
    u32 carry = 0;
    u32 crc = 0x87654321;
    s32 numBits = size * 8;

    for (i = 0; i < numBits; i++) {
        crc ^= 0x04C11DB7 >> ((carry ^ 1) << 5);
        carry = crc >> 31;
        crc <<= 1;
        crc |= (data[i / 8] >> (7 - (i & 7))) & 1;
    }
    return crc;
}

static inline s16 ComputeDataChecksum(char* data, s32 size) {
    s32 i;
    s16 carry = 0;
    s16 crc = 0x8421;
    s32 numBits = size * 8;

    for (i = 0; i < numBits; i++) {
        crc ^= 0x2D >> ((carry ^ 1) * 16);
        carry = ((u32)crc >> 15) & 1;
        crc <<= 1;
        crc |= (data[i / 8] >> (7 - (i & 7))) & 1;
    }
    return crc;
}

// TODO: the same dead `b` as ComputeSaveChecksum (3 lines left). Also in DecryptData, dataToStr and strToData.
s32 encryptData(char* data, s32 size) {
    volatile u32 key;
    volatile s32 i;
    volatile s32 j;
    PAD_STACK(4);

    if (data == NULL || size <= 2) {
        OSPanic(__FILE__, 514, "encryptData: invalid arguments\n");
    }
    if (data[size - 1] != 0 || data[size - 2] != 0) {
        OSPanic(__FILE__, 518, "encryptData: error, the last 2 bytes of the input data MUST be 0\n");
    }
    key = ComputeDataChecksum(data, size);
    for (i = 0; i < size - 1; i++) {
        data[i] ^= (key >> 8) & 0xFF;
    }
    for (i = 0; i < size; i++) {
        data[i] ^= key & 0xFF;
    }
    for (i = 0; i < size; i++) {
        for (j = i + 1; j < size; j++) {
            data[j] ^= data[i];
        }
    }
    for (i = 0; i < size; i++) {
        data[i] += 7;
    }
    for (i = 0; i < size / 2; i += 2) {
        j = size - i - 1;
        data[i] ^= data[j];
        data[j] ^= data[i];
        data[i] ^= data[j];
    }
    return 0;
}

// TODO: still nonmatching: registers in the inlined checksum, and the dead `b`.
s32 DecryptData(char* data, s32 size) {
    volatile s32 i;
    volatile s32 j;

    if (data == NULL || size <= 2) {
        return -1;
    }
    for (i = 0; i < size / 2; i += 2) {
        j = size - i - 1;
        data[i] ^= data[j];
        data[j] ^= data[i];
        data[i] ^= data[j];
    }
    for (i = 0; i < size; i++) {
        data[i] -= 7;
    }
    for (i = size - 2; i >= 0; i--) {
        for (j = i + 1; j < size; j++) {
            data[j] ^= data[i];
        }
    }
    for (i = 0, j = data[size - 1]; i < size - 1; i++) {
        data[i] ^= j;
    }
    for (i = 0, j = data[size - 2]; i < size - 2; i++) {
        data[i] ^= j;
    }
    if (ComputeDataChecksum(data, size) != 0) {
        return -1;
    }
    data[size - 2] = 0;
    data[size - 1] = 0;
    return 0;
}

s32 dataToStr(char* data, char* str, s32 size) {
    s32 numBits;
    s32 length;
    volatile s32 i;

    if (data == NULL || str == NULL || size <= 0) {
        OSPanic(__FILE__, 594, "dataToStr: invalid arguments\n");
    }
    numBits = size * 8;
    length = (numBits + 4) / 5;
    memset(str, 0, length);
    for (i = 0; i < numBits; i++) {
        str[i / 5] |= ((data[i / 8] >> (7 - (i & 7))) & 1) << (i % 5);
    }
    for (i = 0; i <= (numBits - 1) / 5; i++) {
        if (str[i] < 8) {
            str[i] = str[i] + 0x32;
        } else {
            str[i] = str[i] + 0x39;
        }
        if (str[i] == 0x49) {
            str[i] = 0x5A;
        } else if (str[i] == 0x4F) {
            str[i] = 0x59;
        }
    }
    return length;
}

s32 strToData(char* str, char* data, s32 length) {
    char copy[64];
    s32 numBits;
    s32 size;
    volatile s32 i;

    if (str == NULL || data == NULL || length <= 0 || length > 64) {
        OSPanic(__FILE__, 628, "strToData: invalid arguments\n");
    }
    memcpy(copy, str, length);
    numBits = length * 5;
    size = (numBits + 7) / 8;
    memset(data, 0, size);
    for (i = 0; i < length; i++) {
        if (str[i] < 0x32 || str[i] > 0x5A || (str[i] > 0x39 && str[i] < 0x41) || str[i] == 0x49 || str[i] == 0x4F) {
            break;
        }
        if (str[i] == 0x5A) {
            str[i] = 0x49;
        } else if (str[i] == 0x59) {
            str[i] = 0x4F;
        }
        if (str[i] <= 0x39) {
            str[i] = str[i] - 0x32;
        } else {
            str[i] = str[i] - 0x39;
        }
    }
    if (i != length) {
        memcpy(str, copy, length);
        return -1;
    }
    for (i = 0; i < numBits; i++) {
        data[i / 8] |= ((str[i / 5] >> (i % 5)) & 1) << (7 - (i % 8));
    }
    memcpy(str, copy, length);
    return size;
}

void InitMemCardBuffersAndDefaults(void);

// TODO: these unused vectors only explain the first copy of them in .rodata, which nothing reads.
void MemCardSystemInit(void) {
    Vec eye = { 320.0f, 240.0f, 240.0f };
    Vec target = { 320.0f, 0.0f, 240.0f };
    Vec up = { 0.0f, 0.0f, -1.0f };

    CARDInit();
    InitMemCardBuffersAndDefaults();
}

void InitMemCardBuffersAndDefaults(void) {
    Vec eye = { 320.0f, 240.0f, 240.0f };
    Vec target = { 320.0f, 0.0f, 240.0f };
    Vec up = { 0.0f, 0.0f, -1.0f };
    s32 i;

    if (MemCardScreenActive == 0) {
        for (i = 0; i < SAVE_FILE_COUNT; i++) {
            CardSaveFileBuffers[i] = (s32*)(CardFileBuffer + 0x6000 + i * SAVE_FILE_SIZE);
            InitCardSaveFile(i);
        }
        CardSaveFileBuffers[i] = (s32*)(CardFileBuffer + 0x12000);
        InitCardSaveFile(3);
        ResetGameDataToDefaults();
        MemCardChannel = 0;
        MTXPerspective(lbl_806567A4, 90.0f, 4.0f / 3.0f, 120.0f, 480.0f);
        C_MTXLookAt(lbl_806567E4, &eye, &up, &target);
        lbl_80691A9A = 0;
    }
}

void LoadCardMenuPopupTPL(void) {
    if (lbl_80691AEC == NULL) {
        WaveLoadTPLAdd(&lbl_80691AEC, "LoadScr/cardMPop.tpl");
    }
}

void MemCardInit(void) {
    void* buffer;
    PAD_STACK(16);

    if (NextGameState == 3) {
        if (*CardSaveFileBuffers[SelectedSaveSlot] & 1) {
            NextGameState = 4;
            return;
        }
        WaveBGInit();
    }
    if (NextGameState == 3) {
        lbl_80691AB0 = 1;
        MemCardScreenAlpha = 0xFF;
        lbl_80691AB4 = 0;
        lbl_80691AB6 = 0;
        lbl_80691AB8 = 0;
        lbl_80691ABA = 3;
        lbl_80691ABC = 0;
    } else {
        lbl_80691AB0 = 0;
        MemCardScreenAlpha = 0;
        lbl_80691AB4 = 1;
        lbl_80691AB6 = 1;
        lbl_80691AB8 = 0;
        lbl_80691ABA = 3;
        lbl_80691ABC = 0;
        lbl_80691AD0 = SelectedSaveSlot;
        CardSaveFileBackupChecksums[0] = CardSaveFileChecksums[0];
        CardSaveFileBackupChecksums[1] = CardSaveFileChecksums[1];
        CardSaveFileBackupChecksums[2] = CardSaveFileChecksums[2];
        lbl_80691ACC = buffer = OSAllocFromHeap(__OSCurrHeap, 0x18000);
        if (buffer == NULL) {
            OSPanic(__FILE__, 963, "MemCardInit: error, cannot allocate memory\n");
        }
        memcpy(lbl_80691ACC, CardFileBuffer, 0x18000);
        lbl_80691AD6 = 0;
    }
    MemCardState = 0;
    MemCardNextState = 0x40;
    MemCardSubState = 0;
    MemCardNextSubState = 0;
    lbl_80691AC0 = 0x1E;
    MemCardChannel = 0;
    lbl_80691AC4 = 0;
    lbl_80691AC8 = 0;
    SelectedSaveSlot = 0;
    MemCardMenuCursor = 0;
    lbl_80691AE8 = 0;
    lbl_80691ABE = 0;
    MemCardHighlightPulse = 0;
    LoadCardMenuPopupTPL();
    lbl_80691AF0 = 0;
    lbl_80691A9C = NextGameState;
    MemCardScreenActive = 1;
    lbl_80691A9A = 0;
}

void MemCardEnd(void) {
    CancelDVDReadByFilename("LoadScr/cardMPop.tpl");
    if (lbl_80691A9C == 3) {
        WaveBGEnd();
    }
    if (lbl_80691AEC != NULL) {
        OSFreeToHeap(__OSCurrHeap, lbl_80691AEC);
    }
    if (lbl_80691ACC != NULL) {
        OSFreeToHeap(__OSCurrHeap, lbl_80691ACC);
    }
    lbl_80691AEC = NULL;
    lbl_80691ACC = NULL;
    MemCardScreenActive = 0;
    lbl_80691A9A = 0;
}

// TODO: nonmatching: the block for SmthDvdCheckDiskFailed is laid out like a loop in the original, `b test; body; test: bne body`.
// A `while` around it with a `break` at the end of the body gives the original's asm, but it would be odd source.
void MemCardUpdate(void) {
    s32 bytesFree;
    s32 filesFree;
    CARDFileInfo fileInfo;
    s32 result;
    s32 i;
    PAD_STACK(8);

    if (lbl_80691AF0 == 0 && PollAsyncTexPaletteLoadsMaybe_80011350() != 0) {
        return;
    }
    lbl_80691AF0 = 1;
    if (lbl_80691A9C == 3) {
        WaveBGUpdate();
    }
    if (MemCardScreenActive == 0) {
        return;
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
    if (lbl_80691AE8 > 0) {
        if (PadStatus[0].stickX != 0 || PadStatus[0].stickY != 0) {
            lbl_80691AE8--;
        } else {
            lbl_80691AE8 = 0;
        }
    }
    if (lbl_80691AE8 > 0) {
        PadStatus[0].stickX = 0;
        PadStatus[0].stickY = 0;
    } else if (PadStatus[0].stickX != 0 || PadStatus[0].stickY != 0) {
        lbl_80691AE8 = 15;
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
    if (lbl_80691A9C != 3) {
        if (MemCardNextState != 0xC && MemCardNextState != 0xD && MemCardNextState != 0xE && MemCardNextState != 0x10) {
            if (lbl_80691AB8 != 0xFF && lbl_80691AB8 < 0x2DF) {
                lbl_80691AB8 += 0x20;
                if (lbl_80691AB8 == 0xFF) {
                    lbl_80691AB8++;
                }
                return;
            }
            lbl_80691AB8 = 0xFF;
        } else {
            if ((lbl_80691AB8 -= 0x20) < -0x40) {
                lbl_80691AB8 = 0;
            }
        }
    }
    switch (lbl_80691AB6) {
    case 0:
        if ((lbl_80691AB8 += 0x20) >= 0xFF) {
            lbl_80691AB8 = 0xFF;
            lbl_80691AB6 = 1;
        }
        break;
    case 2:
        if ((lbl_80691AB8 -= 0x20) < -0x40) {
            lbl_80691AB8 = 0;
            lbl_80691AB6 = 3;
            MemCardState = MemCardNextState;
        }
        break;
    case 1:
    default:
        switch (lbl_80691AB0) {
        case 0:
            if ((MemCardScreenAlpha += 0x20) >= 0xFF) {
                MemCardScreenAlpha = 0xFF;
                lbl_80691AB0 = 1;
                lbl_80691AB4 >>= 1;
            }
            break;
        case 2:
            if ((MemCardScreenAlpha -= 0x20) < -0x40) {
                MemCardState = MemCardNextState;
                MemCardScreenAlpha = 0;
                lbl_80691AB0 = 0;
                lbl_80691AB4 >>= 1;
                MemCardMenuCursor = MemCardState == 0x11 ? 0 : 1;
            }
            break;
        case 1:
        default:
            if (CARDProbe(MemCardChannel) == 0
                && (MemCardState == 0x11 || MemCardState == 0x12 || MemCardState == 0x15 || MemCardState == 0x19
                    || MemCardState == 0x1F || MemCardState == 0x21)) {
                MemCardNextState = 0;
                lbl_80691AB0 = 2;
                lbl_80691ABA = 2;
                MemCardNextSubState = 0;
                if (MemCardState == 0x12) {
                    lbl_80691AB4 = 7;
                }
            }
            break;
        }
        switch (lbl_80691ABA) {
        case 1:
            break;
        case 0:
            if ((lbl_80691ABC += 0x20) >= 0xFF) {
                lbl_80691ABC = 0xFF;
                lbl_80691ABA = 1;
                lbl_80691AB4 >>= 1;
            }
            break;
        case 2:
            if ((lbl_80691ABC -= 0x20) < -0x40) {
                lbl_80691ABC = 0;
                lbl_80691ABA = MemCardNextSubState != 0 ? 0 : 3;
                MemCardSubState = MemCardNextSubState;
                MemCardNextSubState = 0;
                lbl_80691AB4 >>= 1;
            }
            break;
        }
        break;
    }
    if (MemCardState != 0x12) {
        if (lbl_80691AB0 == 2 && (MemCardNextState == 0xC || MemCardNextState == 0xE)) {
            lbl_80691ABE -= 0x20;
        } else {
            lbl_80691ABE += 0x20;
        }
    } else if (MemCardSubState == 0 || (lbl_80691ABA == 2 && MemCardNextSubState == 0)) {
        lbl_80691ABE -= 0x20;
    } else {
        lbl_80691ABE += 0x20;
    }
    lbl_80691ABE = MAX_ZERO(lbl_80691ABE);
    lbl_80691ABE = 0xFF - MAX_ZERO(0xFF - lbl_80691ABE);
    if (lbl_80691AB6 == 0 || lbl_80691AB6 == 2 || lbl_80691AB0 == 0 || lbl_80691AB0 == 2 || lbl_80691ABA == 0
        || lbl_80691ABA == 2) {
        return;
    }
    MemCardHighlightPulse = (MemCardHighlightPulse + 11) % 20 - 10;
    // TODO: this flag looks like "quit to menu requested", and it may never be set while this screen runs.
    if (SmthDvdCheckDiskFailed != 0 && lbl_80691A9A == 0) {
        if (MemCardState != 0x12 && MemCardState != 0x11) {
            CARDUnmount(MemCardChannel);
            if (lbl_80691A9C == 3) {
                MemCardNextState = 0xF;
                lbl_80691AB6 = 2;
            } else {
                MemCardNextState = 0xF;
                lbl_80691AB0 = 2;
                lbl_80691AB4 = 0xF;
            }
        } else if (MemCardSubState == 0 || (MemCardSubState == 0x20 || MemCardSubState == 0x21 || MemCardSubState == 0x22)) {
            CARDUnmount(MemCardChannel);
            if (lbl_80691A9C == 3) {
                MemCardNextState = 0xF;
                lbl_80691AB6 = 2;
            } else {
                MemCardNextState = 0xF;
                MemCardNextSubState = 0;
                lbl_80691AB0 = 2;
                lbl_80691ABA = 2;
                lbl_80691AB4 = 0xF;
            }
        }
    }
    lbl_80691A9A = 0;
    switch (MemCardState) {
    case 0:
        MemCardState = 1;
        lbl_80691AC0 = 0x1E;
        break;
    case 1:
        result = CARDProbeEx(MemCardChannel, &lbl_80691AC8, &lbl_80691AC4);
        if (result != 0 || lbl_80691AC0 > 0x16) {
            if (lbl_80691AC0-- < 0) {
                switch (result) {
                case -3:
                case -2:
                    MemCardNextState = 0x13;
                    lbl_80691AB0 = 2;
                    break;
                default:
                    MemCardNextState = 0x14;
                    lbl_80691AB0 = 2;
                    break;
                }
            }
        } else {
            MemCardState = 2;
        }
        break;
    case 2:
        if (lbl_80691AC4 != 0x2000) {
            MemCardNextState = 0x14;
            lbl_80691AB0 = 2;
        } else {
            MemCardState = 3;
        }
        break;
    case 3:
        CARDMountAsync(MemCardChannel, CardFileBuffer + 0x18000, NULL, NULL);
        MemCardState = 4;
        break;
    case 4:
        switch (CARDGetResultCode(MemCardChannel)) {
        case -1:
            break;
        case 0:
        case -6:
            MemCardState = 5;
            break;
        case -13:
            MemCardNextState = 0x15;
            lbl_80691AB0 = 2;
            break;
        case -3:
            CARDUnmount(MemCardChannel);
            MemCardState = 0;
            break;
        default:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0x14;
            lbl_80691AB0 = 2;
            break;
        }
        break;
    case 5:
        CARDCheckAsync(MemCardChannel, NULL);
        MemCardState = 6;
        break;
    case 6:
        switch (CARDGetResultCode(MemCardChannel)) {
        case -1:
            break;
        case -13:
        case -6:
            MemCardNextState = 0x15;
            lbl_80691AB0 = 2;
            break;
        case 0:
            MemCardState = 7;
            break;
        case -3:
            CARDUnmount(MemCardChannel);
            MemCardState = 0;
            break;
        default:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0x14;
            lbl_80691AB0 = 2;
            break;
        }
        break;
    case 7:
        if (CARDOpen(MemCardChannel, CardFileName, &fileInfo) == 0) {
            CARDClose(&fileInfo);
            MemCardNextState = 0x11;
            lbl_80691AB0 = 2;
            lbl_80691AB4 = 0xF;
        } else {
            MemCardState = 9;
        }
        break;
    case 9:
        switch (CARDFreeBlocks(MemCardChannel, &bytesFree, &filesFree)) {
        case 0:
            if (bytesFree >= 0x18000 && filesFree > 0) {
                MemCardNextState = 0x11;
                lbl_80691AB0 = 2;
                lbl_80691AB4 = 0xF;
            } else {
                CARDUnmount(MemCardChannel);
                MemCardNextState = filesFree < 1 ? 0x17 : 0x16;
                lbl_80691AB0 = 2;
            }
            break;
        case -6:
            MemCardNextState = 0x15;
            lbl_80691AB0 = 2;
            break;
        case -3:
            CARDUnmount(MemCardChannel);
            MemCardState = 0;
            break;
        default:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0x14;
            lbl_80691AB0 = 2;
            break;
        }
        break;
    case 10:
        if (CARDFormatAsync(MemCardChannel, NULL) != 0) {
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0;
            lbl_80691AB0 = 2;
        } else {
            MemCardState = 0xB;
            lbl_80691AD8 = CARDGetXferredBytes(MemCardChannel);
            lbl_80691ADC = 0xA000;
            lbl_80691A9A = 1;
        }
        break;
    case 11:
        lbl_80691A9A = 1;
        result = CARDGetResultCode(MemCardChannel);
        MemCardProgress = ((CARDGetXferredBytes(MemCardChannel) - lbl_80691AD8) << 8) / lbl_80691ADC;
        switch (result) {
        case -1:
            break;
        case 0:
            PlaySfx(0xDB, 0x7F, 0x40);
            MemCardNextState = 0x19;
            lbl_80691AB0 = 2;
            break;
        case -3:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0;
            lbl_80691AB0 = 2;
            break;
        default:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0x18;
            lbl_80691AB0 = 2;
            break;
        }
        break;
    case 12:
        VISetBlack(TRUE);
        VIFlush();
        VIWaitForRetrace();
        SndQuit();
        AISetStreamVolLeft(0);
        AISetStreamVolRight(0);
        AISetStreamPlayState(0);
        ShutdownMusicStreamBlocking();
        AIReset();
        ARQReset();
        ARReset();
        PADRecalibrate(PAD_CHAN0_BIT | PAD_CHAN1_BIT | PAD_CHAN2_BIT | PAD_CHAN3_BIT);
        GXAbortFrame();
        LCDisable();
        OSResetSystem(TRUE, 0, TRUE);
        break;
    case 13:
        MemCardScreenActive = 0;
        if (lbl_80691A9C == 3) {
            NextGameState = 4;
        }
        break;
    case 14:
        MemCardScreenActive = 0;
        for (i = 0; i < SAVE_FILE_COUNT; i++) {
            InitCardSaveFile(i);
        }
        if (lbl_80691A9C == 3) {
            NextGameState = 4;
        }
        break;
    case 15:
        MemCardScreenActive = 0;
        InitMemCardBuffersAndDefaults();
        if (lbl_80691A9C == 3) {
            NextGameState = 0;
        }
        break;
    case 16:
        MemCardScreenActive = 0;
        SelectedSaveSlot = lbl_80691AD0;
        CardSaveFileChecksums[0] = CardSaveFileBackupChecksums[0];
        CardSaveFileChecksums[1] = CardSaveFileBackupChecksums[1];
        CardSaveFileChecksums[2] = CardSaveFileBackupChecksums[2];
        memcpy(CardFileBuffer, lbl_80691ACC, 0x18000);
        LoadGameDataFromSaveSlot();
        break;
    case 17:
        BeginSaveSlotSelect();
        MemCardState = 0x12;
        MemCardNextState = 0x12;
    case 18:
        UpdateSaveSlotSelect();
        if (MemCardNextState != 0x12) {
            lbl_80691ABA = 2;
            lbl_80691AB4 = 7;
        }
        break;
    case 19:
    case 20:
        if (ButtonDownBitfield[0] & 0x100) {
            PlaySfx(0x18, 0x7F, 0x40);
            if (lbl_80691A9C == 3) {
                MemCardNextState = 0xE;
                lbl_80691AB6 = 2;
            } else {
                MemCardNextState = 0xE;
                lbl_80691AB0 = 2;
                lbl_80691AB4 = 1;
            }
        }
        break;
    case 21:
        if ((MemCardMenuCursor == 0 && PadStatus[0].stickX > 0) || (MemCardMenuCursor == 1 && PadStatus[0].stickX < 0)) {
            MemCardMenuCursor = (MemCardMenuCursor ^ 1) & 1;
            PlaySfx(0xC6, 0x7F, 0x40);
        }
        if (ButtonDownBitfield[0] & 0x100) {
            PlaySfx(0x18, 0x7F, 0x40);
            if (MemCardMenuCursor == 0) {
                MemCardNextState = 0x1F;
                lbl_80691AB0 = 2;
            } else {
                CARDUnmount(MemCardChannel);
                MemCardNextState = 0x14;
                lbl_80691AB0 = 2;
            }
        }
        break;
    case 22:
    case 23:
        if ((MemCardMenuCursor == 0 && PadStatus[0].stickX > 0) || (MemCardMenuCursor == 1 && PadStatus[0].stickX < 0)) {
            MemCardMenuCursor = (MemCardMenuCursor ^ 1) & 1;
            PlaySfx(0xC6, 0x7F, 0x40);
        }
        if (ButtonDownBitfield[0] & 0x100) {
            PlaySfx(0x18, 0x7F, 0x40);
            if (MemCardMenuCursor == 0) {
                if (lbl_80691A9C == 3) {
                    MemCardNextState = 0xC;
                    lbl_80691AB6 = 2;
                } else {
                    MemCardNextState = 0xC;
                    lbl_80691AB0 = 2;
                    lbl_80691AB4 = 1;
                }
            } else {
                MemCardNextState = 0x20;
                lbl_80691AB0 = 2;
            }
        }
        break;
    case 25:
        if (ButtonDownBitfield[0] & 0x100) {
            PlaySfx(0x18, 0x7F, 0x40);
            MemCardNextState = 0x11;
            lbl_80691AB0 = 2;
            lbl_80691AB4 = 0xF;
        }
        break;
    case 24:
        if (ButtonDownBitfield[0] & 0x100) {
            PlaySfx(0x18, 0x7F, 0x40);
            MemCardNextState = 0x14;
            lbl_80691AB0 = 2;
        }
        break;
    case 31:
        if ((MemCardMenuCursor == 0 && PadStatus[0].stickX > 0) || (MemCardMenuCursor == 1 && PadStatus[0].stickX < 0)) {
            MemCardMenuCursor = (MemCardMenuCursor ^ 1) & 1;
            PlaySfx(0xC6, 0x7F, 0x40);
        }
        if (ButtonDownBitfield[0] & 0x100) {
            PlaySfx(0x18, 0x7F, 0x40);
            lbl_80691AB0 = 2;
            if (MemCardMenuCursor == 0) {
                MemCardNextState = 0xA;
                MemCardProgress = 0;
            } else {
                MemCardNextState = 0x14;
            }
        }
        break;
    case 32:
        if ((MemCardMenuCursor == 0 && PadStatus[0].stickX > 0) || (MemCardMenuCursor == 1 && PadStatus[0].stickX < 0)) {
            MemCardMenuCursor = (MemCardMenuCursor ^ 1) & 1;
            PlaySfx(0xC6, 0x7F, 0x40);
        }
        if (ButtonDownBitfield[0] & 0x100) {
            PlaySfx(0x18, 0x7F, 0x40);
            if (MemCardMenuCursor == 0) {
                if (lbl_80691A9C == 3) {
                    MemCardNextState = 0xE;
                    lbl_80691AB6 = 2;
                } else {
                    MemCardNextState = 0xE;
                    lbl_80691AB0 = 2;
                    lbl_80691AB4 = 1;
                }
            } else {
                MemCardNextState = 0;
                lbl_80691AB0 = 2;
            }
        }
        break;
    default:
        OSPanic(__FILE__, 1825, "MemCardUpdate: error, unknown state!!!! ALIEN ATTACKING!!!!\n");
        MemCardState = 0;
        break;
    }
}

// TODO: nonmatching: the original schedules the loads of the arguments before the stores to lines[], like
// DrawSaveMenuScreen and SaveConfirmPopupDraw, and its frame is 8 bytes larger.
void MemCardDraw(void) {
    s32 lines[8];
    GXTexObj texObj;
    s32 alpha;
    s32 width;
    s32 height;
    PAD_STACK(8);

    if (lbl_80691AF0 == 0) {
        return;
    }
    if (lbl_80691A9C == 3) {
        if (lbl_80691AB6 == 3 || lbl_80691AB8 <= 0) {
            return;
        }
        WaveBGDraw();
    } else if (lbl_80691AB8 <= 0 && MemCardNextState != 0xC) {
        return;
    }
    TEXGetGXTexObjFromPalette(lbl_80691AEC, &texObj, 0x1E);
    GXInitTexObjWrapMode(&texObj, GX_CLAMP, GX_CLAMP);
    width = GXGetTexObjWidth(&texObj);
    height = GXGetTexObjHeight(&texObj);
    alpha = MAX_ZERO(0xFF - MAX_ZERO(0xFF - lbl_80691AB8));
    SetupWaveBGPerspective();
    if (lbl_80691A9C == 3) {
        alpha = 0xFF;
    }
    DrawScreenSpaceWaterOverlay(&texObj, 320 - width / 2, 260 - height / 2, width, height, 0.25f * alpha, 0.5f);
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
    GXSetZMode(GX_FALSE, GX_LESS, GX_FALSE);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_CLEAR);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_S16, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_CLR0, GX_CLR_RGBA, GX_RGBA8, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_S16, 8);
    if (lbl_80691A9C != 3) {
        GXColor color0 = { 0x00, 0x00, 0x00, 0x00 };
        GXColor color1;
        s32 a = MAX_ZERO(0xFF - MAX_ZERO(0xFF - lbl_80691AB8));

        GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_CLEAR);
        color1.r = 0x08;
        color1.g = 0x13;
        color1.b = 0x75;
        color1.a = (a * 0x49) / 100;
        DrawTintedTextureAt(0x25, 0, 0, color0, color1);
        color1.b = 0xFF;
        color1.g = 0xFF;
        color1.r = 0xFF;
        color1.a = a;
        DrawTintedTextureAt(0x28, 0, 0x18, color0, color1);
        DrawTintedTextureAt(0x27, 0, 0x20, color0, color1);
    } else {
        GXColor color0 = { 0x00, 0x00, 0x00, 0x00 };
        GXColor color1;

        GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_CLEAR);
        color1.r = 0x08;
        color1.g = 0x13;
        color1.b = 0x75;
        color1.a = 0xBA;
        DrawTintedTextureAt(0x25, 0, 0, color0, color1);
        color1.a = 0xFF;
        color1.b = 0xFF;
        color1.g = 0xFF;
        color1.r = 0xFF;
        DrawTintedTextureAt(0x28, 0, 0x18, color0, color1);
        DrawTintedTextureAt(0x27, 0, 0x20, color0, color1);
    }
    lines[0] = -1;
    lines[1] = -1;
    lines[2] = -1;
    lines[3] = -1;
    lines[4] = -1;
    lines[5] = -1;
    lines[6] = -1;
    lines[7] = -1;
    if (MemCardState != 0x11 && MemCardState != 0x12) {
        DrawFullscreenColorQuad(0, 0, 0, lbl_80691ABE >> 1);
    }
    switch (MemCardState) {
    case 0:
    case 1:
    case 2:
    case 3:
    case 4:
    case 5:
    case 6:
    case 7:
    case 9:
        lines[1] = 8;
        DrawMemCardMessageBox(lines, -1, MemCardScreenAlpha);
        break;
    case 10:
    case 11:
        lines[1] = 0xB;
        DrawMemCardMessageBox(lines, -1, MemCardScreenAlpha);
        DrawTexturedPanelWithOverlayMaybe_800d5574(100, 270, 440, 20, MemCardScreenAlpha, MemCardProgress);
        break;
    case 17:
    case 18:
        DrawSaveSlotSelect();
        break;
    case 19:
        lines[1] = 0xC;
        lines[5] = 7;
        DrawMemCardMessageBox(lines, 5, MemCardScreenAlpha);
        break;
    case 20:
        lines[1] = 0xF;
        lines[5] = 7;
        DrawMemCardMessageBox(lines, 5, MemCardScreenAlpha);
        break;
    case 21:
        lines[1] = 0x10;
        lines[4] = 5;
        lines[5] = 6;
        DrawMemCardMessageBox(lines, MemCardMenuCursor + 4, MemCardScreenAlpha);
        break;
    case 22:
        lines[1] = 0xE;
        lines[4] = 5;
        lines[5] = 6;
        DrawMemCardMessageBox(lines, MemCardMenuCursor + 4, MemCardScreenAlpha);
        break;
    case 23:
        lines[1] = 0xD;
        lines[4] = 5;
        lines[5] = 6;
        DrawMemCardMessageBox(lines, MemCardMenuCursor + 4, MemCardScreenAlpha);
        break;
    case 24:
        lines[1] = 0x13;
        lines[5] = 7;
        DrawMemCardMessageBox(lines, 5, MemCardScreenAlpha);
        break;
    case 25:
        lines[1] = 0x12;
        lines[5] = 7;
        DrawMemCardMessageBox(lines, 5, MemCardScreenAlpha);
        break;
    case 31:
        lines[1] = 0x14;
        lines[4] = 5;
        lines[5] = 6;
        DrawMemCardMessageBox(lines, MemCardMenuCursor + 4, MemCardScreenAlpha);
        break;
    case 32:
        lines[1] = 0x15;
        lines[4] = 5;
        lines[5] = 6;
        DrawMemCardMessageBox(lines, MemCardMenuCursor + 4, MemCardScreenAlpha);
        break;
    }
    if (MemCardState == 0x11 || MemCardState == 0x12) {
        DrawFullscreenColorQuad(0, 0, 0, lbl_80691ABE >> 1);
    }
    switch (MemCardSubState) {
    case 0x27:
    case 0x28:
    case 0x29:
    case 0x2E:
    case 0x2F:
    case 0x30:
    case 0x31:
    case 0x32:
    case 0x33:
    case 0x34:
    case 0x35:
    case 0x36:
    case 0x37:
    case 0x38:
    case 0x39:
        lines[1] = 9;
        DrawMemCardMessageBox(lines, -1, lbl_80691ABC);
        DrawTexturedPanelWithOverlayMaybe_800d5574(100, 270, 440, 20, lbl_80691ABC, MemCardProgress);
        break;
    case 0x3A:
    case 0x3B:
    case 0x3C:
        lines[1] = MemCardSubState - 0x11;
        lines[5] = 7;
        DrawMemCardMessageBox(lines, 5, lbl_80691ABC);
        break;
    case 0x3D:
    case 0x3E:
    case 0x3F:
        lines[1] = MemCardSubState - 0x11;
        lines[5] = 7;
        DrawMemCardMessageBox(lines, 5, lbl_80691ABC);
        break;
    case 0x24:
    case 0x25:
    case 0x26:
    case 0x2A:
    case 0x2B:
    case 0x2C:
    case 0x2D:
        lines[1] = 0xA;
        DrawMemCardMessageBox(lines, -1, lbl_80691ABC);
        DrawTexturedPanelWithOverlayMaybe_800d5574(100, 270, 440, 20, lbl_80691ABC, MemCardProgress);
        break;
    case 0x20:
    case 0x23:
        lines[1] = 0x15;
        lines[4] = 5;
        lines[5] = 6;
        DrawMemCardMessageBox(lines, lbl_80691AE6 + 4, lbl_80691ABC);
        break;
    case 0x21:
        lines[1] = 0x16;
        lines[4] = 5;
        lines[5] = 6;
        DrawMemCardMessageBox(lines, lbl_80691AE6 + 4, lbl_80691ABC);
        break;
    case 0x22:
        lines[1] = 0x11;
        lines[4] = 5;
        lines[5] = 6;
        DrawMemCardMessageBox(lines, lbl_80691AE6 + 4, lbl_80691ABC);
        break;
    }
    if (lbl_80691AB8 < 0xFF && (lbl_80691A9C == 3 || MemCardNextState == 0xC)) {
        DrawFullscreenColorQuad(0, 0, 0, 0xFF - MAX_ZERO(lbl_80691AB8));
    }
    GXSetBlendMode(GX_BM_NONE, GX_BL_ONE, GX_BL_ZERO, GX_LO_NOOP);
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    GXSetAlphaCompare(GX_ALWAYS, 0, GX_AOP_AND, GX_ALWAYS, 0);
    GXSetZCompLoc(GX_TRUE);
}

void BeginSaveSlotSelect(void) {
    CARDFileInfo fileInfo;

    SelectedSaveSlot = 0;
    MemCardMenuCursor = 0;
    lbl_80691AE6 = 0;
    lbl_80691ABA = 0;
    lbl_80691ABC = 0;
    MemCardProgress = 0;
    NewlyCreatedSaveSlotsMask = 0;
    if (CARDOpen(MemCardChannel, CardFileName, &fileInfo) == 0) {
        CARDClose(&fileInfo);
        MemCardSubState = 0x27;
        lbl_80691AB4 = 1;
    } else {
        MemCardSubState = 0x24;
        lbl_80691AB4 = 3;
    }
}

void UpdateSaveSlotSelect(void) {
    s32 sub;
    PAD_STACK(8);

    if (ButtonDownBitfield[0] & 0xF) {
        ButtonDownBitfield[0] &= ~0x100;
    }
    sub = MemCardSubState;
    if (sub != 0) {
        if (lbl_80691ABA == 0 || lbl_80691ABA == 2) {
            return;
        }
        switch (sub) {
        case 0x27:
        case 0x28:
        case 0x29:
            ReadCardSaveFile();
            break;
        case 0x2A:
        case 0x2B:
        case 0x2C:
        case 0x2D:
            WriteSaveSlotToCard();
            lbl_80691A9A = 1;
            break;
        case 0x24:
        case 0x25:
        case 0x26:
            CreateCardSaveFile();
            lbl_80691A9A = 1;
            break;
        case 0x2E:
        case 0x2F:
        case 0x30:
        case 0x31:
        case 0x32:
        case 0x33:
        case 0x34:
        case 0x35:
        case 0x36:
        case 0x37:
        case 0x38:
        case 0x39:
        case 0x3A:
        case 0x3B:
        case 0x3C:
        case 0x3D:
        case 0x3E:
        case 0x3F:
            VerifyAndRepairCardSaveFile();
            MemCardProgress = ((CARDGetXferredBytes(MemCardChannel) - lbl_80691AD8) << 8) / lbl_80691ADC;
            lbl_80691A9A = 1;
            break;
        case 0x20:
        case 0x23:
            if ((lbl_80691AE6 == 0 && PadStatus[0].stickX > 0) || (lbl_80691AE6 == 1 && PadStatus[0].stickX < 0)) {
                PlaySfx(0xC6, 0x7F, 0x40);
                lbl_80691AE6 ^= 1;
            }
            if (ButtonDownBitfield[0] & 0x100) {
                PlaySfx(0x18, 0x7F, 0x40);
                if (lbl_80691AE6 == 0) {
                    CARDUnmount(MemCardChannel);
                    if (lbl_80691A9C == 3) {
                        MemCardNextState = 0xE;
                        lbl_80691AB6 = 2;
                        return;
                    }
                    MemCardNextState = 0xE;
                    lbl_80691AB0 = 2;
                    lbl_80691ABA = 2;
                    lbl_80691AB4 = 1;
                    return;
                }
                lbl_80691ABA = 2;
            }
            break;
        case 0x21:
        case 0x22:
            if ((lbl_80691AE6 == 0 && PadStatus[0].stickX > 0) || (lbl_80691AE6 == 1 && PadStatus[0].stickX < 0)) {
                PlaySfx(0xC6, 0x7F, 0x40);
                lbl_80691AE6 ^= 1;
            }
            if (ButtonDownBitfield[0] & 0x100) {
                PlaySfx(0x18, 0x7F, 0x40);
                if (lbl_80691AE6 == 1) {
                    lbl_80691ABA = 2;
                    return;
                }
                if (MemCardMenuCursor == 0) {
                    LoadSelectedSaveSlot();
                    CARDUnmount(MemCardChannel);
                    MemCardNextState = 0xD;
                    lbl_80691AB0 = 2;
                    lbl_80691ABA = 2;
                    lbl_80691AB4 = 1;
                    return;
                }
                if (lbl_80691A9C != 3) {
                    if (CardSaveFileBackupChecksums[lbl_80691AD0] == CardSaveFileChecksums[SelectedSaveSlot]
                        && *(s32*)CardFileBuffer == *(s32*)lbl_80691ACC) {
                        lbl_80691AD6 = 1;
                    }
                }
                InitCardSaveFile(SelectedSaveSlot);
                MemCardNextSubState = 0x2A;
                lbl_80691ABA = 2;
                lbl_80691AB4 = 4;
                MemCardProgress = 0;
                MemCardMenuCursor = 0;
            }
            break;
        default:
            MemCardSubState = 0;
            break;
        }
    } else {
        if (PadStatus[0].stickX < 0) {
            PlaySfx(0xC6, 0x7F, 0x40);
            MemCardMenuCursor = 0;
            SelectedSaveSlot = (SelectedSaveSlot + 2) % 3;
        } else if (PadStatus[0].stickX > 0) {
            PlaySfx(0xC6, 0x7F, 0x40);
            MemCardMenuCursor = 0;
            SelectedSaveSlot = (SelectedSaveSlot + 1) % 3;
        }
        if ((MemCardMenuCursor == 0 && PadStatus[0].stickY < 0) || (MemCardMenuCursor == 1 && PadStatus[0].stickY > 0)) {
            PlaySfx(0x92, 0x7F, 0x40);
            MemCardMenuCursor ^= 1;
        }
        if (lbl_80691A9C != 3 && (ButtonDownBitfield[0] & 0x200)) {
            if (lbl_80691AD6 == 0) {
                PlaySfx(0x17, 0x7F, 0x40);
                CARDUnmount(MemCardChannel);
                MemCardNextState = 0x10;
                lbl_80691AB0 = 2;
                lbl_80691AB4 = 1;
                return;
            }
            PlaySfx(0x18, 0x7F, 0x40);
            MemCardSubState = 0x23;
            lbl_80691ABA = 0;
            lbl_80691AB4 = 3;
            lbl_80691AE6 = 1;
            return;
        }
        if (*CardSaveFileBuffers[SelectedSaveSlot] & 1) {
            MemCardMenuCursor &= 1;
            if (ButtonDownBitfield[0] & 0x100) {
                PlaySfx(0x18, 0x7F, 0x40);
                if (MemCardMenuCursor == 0) {
                    if (lbl_80691A9C == 3) {
                        LoadSelectedSaveSlot();
                        CARDUnmount(MemCardChannel);
                        MemCardNextState = 0xD;
                        lbl_80691AB6 = 2;
                        return;
                    }
                    if ((*(s32*)((u8*)lbl_80691ACC + (SelectedSaveSlot << 14) + 0x6000) & 1)
                        && CardSaveFileBackupChecksums[lbl_80691AD0] != CardSaveFileChecksums[SelectedSaveSlot]) {
                        if (NewlyCreatedSaveSlotsMask & (1 << SelectedSaveSlot)) {
                            LoadSelectedSaveSlot();
                            CARDUnmount(MemCardChannel);
                            lbl_80691AB4 = 1;
                            MemCardNextState = 0xD;
                            lbl_80691AB0 = 2;
                            return;
                        }
                        lbl_80691AE6 = 1;
                        MemCardSubState = 0x22;
                        lbl_80691ABA = 0;
                        lbl_80691AB4 = 3;
                        return;
                    }
                    LoadSelectedSaveSlot();
                    CARDUnmount(MemCardChannel);
                    MemCardNextState = 0xD;
                    lbl_80691AB0 = 2;
                    lbl_80691AB4 = 1;
                    return;
                }
                MemCardSubState = 0x21;
                lbl_80691ABA = 0;
                lbl_80691AB4 = 3;
                lbl_80691AE6 = 1;
            }
        } else {
            MemCardMenuCursor &= 1;
            if (ButtonDownBitfield[0] & 0x100) {
                PlaySfx(0x18, 0x7F, 0x40);
                if (MemCardMenuCursor == 0) {
                    CreateNewSaveInSlot();
                    MemCardSubState = 0x2A;
                    lbl_80691ABA = 0;
                    lbl_80691AB4 = 3;
                    MemCardProgress = 0;
                    return;
                }
                MemCardSubState = 0x20;
                lbl_80691ABA = 0;
                lbl_80691AB4 = 3;
                lbl_80691AE6 = 1;
            }
        }
    }
}

void DrawFullscreenColorQuad(s32 red, s32 green, s32 blue, s32 alpha) {
    u8 r = CLAMP_BYTE(red);
    u8 g = CLAMP_BYTE(green);
    u8 b = CLAMP_BYTE(blue);
    u8 a = CLAMP_BYTE(alpha);

    GXSetTevOp(GX_TEVSTAGE0, GX_PASSCLR);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxDesc(GX_VA_CLR0, GX_DIRECT);
    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
    GXPosition3s16(0, 0, 0);
    GXColor4u8(r, g, b, a);
    GXPosition3s16(0, 0, 480);
    GXColor4u8(r, g, b, a);
    GXPosition3s16(640, 0, 480);
    GXColor4u8(r, g, b, a);
    GXPosition3s16(640, 0, 0);
    GXColor4u8(r, g, b, a);
}

void DrawTintedTextureAt(s32 index, s32 x, s32 y, GXColor color0, GXColor color1) {
    GXTexObj texObj;
    s32 width;
    s32 height;

    if (index < 0 || index >= lbl_80691AEC->numDescriptors) {
        return;
    }
    TEXGetGXTexObjFromPalette(lbl_80691AEC, &texObj, index);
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
}

// Draws a progress bar: the second texture scrolled by progress (0 to 256), under the frame.
// TODO: nonmatching: r0 and r3 are swapped in the clamps.
void DrawTexturedPanelWithOverlayMaybe_800d5574(s32 x, s32 y, s32 width, s32 height, s32 fadeAlpha, s32 progress) {
    GXColor color0 = { 0x00, 0x00, 0x00, 0x00 };
    GXColor color1 = { 0xFF, 0xFF, 0xFF, 0xFF };
    GXTexObj texObj;
    s32 scroll;

    if (x > 640 || y > 480 || x < -width || y < -height) {
        return;
    }
    scroll = CLAMP_256(progress);
    color1.a = (color1.a * CLAMP_256(fadeAlpha)) >> 8;
    GXSetTevColor(GX_TEVREG0, color0);
    GXSetTevColor(GX_TEVREG1, color1);
    TEXGetGXTexObjFromPalette(lbl_80691AEC, &texObj, 2);
    GXInitTexObjWrapMode(&texObj, GX_CLAMP, GX_CLAMP);
    GXLoadTexObj(&texObj, GX_TEXMAP0);
    GXSetTevColorIn(GX_TEVSTAGE0, GX_CC_C0, GX_CC_C1, GX_CC_TEXC, GX_CC_ZERO);
    GXSetTevAlphaIn(GX_TEVSTAGE0, GX_CA_A0, GX_CA_A1, GX_CA_TEXA, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTexCoordGen2(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY, GX_FALSE, GX_PTIDENTITY);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
    GXPosition3s16(x, 0, y);
    GXTexCoord2s16(0x100 - scroll, 0);
    GXPosition3s16(x, 0, y + height);
    GXTexCoord2s16(0x100 - scroll, 0x100);
    GXPosition3s16(x + width, 0, y + height);
    GXTexCoord2s16(0x200 - scroll, 0x100);
    GXPosition3s16(x + width, 0, y);
    GXTexCoord2s16(0x200 - scroll, 0);
    TEXGetGXTexObjFromPalette(lbl_80691AEC, &texObj, 1);
    GXInitTexObjWrapMode(&texObj, GX_CLAMP, GX_CLAMP);
    GXLoadTexObj(&texObj, GX_TEXMAP0);
    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
    GXPosition3s16(x, 0, y);
    GXTexCoord2s16(0, 0);
    GXPosition3s16(x, 0, y + height);
    GXTexCoord2s16(0, 0x100);
    GXPosition3s16(x + width, 0, y + height);
    GXTexCoord2s16(0x100, 0x100);
    GXPosition3s16(x + width, 0, y);
    GXTexCoord2s16(0x100, 0);
}

// TODO: nonmatching, registers only.
void DrawMemCardMessageBox(s32* lines, s32 highlighted, s32 fadeAlpha) {
    GXColor textColor = { 0xFF, 0xFF, 0xFF, 0xFF };
    GXColor highlight0 = { 0xFF, 0xDC, 0x00, 0xFF };
    GXColor highlight1 = { 0x80, 0x80, 0x80, 0xFF };
    GXColor color0 = { 0x00, 0x00, 0x00, 0x00 };
    GXColor color1 = { 0xFF, 0xFF, 0xFF, 0xFF };
    s32 alpha = CLAMP_BYTE(fadeAlpha);
    s32 pulse;
    s32 i;

    if (lbl_80691AB4 & 1) {
        color1.a = (color1.a * alpha) >> 8;
    }
    DrawTintedTextureAt(0, 80, 160, color0, color1);
    pulse = MemCardHighlightPulse >> 31;
    pulse = (pulse & 1) + (MemCardHighlightPulse ^ pulse);
    highlight0.r = ((10 - pulse) * highlight0.r + pulse * highlight1.r) / 10;
    highlight0.g = ((10 - pulse) * highlight0.g + pulse * highlight1.g) / 10;
    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;
    textColor.a = (textColor.a * alpha) >> 8;
    highlight0.a = (highlight0.a * alpha) >> 8;
    highlight1.a = (highlight1.a * alpha) >> 8;
    for (i = 0; i < 8; i++) {
        if (lines[i] >= 0) {
            GXColor* c;

            if (i < 2) {
                c = &textColor;
            } else if (highlighted == i) {
                c = &highlight0;
            } else {
                c = &highlight1;
            }
            DrawTintedTextureAt(lines[i], 100, i * 20 + 160, color0, *c);
        }
    }
}

// TODO: nonmatching: x and slot * 4 have each other's registers, and the x += 0x1B doesn't stay a separate step.
void DrawSaveSlotPanel(s32 slot, s32* lines, s32 highlighted, s32 fadeAlpha) {
    GXColor textColor = { 0xFF, 0xFF, 0xFF, 0xFF };
    GXColor dimColor = { 0x36, 0x63, 0xA1, 0xFF };
    GXColor highlight0 = { 0xFF, 0xDC, 0x00, 0xFF };
    GXColor highlight1 = { 0x80, 0x80, 0x80, 0xFF };
    GXColor black = { 0x00, 0x00, 0x00, 0x00 };
    GXColor white = { 0xFF, 0xFF, 0xFF, 0xFF };
    GXColor slotColors[3] = {
        { 0xD8, 0xE5, 0xFF, 0xFF },
        { 0xE1, 0xFF, 0xB2, 0xFF },
        { 0xFF, 0xC2, 0xBF, 0xFF },
    };
    s32 x = slot * 205;
    s32 alpha = CLAMP_BYTE(fadeAlpha);
    s32 pulse;
    s32 i;
    s32 textX;
    s32 doubled;

    textColor.a = (textColor.a * alpha) >> 8;
    dimColor.a = (dimColor.a * alpha) >> 8;
    highlight0.a = (highlight0.a * alpha) >> 8;
    highlight1.a = (highlight1.a * alpha) >> 8;
    white.a = (white.a * alpha) >> 8;
    slotColors[slot].a = (alpha * slotColors[slot].a) >> 8;
    DrawTintedTextureAt(0x17, x + 0x10, 0xA0, black, white);
    if (slot == SelectedSaveSlot) {
        textX = x + 0x17;
        doubled = slot * 2;
        DrawTintedTextureAt(doubled + 0x19, textX, 0xA6, black, white);
        DrawTintedTextureAt(doubled + 0x18, textX, 0xA6, black, slotColors[slot]);
    } else {
        DrawTintedTextureAt(slot * 2 + 0x18, x + 0x17, 0xA6, black, dimColor);
    }
    if (slot == SelectedSaveSlot) {
        if (MemCardSubState == 0) {
            pulse = MemCardHighlightPulse >> 31;
            pulse = (pulse & 1) + (MemCardHighlightPulse ^ pulse);
            highlight0.r = ((10 - pulse) * highlight0.r + pulse * highlight1.r) / 10;
            highlight0.g = ((10 - pulse) * highlight0.g + pulse * highlight1.g) / 10;
            highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;
        }
    } else {
        textColor = highlight0 = highlight1 = dimColor;
    }
    x += 0x1B;
    for (i = 0; i < 7; i++) {
        if (lines[i] >= 0) {
            GXColor* c;

            if (i == 0) {
                c = &textColor;
            } else if (i == highlighted) {
                c = &highlight0;
            } else {
                c = &highlight1;
            }
            DrawTintedTextureAt(lines[i], x, 214.0f + 17.5f * i, black, *c);
        }
    }
}

// TODO: nonmatching: the order of the -1 stores and the constants' registers.
void DrawSaveSlotSelect(void) {
    s32** file = CardSaveFileBuffers;
    s16* brightness = SaveSlotPanelBrightness;
    s32 alpha = CLAMP_BYTE(MemCardScreenAlpha);
    s32 highlighted;
    s32 slot;
    s32 lines[7];
    PAD_STACK(8);

    for (slot = 0; slot < SAVE_FILE_COUNT; slot++, file++, brightness++) {
        lines[0] = -1;
        highlighted = -1;
        lines[1] = -1;
        lines[2] = -1;
        lines[3] = -1;
        lines[4] = -1;
        lines[5] = -1;
        lines[6] = -1;
        if (slot == SelectedSaveSlot) {
            if (**file & 1) {
                lines[1] = 0x21;
                lines[5] = 0x22;
                highlighted = MemCardMenuCursor * 4 + 1;
            } else {
                lines[0] = 0x20;
                lines[4] = 0x23;
                highlighted = MemCardMenuCursor * 2 + 4;
                lines[6] = 0x24;
            }
        } else if (**file & 1) {
            lines[1] = 0x21;
            lines[5] = 0x22;
        } else {
            lines[1] = 0x1F;
        }
        *brightness = MAX_ZERO(*brightness);
        *brightness = 0x20 - MAX_ZERO(0x20 - *brightness);
        if (slot == SelectedSaveSlot) {
            if (*brightness < 8) {
                (*brightness)++;
            }
        } else if (*brightness > 0) {
            (*brightness)--;
        }
        DrawSaveSlotPanel(slot, lines, highlighted, (alpha * (*brightness * 12 + 0x9F)) >> 8);
    }
}

// fabricated: the name. In both callers this checksum is a `bl` while their other checksums are inlined, so it is one level deeper.
static inline void BuildCardFileHeader(void) {
    OSCalendarTime date;
    GXTexObj texObj;

    memset(CardFileBuffer, 0, 0x6000);
    OSTicksToCalendarTime(OSGetTime(), &date);
    memcpy(CardFileBuffer + 0x5844, &date, sizeof(OSCalendarTime));
    memcpy(CardFileBuffer + 4, "WAVE RACE BLUE STORM", strlen("WAVE RACE BLUE STORM"));
    memcpy(CardFileBuffer + 0x24, "Don't forget your towel", strlen("Don't forget your towel"));
    TEXGetGXTexObjFromPalette(lbl_80691AEC, &texObj, 3);
    memcpy(CardFileBuffer + 0x44, OSPhysicalToCached(GXGetTexObjData(&texObj)), 0x1800);
    TEXGetGXTexObjFromPalette(lbl_80691AEC, &texObj, 4);
    memcpy(CardFileBuffer + 0x1844, OSPhysicalToCached(GXGetTexObjData(&texObj)), 0x4000);
    *(s32*)CardFileBuffer = ComputeSaveChecksum((char*)CardFileBuffer, 0x6000);
}

// TODO: frame-only: the original's frame is 0x38 bytes larger and the locals are 4 bytes higher.
void CreateCardSaveFile(void) {
    CARDStat stat;
    s32 result;
    s32 i;
    s32 fileNo;

    if (MemCardSubState == 0x24) {
        result = CARDCreateAsync(MemCardChannel, CardFileName, 0x18000, &lbl_80656814, NULL);
        if (result != 0) {
            CARDUnmount(MemCardChannel);
            MemCardNextState = result == -3 ? 0 : 0x14;
            lbl_80691AB0 = 2;
            return;
        }
        CardSaveFileChecksums[0] = 0;
        CardSaveFileChecksums[1] = 0;
        CardSaveFileChecksums[2] = 0;
        lbl_80691AD8 = CARDGetXferredBytes(MemCardChannel);
        lbl_80691ADC = 0x1E000;
        MemCardSubState = 0x25;
        lbl_80691AFA = 0;
    } else if (MemCardSubState == 0x25) {
        result = CARDGetResultCode(MemCardChannel);
        switch (result) {
        case -1:
            MemCardProgress = ((CARDGetXferredBytes(MemCardChannel) - lbl_80691AD8) << 8) / lbl_80691ADC;
            return;
        case 0:
            if (lbl_80691AFA == 2) {
                PlaySfx(0xDB, 0x7F, 0x40);
            }
            break;
        case -3:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0;
            lbl_80691AB0 = 2;
            return;
        default:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0x14;
            lbl_80691AB0 = 2;
            return;
        }
        if (lbl_80691AFA == 0) {
            memset(CardFileBuffer, 0, 0x18000);
            for (i = 0; i < SAVE_FILE_COUNT; i++) {
                CardSaveFileChecksums[i] = CardSaveFileBuffers[i][1] = ComputeSaveChecksum((char*)CardSaveFileBuffers[i], SAVE_FILE_SIZE);
            }
            BuildCardFileHeader();
            DCStoreRange(CardFileBuffer, 0x18000);
            result = CARDWriteAsync(&lbl_80656814, CardFileBuffer, 0x18000, 0, NULL);
            if (result != 0) {
                CARDUnmount(MemCardChannel);
                MemCardNextState = result == -3 ? 0 : 0x14;
                lbl_80691AB0 = 2;
                return;
            }
            lbl_80691AFA = 1;
        } else if (lbl_80691AFA == 1) {
            fileNo = lbl_80656814.fileNo;
            CARDClose(&lbl_80656814);
            result = CARDGetStatus(MemCardChannel, fileNo, &stat);
            if (result != 0) {
                CARDUnmount(MemCardChannel);
                MemCardNextState = result == -3 ? 0 : 0x14;
                lbl_80691AB0 = 2;
                return;
            }
            CARDSetCommentAddress(&stat, 4);
            CARDSetIconAddress(&stat, 0x44);
            CARDSetBannerFormat(&stat, CARD_STAT_BANNER_RGB5A3);
            for (i = 0; i < 8; i++) {
                CARDSetIconFormat(&stat, i, CARD_STAT_ICON_RGB5A3);
                CARDSetIconSpeed(&stat, i, CARD_STAT_SPEED_FAST);
            }
            CARDSetIconAnim(&stat, CARD_STAT_ANIM_LOOP);
            result = CARDSetStatusAsync(MemCardChannel, fileNo, &stat, NULL);
            if (result != 0) {
                CARDUnmount(MemCardChannel);
                MemCardNextState = result == -3 ? 0 : 0x14;
                lbl_80691AB0 = 2;
                return;
            }
            lbl_80691AFA = 2;
        } else {
            lbl_80691ABA = 2;
        }
    }
}

// TODO: nonmatching: registers, and the original's frame is 8 bytes smaller.
void VerifyAndRepairCardSaveFile(void) {
    CARDStat stat;
    CARDStat oldStat;
    s32 result;
    s32 slot;
    s32 fileNo;
    s32 checksum;
    s32 i;

    if (MemCardSubState == 0x2E) {
        if (*CardSaveFileBuffers[3] & 1) {
            checksum = CardSaveFileBuffers[3][1];
            CardSaveFileBuffers[3][1] = 0;
            CardSaveFileBuffers[3][1] = ComputeSaveChecksum((char*)CardSaveFileBuffers[3], SAVE_FILE_SIZE);
            if (checksum != CardSaveFileBuffers[3][1]) {
                InitCardSaveFile(3);
            }
        }
        result = CARDOpen(MemCardChannel, CardFileName, &lbl_80656828);
        if (result != 0) {
            CARDUnmount(MemCardChannel);
            MemCardNextState = result == -3 ? 0 : 0x14;
            lbl_80691AB0 = 2;
            return;
        }
        lbl_80691AFC = 0;
        MemCardSubState = 0x2F;
    } else if (MemCardSubState == 0x2F || MemCardSubState == 0x31 || MemCardSubState == 0x33) {
        if (MemCardSubState == 0x2F) {
            slot = 0;
        } else if (MemCardSubState == 0x31) {
            slot = 1;
        } else {
            slot = 2;
        }
        CardSaveFileBuffers[slot][1] = 0;
        CardSaveFileBuffers[slot][1] = ComputeSaveChecksum((char*)CardSaveFileBuffers[slot], SAVE_FILE_SIZE);
        if (CardSaveFileBuffers[slot][1] == CardSaveFileChecksums[slot]) {
            lbl_80691AFC = 0x4000;
            MemCardSubState++;
            return;
        }
        if (*CardSaveFileBuffers[3] == *CardSaveFileBuffers[slot]) {
            memcpy(CardSaveFileBuffers[slot], CardSaveFileBuffers[3], SAVE_FILE_SIZE);
            DCStoreRange(CardSaveFileBuffers[slot], SAVE_FILE_SIZE);
            result = CARDWriteAsync(&lbl_80656828, CardSaveFileBuffers[slot], SAVE_FILE_SIZE,
                                    (slot << 14) + 0x6000, NULL);
            if (result != 0) {
                CARDUnmount(MemCardChannel);
                MemCardNextState = result == -3 ? 0 : 0x14;
                lbl_80691AB0 = 2;
                return;
            }
            MemCardSubState++;
            return;
        }
        MemCardNextSubState = slot + 0x3A;
        lbl_80691ABA = 2;
    } else if (MemCardSubState == 0x3A || MemCardSubState == 0x3B || MemCardSubState == 0x3C) {
        if (ButtonDownBitfield[0] & 0x100) {
            PlaySfx(0x18, 0x7F, 0x40);
            if (MemCardSubState == 0x3A) {
                slot = 0;
            } else if (MemCardSubState == 0x3B) {
                slot = 1;
            } else {
                slot = 2;
            }
            InitCardSaveFile(slot);
            DCStoreRange(CardSaveFileBuffers[slot], SAVE_FILE_SIZE);
            result = CARDWriteAsync(&lbl_80656828, CardSaveFileBuffers[slot], SAVE_FILE_SIZE,
                                    (slot << 14) + 0x6000, NULL);
            if (result != 0) {
                CARDUnmount(MemCardChannel);
                MemCardNextState = result == -3 ? 0 : 0x14;
                lbl_80691AB0 = 2;
                return;
            }
            if (slot == 0) {
                MemCardNextSubState = 0x30;
            } else if (slot == 1) {
                MemCardNextSubState = 0x32;
            } else {
                MemCardNextSubState = 0x34;
            }
            lbl_80691ABA = 2;
        }
    } else if (MemCardSubState == 0x3D || MemCardSubState == 0x3E || MemCardSubState == 0x3F) {
        if (ButtonDownBitfield[0] & 0x100) {
            PlaySfx(0x18, 0x7F, 0x40);
            if (MemCardSubState == 0x3D) {
                slot = 0;
            } else if (MemCardSubState == 0x3E) {
                slot = 1;
            } else {
                slot = 2;
            }
            result = CARDWriteAsync(&lbl_80656828, CardSaveFileBuffers[slot], SAVE_FILE_SIZE,
                                    (slot << 14) + 0x6000, NULL);
            if (result != 0) {
                CARDUnmount(MemCardChannel);
                MemCardNextState = result == -3 ? 0 : 0x14;
                lbl_80691AB0 = 2;
                return;
            }
            if (slot == 0) {
                MemCardNextSubState = 0x30;
            } else if (slot == 1) {
                MemCardNextSubState = 0x32;
            } else {
                MemCardNextSubState = 0x34;
            }
            lbl_80691ABA = 2;
        }
    } else if (MemCardSubState == 0x35) {
        checksum = *(s32*)CardFileBuffer;
        *(s32*)CardFileBuffer = 0;
        *(s32*)CardFileBuffer = ComputeSaveChecksum((char*)CardFileBuffer, 0x6000);
        if (*(s32*)CardFileBuffer == checksum) {
            MemCardSubState = 0x36;
            lbl_80691AFC = 0x6000;
            return;
        }
        BuildCardFileHeader();
        DCStoreRange(CardFileBuffer, 0x6000);
        result = CARDWriteAsync(&lbl_80656828, CardFileBuffer, 0x6000, 0, NULL);
        if (result != 0) {
            CARDUnmount(MemCardChannel);
            MemCardNextState = result == -3 ? 0 : 0x14;
            lbl_80691AB0 = 2;
            return;
        }
        MemCardSubState = 0x36;
    } else if (MemCardSubState == 0x37) {
        fileNo = lbl_80656828.fileNo;
        result = CARDGetStatus(MemCardChannel, fileNo, &stat);
        if (result != 0) {
            CARDUnmount(MemCardChannel);
            MemCardNextState = result == -3 ? 0 : 0x14;
            lbl_80691AB0 = 2;
            return;
        }
        oldStat = stat;
        CARDSetCommentAddress(&stat, 4);
        CARDSetIconAddress(&stat, 0x44);
        CARDSetBannerFormat(&stat, CARD_STAT_BANNER_RGB5A3);
        for (i = 0; i < 8; i++) {
            CARDSetIconFormat(&stat, i, CARD_STAT_ICON_RGB5A3);
            CARDSetIconSpeed(&stat, i, CARD_STAT_SPEED_FAST);
        }
        CARDSetIconAnim(&stat, CARD_STAT_ANIM_LOOP);
        if (stat.commentAddr == oldStat.commentAddr && stat.iconAddr == oldStat.iconAddr
            && stat.bannerFormat == oldStat.bannerFormat && stat.iconFormat == oldStat.iconFormat
            && stat.iconSpeed == oldStat.iconSpeed) {
            MemCardSubState = 0x38;
            lbl_80691AFC = 0x2000;
            return;
        }
        result = CARDSetStatusAsync(MemCardChannel, fileNo, &stat, NULL);
        if (result != 0) {
            CARDUnmount(MemCardChannel);
            MemCardNextState = result == -3 ? 0 : 0x14;
            lbl_80691AB0 = 2;
            return;
        }
        MemCardSubState = 0x38;
    } else {
        if (lbl_80691AFC > 0) {
            if (lbl_80691AFC > 0x1000) {
                lbl_80691AFC -= 0x1000;
                result = -1;
                lbl_80691AD8 -= 0x1000;
            } else {
                result = 0;
                lbl_80691AD8 -= lbl_80691AFC;
                lbl_80691AFC = 0;
            }
        } else {
            result = CARDGetResultCode(MemCardChannel);
        }
        switch (result) {
        case -1:
            return;
        case 0:
            break;
        case -3:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0;
            lbl_80691AB0 = 2;
            break;
        default:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0x14;
            lbl_80691AB0 = 2;
            break;
        }
        if (MemCardSubState == 0x38) {
            PlaySfx(0xDB, 0x7F, 0x40);
            CARDClose(&lbl_80656828);
            lbl_80691ABA = 2;
            lbl_80691AB4 = 1;
            return;
        }
        MemCardSubState++;
    }
}

void ReadCardSaveFile(void) {
    s32 result;
    PAD_STACK(16);

    if (MemCardSubState == 0x27) {
        result = CARDOpen(MemCardChannel, CardFileName, &lbl_8065683C);
        if (result != 0) {
            CARDUnmount(MemCardChannel);
            MemCardNextState = result == -3 ? 0 : 0x14;
            lbl_80691AB0 = 2;
            return;
        }
        result = CARDReadAsync(&lbl_8065683C, CardFileBuffer, 0x18000, 0, NULL);
        if (result != 0) {
            CARDUnmount(MemCardChannel);
            MemCardNextState = result == -3 ? 0 : 0x14;
            lbl_80691AB0 = 2;
            return;
        }
        CardSaveFileChecksums[0] = 0;
        CardSaveFileChecksums[1] = 0;
        CardSaveFileChecksums[2] = 0;
        lbl_80691AD8 = CARDGetXferredBytes(MemCardChannel);
        lbl_80691ADC = 0x2C000;
        MemCardSubState = 0x28;
    } else if (MemCardSubState == 0x28) {
        result = CARDGetResultCode(MemCardChannel);
        switch (result) {
        case -1:
            MemCardProgress = ((CARDGetXferredBytes(MemCardChannel) - lbl_80691AD8) << 8) / lbl_80691ADC;
            return;
        case 0:
            break;
        case -3:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0;
            lbl_80691AB0 = 2;
            break;
        default:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0x14;
            lbl_80691AB0 = 2;
            break;
        }
        CARDClose(&lbl_8065683C);
        DCInvalidateRange(CardFileBuffer, 0x18000);
        CardSaveFileChecksums[0] = CardSaveFileBuffers[0][1];
        CardSaveFileChecksums[1] = CardSaveFileBuffers[1][1];
        CardSaveFileChecksums[2] = CardSaveFileBuffers[2][1];
        MemCardSubState = 0x2E;
    }
}

void WriteSaveSlotToCard(void) {
    s32 result;

    if (MemCardSubState == 0x2A) {
        result = CARDOpen(MemCardChannel, CardFileName, &lbl_80656850);
        if (result != 0) {
            CARDUnmount(MemCardChannel);
            MemCardNextState = result == -3 ? 0 : 0x14;
            lbl_80691AB0 = 2;
            return;
        }
        DCStoreRange(CardFileBuffer, 0x18000);
        result = CARDWriteAsync(&lbl_80656850, CardSaveFileBuffers[SelectedSaveSlot], SAVE_FILE_SIZE, 0x12000, NULL);
        if (result != 0) {
            CARDUnmount(MemCardChannel);
            MemCardNextState = result == -3 ? 0 : 0x14;
            lbl_80691AB0 = 2;
            return;
        }
        lbl_80691AD8 = CARDGetXferredBytes(MemCardChannel);
        lbl_80691ADC = 0x8000;
        MemCardSubState = 0x2B;
    } else if (MemCardSubState == 0x2B || MemCardSubState == 0x2C) {
        result = CARDGetResultCode(MemCardChannel);
        switch (result) {
        case -1:
            MemCardProgress = ((CARDGetXferredBytes(MemCardChannel) - lbl_80691AD8) << 8) / lbl_80691ADC;
            return;
        case 0:
            if (MemCardSubState == 0x2B) {
                result = CARDWriteAsync(&lbl_80656850, CardSaveFileBuffers[SelectedSaveSlot], SAVE_FILE_SIZE,
                                        SelectedSaveSlot * SAVE_FILE_SIZE + 0x6000, NULL);
                if (result == 0) {
                    MemCardSubState = 0x2C;
                    return;
                }
                CARDUnmount(MemCardChannel);
                MemCardNextState = result == -3 ? 0 : 0x14;
                lbl_80691AB0 = 2;
                return;
            }
            break;
        case -3:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0;
            lbl_80691AB0 = 2;
            break;
        default:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0x14;
            lbl_80691AB0 = 2;
            break;
        }
        if (result == 0 && MemCardSubState == 0x2C) {
            PlaySfx(0xDB, 0x7F, 0x40);
        }
        CARDClose(&lbl_80656850);
        lbl_80691ABA = 2;
    }
}

void InitCardSaveFile(s32 index) {
    if (index < 0 || index > 3) {
        OSPanic(__FILE__, 3713, "Invalid index\n");
    }
    memset(CardSaveFileBuffers[index], 0, SAVE_FILE_SIZE);
    CardSaveFileBuffers[index][1] = ComputeSaveChecksum((char*)CardSaveFileBuffers[index], SAVE_FILE_SIZE);
    if (index < SAVE_FILE_COUNT) {
        CardSaveFileChecksums[index] = CardSaveFileBuffers[index][1];
    }
}

void CreateNewSaveInSlot(void) {
    OSCalendarTime date;

    InitCardSaveFile(SelectedSaveSlot);
    CardSaveFileBuffers[SelectedSaveSlot][0] |= 1;
    CardSaveFileBuffers[SelectedSaveSlot][0] |= SelectedSaveSlot * 0x10;
    ResetGameDataToDefaults();
    StoreGameDataToSaveSlot();
    OSTicksToCalendarTime(OSGetTime(), &date);
    CardSaveFileBuffers[SelectedSaveSlot][4] = date.year * 10000 + date.mon * 100 + date.mday;
    CardSaveFileBuffers[SelectedSaveSlot][5] = date.msec + (date.sec + (date.min + date.hour * 60) * 60) * 1000;
    CardSaveFileBuffers[SelectedSaveSlot][6] = CardSaveFileBuffers[SelectedSaveSlot][4];
    CardSaveFileBuffers[SelectedSaveSlot][7] = CardSaveFileBuffers[SelectedSaveSlot][5];
    CardSaveFileBuffers[SelectedSaveSlot][1] = 0;
    CardSaveFileBuffers[SelectedSaveSlot][1] = ComputeSaveChecksum((char*)CardSaveFileBuffers[SelectedSaveSlot], SAVE_FILE_SIZE);
    CardSaveFileChecksums[SelectedSaveSlot] = CardSaveFileBuffers[SelectedSaveSlot][1];
    NewlyCreatedSaveSlotsMask |= 1 << SelectedSaveSlot;
}

void LoadSelectedSaveSlot(void) {
    LoadGameDataFromSaveSlot();
    ChampionshipCareerPoints[0] = SavedChampionshipCareerPoints[0];
    ChampionshipCareerPoints[1] = SavedChampionshipCareerPoints[1];
    ChampionshipCareerPoints[2] = SavedChampionshipCareerPoints[2];
    ChampionshipCareerPoints[3] = SavedChampionshipCareerPoints[3];
    if (lbl_80691A9C == 4) {
        ResetCharacterAndControllerMenuSettings();
    }
}

void getCardData(void* dst, s32 offset, s32 size) {
    s32* file;

    if (dst == NULL || offset + size >= SAVE_FILE_SIZE) {
        OSPanic(__FILE__, 3857, "getCardData: error, invalid parameters\n");
    }
    file = CardSaveFileBuffers[SelectedSaveSlot];
    if (*file & 1) {
        memcpy(dst, (u8*)file + offset, size);
    }
}

void setCardData(void* src, s32 offset, s32 size) {
    s32* file;

    if (src == NULL || offset + size >= SAVE_FILE_SIZE) {
        OSPanic(__FILE__, 3873, "setCardData: error, invalid parameters\n");
    }
    file = CardSaveFileBuffers[SelectedSaveSlot];
    if (*file & 1) {
        memcpy((u8*)file + offset, src, size);
    }
}

void ClearCardSaveFileBuffers(void) {
    s32 i;

    for (i = 0; i < SAVE_FILE_COUNT; i++) {
        InitCardSaveFile(i);
    }
}

s32 IsCardSavingEnabled(void) {
    return (*CardSaveFileBuffers[SelectedSaveSlot] & 1) != 0;
}

void SaveConfirmPopupInit(void) {
    MemCardScreenActive = 0;
    MemCardMenuCursor = 0;
    MemCardState = 0;
    lbl_80691AB0 = 0;
    MemCardScreenAlpha = 0;
    lbl_80691AB4 = 1;
    lbl_80691ABE = 0;
    WaveLoadTPLAdd(&lbl_80691AEC, "LoadScr/saveMPop.tpl");
    lbl_80691AF0 = 0;
    lbl_80691A9A = 0;
}

void SaveConfirmPopupFree(void) {
    CancelDVDReadByFilename("LoadScr/saveMPop.tpl");
    if (lbl_80691AEC != NULL) {
        OSFreeToHeap(__OSCurrHeap, lbl_80691AEC);
    }
    lbl_80691AEC = NULL;
    lbl_80691A9A = 0;
}

// TODO: nonmatching, registers only.
void UpdateMemCardSaveStateMachine(void) {
    OSCalendarTime date;
    s32 result;
    s32* backup;
    s32* file;

    if (MemCardScreenActive == 0) {
        file = CardSaveFileBuffers[SelectedSaveSlot];
        if (!(*file & 1)) {
            return;
        }
        file[1] = 0;
        CardSaveFileBuffers[SelectedSaveSlot][1] = ComputeSaveChecksum((char*)CardSaveFileBuffers[SelectedSaveSlot], SAVE_FILE_SIZE);
        if (CardSaveFileBuffers[SelectedSaveSlot][1] == CardSaveFileChecksums[SelectedSaveSlot]) {
            return;
        }
        OSTicksToCalendarTime(OSGetTime(), &date);
        CardSaveFileBuffers[SelectedSaveSlot][6] = date.year * 10000 + date.mon * 100 + date.mday;
        CardSaveFileBuffers[SelectedSaveSlot][7] = date.msec + (date.sec + (date.min + date.hour * 60) * 60) * 1000;
        CardSaveFileBuffers[SelectedSaveSlot][1] = 0;
        CardSaveFileBuffers[SelectedSaveSlot][1] = ComputeSaveChecksum((char*)CardSaveFileBuffers[SelectedSaveSlot], SAVE_FILE_SIZE);
        MemCardScreenActive = 1;
        MemCardMenuCursor = 0;
        MemCardState = 0;
        MemCardNextState = 0;
        lbl_80691AB0 = 0;
        MemCardScreenAlpha = 0;
        lbl_80691AB4 = 1;
        lbl_80691ABE = lbl_80691A9C == 0xE ? 0xFF : 0;
        lbl_80691A9A = 0;
    }
    if (lbl_80691AF0 == 0 && PollAsyncTexPaletteLoadsMaybe_80011350() != 0) {
        return;
    }
    lbl_80691AF0 = 1;
    backup = CardSaveFileBuffers[3];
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
    if (lbl_80691AE8 > 0) {
        if (PadStatus[0].stickX != 0 || PadStatus[0].stickY != 0) {
            lbl_80691AE8--;
        } else {
            lbl_80691AE8 = 0;
        }
    }
    if (lbl_80691AE8 > 0) {
        PadStatus[0].stickX = 0;
        PadStatus[0].stickY = 0;
    } else if (PadStatus[0].stickX != 0 || PadStatus[0].stickY != 0) {
        lbl_80691AE8 = 15;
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
    switch (lbl_80691AB0) {
    case 0:
        if ((MemCardScreenAlpha += 0x20) >= 0xFF) {
            MemCardScreenAlpha = 0xFF;
            lbl_80691AB0 = 1;
            lbl_80691AB4 >>= 1;
        }
        break;
    case 2:
        if ((MemCardScreenAlpha -= 0x20) < -0x40) {
            MemCardScreenAlpha = 0;
            lbl_80691AB0 = 0;
            MemCardState = MemCardNextState;
            lbl_80691AB4 >>= 1;
        }
        break;
    case 1:
    default:
        if (CARDProbe(MemCardChannel) == 0 && MemCardState == 0x1C) {
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0;
            lbl_80691AB0 = 2;
        }
        break;
    }
    if (MemCardNextState != 0xD) {
        lbl_80691ABE += 0x20;
    } else {
        lbl_80691ABE -= 0x20;
    }
    lbl_80691ABE = MAX_ZERO(lbl_80691ABE);
    lbl_80691ABE = 0xFF - MAX_ZERO(0xFF - lbl_80691ABE);
    if (lbl_80691AB0 == 0 || lbl_80691AB0 == 2) {
        return;
    }
    lbl_80691A9A = 0;
    MemCardHighlightPulse = (MemCardHighlightPulse + 11) % 20 - 10;
    switch (MemCardState) {
    case 0:
        MemCardMenuCursor = 0;
        lbl_80691AC0 = 0x1E;
        MemCardState = 1;
    case 1:
        result = CARDProbeEx(MemCardChannel, &lbl_80691AC8, &lbl_80691AC4);
        if (result != 0) {
            if (lbl_80691AC0-- < 0) {
                switch (result) {
                case -3:
                case -2:
                    MemCardNextState = 0x13;
                    lbl_80691AB0 = 2;
                    break;
                default:
                    MemCardNextState = 0x14;
                    lbl_80691AB0 = 2;
                    break;
                }
            }
            break;
        }
        MemCardState = 2;
    case 2:
        if (lbl_80691AC4 != 0x2000) {
            MemCardNextState = 0x14;
            lbl_80691AB0 = 2;
            break;
        }
        MemCardState = 3;
    case 3:
        CARDMountAsync(MemCardChannel, CardFileBuffer + 0x18000, NULL, NULL);
        MemCardState = 4;
    case 4:
        switch (CARDGetResultCode(MemCardChannel)) {
        case -1:
            break;
        case 0:
        case -6:
            MemCardState = 5;
            break;
        case -13:
            MemCardNextState = 0x15;
            lbl_80691AB0 = 2;
            break;
        case -3:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0x13;
            lbl_80691AB0 = 2;
            break;
        default:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0x14;
            lbl_80691AB0 = 2;
            break;
        }
        break;
    case 5:
        CARDCheckAsync(MemCardChannel, NULL);
        MemCardState = 6;
    case 6:
        switch (CARDGetResultCode(MemCardChannel)) {
        case -1:
            break;
        case 0:
            MemCardState = 7;
            break;
        case -13:
        case -6:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0x15;
            lbl_80691AB0 = 2;
            break;
        case -3:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0x13;
            lbl_80691AB0 = 2;
            break;
        default:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0x14;
            lbl_80691AB0 = 2;
            break;
        }
        break;
    case 7:
        switch (CARDOpen(MemCardChannel, CardFileName, &lbl_80656864)) {
        case -4:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0x1A;
            lbl_80691AB0 = 2;
            break;
        case 0:
            if (CARDReadAsync(&lbl_80656864, backup, 0x200, 0, NULL) == 0) {
                MemCardState = 8;
            } else {
                CARDUnmount(MemCardChannel);
                MemCardNextState = 0x14;
                lbl_80691AB0 = 2;
            }
            break;
        default:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0x14;
            lbl_80691AB0 = 2;
            break;
        }
        break;
    case 8:
        switch (CARDGetResultCode(MemCardChannel)) {
        case -1:
            break;
        case 0:
            CARDClose(&lbl_80656864);
            DCInvalidateRange(backup, 0x200);
            if (*backup == *(s32*)CardFileBuffer) {
                MemCardNextState = 0x1C;
                lbl_80691AB0 = 2;
            } else {
                CARDUnmount(MemCardChannel);
                MemCardNextState = 0x1B;
                lbl_80691AB0 = 2;
            }
            break;
        case -3:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0x13;
            lbl_80691AB0 = 2;
            break;
        default:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0x14;
            lbl_80691AB0 = 2;
            break;
        }
        break;
    case 19:
    case 20:
    case 21:
    case 26:
    case 27:
    case 30:
        if ((MemCardMenuCursor == 0 && PadStatus[0].stickX > 0) || (MemCardMenuCursor == 1 && PadStatus[0].stickX < 0)) {
            MemCardMenuCursor = (MemCardMenuCursor ^ 1) & 1;
            PlaySfx(0xC6, 0x7F, 0x40);
        }
        if (ButtonDownBitfield[0] & 0x100) {
            PlaySfx(0x18, 0x7F, 0x40);
            lbl_80691AB0 = 2;
            if (MemCardMenuCursor == 0) {
                MemCardNextState = 0;
                MemCardMenuCursor = 0;
            } else {
                MemCardNextState = 0x20;
                MemCardMenuCursor = 1;
            }
        }
        break;
    case 28:
        if (ButtonDownBitfield[0] & 0x100) {
            PlaySfx(0x18, 0x7F, 0x40);
            MemCardNextState = 0x2A;
            lbl_80691AB0 = 2;
            lbl_80691AD8 = CARDGetXferredBytes(MemCardChannel);
            lbl_80691ADC = 0x8000;
            MemCardProgress = 0;
        }
        break;
    case 29:
        if (ButtonDownBitfield[0] & 0x100) {
            PlaySfx(0x18, 0x7F, 0x40);
            MemCardNextState = 0xD;
            lbl_80691AB0 = 2;
            lbl_80691AB4 = 1;
        }
        break;
    case 42:
        result = CARDOpen(MemCardChannel, CardFileName, &lbl_80656864);
        if (result == 0) {
            DCStoreRange(CardSaveFileBuffers[SelectedSaveSlot], SAVE_FILE_SIZE);
            result = CARDWriteAsync(&lbl_80656864, CardSaveFileBuffers[SelectedSaveSlot], SAVE_FILE_SIZE, 0x12000, NULL);
            lbl_80691A9A = 1;
        }
        switch (result) {
        case 0:
            MemCardState = 0x2B;
            break;
        case -3:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0x13;
            lbl_80691AB0 = 2;
            break;
        case -4:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0x1A;
            lbl_80691AB0 = 2;
            break;
        default:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0x14;
            lbl_80691AB0 = 2;
            break;
        }
        break;
    case 43:
    case 44:
        lbl_80691A9A = 1;
        result = CARDGetResultCode(MemCardChannel);
        MemCardProgress = ((CARDGetXferredBytes(MemCardChannel) - lbl_80691AD8) << 8) / lbl_80691ADC;
        switch (result) {
        case -1:
            break;
        case 0:
            if (MemCardState == 0x2B) {
                CARDWriteAsync(&lbl_80656864, CardSaveFileBuffers[SelectedSaveSlot], SAVE_FILE_SIZE,
                               (SelectedSaveSlot << 14) + 0x6000, NULL);
                MemCardState = 0x2C;
            } else {
                PlaySfx(0xDB, 0x7F, 0x40);
                CARDClose(&lbl_80656864);
                CARDUnmount(MemCardChannel);
                CardSaveFileChecksums[SelectedSaveSlot] = CardSaveFileBuffers[SelectedSaveSlot][1];
                MemCardNextState = 0x1D;
                lbl_80691AB0 = 2;
            }
            break;
        case -3:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0x13;
            lbl_80691AB0 = 2;
            break;
        default:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0x1E;
            lbl_80691AB0 = 2;
            break;
        }
        break;
    case 13:
        MemCardScreenActive = 0;
        break;
    case 32:
        if ((MemCardMenuCursor == 0 && PadStatus[0].stickX > 0) || (MemCardMenuCursor == 1 && PadStatus[0].stickX < 0)) {
            MemCardMenuCursor = (MemCardMenuCursor ^ 1) & 1;
            PlaySfx(0xC6, 0x7F, 0x40);
        }
        if (ButtonDownBitfield[0] & 0x100) {
            PlaySfx(0x18, 0x7F, 0x40);
            if (MemCardMenuCursor == 0) {
                MemCardNextState = 0xD;
                lbl_80691AB4 = 1;
            } else {
                MemCardNextState = 0;
            }
            lbl_80691AB0 = 2;
        }
        break;
    default:
        MemCardState = 0;
        break;
    }
}

// TODO: nonmatching: the frame is 8 bytes short and the switch's load comes before the -1 stores in the original.
void DrawSaveMenuScreen(void) {
    s32 lines[8];
    PAD_STACK(8);

    if (lbl_80691AF0 == 0) {
        return;
    }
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
    GXSetZMode(GX_FALSE, GX_LESS, GX_FALSE);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_CLEAR);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_S16, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_CLR0, GX_CLR_RGBA, GX_RGBA8, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_S16, 8);
    DrawFullscreenColorQuad(0, 0, 0, lbl_80691ABE >> 1);
    lines[0] = -1;
    lines[1] = -1;
    lines[2] = -1;
    lines[3] = -1;
    lines[4] = -1;
    lines[5] = -1;
    lines[6] = -1;
    lines[7] = -1;
    switch (MemCardState) {
    case 0:
    case 1:
    case 2:
    case 3:
    case 4:
    case 5:
    case 6:
    case 7:
    case 8:
        lines[1] = 3;
        DrawMemCardMessageBox(lines, -1, MemCardScreenAlpha);
        break;
    case 42:
    case 43:
    case 44:
        lines[1] = 4;
        DrawMemCardMessageBox(lines, -1, MemCardScreenAlpha);
        DrawTexturedPanelWithOverlayMaybe_800d5574(100, 270, 440, 20, MemCardScreenAlpha, MemCardProgress);
        break;
    case 29:
        lines[1] = 0xE;
        lines[5] = 9;
        DrawMemCardMessageBox(lines, 5, MemCardScreenAlpha);
        break;
    case 30:
        lines[1] = 0xF;
        lines[4] = 7;
        lines[5] = 8;
        DrawMemCardMessageBox(lines, MemCardMenuCursor + 4, MemCardScreenAlpha);
        break;
    case 19:
        lines[1] = 0xB;
        lines[4] = 7;
        lines[5] = 8;
        DrawMemCardMessageBox(lines, MemCardMenuCursor + 4, MemCardScreenAlpha);
        break;
    case 20:
    case 21:
        lines[1] = 0xA;
        lines[4] = 7;
        lines[5] = 8;
        DrawMemCardMessageBox(lines, MemCardMenuCursor + 4, MemCardScreenAlpha);
        break;
    case 26:
    case 27:
        lines[1] = 0xC;
        lines[4] = 7;
        lines[5] = 8;
        DrawMemCardMessageBox(lines, MemCardMenuCursor + 4, MemCardScreenAlpha);
        break;
    case 28:
        lines[1] = 0xD;
        lines[5] = 9;
        DrawMemCardMessageBox(lines, 5, MemCardScreenAlpha);
        break;
    case 32:
        lines[1] = 0x10;
        lines[4] = 5;
        lines[5] = 6;
        DrawMemCardMessageBox(lines, MemCardMenuCursor + 4, MemCardScreenAlpha);
        break;
    }
}

void SaveConfirmPopupInit_800d97e8(s32 arg0) {
    lbl_80691AB0 = 0;
    MemCardScreenAlpha = 0;
    lbl_80691AB4 = 3;
    MemCardMenuCursor = (arg0 & 1) ^ 1;
    lbl_80691AE8 = 0;
    lbl_80691B00[0] = -1;
}

void SaveConfirmPopupUpdate(void) {
    if (lbl_80691B00[0] == -1 && (lbl_80691AF0 != 0 || PollAsyncTexPaletteLoadsMaybe_80011350() == 0)) {
        lbl_80691AF0 = 1;
        if (NextGameState != 4) {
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
            if (lbl_80691AE8 > 0) {
                if (PadStatus[0].stickX != 0 || PadStatus[0].stickY != 0) {
                    lbl_80691AE8--;
                } else {
                    lbl_80691AE8 = 0;
                }
            }
            if (lbl_80691AE8 > 0) {
                PadStatus[0].stickX = 0;
                PadStatus[0].stickY = 0;
            } else if (PadStatus[0].stickX != 0 || PadStatus[0].stickY != 0) {
                lbl_80691AE8 = 15;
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
        }
        switch (lbl_80691AB0) {
        case 1:
            break;
        case 0:
            if ((MemCardScreenAlpha += 0x20) >= 0xFF) {
                MemCardScreenAlpha = 0xFF;
                lbl_80691AB0 = 1;
                lbl_80691AB4 >>= 1;
            }
            break;
        case 2:
            if ((MemCardScreenAlpha -= 0x20) < -0x40) {
                MemCardScreenAlpha = 0;
                lbl_80691AB4 >>= 1;
                lbl_80691B00[0] = MemCardMenuCursor ^ 1;
            }
            break;
        }
        if (lbl_80691AB0 == 0 || lbl_80691AB0 == 2) {
            return;
        }
        MemCardHighlightPulse = (MemCardHighlightPulse + 11) % 20 - 10;
        if ((MemCardMenuCursor == 0 && (PadStatus[0].stickX > 0 || (ButtonDownBitfield[0] & 2)))
            || (MemCardMenuCursor == 1 && (PadStatus[0].stickX < 0 || (ButtonDownBitfield[0] & 1)))) {
            PlaySfx(0xC6, 0x7F, 0x40);
            MemCardMenuCursor ^= 1;
            return;
        }
        if (ButtonDownBitfield[0] & 0x100) {
            PlaySfx(0x18, 0x7F, 0x40);
            lbl_80691AB0 = 2;
        }
    }
}

// TODO: nonmatching: -1 is in r7 in the original, before the call's arguments are set up.
void SaveConfirmPopupDraw(s32 message) {
    s32 lines[8];
    PAD_STACK(8);

    if (lbl_80691B00[0] == -1 && lbl_80691AF0 != 0) {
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
        GXSetZMode(GX_FALSE, GX_LESS, GX_FALSE);
        GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_CLEAR);
        GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_S16, 0);
        GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_CLR0, GX_CLR_RGBA, GX_RGBA8, 0);
        GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_S16, 8);
        lines[0] = -1;
        lines[1] = -1;
        lines[2] = -1;
        lines[3] = -1;
        lines[4] = -1;
        lines[5] = -1;
        lines[6] = -1;
        lines[7] = -1;
        DrawFullscreenColorQuad(0, 0, 0, MemCardScreenAlpha >> 1);
        lines[1] = message + 0x11;
        lines[4] = 5;
        lines[5] = 6;
        DrawMemCardMessageBox(lines, MemCardMenuCursor + 4, MemCardScreenAlpha);
    }
}
