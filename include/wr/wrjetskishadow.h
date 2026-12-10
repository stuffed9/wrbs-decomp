#ifndef WR_WRJETSKISHADOW_H
#define WR_WRJETSKISHADOW_H

// Functions of wrjetskishadow.c.

#include <dolphin.h>

void InitJetSkiShadow(void);
void FreeJetSkiShadow(void);
void RenderP1JetSkiShadowTexture(void);

extern GXTexObj JetSkiShadowTplTexObjs[2];
extern GXTexObj JetSkiShadowTexObj;
extern Mtx44 FullscreenProjMtxMaybe;
extern Mtx Player1JetSkiReflectionPartMtxs[20];
extern s32 CharacterSelection;
extern s32 CharacterColor;
extern f32 lbl_80691DD0; // scroll of the indirect texture in SetupJetSkiShadowDraw
extern GXColor WeatherClearColor; // the copy clear color, set by wrWeather

#endif // WR_WRJETSKISHADOW_H
