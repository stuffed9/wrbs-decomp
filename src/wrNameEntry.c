#include <dolphin.h>
#include <charPipeline/texPalette.h>

// The record name entry screen and the password entry screen: both load nameEntry.tpl and share their state.

extern s32 NextGameState;

extern DVDFileInfo NameEntryTPLDVDFileInfo;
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

// TODO: the original keeps &NameEntryTPLDVDFileInfo in a register and reads the length through a second one (r29 = file + 0x34)
void NameEntryInit(void) {
    lbl_80691B10 = 0;
    if (!DVDOpen("LoadScr/nameEntry.tpl", &NameEntryTPLDVDFileInfo)) {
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

// TODO: same as NameEntryInit
void PasswordEntryInit(void) {
    lbl_80691B10 = 0;
    if (!DVDOpen("LoadScr/nameEntry.tpl", &NameEntryTPLDVDFileInfo)) {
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
    lbl_80691B26 = 0;
    lbl_80691B14 = (NextGameState == MENU_STATE) ? 8 : 3;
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
