#ifndef WR_WRMEMCARD_H
#define WR_WRMEMCARD_H

// Functions of wrMemCard.c.

#include <dolphin.h>

u32 ComputeSaveChecksum(char* data, s32 size);
s32 encryptData(char* data, s32 size);
s32 DecryptData(char* data, s32 size);
s32 dataToStr(char* data, char* str, s32 size);
s32 strToData(char* str, char* data, s32 length);
void MemCardSystemInit(void);
void InitMemCardBuffersAndDefaults(void);
void LoadCardMenuPopupTPL(void);
void MemCardInit(void);
void MemCardEnd(void);
void MemCardUpdate(void);
void MemCardDraw(void);
void BeginSaveSlotSelect(void);
void UpdateSaveSlotSelect(void);
void DrawFullscreenColorQuad(s32 red, s32 green, s32 blue, s32 alpha);
void DrawTintedTextureAt(s32 index, s32 x, s32 y, GXColor color0, GXColor color1);
void DrawTexturedPanelWithOverlayMaybe_800d5574(s32 x, s32 y, s32 width, s32 height, s32 fadeAlpha, s32 progress);
void DrawMemCardMessageBox(s32* lines, s32 highlighted, s32 fadeAlpha);
void DrawSaveSlotPanel(s32 slot, s32* lines, s32 highlighted, s32 fadeAlpha);
void DrawSaveSlotSelect(void);
void CreateCardSaveFile(void);
void VerifyAndRepairCardSaveFile(void);
void ReadCardSaveFile(void);
void WriteSaveSlotToCard(void);
void InitCardSaveFile(s32 index);
void CreateNewSaveInSlot(void);
void LoadSelectedSaveSlot(void);
void getCardData(void* dst, s32 offset, s32 size);
void setCardData(void* src, s32 offset, s32 size);
void ClearCardSaveFileBuffers(void);
s32 IsCardSavingEnabled(void);
void SaveConfirmPopupInit(void);
void SaveConfirmPopupFree(void);
void UpdateMemCardSaveStateMachine(void);
void DrawSaveMenuScreen(void);
void SaveConfirmPopupInit_800d97e8(s32 arg0);
void SaveConfirmPopupUpdate(void);
void SaveConfirmPopupDraw(s32 message);

extern Mtx44 ScreenPlaneProjMtx;
extern Mtx ScreenPlaneViewMtx;
extern s16 MemCardScreenActive;
extern s16 MemCardBusy;
extern s16 SaveConfirmPopupAnswer[4];

#endif // WR_WRMEMCARD_H
