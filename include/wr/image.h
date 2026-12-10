#ifndef WR_IMAGE_H
#define WR_IMAGE_H

// Functions of image.c.

#include <dolphin.h>
#include <charPipeline/texPalette.h>

typedef struct LoadedSprite LoadedSprite;
typedef struct Sprite Sprite;

void UnpackTexPalette_image(TEXPalettePtr pal);
void MenuTexLoadCallback(s32 result, DVDFileInfo* fileInfo);
LoadedSprite* FindSprite(DVDFileInfo* fileInfo);
void LoadTPLWhileDrawingMenu(Sprite* sprite, char* path);
void LoadTPLWhileUpdatingMenu(Sprite* sprite, char* path);
void LoadMenuSprite(Sprite** sprite, char* path, s32 hudIndex);
void LoadMenuTPL(Sprite** sprite, char* path);
void LoadMenuTPL2(Sprite** sprite, char* path);
void InitSpriteFromTexPalette(Sprite** sprite, TEXPalettePtr pal, char* name);
void FreeSprite(Sprite** sprite, s32 hudIndex);
s32 DrawSpriteUntintedCenteredX(Sprite* sprite, f32 x, f32 y);
s32 DrawSpriteTintedCenteredX(Sprite* sprite, f32 x, f32 y);
s32 DrawSpriteScaledCenteredX(Sprite* sprite, s32 x, s32 y, f32 scaleX, f32 scaleY);
s32 DrawSpriteUntinted(Sprite* sprite, f32 x, f32 y);
s32 DrawSpriteDuotone(Sprite* sprite, f32 x, f32 y);
s32 DrawSpriteOnWater(Sprite* sprite, s32 x, s32 y, f32 strength);
s32 DrawSpriteScaledOnWater(Sprite* sprite, s32 x, s32 y, f32 strength, f32 scale);
s32 DrawSpriteScaledTintedOnWater(Sprite* sprite, s32 x, s32 y, f32 strength, f32 scale);
s32 DrawSpriteTintedOnWater(Sprite* sprite, s32 x, s32 y, f32 strength, f32 scale);
s32 DrawSpriteTinted(Sprite* sprite, int x, int y);
s32 DrawSpriteScaledCenteredTinted(Sprite* sprite, f32 x, f32 y, f32 scaleX, f32 scaleY);
s32 DrawSpriteResizedCentered(Sprite* sprite, f32 x, f32 y, f32 width, f32 height);
s32 DrawSpriteResized(Sprite* sprite, f32 x, f32 y, f32 width, f32 height);
s32 DrawSpriteScaledCentered(Sprite* sprite, f32 x, f32 y, f32 scaleX, f32 scaleY);
void InitHudData(u32** data);
void Setup2DRenderState(void);
s32 DrawSpriteWithBlendMode(Sprite* sprite, s32 x, s32 y, GXBlendMode type, GXBlendFactor srcFactor, GXBlendFactor dstFactor, GXLogicOp op);

extern s32 MenuFadeAlpha;
extern f32 SpriteScale;
extern s32 Menu2DYOffset;

#endif // WR_IMAGE_H
