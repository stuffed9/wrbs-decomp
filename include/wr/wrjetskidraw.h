#ifndef WR_WRJETSKIDRAW_H
#define WR_WRJETSKIDRAW_H

// Functions of wrjetskidraw.c.

#include <dolphin.h>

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
void LoadMenuJetSkiModel(void);
void FreePlayer1RiderModel(void);
void InitMenuJetSki(void);
void FreeMenuJetSki(void);
void FreeJsrtplusFileContents(void);
void LoadPlayer1JsrtplusVariants(void);
void SplitPlayer1JsrtplusVariants(void);
void LoadJsrtplusVariant0AllCharacters(void);
void FreeJsrtplusAllCharacters(BOOL copyToARAM);

// Not decompiled yet: these signatures come from their callers.
void DrawJetSkis(void);
void UpdateJetSkiLodsAndViewMatrices(void);

#endif // WR_WRJETSKIDRAW_H
