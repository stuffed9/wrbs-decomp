#include <dolphin.h>
#include <dolphin/si.h>
#include <string.h>
#include <charPipeline/texPalette.h>
#include "placeholder.h"
#include <musyx.h>
#include <wr/wave.h>
#include <wr/waveBG.h>
#include <wr/wrMainMenu.h>
#include <wr/wrMemCard.h>
#include <wr/wrMusic.h>
#include <wr/wrSaveData.h>
#include <wr/wrSound.h>

// The memory card: the save file buffers, the password cipher and the memory card screens.

#define SAVE_FILE_SIZE 0x4000
#define SAVE_FILE_COUNT 3

#define MAX_ZERO(x) ((x) & ~((x) >> 31))
#define CLAMP_BYTE(x) (0xFF - MAX_ZERO(0xFF - MAX_ZERO(x)))
#define CLAMP_256(x) (0x100 - MAX_ZERO(0x100 - MAX_ZERO(x)))
#define ABS(x) (((x) ^ ((x) >> 31)) + (((x) >> 31) & 1))

extern s32 NextGameState;
extern s32 ChampionshipCareerPoints[4];
extern s32 SavedChampionshipCareerPoints[4];
extern u32 ButtonPressedBitfield[PAD_MAX_CONTROLLERS];
extern u32 ButtonDownBitfield[PAD_MAX_CONTROLLERS];
extern PADStatus PadStatus[PAD_MAX_CONTROLLERS];
extern s16 SmthDvdCheckDiskFailed;

s32 CARDFormatAsync(s32 chan, void (*callback)(s32, s32));

char* CardFileName = "WAVERACE BLUESTORM";

static u8 CardFileBuffer[0x22000] ATTRIBUTE_ALIGN(32);
static s32 CardSaveFileBackupChecksums[3];
static s32* CardSaveFileBuffers[4];
static s32 CardSaveFileChecksums[3];
static u8 lbl_80656768[0x3C]; // TODO: unknown
// TODO: global in the original, since the linked wrNameEntry.c uses both; making them global may change the .bss order.
static Mtx44 ScreenPlaneProjMtx; // the 640x480 screen as the y = 0 plane, for 2D sprites
static Mtx ScreenPlaneViewMtx;
static CARDFileInfo CardCreateFileInfo;
static CARDFileInfo CardVerifyFileInfo;
static CARDFileInfo CardReadFileInfo;
static CARDFileInfo CardWriteFileInfo;
static CARDFileInfo CardSaveMenuFileInfo;

s16 MemCardScreenActive;
s16 MemCardBusy; // a card transfer is running: the quit race combo waits for it
s32 MemCardEntryGameState; // NextGameState when the screen opened: 3 is the card check at boot
s32 MemCardState;
s32 MemCardNextState;
s32 MemCardSubState;
s32 MemCardNextSubState;
s16 MemCardScreenFadeState;
s16 MemCardScreenAlpha;
s16 MemCardBoxFadeFlags; // bit 0: the message box frame fades with the text; shifted out at each fade
s16 MemCardOverlayFadeState;
s16 MemCardOverlayAlpha;
s16 MemCardSubFadeState;
s16 MemCardSubAlpha;
s16 MemCardDimAlpha;
s16 MemCardProbeTimeout;
s16 MemCardChannel;
s32 MemCardSectorSize;
s32 MemCardMemSize;
void* CardFileBufferBackup;
s16 SelectedSaveSlotOnEntry;
s16 SelectedSaveSlot;
s16 NewlyCreatedSaveSlotsMask;
s16 MemCardCancelLocked; // the loaded save was overwritten, so B can't go back
s32 MemCardXferStartBytes;
s32 MemCardXferTotalBytes;
s32 MemCardProgress;
s16 MemCardMenuCursor;
s16 SaveSlotPromptCursor;
s16 MemCardStickRepeatTimer;
s16 MemCardHighlightPulse;
TEXPalettePtr CardMenuPopupTexPalette;
s16 CardMenuPopupTPLLoaded;
s16 SaveSlotPanelBrightness[3];
s8 CardCreateStep;
s32 MemCardSkippedXferBytes; // writes skipped as unchanged, counted into the progress bar
s16 SaveConfirmPopupAnswer[4];

// CRC-32, with a nonstandard initial value and with the bits fed in at the bottom
u32 ComputeSaveChecksum(char* data, s32 size) {
    s32 i;
    u32 carry = 0;
    u32 crc = 0x87654321;
    s32 numBits = size * 8; // unused, needed for the stack frame size

    for (i = 0; i < size * 8; i++) {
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

    for (i = 0; i < size * 8; i++) {
        crc ^= 0x2D >> ((carry ^ 1) * 16);
        carry = ((u32)crc >> 15) & 1;
        crc <<= 1;
        crc |= (data[i / 8] >> (7 - (i & 7))) & 1;
    }
    return crc;
}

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
    s32 length;
    volatile s32 i;

    if (data == NULL || str == NULL || size <= 0) {
        OSPanic(__FILE__, 594, "dataToStr: invalid arguments\n");
    }
    length = (size * 8 + 4) / 5;
    memset(str, 0, length);
    for (i = 0; i < size * 8; i++) {
        str[i / 5] |= ((data[i / 8] >> (7 - (i & 7))) & 1) << (i % 5);
    }
    for (i = 0; i <= (size * 8 - 1) / 5; i++) {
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
    s32 size;
    volatile s32 i;

    if (str == NULL || data == NULL || length <= 0 || length > 64) {
        OSPanic(__FILE__, 628, "strToData: invalid arguments\n");
    }
    memcpy(copy, str, length);
    size = (length * 5 + 7) / 8;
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
    for (i = 0; i < length * 5; i++) {
        data[i / 8] |= ((str[i / 5] >> (i % 5)) & 1) << (7 - (i % 8));
    }
    memcpy(str, copy, length);
    return size;
}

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
        MTXPerspective(ScreenPlaneProjMtx, 90.0f, 4.0f / 3.0f, 120.0f, 480.0f);
        C_MTXLookAt(ScreenPlaneViewMtx, &eye, &up, &target);
        MemCardBusy = 0;
    }
}

void LoadCardMenuPopupTPL(void) {
    if (CardMenuPopupTexPalette == NULL) {
        WaveLoadTPLAdd(&CardMenuPopupTexPalette, "LoadScr/cardMPop.tpl");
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
        MemCardScreenFadeState = 1;
        MemCardScreenAlpha = 0xFF;
        MemCardBoxFadeFlags = 0;
        MemCardOverlayFadeState = 0;
        MemCardOverlayAlpha = 0;
        MemCardSubFadeState = 3;
        MemCardSubAlpha = 0;
    } else {
        MemCardScreenFadeState = 0;
        MemCardScreenAlpha = 0;
        MemCardBoxFadeFlags = 1;
        MemCardOverlayFadeState = 1;
        MemCardOverlayAlpha = 0;
        MemCardSubFadeState = 3;
        MemCardSubAlpha = 0;
        SelectedSaveSlotOnEntry = SelectedSaveSlot;
        CardSaveFileBackupChecksums[0] = CardSaveFileChecksums[0];
        CardSaveFileBackupChecksums[1] = CardSaveFileChecksums[1];
        CardSaveFileBackupChecksums[2] = CardSaveFileChecksums[2];
        CardFileBufferBackup = buffer = OSAllocFromHeap(__OSCurrHeap, 0x18000);
        if (buffer == NULL) {
            OSPanic(__FILE__, 963, "MemCardInit: error, cannot allocate memory\n");
        }
        memcpy(CardFileBufferBackup, CardFileBuffer, 0x18000);
        MemCardCancelLocked = 0;
    }
    MemCardState = 0;
    MemCardNextState = 0x40;
    MemCardSubState = 0;
    MemCardNextSubState = 0;
    MemCardProbeTimeout = 0x1E;
    MemCardChannel = 0;
    MemCardSectorSize = 0;
    MemCardMemSize = 0;
    SelectedSaveSlot = 0;
    MemCardMenuCursor = 0;
    MemCardStickRepeatTimer = 0;
    MemCardDimAlpha = 0;
    MemCardHighlightPulse = 0;
    LoadCardMenuPopupTPL();
    CardMenuPopupTPLLoaded = 0;
    MemCardEntryGameState = NextGameState;
    MemCardScreenActive = 1;
    MemCardBusy = 0;
}

