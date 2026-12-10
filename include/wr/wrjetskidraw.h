#ifndef WR_WRJETSKIDRAW_H
#define WR_WRJETSKIDRAW_H

// Functions of wrjetskidraw.c.

#include <dolphin.h>
#include <wr/filecontents.h>

typedef struct FileContents FileContents;

void DrawCloseCamRiderTranslucentDeferred(void);
void DrawJetSkisAllWindows(s16 start, s16 end);
void DrawCloseCamRiderTranslucentAllWindows(s16 start, s16 end);
void SetupJetSkiLighting(void);
void DisableChanLighting(void);
void SkinRiderVertsPlayer0AfterDrawSync(void);
void SkinRiderVertsAllPlayersAfterDrawSync(void);
void InitJetSkiMemory(void);
void InitJetSkiSpecTextures(void);
void ParseJsrtplusHeader(FileContents* file);
void CopyJsrgeousToARAM(FileContents* file, s32 part);
void InitJetSkiModels(void);
void FreeJetSkiMemory(void);
void AddJetSkiSpecularStageBodyOther(s32 stage, s32 texCoord, s32 texMap);
void AddJetSkiSpecularStageBody(s32 stage, s32 texCoord, s32 texMap);
void LoadMenuJetSkiIfNeeded(void);
void FreeCharacterSelectRiderDataMaybe(void);
void DrawMenuJetSki(void);
void UpdateMenuJetSki(void);
void LoadMenuJetSkiModel(void);
void FreePlayer1RiderModel(void);
void InitMenuJetSki(void);
void FreeMenuJetSki(void);
void FreeJsrtplusFileContents(void);
void LoadPlayer1JsrtplusVariants(void);
void SplitPlayer1JsrtplusVariants(void);
void LoadJsrtplusVariant0AllCharacters(void);
void FreeJsrtplusAllCharacters(BOOL copyToARAM);
void DrawJetSkis(void);
void UpdateJetSkiLodsAndViewMatrices(void);

extern u32 GXPosMtxIds[10];
extern Mtx sJetSkiViewPosMtx[8][20];
extern s8 JetSkiLodPerWindow[4][8];
extern FileContents JsrtplusEntryTable[32];
extern FileContents JsrtplusFileContents[8];
extern DVDFileInfo JsrtplusFileInfos[8];
extern s32 jsrtplusFileEntryNum;
extern u32 JsrtplusFileSize; // the size of Misc/jsrtplus.all
extern u8 MenuJetSkiAlpha;
extern u16 MenuJetSkiDrawnAfterPick;
extern u16 MenuJetSkiPickPending[4];
extern s32 CharacterSelection;
extern s32 CharacterColor;

#endif // WR_WRJETSKIDRAW_H
