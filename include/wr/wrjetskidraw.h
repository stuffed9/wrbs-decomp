#ifndef WR_WRJETSKIDRAW_H
#define WR_WRJETSKIDRAW_H

// Functions of wrjetskidraw.c.

#include <dolphin.h>

typedef struct FileContents FileContents;

void DisableChanLighting(void);
void InitJetSkiSpecTextures(void);
void ParseJsrtplusHeader(FileContents* file);
void InitJetSkiModels(void);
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
void DrawCloseCamRiderTranslucentDeferred(void);
void DrawJetSkisAllWindows(s16 start, s16 end);
void DrawCloseCamRiderTranslucentAllWindows(s16 start, s16 end);
void SkinRiderVertsPlayer0AfterDrawSync(void);
void SkinRiderVertsAllPlayersAfterDrawSync(void);
void UpdateJetSkiLodsAndViewMatrices(void);
void FreeJetSkiMemory(void);
void AddJetSkiSpecularStageBodyOther(s32 stage, s32 texCoord, s32 texMap);
void AddJetSkiSpecularStageBody(s32 stage, s32 texCoord, s32 texMap);

#endif // WR_WRJETSKIDRAW_H