void MemCardEnd(void) {
    CancelDVDReadByFilename("LoadScr/cardMPop.tpl");
    if (MemCardEntryGameState == 3) {
        WaveBGEnd();
    }
    if (CardMenuPopupTexPalette != NULL) {
        OSFreeToHeap(__OSCurrHeap, CardMenuPopupTexPalette);
    }
    if (CardFileBufferBackup != NULL) {
        OSFreeToHeap(__OSCurrHeap, CardFileBufferBackup);
    }
    CardMenuPopupTexPalette = NULL;
    CardFileBufferBackup = NULL;
    MemCardScreenActive = 0;
    MemCardBusy = 0;
}

void MemCardUpdate(void) {
    s32 bytesFree;
    s32 filesFree;
    CARDFileInfo fileInfo;
    s32 result;
    s32 i;
    PAD_STACK(8);

    if (CardMenuPopupTPLLoaded == 0 && PollAsyncTexPaletteLoadsMaybe_80011350() != 0) {
        return;
    }
    CardMenuPopupTPLLoaded = 1;
    if (MemCardEntryGameState == 3) {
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
    if (MemCardStickRepeatTimer > 0) {
        if (PadStatus[0].stickX != 0 || PadStatus[0].stickY != 0) {
            MemCardStickRepeatTimer--;
        } else {
            MemCardStickRepeatTimer = 0;
        }
    }
    if (MemCardStickRepeatTimer > 0) {
        PadStatus[0].stickX = 0;
        PadStatus[0].stickY = 0;
    } else if (PadStatus[0].stickX != 0 || PadStatus[0].stickY != 0) {
        MemCardStickRepeatTimer = 15;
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
    if (MemCardEntryGameState != 3) {
        if (MemCardNextState != 0xC && MemCardNextState != 0xD && MemCardNextState != 0xE && MemCardNextState != 0x10) {
            if (MemCardOverlayAlpha != 0xFF && MemCardOverlayAlpha < 0x2DF) {
                MemCardOverlayAlpha += 0x20;
                if (MemCardOverlayAlpha == 0xFF) {
                    MemCardOverlayAlpha++;
                }
                return;
            }
            MemCardOverlayAlpha = 0xFF;
        } else {
            if ((MemCardOverlayAlpha -= 0x20) < -0x40) {
                MemCardOverlayAlpha = 0;
            }
        }
    }
    switch (MemCardOverlayFadeState) {
    case 0:
        if ((MemCardOverlayAlpha += 0x20) >= 0xFF) {
            MemCardOverlayAlpha = 0xFF;
            MemCardOverlayFadeState = 1;
        }
        break;
    case 2:
        if ((MemCardOverlayAlpha -= 0x20) < -0x40) {
            MemCardOverlayAlpha = 0;
            MemCardOverlayFadeState = 3;
            MemCardState = MemCardNextState;
        }
        break;
    case 1:
    default:
        switch (MemCardScreenFadeState) {
        case 0:
            if ((MemCardScreenAlpha += 0x20) >= 0xFF) {
                MemCardScreenAlpha = 0xFF;
                MemCardScreenFadeState = 1;
                MemCardBoxFadeFlags >>= 1;
            }
            break;
        case 2:
            if ((MemCardScreenAlpha -= 0x20) < -0x40) {
                MemCardState = MemCardNextState;
                MemCardScreenAlpha = 0;
                MemCardScreenFadeState = 0;
                MemCardBoxFadeFlags >>= 1;
                MemCardMenuCursor = MemCardState == 0x11 ? 0 : 1;
            }
            break;
        case 1:
        default:
            if (CARDProbe(MemCardChannel) == 0
                && (MemCardState == 0x11 || MemCardState == 0x12 || MemCardState == 0x15 || MemCardState == 0x19
                    || MemCardState == 0x1F || MemCardState == 0x21)) {
                MemCardNextState = 0;
                MemCardScreenFadeState = 2;
                MemCardSubFadeState = 2;
                MemCardNextSubState = 0;
                if (MemCardState == 0x12) {
                    MemCardBoxFadeFlags = 7;
                }
            }
            break;
        }
        switch (MemCardSubFadeState) {
        case 1:
            break;
        case 0:
            if ((MemCardSubAlpha += 0x20) >= 0xFF) {
                MemCardSubAlpha = 0xFF;
                MemCardSubFadeState = 1;
                MemCardBoxFadeFlags >>= 1;
            }
            break;
        case 2:
            if ((MemCardSubAlpha -= 0x20) < -0x40) {
                MemCardSubAlpha = 0;
                MemCardSubFadeState = MemCardNextSubState != 0 ? 0 : 3;
                MemCardSubState = MemCardNextSubState;
                MemCardNextSubState = 0;
                MemCardBoxFadeFlags >>= 1;
            }
            break;
        }
        break;
    }
    if (MemCardState != 0x12) {
        if (MemCardScreenFadeState == 2 && (MemCardNextState == 0xC || MemCardNextState == 0xE)) {
            MemCardDimAlpha -= 0x20;
        } else {
            MemCardDimAlpha += 0x20;
        }
    } else if (MemCardSubState == 0 || (MemCardSubFadeState == 2 && MemCardNextSubState == 0)) {
        MemCardDimAlpha -= 0x20;
    } else {
        MemCardDimAlpha += 0x20;
    }
    MemCardDimAlpha = MAX_ZERO(MemCardDimAlpha);
    MemCardDimAlpha = 0xFF - MAX_ZERO(0xFF - MemCardDimAlpha);
    if (MemCardOverlayFadeState == 0 || MemCardOverlayFadeState == 2 || MemCardScreenFadeState == 0 || MemCardScreenFadeState == 2 || MemCardSubFadeState == 0
        || MemCardSubFadeState == 2) {
        return;
    }
    MemCardHighlightPulse = (MemCardHighlightPulse + 11) % 20 - 10;
    // TODO: this flag looks like "quit to menu requested", and it may never be set while this screen runs.
    // A loop whose every path breaks out: maybe a retry path that only the debug build had.
    while (SmthDvdCheckDiskFailed != 0) {
        if (MemCardBusy != 0) {
            break;
        }
        if (MemCardState != 0x12 && MemCardState != 0x11) {
            CARDUnmount(MemCardChannel);
            if (MemCardEntryGameState == 3) {
                MemCardNextState = 0xF;
                MemCardOverlayFadeState = 2;
            } else {
                MemCardNextState = 0xF;
                MemCardScreenFadeState = 2;
                MemCardBoxFadeFlags = 0xF;
            }
        } else if (MemCardSubState == 0 || (MemCardSubState == 0x20 || MemCardSubState == 0x21 || MemCardSubState == 0x22)) {
            CARDUnmount(MemCardChannel);
            if (MemCardEntryGameState == 3) {
                MemCardNextState = 0xF;
                MemCardOverlayFadeState = 2;
            } else {
                MemCardNextState = 0xF;
                MemCardNextSubState = 0;
                MemCardScreenFadeState = 2;
                MemCardSubFadeState = 2;
                MemCardBoxFadeFlags = 0xF;
            }
        }
        break;
    }
    MemCardBusy = 0;
    switch (MemCardState) {
    case 0:
        MemCardState = 1;
        MemCardProbeTimeout = 0x1E;
        break;
    case 1:
        result = CARDProbeEx(MemCardChannel, &MemCardMemSize, &MemCardSectorSize);
        if (result != 0 || MemCardProbeTimeout > 0x16) {
            if (MemCardProbeTimeout-- < 0) {
                switch (result) {
                case -3:
                case -2:
                    MemCardNextState = 0x13;
                    MemCardScreenFadeState = 2;
                    break;
                default:
                    MemCardNextState = 0x14;
                    MemCardScreenFadeState = 2;
                    break;
                }
            }
        } else {
            MemCardState = 2;
        }
        break;
    case 2:
        if (MemCardSectorSize != 0x2000) {
            MemCardNextState = 0x14;
            MemCardScreenFadeState = 2;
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
            MemCardScreenFadeState = 2;
            break;
        case -3:
            CARDUnmount(MemCardChannel);
            MemCardState = 0;
            break;
        default:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0x14;
            MemCardScreenFadeState = 2;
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
            MemCardScreenFadeState = 2;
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
            MemCardScreenFadeState = 2;
            break;
        }
        break;
    case 7:
        if (CARDOpen(MemCardChannel, CardFileName, &fileInfo) == 0) {
            CARDClose(&fileInfo);
            MemCardNextState = 0x11;
            MemCardScreenFadeState = 2;
            MemCardBoxFadeFlags = 0xF;
        } else {
            MemCardState = 9;
        }
        break;
    case 9:
        switch (CARDFreeBlocks(MemCardChannel, &bytesFree, &filesFree)) {
        case 0:
            if (bytesFree >= 0x18000 && filesFree > 0) {
                MemCardNextState = 0x11;
                MemCardScreenFadeState = 2;
                MemCardBoxFadeFlags = 0xF;
            } else {
                CARDUnmount(MemCardChannel);
                MemCardNextState = filesFree < 1 ? 0x17 : 0x16;
                MemCardScreenFadeState = 2;
            }
            break;
        case -6:
            MemCardNextState = 0x15;
            MemCardScreenFadeState = 2;
            break;
        case -3:
            CARDUnmount(MemCardChannel);
            MemCardState = 0;
            break;
        default:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0x14;
            MemCardScreenFadeState = 2;
            break;
        }
        break;
    case 10:
        if (CARDFormatAsync(MemCardChannel, NULL) != 0) {
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0;
            MemCardScreenFadeState = 2;
        } else {
            MemCardState = 0xB;
            MemCardXferStartBytes = CARDGetXferredBytes(MemCardChannel);
            MemCardXferTotalBytes = 0xA000;
            MemCardBusy = 1;
        }
        break;
    case 11:
        MemCardBusy = 1;
        result = CARDGetResultCode(MemCardChannel);
        MemCardProgress = ((CARDGetXferredBytes(MemCardChannel) - MemCardXferStartBytes) << 8) / MemCardXferTotalBytes;
        switch (result) {
        case -1:
            break;
        case 0:
            PlaySfx(0xDB, 0x7F, 0x40);
            MemCardNextState = 0x19;
            MemCardScreenFadeState = 2;
            break;
        case -3:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0;
            MemCardScreenFadeState = 2;
            break;
        default:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0x18;
            MemCardScreenFadeState = 2;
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
        if (MemCardEntryGameState == 3) {
            NextGameState = 4;
        }
        break;
    case 14:
        MemCardScreenActive = 0;
        for (i = 0; i < SAVE_FILE_COUNT; i++) {
            InitCardSaveFile(i);
        }
        if (MemCardEntryGameState == 3) {
            NextGameState = 4;
        }
        break;
    case 15:
        MemCardScreenActive = 0;
        InitMemCardBuffersAndDefaults();
        if (MemCardEntryGameState == 3) {
            NextGameState = 0;
        }
        break;
    case 16:
        MemCardScreenActive = 0;
        SelectedSaveSlot = SelectedSaveSlotOnEntry;
        CardSaveFileChecksums[0] = CardSaveFileBackupChecksums[0];
        CardSaveFileChecksums[1] = CardSaveFileBackupChecksums[1];
        CardSaveFileChecksums[2] = CardSaveFileBackupChecksums[2];
        memcpy(CardFileBuffer, CardFileBufferBackup, 0x18000);
        LoadGameDataFromSaveSlot();
        break;
    case 17:
        BeginSaveSlotSelect();
        MemCardState = 0x12;
        MemCardNextState = 0x12;
    case 18:
        UpdateSaveSlotSelect();
        if (MemCardNextState != 0x12) {
            MemCardSubFadeState = 2;
            MemCardBoxFadeFlags = 7;
        }
        break;
    case 19:
    case 20:
        if (ButtonDownBitfield[0] & 0x100) {
            PlaySfx(0x18, 0x7F, 0x40);
            if (MemCardEntryGameState == 3) {
                MemCardNextState = 0xE;
                MemCardOverlayFadeState = 2;
            } else {
                MemCardNextState = 0xE;
                MemCardScreenFadeState = 2;
                MemCardBoxFadeFlags = 1;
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
                MemCardScreenFadeState = 2;
            } else {
                CARDUnmount(MemCardChannel);
                MemCardNextState = 0x14;
                MemCardScreenFadeState = 2;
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
                if (MemCardEntryGameState == 3) {
                    MemCardNextState = 0xC;
                    MemCardOverlayFadeState = 2;
                } else {
                    MemCardNextState = 0xC;
                    MemCardScreenFadeState = 2;
                    MemCardBoxFadeFlags = 1;
                }
            } else {
                MemCardNextState = 0x20;
                MemCardScreenFadeState = 2;
            }
        }
        break;
    case 25:
        if (ButtonDownBitfield[0] & 0x100) {
            PlaySfx(0x18, 0x7F, 0x40);
            MemCardNextState = 0x11;
            MemCardScreenFadeState = 2;
            MemCardBoxFadeFlags = 0xF;
        }
        break;
    case 24:
        if (ButtonDownBitfield[0] & 0x100) {
            PlaySfx(0x18, 0x7F, 0x40);
            MemCardNextState = 0x14;
            MemCardScreenFadeState = 2;
        }
        break;
    case 31:
        if ((MemCardMenuCursor == 0 && PadStatus[0].stickX > 0) || (MemCardMenuCursor == 1 && PadStatus[0].stickX < 0)) {
            MemCardMenuCursor = (MemCardMenuCursor ^ 1) & 1;
            PlaySfx(0xC6, 0x7F, 0x40);
        }
        if (ButtonDownBitfield[0] & 0x100) {
            PlaySfx(0x18, 0x7F, 0x40);
            MemCardScreenFadeState = 2;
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
                if (MemCardEntryGameState == 3) {
                    MemCardNextState = 0xE;
                    MemCardOverlayFadeState = 2;
                } else {
                    MemCardNextState = 0xE;
                    MemCardScreenFadeState = 2;
                    MemCardBoxFadeFlags = 1;
                }
            } else {
                MemCardNextState = 0;
                MemCardScreenFadeState = 2;
            }
        }
        break;
    default:
        OSPanic(__FILE__, 1825, "MemCardUpdate: error, unknown state!!!! ALIEN ATTACKING!!!!\n");
        MemCardState = 0;
        break;
    }
}

void MemCardDraw(void) {
    s32 i;
    s32 lines[8];
    GXTexObj texObj;
    s32 alpha;
    s32 width;
    s32 height;

    if (CardMenuPopupTPLLoaded == 0) {
        return;
    }
    if (MemCardEntryGameState == 3) {
        if (MemCardOverlayFadeState == 3 || MemCardOverlayAlpha <= 0) {
            return;
        }
        WaveBGDraw();
    } else if (MemCardOverlayAlpha <= 0 && MemCardNextState != 0xC) {
        return;
    }
    TEXGetGXTexObjFromPalette(CardMenuPopupTexPalette, &texObj, 0x1E);
    GXInitTexObjWrapMode(&texObj, GX_CLAMP, GX_CLAMP);
    width = GXGetTexObjWidth(&texObj);
    height = GXGetTexObjHeight(&texObj);
    alpha = MAX_ZERO(0xFF - MAX_ZERO(0xFF - MemCardOverlayAlpha));
    SetupWaveBGPerspective();
    if (MemCardEntryGameState == 3) {
        alpha = 0xFF;
    }
    DrawScreenSpaceWaterOverlay(&texObj, 320 - width / 2, 260 - height / 2, width, height, 0.25f * alpha, 0.5f);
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
    GXSetZMode(GX_FALSE, GX_LESS, GX_FALSE);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_CLEAR);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_S16, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_CLR0, GX_CLR_RGBA, GX_RGBA8, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_S16, 8);
    if (MemCardEntryGameState != 3) {
        GXColor color1;
        GXColor color0 = { 0x00, 0x00, 0x00, 0x00 };
        s32 a = MAX_ZERO(0xFF - MAX_ZERO(0xFF - MemCardOverlayAlpha));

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
        GXColor color1;
        GXColor color0 = { 0x00, 0x00, 0x00, 0x00 };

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
    for (i = 0; i < 8; i++) {
        lines[i] = -1;
    }
    if (MemCardState != 0x11 && MemCardState != 0x12) {
        DrawFullscreenColorQuad(0, 0, 0, MemCardDimAlpha >> 1);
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
        DrawFullscreenColorQuad(0, 0, 0, MemCardDimAlpha >> 1);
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
        DrawMemCardMessageBox(lines, -1, MemCardSubAlpha);
        DrawTexturedPanelWithOverlayMaybe_800d5574(100, 270, 440, 20, MemCardSubAlpha, MemCardProgress);
        break;
    case 0x3A:
    case 0x3B:
    case 0x3C:
        lines[1] = MemCardSubState - 0x11;
        lines[5] = 7;
        DrawMemCardMessageBox(lines, 5, MemCardSubAlpha);
        break;
    case 0x3D:
    case 0x3E:
    case 0x3F:
        lines[1] = MemCardSubState - 0x11;
        lines[5] = 7;
        DrawMemCardMessageBox(lines, 5, MemCardSubAlpha);
        break;
    case 0x24:
    case 0x25:
    case 0x26:
    case 0x2A:
    case 0x2B:
    case 0x2C:
    case 0x2D:
        lines[1] = 0xA;
        DrawMemCardMessageBox(lines, -1, MemCardSubAlpha);
        DrawTexturedPanelWithOverlayMaybe_800d5574(100, 270, 440, 20, MemCardSubAlpha, MemCardProgress);
        break;
    case 0x20:
    case 0x23:
        lines[1] = 0x15;
        lines[4] = 5;
        lines[5] = 6;
        DrawMemCardMessageBox(lines, SaveSlotPromptCursor + 4, MemCardSubAlpha);
        break;
    case 0x21:
        lines[1] = 0x16;
        lines[4] = 5;
        lines[5] = 6;
        DrawMemCardMessageBox(lines, SaveSlotPromptCursor + 4, MemCardSubAlpha);
        break;
    case 0x22:
        lines[1] = 0x11;
        lines[4] = 5;
        lines[5] = 6;
        DrawMemCardMessageBox(lines, SaveSlotPromptCursor + 4, MemCardSubAlpha);
        break;
    }
    if (MemCardOverlayAlpha < 0xFF && (MemCardEntryGameState == 3 || MemCardNextState == 0xC)) {
        DrawFullscreenColorQuad(0, 0, 0, 0xFF - MAX_ZERO(MemCardOverlayAlpha));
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
    SaveSlotPromptCursor = 0;
    MemCardSubFadeState = 0;
    MemCardSubAlpha = 0;
    MemCardProgress = 0;
    NewlyCreatedSaveSlotsMask = 0;
    if (CARDOpen(MemCardChannel, CardFileName, &fileInfo) == 0) {
        CARDClose(&fileInfo);
        MemCardSubState = 0x27;
        MemCardBoxFadeFlags = 1;
    } else {
        MemCardSubState = 0x24;
        MemCardBoxFadeFlags = 3;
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
        if (MemCardSubFadeState == 0 || MemCardSubFadeState == 2) {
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
            MemCardBusy = 1;
            break;
        case 0x24:
        case 0x25:
        case 0x26:
            CreateCardSaveFile();
            MemCardBusy = 1;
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
            MemCardProgress = ((CARDGetXferredBytes(MemCardChannel) - MemCardXferStartBytes) << 8) / MemCardXferTotalBytes;
            MemCardBusy = 1;
            break;
        case 0x20:
        case 0x23:
            if ((SaveSlotPromptCursor == 0 && PadStatus[0].stickX > 0) || (SaveSlotPromptCursor == 1 && PadStatus[0].stickX < 0)) {
                PlaySfx(0xC6, 0x7F, 0x40);
                SaveSlotPromptCursor ^= 1;
            }
            if (ButtonDownBitfield[0] & 0x100) {
                PlaySfx(0x18, 0x7F, 0x40);
                if (SaveSlotPromptCursor == 0) {
                    CARDUnmount(MemCardChannel);
                    if (MemCardEntryGameState == 3) {
                        MemCardNextState = 0xE;
                        MemCardOverlayFadeState = 2;
                        return;
                    }
                    MemCardNextState = 0xE;
                    MemCardScreenFadeState = 2;
                    MemCardSubFadeState = 2;
                    MemCardBoxFadeFlags = 1;
                    return;
                }
                MemCardSubFadeState = 2;
            }
            break;
        case 0x21:
        case 0x22:
            if ((SaveSlotPromptCursor == 0 && PadStatus[0].stickX > 0) || (SaveSlotPromptCursor == 1 && PadStatus[0].stickX < 0)) {
                PlaySfx(0xC6, 0x7F, 0x40);
                SaveSlotPromptCursor ^= 1;
            }
            if (ButtonDownBitfield[0] & 0x100) {
                PlaySfx(0x18, 0x7F, 0x40);
                if (SaveSlotPromptCursor == 1) {
                    MemCardSubFadeState = 2;
                    return;
                }
                if (MemCardMenuCursor == 0) {
                    LoadSelectedSaveSlot();
                    CARDUnmount(MemCardChannel);
                    MemCardNextState = 0xD;
                    MemCardScreenFadeState = 2;
                    MemCardSubFadeState = 2;
                    MemCardBoxFadeFlags = 1;
                    return;
                }
                if (MemCardEntryGameState != 3) {
                    if (CardSaveFileBackupChecksums[SelectedSaveSlotOnEntry] == CardSaveFileChecksums[SelectedSaveSlot]
                        && *(s32*)CardFileBuffer == *(s32*)CardFileBufferBackup) {
                        MemCardCancelLocked = 1;
                    }
                }
                InitCardSaveFile(SelectedSaveSlot);
                MemCardNextSubState = 0x2A;
                MemCardSubFadeState = 2;
                MemCardBoxFadeFlags = 4;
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
        if (MemCardEntryGameState != 3 && (ButtonDownBitfield[0] & 0x200)) {
            if (MemCardCancelLocked == 0) {
                PlaySfx(0x17, 0x7F, 0x40);
                CARDUnmount(MemCardChannel);
                MemCardNextState = 0x10;
                MemCardScreenFadeState = 2;
                MemCardBoxFadeFlags = 1;
                return;
            }
            PlaySfx(0x18, 0x7F, 0x40);
            MemCardSubState = 0x23;
            MemCardSubFadeState = 0;
            MemCardBoxFadeFlags = 3;
            SaveSlotPromptCursor = 1;
            return;
        }
        if (*CardSaveFileBuffers[SelectedSaveSlot] & 1) {
            MemCardMenuCursor &= 1;
            if (ButtonDownBitfield[0] & 0x100) {
                PlaySfx(0x18, 0x7F, 0x40);
                if (MemCardMenuCursor == 0) {
                    if (MemCardEntryGameState == 3) {
                        LoadSelectedSaveSlot();
                        CARDUnmount(MemCardChannel);
                        MemCardNextState = 0xD;
                        MemCardOverlayFadeState = 2;
                        return;
                    }
                    if ((*(s32*)((u8*)CardFileBufferBackup + (SelectedSaveSlot << 14) + 0x6000) & 1)
                        && CardSaveFileBackupChecksums[SelectedSaveSlotOnEntry] != CardSaveFileChecksums[SelectedSaveSlot]) {
                        if (NewlyCreatedSaveSlotsMask & (1 << SelectedSaveSlot)) {
                            LoadSelectedSaveSlot();
                            CARDUnmount(MemCardChannel);
                            MemCardBoxFadeFlags = 1;
                            MemCardNextState = 0xD;
                            MemCardScreenFadeState = 2;
                            return;
                        }
                        SaveSlotPromptCursor = 1;
                        MemCardSubState = 0x22;
                        MemCardSubFadeState = 0;
                        MemCardBoxFadeFlags = 3;
                        return;
                    }
                    LoadSelectedSaveSlot();
                    CARDUnmount(MemCardChannel);
                    MemCardNextState = 0xD;
                    MemCardScreenFadeState = 2;
                    MemCardBoxFadeFlags = 1;
                    return;
                }
                MemCardSubState = 0x21;
                MemCardSubFadeState = 0;
                MemCardBoxFadeFlags = 3;
                SaveSlotPromptCursor = 1;
            }
        } else {
            MemCardMenuCursor &= 1;
            if (ButtonDownBitfield[0] & 0x100) {
                PlaySfx(0x18, 0x7F, 0x40);
                if (MemCardMenuCursor == 0) {
                    CreateNewSaveInSlot();
                    MemCardSubState = 0x2A;
                    MemCardSubFadeState = 0;
                    MemCardBoxFadeFlags = 3;
                    MemCardProgress = 0;
                    return;
                }
                MemCardSubState = 0x20;
                MemCardSubFadeState = 0;
                MemCardBoxFadeFlags = 3;
                SaveSlotPromptCursor = 1;
            }
        }
    }
}

void DrawFullscreenColorQuad(s32 red, s32 green, s32 blue, s32 alpha) {
    s32 r = CLAMP_BYTE(red);
    s32 g = CLAMP_BYTE(green);
    s32 b = CLAMP_BYTE(blue);
    s32 a = CLAMP_BYTE(alpha);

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

    if (index < 0 || index >= CardMenuPopupTexPalette->numDescriptors) {
        return;
    }
    TEXGetGXTexObjFromPalette(CardMenuPopupTexPalette, &texObj, index);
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
void DrawTexturedPanelWithOverlayMaybe_800d5574(s32 x, s32 y, s32 width, s32 height, s32 fadeAlpha, s32 progress) {
    GXColor color0 = { 0x00, 0x00, 0x00, 0x00 };
    GXColor color1 = { 0xFF, 0xFF, 0xFF, 0xFF };
    GXTexObj texObj;
    s32 scroll;

    if (x > 640 || y > 480 || x < -width || y < -height) {
        return;
    }
    scroll = CLAMP_256(progress);
    fadeAlpha = CLAMP_256(fadeAlpha);
    color1.a = (color1.a * fadeAlpha) >> 8;
    GXSetTevColor(GX_TEVREG0, color0);
    GXSetTevColor(GX_TEVREG1, color1);
    TEXGetGXTexObjFromPalette(CardMenuPopupTexPalette, &texObj, 2);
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
    TEXGetGXTexObjFromPalette(CardMenuPopupTexPalette, &texObj, 1);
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

// TODO: nonmatching, registers only: the original copies lines into a new register for the loop pointer and reuses
// lines' register for the y step. Tried: decl orders, c at the top, a ternary, a y local, rewrite_search.
// mwcc_whatif: with the scheduler issuing the .g line's pulse * highlight1.g before the .r store's truncation,
// every saved register matches (only the volatile ones of the lerp move): the loop's invariant addresses and y step
// then get one more neighbour and are coloured first. Also tried: the lerp operands in each order, the .a lines
// moved or reordered, an inv = 10 - pulse local, fadeAlpha clamped in place, 160 + 20 * i, a line local, the permuter.
// The tie: before colouring, the .r line's truncation wins because it is the last input of the .r store, while the
// .g product's add still waits for the highlight0.g load, which waits on that store; no source order changes that.
// mwcc_sched: the final order already matches, so it has no order to propose. Also tried: if (...) continue,
// i == highlighted, i <= 1, lines[i] != -1, pulse as s16, alpha as u8, pulse read into a local then ABS, __abs.
// That pick can't happen in our dependence graph, whatever is issued before it: the .g product is never critical
// before the truncation, has no dependent until the highlight0.g load (after the .r store) is issued, and the 603's
// one integer unit always has a ready .r instruction. So the original's graph differs (a node or edge more or
// less in this block), not the order of a tie. DrawSaveSlotPanel has the same lerp code and it matches.
// Not only registers: the original keeps one copy more (the loop pointer), and that pick still leaves 19 wrong lines.
// No-op `(u8)(s32)`/`(s16)(s32)` probes on each lerp operand and on pulse (extra nodes before colouring) don't help.
// The scheduler orders accesses to a local struct per object, not per field, so the .g load could go first only if
// generated before the .r store or from another object: per-channel locals, a lerp helper (s32 or u8 operands) and
// a separate base colour are much worse (63 to 94 lines).
// Before colouring, the .g and .b loads go through the CSE'd &highlight0 + 1 / + 2 (read and written) as pointer
// ops, which wait on every earlier store to a struct local, so the .r store blocks them by either rule. Also tried:
// walking lines++ (23 wrong but 6 left), a channel loop, a GXColor* to highlight0, a lerp result struct, a colour
// temp for *c (65 to 102), print_probe (nothing), and GC/1.0, 1.1, 1.2.5n (same scores).
// Best candidate (2026-12-07): `DEBUG_PRINT("alpha %d\n", (textColor.a * alpha) >> 8);` after the textColor.a
// line (or after either highlight .a line) matches (0): a print that copies the line's right-hand side, so it
// would show the alpha scaled twice. Any dead carry there works (`highlight0.r / 2`, `255 - textColor.a`); before
// the .a lines it does nothing (24), and so do plain or cast reads of the channels. Rejected by the
// user (2026-12-07), kept here in case a more plausible debug print turns up.
void DrawMemCardMessageBox(s32* lines, s32 highlighted, s32 fadeAlpha) {
    GXColor textColor = { 0xFF, 0xFF, 0xFF, 0xFF };
    GXColor highlight0 = { 0xFF, 0xDC, 0x00, 0xFF };
    GXColor highlight1 = { 0x80, 0x80, 0x80, 0xFF };
    GXColor color0 = { 0x00, 0x00, 0x00, 0x00 };
    GXColor color1 = { 0xFF, 0xFF, 0xFF, 0xFF };
    s32 alpha = CLAMP_BYTE(fadeAlpha);
    s32 pulse;
    s32 i;

    if (MemCardBoxFadeFlags & 1) {
        color1.a = (color1.a * alpha) >> 8;
    }
    DrawTintedTextureAt(0, 80, 160, color0, color1);
    pulse = ABS(MemCardHighlightPulse);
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
    s32 alpha = CLAMP_BYTE(fadeAlpha);
    s32 pulse;
    s32 i;

    textColor.a = (textColor.a * alpha) >> 8;
    dimColor.a = (dimColor.a * alpha) >> 8;
    highlight0.a = (highlight0.a * alpha) >> 8;
    highlight1.a = (highlight1.a * alpha) >> 8;
    white.a = (white.a * alpha) >> 8;
    slotColors[slot].a = (alpha * slotColors[slot].a) >> 8;
    DrawTintedTextureAt(0x17, slot * 205 + 16, 160, black, white);
    if (slot == SelectedSaveSlot) {
        DrawTintedTextureAt(slot * 2 + 0x19, slot * 205 + 23, 166, black, white);
        DrawTintedTextureAt(slot * 2 + 0x18, slot * 205 + 23, 166, black, slotColors[slot]);
    } else {
        DrawTintedTextureAt(slot * 2 + 0x18, slot * 205 + 23, 166, black, dimColor);
    }
    if (slot == SelectedSaveSlot) {
        if (MemCardSubState == 0) {
            pulse = ABS(MemCardHighlightPulse);
            highlight0.r = ((10 - pulse) * highlight0.r + pulse * highlight1.r) / 10;
            highlight0.g = ((10 - pulse) * highlight0.g + pulse * highlight1.g) / 10;
            highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;
        }
    } else {
        textColor = highlight0 = highlight1 = dimColor;
    }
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
            DrawTintedTextureAt(lines[i], slot * 205 + 27, 214.0f + 17.5f * i, black, *c);
        }
    }
}

void DrawSaveSlotSelect(void) {
    s32 alpha = CLAMP_BYTE(MemCardScreenAlpha);
    s32 highlighted;
    s32 slot;
    s32 i;
    s32 lines[7];

    for (slot = 0; slot < SAVE_FILE_COUNT; slot++) {
        for (i = 0; i < 7; i++) {
            lines[i] = -1;
        }
        highlighted = -1;
        if (slot == SelectedSaveSlot) {
            if (*CardSaveFileBuffers[slot] & 1) {
                lines[1] = 0x21;
                lines[5] = 0x22;
                highlighted = MemCardMenuCursor * 4 + 1;
            } else {
                lines[0] = 0x20;
                lines[4] = 0x23;
                lines[6] = 0x24;
                highlighted = MemCardMenuCursor * 2 + 4;
            }
        } else if (*CardSaveFileBuffers[slot] & 1) {
            lines[1] = 0x21;
            lines[5] = 0x22;
        } else {
            lines[1] = 0x1F;
        }
        SaveSlotPanelBrightness[slot] = MAX_ZERO(SaveSlotPanelBrightness[slot]);
        SaveSlotPanelBrightness[slot] = 0x20 - MAX_ZERO(0x20 - SaveSlotPanelBrightness[slot]);
        if (slot == SelectedSaveSlot) {
            if (SaveSlotPanelBrightness[slot] < 8) {
                SaveSlotPanelBrightness[slot]++;
            }
        } else if (SaveSlotPanelBrightness[slot] > 0) {
            SaveSlotPanelBrightness[slot]--;
        }
        DrawSaveSlotPanel(slot, lines, highlighted, (alpha * (SaveSlotPanelBrightness[slot] * 12 + 0x9F)) >> 8);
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
    TEXGetGXTexObjFromPalette(CardMenuPopupTexPalette, &texObj, 3);
    memcpy(CardFileBuffer + 0x44, OSPhysicalToCached(GXGetTexObjData(&texObj)), 0x1800);
    TEXGetGXTexObjFromPalette(CardMenuPopupTexPalette, &texObj, 4);
    memcpy(CardFileBuffer + 0x1844, OSPhysicalToCached(GXGetTexObjData(&texObj)), 0x4000);
    *(s32*)CardFileBuffer = ComputeSaveChecksum((char*)CardFileBuffer, 0x6000);
}

void CreateCardSaveFile(void) {
    u8 _[0x30]; // TODO: unexplained frame space, like PAD_STACK
    CARDStat stat;
    s32 result;
    s32 i;
    s32 fileNo;

    if (MemCardSubState == 0x24) {
        result = CARDCreateAsync(MemCardChannel, CardFileName, 0x18000, &CardCreateFileInfo, NULL);
        if (result != 0) {
            CARDUnmount(MemCardChannel);
            MemCardNextState = result == -3 ? 0 : 0x14;
            MemCardScreenFadeState = 2;
            return;
        }
        for (i = 0; i < SAVE_FILE_COUNT; i++) {
            CardSaveFileChecksums[i] = 0;
        }
        MemCardXferStartBytes = CARDGetXferredBytes(MemCardChannel);
        MemCardXferTotalBytes = 0x1E000;
        MemCardSubState = 0x25;
        CardCreateStep = 0;
    } else if (MemCardSubState == 0x25) {
        result = CARDGetResultCode(MemCardChannel);
        switch (result) {
        case -1:
            MemCardProgress = ((CARDGetXferredBytes(MemCardChannel) - MemCardXferStartBytes) << 8) / MemCardXferTotalBytes;
            return;
        case 0:
            if (CardCreateStep == 2) {
                PlaySfx(0xDB, 0x7F, 0x40);
            }
            break;
        case -3:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0;
            MemCardScreenFadeState = 2;
            return;
        default:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0x14;
            MemCardScreenFadeState = 2;
            return;
        }
        if (CardCreateStep == 0) {
            memset(CardFileBuffer, 0, 0x18000);
            for (i = 0; i < SAVE_FILE_COUNT; i++) {
                CardSaveFileChecksums[i] = CardSaveFileBuffers[i][1] = ComputeSaveChecksum((char*)CardSaveFileBuffers[i], SAVE_FILE_SIZE);
            }
            BuildCardFileHeader();
            DCStoreRange(CardFileBuffer, 0x18000);
            result = CARDWriteAsync(&CardCreateFileInfo, CardFileBuffer, 0x18000, 0, NULL);
            if (result != 0) {
                CARDUnmount(MemCardChannel);
                MemCardNextState = result == -3 ? 0 : 0x14;
                MemCardScreenFadeState = 2;
                return;
            }
            CardCreateStep = 1;
        } else if (CardCreateStep == 1) {
            fileNo = CardCreateFileInfo.fileNo;
            CARDClose(&CardCreateFileInfo);
            result = CARDGetStatus(MemCardChannel, fileNo, &stat);
            if (result != 0) {
                CARDUnmount(MemCardChannel);
                MemCardNextState = result == -3 ? 0 : 0x14;
                MemCardScreenFadeState = 2;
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
                MemCardScreenFadeState = 2;
                return;
            }
            CardCreateStep = 2;
        } else {
            MemCardSubFadeState = 2;
        }
    }
}

void VerifyAndRepairCardSaveFile(void) {
    s32 result;
    s32 i; // TODO reused variable, but I couldn't find a better spelling
    s32 fileNo;
    s32 checksum;
    CARDStat stat;
    CARDStat oldStat;

    if (MemCardSubState == 0x2E) {
        if (*CardSaveFileBuffers[3] & 1) {
            checksum = CardSaveFileBuffers[3][1];
            CardSaveFileBuffers[3][1] = 0;
            CardSaveFileBuffers[3][1] = ComputeSaveChecksum((char*)CardSaveFileBuffers[3], SAVE_FILE_SIZE);
            if (checksum != CardSaveFileBuffers[3][1]) {
                InitCardSaveFile(3);
            }
        }
        result = CARDOpen(MemCardChannel, CardFileName, &CardVerifyFileInfo);
        if (result != 0) {
            CARDUnmount(MemCardChannel);
            MemCardNextState = result == -3 ? 0 : 0x14;
            MemCardScreenFadeState = 2;
            return;
        }
        MemCardSkippedXferBytes = 0;
        MemCardSubState = 0x2F;
    } else if (MemCardSubState == 0x2F || MemCardSubState == 0x31 || MemCardSubState == 0x33) {
        i = MemCardSubState == 0x2F ? 0 : MemCardSubState == 0x31 ? 1 : 2;
        CardSaveFileBuffers[i][1] = 0;
        CardSaveFileBuffers[i][1] = ComputeSaveChecksum((char*)CardSaveFileBuffers[i], SAVE_FILE_SIZE);
        if (CardSaveFileBuffers[i][1] == CardSaveFileChecksums[i]) {
            MemCardSkippedXferBytes = 0x4000;
            MemCardSubState++;
            return;
        }
        if (*CardSaveFileBuffers[3] == *CardSaveFileBuffers[i]) {
            memcpy(CardSaveFileBuffers[i], CardSaveFileBuffers[3], SAVE_FILE_SIZE);
            DCStoreRange(CardSaveFileBuffers[i], SAVE_FILE_SIZE);
            result = CARDWriteAsync(&CardVerifyFileInfo, CardSaveFileBuffers[i], SAVE_FILE_SIZE,
                                    (i << 14) + 0x6000, NULL);
            if (result != 0) {
                CARDUnmount(MemCardChannel);
                MemCardNextState = result == -3 ? 0 : 0x14;
                MemCardScreenFadeState = 2;
                return;
            }
            MemCardSubState++;
            return;
        }
        MemCardNextSubState = i + 0x3A;
        MemCardSubFadeState = 2;
    } else if (MemCardSubState == 0x3A || MemCardSubState == 0x3B || MemCardSubState == 0x3C) {
        if (ButtonDownBitfield[0] & 0x100) {
            PlaySfx(0x18, 0x7F, 0x40);
            i = MemCardSubState == 0x3A ? 0 : MemCardSubState == 0x3B ? 1 : 2;
            InitCardSaveFile(i);
            DCStoreRange(CardSaveFileBuffers[i], SAVE_FILE_SIZE);
            result = CARDWriteAsync(&CardVerifyFileInfo, CardSaveFileBuffers[i], SAVE_FILE_SIZE,
                                    (i << 14) + 0x6000, NULL);
            if (result != 0) {
                CARDUnmount(MemCardChannel);
                MemCardNextState = result == -3 ? 0 : 0x14;
                MemCardScreenFadeState = 2;
                return;
            }
            MemCardNextSubState = i == 0 ? 0x30 : i == 1 ? 0x32 : 0x34;
            MemCardSubFadeState = 2;
        }
    } else if (MemCardSubState == 0x3D || MemCardSubState == 0x3E || MemCardSubState == 0x3F) {
        if (ButtonDownBitfield[0] & 0x100) {
            PlaySfx(0x18, 0x7F, 0x40);
            i = MemCardSubState == 0x3D ? 0 : MemCardSubState == 0x3E ? 1 : 2;
            result = CARDWriteAsync(&CardVerifyFileInfo, CardSaveFileBuffers[i], SAVE_FILE_SIZE,
                                    (i << 14) + 0x6000, NULL);
            if (result != 0) {
                CARDUnmount(MemCardChannel);
                MemCardNextState = result == -3 ? 0 : 0x14;
                MemCardScreenFadeState = 2;
                return;
            }
            MemCardNextSubState = i == 0 ? 0x30 : i == 1 ? 0x32 : 0x34;
            MemCardSubFadeState = 2;
        }
    } else if (MemCardSubState == 0x35) {
        s32* header = (s32*)CardFileBuffer;
        checksum = *header;
        *header = 0;
        *header = ComputeSaveChecksum((char*)header, 0x6000);
        if (*header == checksum) {
            MemCardSubState = 0x36;
            MemCardSkippedXferBytes = 0x6000;
            return;
        }
        BuildCardFileHeader();
        DCStoreRange(header, 0x6000);
        result = CARDWriteAsync(&CardVerifyFileInfo, header, 0x6000, 0, NULL);
        if (result != 0) {
            CARDUnmount(MemCardChannel);
            MemCardNextState = result == -3 ? 0 : 0x14;
            MemCardScreenFadeState = 2;
            return;
        }
        MemCardSubState = 0x36;
    } else if (MemCardSubState == 0x37) {
        fileNo = CardVerifyFileInfo.fileNo;
        result = CARDGetStatus(MemCardChannel, fileNo, &stat);
        if (result != 0) {
            CARDUnmount(MemCardChannel);
            MemCardNextState = result == -3 ? 0 : 0x14;
            MemCardScreenFadeState = 2;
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
            MemCardSkippedXferBytes = 0x2000;
            return;
        }
        result = CARDSetStatusAsync(MemCardChannel, fileNo, &stat, NULL);
        if (result != 0) {
            CARDUnmount(MemCardChannel);
            MemCardNextState = result == -3 ? 0 : 0x14;
            MemCardScreenFadeState = 2;
            return;
        }
        MemCardSubState = 0x38;
    } else {
        if (MemCardSkippedXferBytes > 0) {
            if (MemCardSkippedXferBytes > 0x1000) {
                MemCardSkippedXferBytes -= 0x1000;
                result = -1;
                MemCardXferStartBytes -= 0x1000;
            } else {
                result = 0;
                MemCardXferStartBytes -= MemCardSkippedXferBytes;
                MemCardSkippedXferBytes = 0;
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
            MemCardScreenFadeState = 2;
            break;
        default:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0x14;
            MemCardScreenFadeState = 2;
            break;
        }
        if (MemCardSubState == 0x38) {
            PlaySfx(0xDB, 0x7F, 0x40);
            CARDClose(&CardVerifyFileInfo);
            MemCardSubFadeState = 2;
            MemCardBoxFadeFlags = 1;
            return;
        }
        MemCardSubState++;
    }
}

void ReadCardSaveFile(void) {
    s32 result;
    PAD_STACK(16);

    if (MemCardSubState == 0x27) {
        result = CARDOpen(MemCardChannel, CardFileName, &CardReadFileInfo);
        if (result != 0) {
            CARDUnmount(MemCardChannel);
            MemCardNextState = result == -3 ? 0 : 0x14;
            MemCardScreenFadeState = 2;
            return;
        }
        result = CARDReadAsync(&CardReadFileInfo, CardFileBuffer, 0x18000, 0, NULL);
        if (result != 0) {
            CARDUnmount(MemCardChannel);
            MemCardNextState = result == -3 ? 0 : 0x14;
            MemCardScreenFadeState = 2;
            return;
        }
        CardSaveFileChecksums[0] = 0;
        CardSaveFileChecksums[1] = 0;
        CardSaveFileChecksums[2] = 0;
        MemCardXferStartBytes = CARDGetXferredBytes(MemCardChannel);
        MemCardXferTotalBytes = 0x2C000;
        MemCardSubState = 0x28;
    } else if (MemCardSubState == 0x28) {
        result = CARDGetResultCode(MemCardChannel);
        switch (result) {
        case -1:
            MemCardProgress = ((CARDGetXferredBytes(MemCardChannel) - MemCardXferStartBytes) << 8) / MemCardXferTotalBytes;
            return;
        case 0:
            break;
        case -3:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0;
            MemCardScreenFadeState = 2;
            break;
        default:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0x14;
            MemCardScreenFadeState = 2;
            break;
        }
        CARDClose(&CardReadFileInfo);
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
        result = CARDOpen(MemCardChannel, CardFileName, &CardWriteFileInfo);
        if (result != 0) {
            CARDUnmount(MemCardChannel);
            MemCardNextState = result == -3 ? 0 : 0x14;
            MemCardScreenFadeState = 2;
            return;
        }
        DCStoreRange(CardFileBuffer, 0x18000);
        result = CARDWriteAsync(&CardWriteFileInfo, CardSaveFileBuffers[SelectedSaveSlot], SAVE_FILE_SIZE, 0x12000, NULL);
        if (result != 0) {
            CARDUnmount(MemCardChannel);
            MemCardNextState = result == -3 ? 0 : 0x14;
            MemCardScreenFadeState = 2;
            return;
        }
        MemCardXferStartBytes = CARDGetXferredBytes(MemCardChannel);
        MemCardXferTotalBytes = 0x8000;
        MemCardSubState = 0x2B;
    } else if (MemCardSubState == 0x2B || MemCardSubState == 0x2C) {
        result = CARDGetResultCode(MemCardChannel);
        switch (result) {
        case -1:
            MemCardProgress = ((CARDGetXferredBytes(MemCardChannel) - MemCardXferStartBytes) << 8) / MemCardXferTotalBytes;
            return;
        case 0:
            if (MemCardSubState == 0x2B) {
                result = CARDWriteAsync(&CardWriteFileInfo, CardSaveFileBuffers[SelectedSaveSlot], SAVE_FILE_SIZE,
                                        SelectedSaveSlot * SAVE_FILE_SIZE + 0x6000, NULL);
                if (result == 0) {
                    MemCardSubState = 0x2C;
                    return;
                }
                CARDUnmount(MemCardChannel);
                MemCardNextState = result == -3 ? 0 : 0x14;
                MemCardScreenFadeState = 2;
                return;
            }
            break;
        case -3:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0;
            MemCardScreenFadeState = 2;
            break;
        default:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0x14;
            MemCardScreenFadeState = 2;
            break;
        }
        if (result == 0 && MemCardSubState == 0x2C) {
            PlaySfx(0xDB, 0x7F, 0x40);
        }
        CARDClose(&CardWriteFileInfo);
        MemCardSubFadeState = 2;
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
    if (MemCardEntryGameState == 4) {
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
    MemCardScreenFadeState = 0;
    MemCardScreenAlpha = 0;
    MemCardBoxFadeFlags = 1;
    MemCardDimAlpha = 0;
    WaveLoadTPLAdd(&CardMenuPopupTexPalette, "LoadScr/saveMPop.tpl");
    CardMenuPopupTPLLoaded = 0;
    MemCardBusy = 0;
}

void SaveConfirmPopupFree(void) {
    CancelDVDReadByFilename("LoadScr/saveMPop.tpl");
    if (CardMenuPopupTexPalette != NULL) {
        OSFreeToHeap(__OSCurrHeap, CardMenuPopupTexPalette);
    }
    CardMenuPopupTexPalette = NULL;
    MemCardBusy = 0;
}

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
        MemCardScreenFadeState = 0;
        MemCardScreenAlpha = 0;
        MemCardBoxFadeFlags = 1;
        MemCardDimAlpha = MemCardEntryGameState == 0xE ? 0xFF : 0;
        MemCardBusy = 0;
    }
    if (CardMenuPopupTPLLoaded == 0 && PollAsyncTexPaletteLoadsMaybe_80011350() != 0) {
        return;
    }
    CardMenuPopupTPLLoaded = 1;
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
    if (MemCardStickRepeatTimer > 0) {
        if (PadStatus[0].stickX != 0 || PadStatus[0].stickY != 0) {
            MemCardStickRepeatTimer--;
        } else {
            MemCardStickRepeatTimer = 0;
        }
    }
    if (MemCardStickRepeatTimer > 0) {
        PadStatus[0].stickX = 0;
        PadStatus[0].stickY = 0;
    } else if (PadStatus[0].stickX != 0 || PadStatus[0].stickY != 0) {
        MemCardStickRepeatTimer = 15;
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
    switch (MemCardScreenFadeState) {
    case 0:
        if ((MemCardScreenAlpha += 0x20) >= 0xFF) {
            MemCardScreenAlpha = 0xFF;
            MemCardScreenFadeState = 1;
            MemCardBoxFadeFlags >>= 1;
        }
        break;
    case 2:
        if ((MemCardScreenAlpha -= 0x20) < -0x40) {
            MemCardScreenAlpha = 0;
            MemCardScreenFadeState = 0;
            MemCardState = MemCardNextState;
            MemCardBoxFadeFlags >>= 1;
        }
        break;
    case 1:
    default:
        if (CARDProbe(MemCardChannel) == 0 && MemCardState == 0x1C) {
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0;
            MemCardScreenFadeState = 2;
        }
        break;
    }
    if (MemCardNextState != 0xD) {
        MemCardDimAlpha += 0x20;
    } else {
        MemCardDimAlpha -= 0x20;
    }
    MemCardDimAlpha = MAX_ZERO(MemCardDimAlpha);
    MemCardDimAlpha = 0xFF - MAX_ZERO(0xFF - MemCardDimAlpha);
    if (MemCardScreenFadeState == 0 || MemCardScreenFadeState == 2) {
        return;
    }
    MemCardHighlightPulse = (MemCardHighlightPulse + 11) % 20 - 10;
    MemCardBusy = 0;
    switch (MemCardState) {
    case 0:
        MemCardMenuCursor = 0;
        MemCardProbeTimeout = 0x1E;
        MemCardState = 1;
    case 1:
        result = CARDProbeEx(MemCardChannel, &MemCardMemSize, &MemCardSectorSize);
        if (result != 0) {
            if (MemCardProbeTimeout-- < 0) {
                switch (result) {
                case -3:
                case -2:
                    MemCardNextState = 0x13;
                    MemCardScreenFadeState = 2;
                    break;
                default:
                    MemCardNextState = 0x14;
                    MemCardScreenFadeState = 2;
                    break;
                }
            }
            break;
        }
        MemCardState = 2;
    case 2:
        if (MemCardSectorSize != 0x2000) {
            MemCardNextState = 0x14;
            MemCardScreenFadeState = 2;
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
            MemCardScreenFadeState = 2;
            break;
        case -3:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0x13;
            MemCardScreenFadeState = 2;
            break;
        default:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0x14;
            MemCardScreenFadeState = 2;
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
            MemCardScreenFadeState = 2;
            break;
        case -3:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0x13;
            MemCardScreenFadeState = 2;
            break;
        default:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0x14;
            MemCardScreenFadeState = 2;
            break;
        }
        break;
    case 7:
        switch (CARDOpen(MemCardChannel, CardFileName, &CardSaveMenuFileInfo)) {
        case -4:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0x1A;
            MemCardScreenFadeState = 2;
            break;
        case 0:
            if (CARDReadAsync(&CardSaveMenuFileInfo, backup, 0x200, 0, NULL) == 0) {
                MemCardState = 8;
            } else {
                CARDUnmount(MemCardChannel);
                MemCardNextState = 0x14;
                MemCardScreenFadeState = 2;
            }
            break;
        default:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0x14;
            MemCardScreenFadeState = 2;
            break;
        }
        break;
    case 8:
        switch (CARDGetResultCode(MemCardChannel)) {
        case -1:
            break;
        case 0:
            CARDClose(&CardSaveMenuFileInfo);
            DCInvalidateRange(backup, 0x200);
            if (*backup == *(s32*)CardFileBuffer) {
                MemCardNextState = 0x1C;
                MemCardScreenFadeState = 2;
            } else {
                CARDUnmount(MemCardChannel);
                MemCardNextState = 0x1B;
                MemCardScreenFadeState = 2;
            }
            break;
        case -3:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0x13;
            MemCardScreenFadeState = 2;
            break;
        default:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0x14;
            MemCardScreenFadeState = 2;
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
            MemCardScreenFadeState = 2;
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
            MemCardScreenFadeState = 2;
            MemCardXferStartBytes = CARDGetXferredBytes(MemCardChannel);
            MemCardXferTotalBytes = 0x8000;
            MemCardProgress = 0;
        }
        break;
    case 29:
        if (ButtonDownBitfield[0] & 0x100) {
            PlaySfx(0x18, 0x7F, 0x40);
            MemCardNextState = 0xD;
            MemCardScreenFadeState = 2;
            MemCardBoxFadeFlags = 1;
        }
        break;
    case 42:
        result = CARDOpen(MemCardChannel, CardFileName, &CardSaveMenuFileInfo);
        if (result == 0) {
            DCStoreRange(CardSaveFileBuffers[SelectedSaveSlot], SAVE_FILE_SIZE);
            result = CARDWriteAsync(&CardSaveMenuFileInfo, CardSaveFileBuffers[SelectedSaveSlot], SAVE_FILE_SIZE, 0x12000, NULL);
            MemCardBusy = 1;
        }
        switch (result) {
        case 0:
            MemCardState = 0x2B;
            break;
        case -3:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0x13;
            MemCardScreenFadeState = 2;
            break;
        case -4:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0x1A;
            MemCardScreenFadeState = 2;
            break;
        default:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0x14;
            MemCardScreenFadeState = 2;
            break;
        }
        break;
    case 43:
    case 44:
        MemCardBusy = 1;
        result = CARDGetResultCode(MemCardChannel);
        MemCardProgress = ((CARDGetXferredBytes(MemCardChannel) - MemCardXferStartBytes) << 8) / MemCardXferTotalBytes;
        switch (result) {
        case -1:
            break;
        case 0:
            if (MemCardState == 0x2B) {
                CARDWriteAsync(&CardSaveMenuFileInfo, CardSaveFileBuffers[SelectedSaveSlot], SAVE_FILE_SIZE,
                               (SelectedSaveSlot << 14) + 0x6000, NULL);
                MemCardState = 0x2C;
            } else {
                PlaySfx(0xDB, 0x7F, 0x40);
                CARDClose(&CardSaveMenuFileInfo);
                CARDUnmount(MemCardChannel);
                CardSaveFileChecksums[SelectedSaveSlot] = CardSaveFileBuffers[SelectedSaveSlot][1];
                MemCardNextState = 0x1D;
                MemCardScreenFadeState = 2;
            }
            break;
        case -3:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0x13;
            MemCardScreenFadeState = 2;
            break;
        default:
            CARDUnmount(MemCardChannel);
            MemCardNextState = 0x1E;
            MemCardScreenFadeState = 2;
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
                MemCardBoxFadeFlags = 1;
            } else {
                MemCardNextState = 0;
            }
            MemCardScreenFadeState = 2;
        }
        break;
    default:
        MemCardState = 0;
        break;
    }
}

void DrawSaveMenuScreen(void) {
    s32 i;
    s32 lines[8];

    if (CardMenuPopupTPLLoaded == 0) {
        return;
    }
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
    GXSetZMode(GX_FALSE, GX_LESS, GX_FALSE);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_CLEAR);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_S16, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_CLR0, GX_CLR_RGBA, GX_RGBA8, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_S16, 8);
    DrawFullscreenColorQuad(0, 0, 0, MemCardDimAlpha >> 1);
    for (i = 0; i < 8; i++) {
        lines[i] = -1;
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
    MemCardScreenFadeState = 0;
    MemCardScreenAlpha = 0;
    MemCardBoxFadeFlags = 3;
    MemCardMenuCursor = (arg0 & 1) ^ 1;
    MemCardStickRepeatTimer = 0;
    SaveConfirmPopupAnswer[0] = -1;
}

void SaveConfirmPopupUpdate(void) {
    if (SaveConfirmPopupAnswer[0] == -1 && (CardMenuPopupTPLLoaded != 0 || PollAsyncTexPaletteLoadsMaybe_80011350() == 0)) {
        CardMenuPopupTPLLoaded = 1;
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
            if (MemCardStickRepeatTimer > 0) {
                if (PadStatus[0].stickX != 0 || PadStatus[0].stickY != 0) {
                    MemCardStickRepeatTimer--;
                } else {
                    MemCardStickRepeatTimer = 0;
                }
            }
            if (MemCardStickRepeatTimer > 0) {
                PadStatus[0].stickX = 0;
                PadStatus[0].stickY = 0;
            } else if (PadStatus[0].stickX != 0 || PadStatus[0].stickY != 0) {
                MemCardStickRepeatTimer = 15;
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
        switch (MemCardScreenFadeState) {
        case 1:
            break;
        case 0:
            if ((MemCardScreenAlpha += 0x20) >= 0xFF) {
                MemCardScreenAlpha = 0xFF;
                MemCardScreenFadeState = 1;
                MemCardBoxFadeFlags >>= 1;
            }
            break;
        case 2:
            if ((MemCardScreenAlpha -= 0x20) < -0x40) {
                MemCardScreenAlpha = 0;
                MemCardBoxFadeFlags >>= 1;
                SaveConfirmPopupAnswer[0] = MemCardMenuCursor ^ 1;
            }
            break;
        }
        if (MemCardScreenFadeState == 0 || MemCardScreenFadeState == 2) {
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
            MemCardScreenFadeState = 2;
        }
    }
}

void SaveConfirmPopupDraw(s32 message) {
    s32 i;
    s32 lines[8];

    if (SaveConfirmPopupAnswer[0] == -1 && CardMenuPopupTPLLoaded != 0) {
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
        GXSetZMode(GX_FALSE, GX_LESS, GX_FALSE);
        GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_CLEAR);
        GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_S16, 0);
        GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_CLR0, GX_CLR_RGBA, GX_RGBA8, 0);
        GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_S16, 8);
        for (i = 0; i < 8; i++) {
            lines[i] = -1;
        }
        DrawFullscreenColorQuad(0, 0, 0, MemCardScreenAlpha >> 1);
        lines[1] = message + 0x11;
        lines[4] = 5;
        lines[5] = 6;
        DrawMemCardMessageBox(lines, MemCardMenuCursor + 4, MemCardScreenAlpha);
    }
}
