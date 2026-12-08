#include <dolphin.h>
#include <charPipeline/texPalette.h>
#include <string.h>
#include <wr/sprite.h>
#include <wr/image.h>
#include <wr/waveBG.h>
#include <wr/wrMain.h>
#include <wr/wrMainMenu.h>
#include <wr/wrMusic.h>
#include <wr/wrReset.h>
#include <wr/wrStatus.h>

// 2D sprites: loading TPLs (from the disc, or from the HudData file) and drawing their textures as screen quads.

// A TPL being read asynchronously into a sprite
typedef struct LoadedSprite {
    Sprite* sprite; // 0x0
    DVDFileInfo fileInfo; // 0x4
    s32 loading; // 0x40
} LoadedSprite;

extern GXRenderModeObj* pRenderMode;
extern Mtx44 ScreenOrthoProjMtx; // orthographic projection for the HUD
extern Mtx IdentityMtx;

s32 MenuFadeAlpha = 255;
f32 SpriteScale = 1.0f;

static LoadedSprite LoadedSprites[32];

// Global .sbss comes out in reverse declaration order
// TODO: the DOL has 0x1C more bytes of .sbss between Menu2DYOffset and HudDataFile that nothing references
s32 MenuTexLoaded;
s32 HudDataHeaderSize;
s32 HudDataNumFiles;
u32* HudDataFile; // [0] is the number of files, then the size of each file
s32 Menu2DYOffset;

// Copy of the static one in the SDK's texPalette.c, with a report of the bad version
void UnpackTexPalette_image(TEXPalettePtr pal) {
    u16 i;

    if (pal->versionNumber != 0x20AF30) {
        OSReport("%d %d %d\n", pal->versionNumber,
                 ((pal->versionNumber >> 24) & 0xFF) | ((pal->versionNumber >> 8) & 0xFF00) |
                     ((pal->versionNumber << 8) & 0xFF0000) | (pal->versionNumber << 24),
                 ((pal->versionNumber >> 8) & 0xFF) | ((pal->versionNumber & 0xFF) << 8));
        OSPanic(__FILE__, 121, "invalid version number for texture palette");
    }

    pal->descriptorArray = (TEXDescriptorPtr)((Ptr)pal->descriptorArray + (u32)pal);
    for (i = 0; i < pal->numDescriptors; i++) {
        if (pal->descriptorArray[i].textureHeader) {
            pal->descriptorArray[i].textureHeader = (TEXHeaderPtr)((Ptr)pal + (u32)pal->descriptorArray[i].textureHeader);
            if (!pal->descriptorArray[i].textureHeader->unpacked) {
                pal->descriptorArray[i].textureHeader->data = (Ptr)pal + (u32)pal->descriptorArray[i].textureHeader->data;
                pal->descriptorArray[i].textureHeader->unpacked = TRUE;
            }
        }
        if (pal->descriptorArray[i].CLUTHeader) {
            pal->descriptorArray[i].CLUTHeader = (CLUTHeaderPtr)((u8*)pal + (u32)pal->descriptorArray[i].CLUTHeader);
            if (!pal->descriptorArray[i].CLUTHeader->unpacked) {
                pal->descriptorArray[i].CLUTHeader->data = (Ptr)pal + (u32)pal->descriptorArray[i].CLUTHeader->data;
                pal->descriptorArray[i].CLUTHeader->unpacked = TRUE;
            }
        }
    }
}

void MenuTexLoadCallback(s32 result, DVDFileInfo* fileInfo) {
    LoadedSprite* loaded;

    if (result != -1) {
        loaded = FindSprite(fileInfo);
        loaded->loading = FALSE;
        UnpackTexPalette_image(loaded->sprite->texPalette);
        loaded->sprite->texNumDescriptors = loaded->sprite->texPalette->numDescriptors;
        DVDClose(fileInfo);
        MenuTexLoaded = TRUE;
    }
}

LoadedSprite* FindSprite(DVDFileInfo* fileInfo) {
    s32 i;

    for (i = 0; i < 32; i++) {
        if (&LoadedSprites[i].fileInfo == fileInfo) {
            return &LoadedSprites[i];
        }
    }
    return NULL;
}

static inline LoadedSprite* FindFreeLoadedSprite(void) {
    s32 i;

    for (i = 0; i < 32; i++) {
        if (!LoadedSprites[i].loading) {
            return &LoadedSprites[i];
        }
    }
    return NULL;
}

// Keeps the menu drawing while the TPL loads
void LoadTPLWhileDrawingMenu(Sprite* sprite, char* path) {
    LoadedSprite* loaded = FindFreeLoadedSprite();

    loaded->sprite = sprite;
    loaded->loading = TRUE;
    DVDOpen(path, &loaded->fileInfo);
    if ((loaded->sprite->texPalette = OSAllocFromHeap(__OSCurrHeap, OSRoundUp32B(loaded->fileInfo.length))) == NULL) {
        OSPanic(__FILE__, 369, "No memory left");
    }
    MenuTexLoaded = FALSE;
    DVDReadAsyncPrio(&loaded->fileInfo, loaded->sprite->texPalette, OSRoundUp32B(loaded->fileInfo.length), 0,
                     MenuTexLoadCallback, 2);
    while (!MenuTexLoaded) {
        MenuDraw();
        EndFrameAndPresent();
        CheckResetRequest(1);
        HandleDiscError();
        UpdateMusicStream();
        BeginFrameGX();
        MenuUpdate();
    }
}

// Same, in the order of a frame that starts with the update
void LoadTPLWhileUpdatingMenu(Sprite* sprite, char* path) {
    LoadedSprite* loaded = FindFreeLoadedSprite();

    loaded->sprite = sprite;
    loaded->loading = TRUE;
    DVDOpen(path, &loaded->fileInfo);
    if ((loaded->sprite->texPalette = OSAllocFromHeap(__OSCurrHeap, OSRoundUp32B(loaded->fileInfo.length))) == NULL) {
        OSPanic(__FILE__, 424, "No memory left");
    }
    MenuTexLoaded = FALSE;
    DVDReadAsyncPrio(&loaded->fileInfo, loaded->sprite->texPalette, OSRoundUp32B(loaded->fileInfo.length), 0,
                     MenuTexLoadCallback, 2);
    while (!MenuTexLoaded) {
        CheckResetRequest(1);
        HandleDiscError();
        UpdateMusicStream();
        BeginFrameGX();
        MenuUpdate();
        MenuDraw();
        EndFrameAndPresent();
    }
}

// Inlined in four functions with the same OSPanic line
static inline void NewSprite(Sprite** sprite) {
    if (*sprite != NULL) {
        OSFreeToHeap(__OSCurrHeap, *sprite);
    }
    if ((*sprite = OSAllocFromHeap(__OSCurrHeap, sizeof(Sprite))) == NULL) {
        OSPanic(__FILE__, 168, "No memory left");
    }
    (*sprite)->alpha = 255;
    (*sprite)->descriptor = 0;
    (*sprite)->offsetX = 0.0f;
    (*sprite)->offsetY = 0.0f;
    (*sprite)->color1 = 0x000000FF;
    (*sprite)->color2 = 0xFFFFFFFF;
    (*sprite)->flags = 0;
    (*sprite)->texPalette = NULL;
    (*sprite)->texNumDescriptors = 0;
}

// Copy of TEXGetPalette from the SDK's texPalette.c, with a check of the allocation
static inline void TEXGetPalette_image(TEXPalettePtr* pal, char* name) {
    DVDFileInfo fileInfo;

    DVDOpen(name, &fileInfo);
    if ((*pal = OSAllocFromHeap(__OSCurrHeap, OSRoundUp32B(fileInfo.length))) == NULL) {
        OSPanic(__FILE__, 337, "No memory left");
    }
    DVDReadPrio(&fileInfo, *pal, OSRoundUp32B(fileInfo.length), 0, 2);
    DVDClose(&fileInfo);
    UnpackTexPalette_image(*pal);
}

// The files of HudData are 32-byte aligned, after the header
static inline void GetHudDataPalette(TEXPalettePtr* pal, s32 index) {
    int i;
    u32 offset = HudDataHeaderSize;

    for (i = 0; i < index; i++) {
        offset += OSRoundUp32B(HudDataFile[i + 1]);
    }
    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)HudDataFile + offset);
    UnpackTexPalette_image(*pal);
}

// hudIndex >= 0 takes the TPL from the HudData file, otherwise it is read from Menus/path
// TODO: the original loads HudDataFile once before the loop guard into r29 and walks the sizes from a copy of it
// (`addi r11, r29, 0`), which a local `u32* sizes = HudDataFile;` gives, but ours then colours the local first, in
// r0, and the long-lived values (offset, pal, the walker) in r3-r5 where the original has r12, r10, r11 after the
// loop temps; the post-colouring schedule of the unrolled body follows (65 masked/16 left without the local,
// 86/22 with it). The local as a parameter, a `u8*`, or declared or assigned in any order gives the same code.
// mwcc_explain finds no declaration order or single renumbering; its annealing needs several renumberings and
// unlinks around pal. `int i` (against the `s32` bound) fixed the guard (`cmpw r31, r30`, see loops.md).
// Also tried: the loop from i = 1, a u8* walking pointer, offset += (u32)HudDataFile, a local pal, the inline
// returning the palette (all worse), GC/1.0, 1.1, 1.2.5n (same). With the local, mwcc_whatif's greedy schedule
// reversals reach only 68/20, and the colouring has offset, sizes, pal and the walker in the second simplify
// pass (degree 31-42), where the original's registers need them coloured after the loop temps.
// Also tried (ledger): the inline returning the offset with HudDataFile added in the caller (not hoisted, 71/21),
// a Sprite** parameter (pal is then computed after the loop, unlike the original's early `addi r10, r3, 0x60`),
// the sizes local in the caller, a common tail or an inverted if, and loop-body spellings (sizes[1 + i],
// (sizes + 1)[i], offset = offset + ..., s32 offset: identical code). The local assigned before strcpy leaves only
// 2 lines with registers masked (HudDataFile is then loaded before the call, the original loads it after), but the
// loop colouring is the same as ours: offset, pal and the walker still take r3-r5, so the colouring is the problem
// on its own, not where the local lives.
// The colouring needs offset, pal, the walker and sizes removed in the first simplify scan, before the body temps:
// `mwcc_explain.py --replay "degree r45 -15; degree r46 -15; degree r43 -15; degree r40 -5"` on the sizes-local
// version leaves 5 of 38 registers wrong. Each is live beside the unrolled body's 24 temps plus sprite, hudIndex
// and i (30 or more neighbours), so at their IR-object numbers, below every temp, they can't leave in the first
// scan; the annealing's best (5 wrong) numbers them among the body temps instead, as codegen values that no
// spelling found makes. A named `size` local in the loop body (raw or rounded) is propagated away (same code).
// A fresh rewrite from the asm alone (2026-12-08) wrote this same body and helper (with the sizes local, 86/22) and
// found no colouring fix either (in the ledger).
void LoadMenuSprite(Sprite** sprite, char* path, s32 hudIndex) {
    DVDChangeDir("Menus");
    if (*sprite != NULL) {
        FreeSprite(sprite, -1);
    }
    NewSprite(sprite);
    strcpy((*sprite)->filename, path);
    if (hudIndex >= 0) {
        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);
        (*sprite)->texNumDescriptors = (*sprite)->texPalette->numDescriptors;
    } else {
        TEXGetPalette_image(&(*sprite)->texPalette, path);
        (*sprite)->texNumDescriptors = (*sprite)->texPalette->numDescriptors;
    }
    DVDChangeDir("..");
}

void LoadMenuTPL(Sprite** sprite, char* path) {
    DVDChangeDir("Menus");
    if (*sprite != NULL) {
        FreeSprite(sprite, -1);
    }
    NewSprite(sprite);
    strcpy((*sprite)->filename, path);
    LoadTPLWhileDrawingMenu(*sprite, path);
    (*sprite)->texNumDescriptors = (*sprite)->texPalette->numDescriptors;
    DVDChangeDir("..");
}

void LoadMenuTPL2(Sprite** sprite, char* path) {
    DVDChangeDir("Menus");
    if (*sprite != NULL) {
        FreeSprite(sprite, -1);
    }
    NewSprite(sprite);
    strcpy((*sprite)->filename, path);
    LoadTPLWhileUpdatingMenu(*sprite, path);
    (*sprite)->texNumDescriptors = (*sprite)->texPalette->numDescriptors;
    DVDChangeDir("..");
}

void InitSpriteFromTexPalette(Sprite** sprite, TEXPalettePtr pal, char* name) {
    if (*sprite == NULL) {
        NewSprite(sprite);
    }
    strcpy((*sprite)->filename, name);
    (*sprite)->texPalette = pal;
    UnpackTexPalette_image((*sprite)->texPalette);
    (*sprite)->texNumDescriptors = (*sprite)->texPalette->numDescriptors;
}

// hudIndex < 0: the palette was read from the disc, so it is freed too
void FreeSprite(Sprite** sprite, s32 hudIndex) {
    if (*sprite != NULL) {
        if (hudIndex < 0) {
            TEXReleasePalette(&(*sprite)->texPalette);
        }
        OSFreeToHeap(__OSCurrHeap, *sprite);
        *sprite = NULL;
    }
}

// The draws check the sprite for NULL a second time here, so this was a function of its own
static inline BOOL GetSpriteDescriptor(Sprite* sprite, s16* descriptor) {
    if (sprite == NULL) {
        return FALSE;
    }
    if (sprite->texNumDescriptors <= sprite->descriptor) {
        sprite->descriptor = 0;
    }
    *descriptor = sprite->descriptor;
    return TRUE;
}

s32 DrawSpriteUntintedCenteredX(Sprite* sprite, f32 x, f32 y) {
    s16 descriptor;
    TEXHeaderPtr header;
    f32 width;
    f32 height;
    f32 right;
    f32 bottom;
    GXColor color;
    f32 u = 1.0f;
    f32 v = 1.0f;

    y += Menu2DYOffset;
    if (sprite == NULL) {
        return 0;
    }
    if (sprite->alpha == 0) {
        return 1;
    }
    if (sprite->descriptor < 0) {
        return 1;
    }
    if (sprite->texNumDescriptors == 0) {
        return 1;
    }
    GXSetZMode(GX_FALSE, GX_ALWAYS, GX_FALSE);
    if (GetSpriteDescriptor(sprite, &descriptor)) {
        TEXGetGXTexObjFromPalette(sprite->texPalette, &sprite->texObj, descriptor);
    } else {
        return 0;
    }
    sprite->texPalette->descriptorArray[descriptor].textureHeader->wrapS = GX_CLAMP;
    sprite->texPalette->descriptorArray[descriptor].textureHeader->wrapT = GX_CLAMP;
    header = sprite->texPalette->descriptorArray[descriptor].textureHeader;
    width = header->width;
    height = header->height;
    x -= 0.5f * width;
    right = x + width;
    if (right < 0.0f || x >= pRenderMode->fbWidth) {
        return 0;
    }
    bottom = y + height;
    if (bottom < 0.0f || y >= pRenderMode->xfbHeight) {
        return 0;
    }
    if (x >= pRenderMode->fbWidth || right - 1.0f < 0.0f) {
        return 0;
    }
    if (y >= pRenderMode->xfbHeight || bottom - 1.0f < 0.0f) {
        return 0;
    }

    color.r = color.g = color.b = 255;
    if (MenuFadeAlpha < 255) {
        if (sprite->alpha < 255) {
            color.a = MenuFadeAlpha * sprite->alpha / 255;
        } else {
            color.a = MenuFadeAlpha;
        }
    } else {
        color.a = sprite->alpha;
    }
    GXSetNumTexGens(1);
    GXInitTexObjLOD(&sprite->texObj, GX_NEAR, GX_NEAR, 0.0f, 0.0f, 0.0f, GX_FALSE, GX_FALSE, GX_ANISO_1);
    GXLoadTexObj(&sprite->texObj, GX_TEXMAP0);
    GXSetNumChans(1);
    GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_REG, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetChanMatColor(GX_COLOR0A0, color);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
    GXSetNumTevStages(1);
    GXSetTevOp(GX_TEVSTAGE0, GX_MODULATE);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_F32, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
    GXPosition2f32(x, y);
    GXTexCoord2f32(sprite->offsetX, sprite->offsetY);
    GXPosition2f32(right, y);
    GXTexCoord2f32(sprite->offsetX + u, sprite->offsetY);
    GXPosition2f32(right, bottom);
    GXTexCoord2f32(sprite->offsetX + u, sprite->offsetY + v);
    GXPosition2f32(x, bottom);
    GXTexCoord2f32(sprite->offsetX, sprite->offsetY + v);
    GXEnd();
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    return 1;
}

s32 DrawSpriteTintedCenteredX(Sprite* sprite, f32 x, f32 y) {
    s16 descriptor;
    TEXHeaderPtr header;
    f32 width;
    f32 height;
    f32 right;
    f32 bottom;
    GXColor color;
    f32 u = 1.0f;
    f32 v = 1.0f;

    y += Menu2DYOffset;
    if (sprite == NULL) {
        return 0;
    }
    if (sprite->alpha == 0) {
        return 1;
    }
    if (sprite->descriptor < 0) {
        return 1;
    }
    if (sprite->texNumDescriptors == 0) {
        return 1;
    }
    GXSetZMode(GX_FALSE, GX_ALWAYS, GX_FALSE);
    if (GetSpriteDescriptor(sprite, &descriptor)) {
        TEXGetGXTexObjFromPalette(sprite->texPalette, &sprite->texObj, descriptor);
    } else {
        return 0;
    }
    sprite->texPalette->descriptorArray[descriptor].textureHeader->wrapS = GX_CLAMP;
    sprite->texPalette->descriptorArray[descriptor].textureHeader->wrapT = GX_CLAMP;
    header = sprite->texPalette->descriptorArray[descriptor].textureHeader;
    width = header->width;
    height = header->height;
    x -= 0.5f * width;
    right = x + width;
    if (right < 0.0f || x >= pRenderMode->fbWidth) {
        return 0;
    }
    bottom = y + height;
    if (bottom < 0.0f || y >= pRenderMode->xfbHeight) {
        return 0;
    }
    if (x >= pRenderMode->fbWidth || right - 1.0f < 0.0f) {
        return 0;
    }
    if (y >= pRenderMode->xfbHeight || bottom - 1.0f < 0.0f) {
        return 0;
    }

    color.r = (sprite->color1 >> 24) & 0xFF;
    color.g = (sprite->color1 >> 16) & 0xFF;
    color.b = (sprite->color1 >> 8) & 0xFF;
    if (MenuFadeAlpha < 255) {
        if (sprite->alpha < 255) {
            color.a = MenuFadeAlpha * sprite->alpha / 255;
        } else {
            color.a = MenuFadeAlpha;
        }
    } else {
        color.a = sprite->alpha;
    }
    GXSetNumTexGens(1);
    GXInitTexObjLOD(&sprite->texObj, GX_NEAR, GX_NEAR, 0.0f, 0.0f, 0.0f, GX_FALSE, GX_FALSE, GX_ANISO_1);
    GXLoadTexObj(&sprite->texObj, GX_TEXMAP0);
    GXSetNumChans(1);
    GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_REG, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetChanMatColor(GX_COLOR0A0, color);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
    GXSetNumTevStages(1);
    GXSetTevOp(GX_TEVSTAGE0, GX_MODULATE);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_F32, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
    GXPosition2f32(x, y);
    GXTexCoord2f32(sprite->offsetX, sprite->offsetY);
    GXPosition2f32(right, y);
    GXTexCoord2f32(sprite->offsetX + u, sprite->offsetY);
    GXPosition2f32(right, bottom);
    GXTexCoord2f32(sprite->offsetX + u, sprite->offsetY + v);
    GXPosition2f32(x, bottom);
    GXTexCoord2f32(sprite->offsetX, sprite->offsetY + v);
    GXEnd();
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    return 1;
}

// Integer position: x is the horizontal center, and the scale keeps the vertical center
s32 DrawSpriteScaledCenteredX(Sprite* sprite, s32 x, s32 y, f32 scaleX, f32 scaleY) {
    s16 descriptor;
    TEXHeaderPtr header;
    u16 width;
    u16 height;
    s32 right;
    s32 bottom;
    GXColor color;
    f32 u = 1.0f;
    f32 v = 1.0f;

    y += Menu2DYOffset;
    if (sprite == NULL) {
        return 0;
    }
    if (sprite->alpha == 0) {
        return 1;
    }
    if (sprite->descriptor < 0) {
        return 1;
    }
    if (sprite->texNumDescriptors == 0) {
        return 1;
    }
    GXSetZMode(GX_FALSE, GX_ALWAYS, GX_FALSE);
    if (GetSpriteDescriptor(sprite, &descriptor)) {
        TEXGetGXTexObjFromPalette(sprite->texPalette, &sprite->texObj, descriptor);
    } else {
        return 0;
    }
    sprite->texPalette->descriptorArray[descriptor].textureHeader->wrapS = GX_CLAMP;
    sprite->texPalette->descriptorArray[descriptor].textureHeader->wrapT = GX_CLAMP;
    header = sprite->texPalette->descriptorArray[descriptor].textureHeader;
    width = scaleX * header->width;
    height = scaleY * header->height;
    x -= 0.5f * width;
    y += 0.5f * (header->height - height);
    right = x + width;
    if (right < 0 || x >= pRenderMode->fbWidth) {
        return 0;
    }
    bottom = y + height;
    if (bottom < 0 || y >= pRenderMode->xfbHeight) {
        return 0;
    }
    if (x >= pRenderMode->fbWidth || right - 1 < 0) {
        return 0;
    }
    if (y >= pRenderMode->xfbHeight || bottom - 1 < 0) {
        return 0;
    }

    color.r = color.g = color.b = 255;
    if (MenuFadeAlpha < 255) {
        if (sprite->alpha < 255) {
            color.a = MenuFadeAlpha * sprite->alpha / 255;
        } else {
            color.a = MenuFadeAlpha;
        }
    } else {
        color.a = sprite->alpha;
    }
    GXSetNumTexGens(1);
    GXInitTexObjLOD(&sprite->texObj, GX_NEAR, GX_NEAR, 0.0f, 0.0f, 0.0f, GX_FALSE, GX_FALSE, GX_ANISO_1);
    GXLoadTexObj(&sprite->texObj, GX_TEXMAP0);
    GXSetNumChans(1);
    GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_REG, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetChanMatColor(GX_COLOR0A0, color);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
    GXSetNumTevStages(1);
    GXSetTevOp(GX_TEVSTAGE0, GX_MODULATE);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_S16, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
    GXPosition2s16(x, y);
    GXTexCoord2f32(sprite->offsetX, sprite->offsetY);
    GXPosition2s16(right, y);
    GXTexCoord2f32(sprite->offsetX + u, sprite->offsetY);
    GXPosition2s16(right, bottom);
    GXTexCoord2f32(sprite->offsetX + u, sprite->offsetY + v);
    GXPosition2s16(x, bottom);
    GXTexCoord2f32(sprite->offsetX, sprite->offsetY + v);
    GXEnd();
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    return 1;
}

// Scaled by SpriteScale around the center; flags & 8 mirrors it horizontally
s32 DrawSpriteUntinted(Sprite* sprite, f32 x, f32 y) {
    s16 descriptor;
    TEXHeaderPtr header;
    u16 width;
    u16 height;
    s32 scaledWidth;
    s32 scaledHeight;
    f32 right;
    f32 bottom;
    GXColor color;
    f32 u = 1.0f;
    f32 v = 1.0f;

    y += Menu2DYOffset;
    if (sprite == NULL) {
        return 0;
    }
    if (sprite->alpha == 0) {
        return 1;
    }
    if (sprite->descriptor < 0) {
        return 1;
    }
    if (sprite->texNumDescriptors == 0) {
        return 1;
    }
    GXSetZMode(GX_FALSE, GX_ALWAYS, GX_FALSE);
    if (GetSpriteDescriptor(sprite, &descriptor)) {
        TEXGetGXTexObjFromPalette(sprite->texPalette, &sprite->texObj, descriptor);
    } else {
        return 0;
    }
    sprite->texPalette->descriptorArray[descriptor].textureHeader->wrapS = GX_CLAMP;
    sprite->texPalette->descriptorArray[descriptor].textureHeader->wrapT = GX_CLAMP;
    if (SpriteScale == 1.0f) {
        header = sprite->texPalette->descriptorArray[descriptor].textureHeader;
        width = header->width;
        height = header->height;
    } else {
        header = sprite->texPalette->descriptorArray[descriptor].textureHeader;
        scaledWidth = SpriteScale * header->width;
        scaledHeight = SpriteScale * header->height;
        width = scaledWidth;
        height = scaledHeight;
        x -= 0.5f * (scaledWidth - header->width);
        y -= 0.5f * (scaledHeight - header->height);
    }
    right = x + width;
    if (right < 0.0f || x >= pRenderMode->fbWidth) {
        return 0;
    }
    bottom = y + height;
    if (bottom < 0.0f || y >= pRenderMode->xfbHeight) {
        return 0;
    }
    if (x >= pRenderMode->fbWidth || right - 1.0f < 0.0f) {
        return 0;
    }
    if (y >= pRenderMode->xfbHeight || bottom - 1.0f < 0.0f) {
        return 0;
    }

    color.r = color.g = color.b = 255;
    if (MenuFadeAlpha < 255) {
        if (sprite->alpha < 255) {
            color.a = MenuFadeAlpha * sprite->alpha / 255;
        } else {
            color.a = MenuFadeAlpha;
        }
    } else {
        color.a = sprite->alpha;
    }
    GXSetNumTexGens(1);
    GXInitTexObjLOD(&sprite->texObj, GX_NEAR, GX_NEAR, 0.0f, 0.0f, 0.0f, GX_FALSE, GX_FALSE, GX_ANISO_1);
    GXLoadTexObj(&sprite->texObj, GX_TEXMAP0);
    GXSetNumChans(1);
    GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_REG, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetChanMatColor(GX_COLOR0A0, color);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
    GXSetNumTevStages(1);
    GXSetTevOp(GX_TEVSTAGE0, GX_MODULATE);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_F32, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
    if (sprite->flags & 8) {
        GXBegin(GX_QUADS, GX_VTXFMT0, 4);
        GXPosition2f32(x, y);
        GXTexCoord2f32(sprite->offsetX + u, sprite->offsetY);
        GXPosition2f32(right, y);
        GXTexCoord2f32(sprite->offsetX, sprite->offsetY);
        GXPosition2f32(right, bottom);
        GXTexCoord2f32(sprite->offsetX, sprite->offsetY + v);
        GXPosition2f32(x, bottom);
        GXTexCoord2f32(sprite->offsetX + u, sprite->offsetY + v);
        GXEnd();
    } else {
        GXBegin(GX_QUADS, GX_VTXFMT0, 4);
        GXPosition2f32(x, y);
        GXTexCoord2f32(sprite->offsetX, sprite->offsetY);
        GXPosition2f32(right, y);
        GXTexCoord2f32(sprite->offsetX + u, sprite->offsetY);
        GXPosition2f32(right, bottom);
        GXTexCoord2f32(sprite->offsetX + u, sprite->offsetY + v);
        GXPosition2f32(x, bottom);
        GXTexCoord2f32(sprite->offsetX, sprite->offsetY + v);
        GXEnd();
    }
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    return 1;
}

// The texture's intensity blends from color1 (black) to color2 (white)
s32 DrawSpriteDuotone(Sprite* sprite, f32 x, f32 y) {
    s16 descriptor;
    TEXHeaderPtr header;
    u16 width;
    u16 height;
    s32 scaledWidth;
    s32 scaledHeight;
    f32 right;
    f32 bottom;
    GXColor color;
    GXColor color1;
    GXColor color2;
    f32 u = 1.0f;
    f32 v = 1.0f;

    y += Menu2DYOffset;
    if (sprite == NULL) {
        return 0;
    }
    if (sprite->alpha == 0) {
        return 1;
    }
    if (sprite->descriptor < 0) {
        return 1;
    }
    if (sprite->texNumDescriptors == 0) {
        return 1;
    }
    GXSetZMode(GX_FALSE, GX_ALWAYS, GX_FALSE);
    if (GetSpriteDescriptor(sprite, &descriptor)) {
        TEXGetGXTexObjFromPalette(sprite->texPalette, &sprite->texObj, descriptor);
    } else {
        return 0;
    }
    sprite->texPalette->descriptorArray[descriptor].textureHeader->wrapS = GX_CLAMP;
    sprite->texPalette->descriptorArray[descriptor].textureHeader->wrapT = GX_CLAMP;
    if (SpriteScale == 1.0f) {
        header = sprite->texPalette->descriptorArray[descriptor].textureHeader;
        width = header->width;
        height = header->height;
    } else {
        header = sprite->texPalette->descriptorArray[descriptor].textureHeader;
        scaledWidth = SpriteScale * header->width;
        scaledHeight = SpriteScale * header->height;
        width = scaledWidth;
        height = scaledHeight;
        x -= 0.5f * (scaledWidth - header->width);
        y -= 0.5f * (scaledHeight - header->height);
    }
    right = x + width;
    if (right < 0.0f || x >= pRenderMode->fbWidth) {
        return 0;
    }
    bottom = y + height;
    if (bottom < 0.0f || y >= pRenderMode->xfbHeight) {
        return 0;
    }
    if (x >= pRenderMode->fbWidth || right - 1.0f < 0.0f) {
        return 0;
    }
    if (y >= pRenderMode->xfbHeight || bottom - 1.0f < 0.0f) {
        return 0;
    }

    color.r = color.g = color.b = 255;
    if (MenuFadeAlpha < 255) {
        if (sprite->alpha < 255) {
            color.a = MenuFadeAlpha * sprite->alpha / 255;
        } else {
            color.a = MenuFadeAlpha;
        }
    } else {
        color.a = sprite->alpha;
    }
    GXSetNumTexGens(1);
    GXInitTexObjLOD(&sprite->texObj, GX_NEAR, GX_NEAR, 0.0f, 0.0f, 0.0f, GX_FALSE, GX_FALSE, GX_ANISO_1);
    GXLoadTexObj(&sprite->texObj, GX_TEXMAP0);
    GXSetNumChans(1);
    GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_REG, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetChanMatColor(GX_COLOR0A0, color);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
    GXSetNumTevStages(1);
    color1.r = (sprite->color1 >> 24) & 0xFF;
    color1.g = (sprite->color1 >> 16) & 0xFF;
    color1.b = (sprite->color1 >> 8) & 0xFF;
    color1.a = 255;
    color2.r = (sprite->color2 >> 24) & 0xFF;
    color2.g = (sprite->color2 >> 16) & 0xFF;
    color2.b = (sprite->color2 >> 8) & 0xFF;
    color2.a = 255;
    GXSetTevColor(GX_TEVREG0, color1);
    GXSetTevColor(GX_TEVREG1, color2);
    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
    GXSetTevColorIn(GX_TEVSTAGE0, GX_CC_C0, GX_CC_C1, GX_CC_TEXC, GX_CC_ZERO);
    GXSetTevAlphaIn(GX_TEVSTAGE0, GX_CA_ZERO, GX_CA_RASA, GX_CA_TEXA, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_F32, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
    if (sprite->flags & 8) {
        GXBegin(GX_QUADS, GX_VTXFMT0, 4);
        GXPosition2f32(x, y);
        GXTexCoord2f32(sprite->offsetX + u, sprite->offsetY);
        GXPosition2f32(right, y);
        GXTexCoord2f32(sprite->offsetX, sprite->offsetY);
        GXPosition2f32(right, bottom);
        GXTexCoord2f32(sprite->offsetX, sprite->offsetY + v);
        GXPosition2f32(x, bottom);
        GXTexCoord2f32(sprite->offsetX + u, sprite->offsetY + v);
        GXEnd();
    } else {
        GXBegin(GX_QUADS, GX_VTXFMT0, 4);
        GXPosition2f32(x, y);
        GXTexCoord2f32(sprite->offsetX, sprite->offsetY);
        GXPosition2f32(right, y);
        GXTexCoord2f32(sprite->offsetX + u, sprite->offsetY);
        GXPosition2f32(right, bottom);
        GXTexCoord2f32(sprite->offsetX + u, sprite->offsetY + v);
        GXPosition2f32(x, bottom);
        GXTexCoord2f32(sprite->offsetX, sprite->offsetY + v);
        GXEnd();
    }
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
    return 1;
}

// Drawn on the menu's water background, rippling with it
s32 DrawSpriteOnWater(Sprite* sprite, s32 x, s32 y, f32 strength) {
    GXTexObj texObj;
    u8 _[4]; // TODO: unexplained frame space, like PAD_STACK
    s16 descriptor;
    s32 alpha;
    GXColor color;

    if (GetSpriteDescriptor(sprite, &descriptor)) {
        TEXGetGXTexObjFromPalette(sprite->texPalette, &texObj, descriptor);
    } else {
        return 0;
    }
    y += Menu2DYOffset;
    GXInitTexObj(&texObj, GXGetTexObjData(&texObj), GXGetTexObjWidth(&texObj), GXGetTexObjHeight(&texObj),
                 GXGetTexObjFmt(&texObj), GX_CLAMP, GX_CLAMP, GXGetTexObjMipMap(&texObj));
    if (MenuFadeAlpha < 255) {
        if (sprite->alpha < 255) {
            alpha = MenuFadeAlpha * sprite->alpha / 255;
        } else {
            alpha = MenuFadeAlpha;
        }
    } else {
        alpha = sprite->alpha;
    }
    SetupWaveBGPerspective();
    GXSetZMode(GX_FALSE, GX_ALWAYS, GX_FALSE);
    color.r = (sprite->color1 >> 24) & 0xFF;
    color.g = (sprite->color1 >> 16) & 0xFF;
    color.b = (sprite->color1 >> 8) & 0xFF;
    color.a = 0;
    DrawTexQuadOnWater(&texObj, alpha, color, x, y, GXGetTexObjWidth(&texObj), GXGetTexObjHeight(&texObj),
                       0.5f * strength);
    Setup2DRenderState();
    GXSetZMode(GX_TRUE, GX_ALWAYS, GX_TRUE);
    return 1;
}

s32 DrawSpriteScaledOnWater(Sprite* sprite, s32 x, s32 y, f32 strength, f32 scale) {
    GXTexObj texObj;
    u8 _[4]; // TODO: unexplained frame space, like PAD_STACK
    s16 descriptor;
    s32 alpha;
    GXColor color;

    if (GetSpriteDescriptor(sprite, &descriptor)) {
        TEXGetGXTexObjFromPalette(sprite->texPalette, &texObj, descriptor);
    } else {
        return 0;
    }
    scale = scale < 0.1f ? 0.1 : scale;
    y += Menu2DYOffset;
    GXInitTexObj(&texObj, GXGetTexObjData(&texObj), GXGetTexObjWidth(&texObj), GXGetTexObjHeight(&texObj),
                 GXGetTexObjFmt(&texObj), GX_CLAMP, GX_CLAMP, GXGetTexObjMipMap(&texObj));
    if (MenuFadeAlpha < 255) {
        if (sprite->alpha < 255) {
            alpha = MenuFadeAlpha * sprite->alpha / 255;
        } else {
            alpha = MenuFadeAlpha;
        }
    } else {
        alpha = sprite->alpha;
    }
    SetupWaveBGPerspective();
    GXSetZMode(GX_FALSE, GX_ALWAYS, GX_FALSE);
    x -= 0.5f * (scale * GXGetTexObjWidth(&texObj) - GXGetTexObjWidth(&texObj));
    y -= 0.5f * (scale * GXGetTexObjHeight(&texObj) - GXGetTexObjHeight(&texObj));
    color.r = (sprite->color1 >> 24) & 0xFF;
    color.g = (sprite->color1 >> 16) & 0xFF;
    color.b = (sprite->color1 >> 8) & 0xFF;
    color.a = 0;
    DrawTexQuadOnWater(&texObj, alpha, color, x, y, scale * GXGetTexObjWidth(&texObj),
                       scale * GXGetTexObjHeight(&texObj), 0.5f * strength);
    Setup2DRenderState();
    GXSetZMode(GX_TRUE, GX_ALWAYS, GX_TRUE);
    return 1;
}

s32 DrawSpriteScaledTintedOnWater(Sprite* sprite, s32 x, s32 y, f32 strength, f32 scale) {
    GXTexObj texObj;
    u8 _[4]; // TODO: unexplained frame space, like PAD_STACK
    s16 descriptor;
    s32 alpha;
    GXColor color;

    if (GetSpriteDescriptor(sprite, &descriptor)) {
        TEXGetGXTexObjFromPalette(sprite->texPalette, &texObj, descriptor);
    } else {
        return 0;
    }
    y += Menu2DYOffset;
    GXInitTexObj(&texObj, GXGetTexObjData(&texObj), GXGetTexObjWidth(&texObj), GXGetTexObjHeight(&texObj),
                 GXGetTexObjFmt(&texObj), GX_CLAMP, GX_CLAMP, GXGetTexObjMipMap(&texObj));
    if (MenuFadeAlpha < 255) {
        if (sprite->alpha < 255) {
            alpha = MenuFadeAlpha * sprite->alpha / 255;
        } else {
            alpha = MenuFadeAlpha;
        }
    } else {
        alpha = sprite->alpha;
    }
    SetupWaveBGPerspective();
    GXSetZMode(GX_FALSE, GX_ALWAYS, GX_FALSE);
    x -= 0.5f * (scale * GXGetTexObjWidth(&texObj) - GXGetTexObjWidth(&texObj));
    y -= 0.5f * (scale * GXGetTexObjHeight(&texObj) - GXGetTexObjHeight(&texObj));
    color.r = (sprite->color1 >> 24) & 0xFF;
    color.g = (sprite->color1 >> 16) & 0xFF;
    color.b = (sprite->color1 >> 8) & 0xFF;
    color.a = 128;
    DrawTexQuadOnWater(&texObj, alpha, color, x, y, scale * GXGetTexObjWidth(&texObj),
                       scale * GXGetTexObjHeight(&texObj), 0.5f * strength);
    Setup2DRenderState();
    GXSetZMode(GX_TRUE, GX_ALWAYS, GX_TRUE);
    return 1;
}

// TODO: 3 lines differ: the original never stores black's initializer to its slot, ours does at the start
s32 DrawSpriteTintedOnWater(Sprite* sprite, s32 x, s32 y, f32 strength, f32 scale) {
    GXTexObj texObj;
    u8 _[4]; // TODO: unexplained frame space, like PAD_STACK
    s16 descriptor;
    s32 alpha;
    GXColor color;

    if (GetSpriteDescriptor(sprite, &descriptor)) {
        TEXGetGXTexObjFromPalette(sprite->texPalette, &texObj, descriptor);
    } else {
        return 0;
    }
    y += Menu2DYOffset;
    GXInitTexObj(&texObj, GXGetTexObjData(&texObj), GXGetTexObjWidth(&texObj), GXGetTexObjHeight(&texObj),
                 GXGetTexObjFmt(&texObj), GX_CLAMP, GX_CLAMP, GXGetTexObjMipMap(&texObj));
    if (MenuFadeAlpha < 255) {
        if (sprite->alpha < 255) {
            alpha = MenuFadeAlpha * sprite->alpha / 255;
        } else {
            alpha = MenuFadeAlpha;
        }
    } else {
        alpha = sprite->alpha;
    }
    SetupWaveBGPerspective();
    GXSetZMode(GX_FALSE, GX_ALWAYS, GX_FALSE);
    x -= 0.5f * (scale * GXGetTexObjWidth(&texObj) - GXGetTexObjWidth(&texObj));
    y -= 0.5f * (scale * GXGetTexObjHeight(&texObj) - GXGetTexObjHeight(&texObj));
    color.r = (sprite->color1 >> 24) & 0xFF;
    color.g = (sprite->color1 >> 16) & 0xFF;
    color.b = (sprite->color1 >> 8) & 0xFF;
    color.a = 255;
    {
        GXColor black = {0, 0, 0, 0};
        DrawTintedWaterEffectPanel_80016de8(&texObj, x, y, scale * GXGetTexObjWidth(&texObj),
                                            scale * GXGetTexObjHeight(&texObj), alpha, black, color,
                                            0.5f * strength);
    }
    Setup2DRenderState();
    GXSetZMode(GX_TRUE, GX_ALWAYS, GX_TRUE);
    return 1;
}

// Integer position, scaled by SpriteScale around the center, tinted by color1; flags & 8 mirrors it
s32 DrawSpriteTinted(Sprite* sprite, int x, int y) {
    s16 descriptor;
    TEXHeaderPtr header;
    u16 width;
    u16 height;
    s32 scaledWidth;
    s32 scaledHeight;
    s32 right;
    s32 bottom;
    GXColor color;
    f32 u = 1.0f;
    f32 v = 1.0f;

    if (sprite == NULL) {
        return 0;
    }
    if (sprite->alpha == 0) {
        return 1;
    }
    if (sprite->descriptor < 0) {
        return 1;
    }
    if (sprite->texNumDescriptors == 0) {
        return 1;
    }
    y += Menu2DYOffset;
    GXSetZMode(GX_FALSE, GX_ALWAYS, GX_FALSE);
    if (GetSpriteDescriptor(sprite, &descriptor)) {
        TEXGetGXTexObjFromPalette(sprite->texPalette, &sprite->texObj, descriptor);
    } else {
        return 0;
    }
    sprite->texPalette->descriptorArray[descriptor].textureHeader->wrapS = GX_CLAMP;
    sprite->texPalette->descriptorArray[descriptor].textureHeader->wrapT = GX_CLAMP;
    if (SpriteScale == 1.0f) {
        header = sprite->texPalette->descriptorArray[descriptor].textureHeader;
        width = header->width;
        height = header->height;
    } else {
        header = sprite->texPalette->descriptorArray[descriptor].textureHeader;
        scaledWidth = SpriteScale * header->width;
        scaledHeight = SpriteScale * header->height;
        width = scaledWidth;
        height = scaledHeight;
        x -= 0.5f * (scaledWidth - header->width);
        y -= 0.5f * (scaledHeight - header->height);
    }
    right = x + width;
    if (right < 0 || x >= pRenderMode->fbWidth) {
        return 0;
    }
    bottom = y + height;
    if (bottom < 0 || y >= pRenderMode->xfbHeight) {
        return 0;
    }
    if (x >= pRenderMode->fbWidth || right - 1 < 0) {
        return 0;
    }
    if (y >= pRenderMode->xfbHeight || bottom - 1 < 0) {
        return 0;
    }

    color.r = (sprite->color1 >> 24) & 0xFF;
    color.g = (sprite->color1 >> 16) & 0xFF;
    color.b = (sprite->color1 >> 8) & 0xFF;
    if (MenuFadeAlpha < 255) {
        if (sprite->alpha < 255) {
            color.a = MenuFadeAlpha * sprite->alpha / 255;
        } else {
            color.a = MenuFadeAlpha;
        }
    } else {
        color.a = sprite->alpha;
    }
    GXSetNumTexGens(1);
    GXInitTexObjLOD(&sprite->texObj, GX_NEAR, GX_NEAR, 0.0f, 0.0f, 0.0f, GX_FALSE, GX_FALSE, GX_ANISO_1);
    GXLoadTexObj(&sprite->texObj, GX_TEXMAP0);
    GXSetNumChans(1);
    GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_REG, GX_SRC_REG, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetChanMatColor(GX_COLOR0A0, color);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
    GXSetNumTevStages(1);
    GXSetTevOp(GX_TEVSTAGE0, GX_MODULATE);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_S16, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
    if (sprite->flags & 8) {
        GXBegin(GX_QUADS, GX_VTXFMT0, 4);
        GXPosition2s16(right, y);
        GXTexCoord2f32(sprite->offsetX, sprite->offsetY);
        GXPosition2s16(x, y);
        GXTexCoord2f32(sprite->offsetX + u, sprite->offsetY);
        GXPosition2s16(x, bottom);
        GXTexCoord2f32(sprite->offsetX + u, sprite->offsetY + v);
        GXPosition2s16(right, bottom);
        GXTexCoord2f32(sprite->offsetX, sprite->offsetY + v);
        GXEnd();
    } else {
        GXBegin(GX_QUADS, GX_VTXFMT0, 4);
        GXPosition2s16(x, y);
        GXTexCoord2f32(sprite->offsetX, sprite->offsetY);
        GXPosition2s16(right, y);
        GXTexCoord2f32(sprite->offsetX + u, sprite->offsetY);
        GXPosition2s16(right, bottom);
        GXTexCoord2f32(sprite->offsetX + u, sprite->offsetY + v);
        GXPosition2s16(x, bottom);
        GXTexCoord2f32(sprite->offsetX, sprite->offsetY + v);
        GXEnd();
    }
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    return 1;
}

// Scaled around the center, tinted by color1
s32 DrawSpriteScaledCenteredTinted(Sprite* sprite, f32 x, f32 y, f32 scaleX, f32 scaleY) {
    s16 descriptor;
    f32 sx;
    f32 sy;
    f32 scaledWidth;
    f32 scaledHeight;
    f32 width;
    f32 height;
    f32 u;
    f32 v;
    f32 right;
    f32 bottom;
    GXColor color;

    if (sprite == NULL) {
        return 0;
    }
    if (sprite->alpha == 0) {
        return 1;
    }
    if (sprite->descriptor < 0) {
        return 1;
    }
    if (sprite->texNumDescriptors == 0) {
        return 1;
    }
    y += Menu2DYOffset;
    GXSetZMode(GX_FALSE, GX_ALWAYS, GX_FALSE);
    if (GetSpriteDescriptor(sprite, &descriptor)) {
        TEXGetGXTexObjFromPalette(sprite->texPalette, &sprite->texObj, descriptor);
    } else {
        return 0;
    }
    if (scaleX <= 0.0f) {
        sx = 0.1f;
    } else {
        sx = scaleX;
    }
    if (scaleY <= 0.0f) {
        sy = 0.1f;
    } else {
        sy = scaleY;
    }
    scaledWidth = sx * sprite->texPalette->descriptorArray[descriptor].textureHeader->width;
    scaledHeight = sy * sprite->texPalette->descriptorArray[descriptor].textureHeader->height;
    sprite->texPalette->descriptorArray[descriptor].textureHeader->wrapS = GX_CLAMP;
    sprite->texPalette->descriptorArray[descriptor].textureHeader->wrapT = GX_CLAMP;
    if (sx != 1.0f) {
        u = 1.0f;
        width = scaledWidth;
        x -= 0.5f * (scaledWidth - sprite->texPalette->descriptorArray[descriptor].textureHeader->width);
    } else {
        u = 1.0f;
        width = sprite->texPalette->descriptorArray[descriptor].textureHeader->width;
    }
    if (sy != 1.0f) {
        v = 1.0f;
        height = scaledHeight;
        y -= 0.5f * (scaledHeight - sprite->texPalette->descriptorArray[descriptor].textureHeader->height);
    } else {
        v = 1.0f;
        height = sprite->texPalette->descriptorArray[descriptor].textureHeader->height;
    }
    right = x + width;
    if (right < 0.0f || x >= pRenderMode->fbWidth) {
        return 0;
    }
    bottom = y + height;
    if (bottom < 0.0f || y >= pRenderMode->xfbHeight) {
        return 0;
    }
    if (x >= pRenderMode->fbWidth || right - 1.0f < 0.0f) {
        return 0;
    }
    if (y >= pRenderMode->xfbHeight || bottom - 1.0f < 0.0f) {
        return 0;
    }

    color.r = (sprite->color1 >> 24) & 0xFF;
    color.g = (sprite->color1 >> 16) & 0xFF;
    color.b = (sprite->color1 >> 8) & 0xFF;
    if (MenuFadeAlpha < 255) {
        if (sprite->alpha < 255) {
            color.a = MenuFadeAlpha * sprite->alpha / 255;
        } else {
            color.a = MenuFadeAlpha;
        }
    } else {
        color.a = sprite->alpha;
    }
    GXSetNumTexGens(1);
    GXInitTexObjLOD(&sprite->texObj, GX_NEAR, GX_NEAR, 0.0f, 0.0f, 0.0f, GX_FALSE, GX_FALSE, GX_ANISO_1);
    GXLoadTexObj(&sprite->texObj, GX_TEXMAP0);
    GXSetNumChans(1);
    GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_REG, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetChanMatColor(GX_COLOR0A0, color);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
    GXSetNumTevStages(1);
    GXSetTevOp(GX_TEVSTAGE0, GX_MODULATE);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_F32, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
    GXPosition2f32(x, y);
    GXTexCoord2f32(sprite->offsetX, sprite->offsetY);
    GXPosition2f32(right, y);
    GXTexCoord2f32(sprite->offsetX + u, sprite->offsetY);
    GXPosition2f32(right, bottom);
    GXTexCoord2f32(sprite->offsetX + u, sprite->offsetY + v);
    GXPosition2f32(x, bottom);
    GXTexCoord2f32(sprite->offsetX, sprite->offsetY + v);
    GXEnd();
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    return 1;
}

// Stretched to width x height around the center; a size of 0 keeps the texture's
s32 DrawSpriteResizedCentered(Sprite* sprite, f32 x, f32 y, f32 width, f32 height) {
    s16 descriptor;
    f32 w;
    f32 h;
    f32 u;
    f32 v;
    f32 right;
    f32 bottom;
    GXColor color;

    y += Menu2DYOffset;
    if (sprite == NULL) {
        return 0;
    }
    if (sprite->alpha == 0) {
        return 1;
    }
    if (sprite->descriptor < 0) {
        return 1;
    }
    if (sprite->texNumDescriptors == 0) {
        return 1;
    }
    GXSetZMode(GX_FALSE, GX_ALWAYS, GX_FALSE);
    if (GetSpriteDescriptor(sprite, &descriptor)) {
        TEXGetGXTexObjFromPalette(sprite->texPalette, &sprite->texObj, descriptor);
    } else {
        return 0;
    }
    sprite->texPalette->descriptorArray[descriptor].textureHeader->wrapS = GX_CLAMP;
    sprite->texPalette->descriptorArray[descriptor].textureHeader->wrapT = GX_CLAMP;
    if (width) {
        w = width;
        u = 1.0f;
        x -= 0.5f * (width - sprite->texPalette->descriptorArray[descriptor].textureHeader->width);
    } else {
        w = sprite->texPalette->descriptorArray[descriptor].textureHeader->width;
        u = 1.0f;
    }
    if (height) {
        h = height;
        v = 1.0f;
        y -= 0.5f * (height - sprite->texPalette->descriptorArray[descriptor].textureHeader->height);
    } else {
        h = sprite->texPalette->descriptorArray[descriptor].textureHeader->height;
        v = 1.0f;
    }
    right = x + w;
    if (right < 0.0f || x >= pRenderMode->fbWidth) {
        return 0;
    }
    bottom = y + h;
    if (bottom < 0.0f || y >= pRenderMode->xfbHeight) {
        return 0;
    }
    if (x >= pRenderMode->fbWidth || right - 1.0f < 0.0f) {
        return 0;
    }
    if (y >= pRenderMode->xfbHeight || bottom - 1.0f < 0.0f) {
        return 0;
    }

    color.r = color.g = color.b = 255;
    if (MenuFadeAlpha < 255) {
        if (sprite->alpha < 255) {
            color.a = MenuFadeAlpha * sprite->alpha / 255;
        } else {
            color.a = MenuFadeAlpha;
        }
    } else {
        color.a = sprite->alpha;
    }
    GXSetNumTexGens(1);
    GXInitTexObjLOD(&sprite->texObj, GX_NEAR, GX_NEAR, 0.0f, 0.0f, 0.0f, GX_FALSE, GX_FALSE, GX_ANISO_1);
    GXLoadTexObj(&sprite->texObj, GX_TEXMAP0);
    GXSetNumChans(1);
    GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_REG, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetChanMatColor(GX_COLOR0A0, color);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
    GXSetNumTevStages(1);
    GXSetTevOp(GX_TEVSTAGE0, GX_MODULATE);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_F32, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
    GXPosition2f32(x, y);
    GXTexCoord2f32(sprite->offsetX, sprite->offsetY);
    GXPosition2f32(right, y);
    GXTexCoord2f32(sprite->offsetX + u, sprite->offsetY);
    GXPosition2f32(right, bottom);
    GXTexCoord2f32(sprite->offsetX + u, sprite->offsetY + v);
    GXPosition2f32(x, bottom);
    GXTexCoord2f32(sprite->offsetX, sprite->offsetY + v);
    GXEnd();
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    return 1;
}

// Stretched to width x height from the top left; a size of 0 keeps the texture's
s32 DrawSpriteResized(Sprite* sprite, f32 x, f32 y, f32 width, f32 height) {
    s16 descriptor;
    f32 w;
    f32 h;
    f32 u;
    f32 v;
    f32 right;
    f32 bottom;
    GXColor color;

    if (sprite == NULL) {
        return 0;
    }
    if (sprite->alpha == 0) {
        return 1;
    }
    if (sprite->descriptor < 0) {
        return 1;
    }
    if (sprite->texNumDescriptors == 0) {
        return 1;
    }
    y += Menu2DYOffset;
    GXSetZMode(GX_FALSE, GX_ALWAYS, GX_FALSE);
    if (GetSpriteDescriptor(sprite, &descriptor)) {
        TEXGetGXTexObjFromPalette(sprite->texPalette, &sprite->texObj, descriptor);
    } else {
        return 0;
    }
    sprite->texPalette->descriptorArray[descriptor].textureHeader->wrapS = GX_CLAMP;
    sprite->texPalette->descriptorArray[descriptor].textureHeader->wrapT = GX_CLAMP;
    if (width) {
        w = width;
        u = 1.0f;
    } else {
        w = sprite->texPalette->descriptorArray[descriptor].textureHeader->width;
        u = 1.0f;
    }
    if (height) {
        h = height;
        v = 1.0f;
    } else {
        h = sprite->texPalette->descriptorArray[descriptor].textureHeader->height;
        v = 1.0f;
    }
    right = x + w;
    if (right < 0.0f || x >= pRenderMode->fbWidth) {
        return 0;
    }
    bottom = y + h;
    if (bottom < 0.0f || y >= pRenderMode->xfbHeight) {
        return 0;
    }
    if (x >= pRenderMode->fbWidth || right - 1.0f < 0.0f) {
        return 0;
    }
    if (y >= pRenderMode->xfbHeight || bottom - 1.0f < 0.0f) {
        return 0;
    }

    color.r = color.g = color.b = 255;
    if (MenuFadeAlpha < 255) {
        if (sprite->alpha < 255) {
            color.a = MenuFadeAlpha * sprite->alpha / 255;
        } else {
            color.a = MenuFadeAlpha;
        }
    } else {
        color.a = sprite->alpha;
    }
    GXSetNumTexGens(1);
    GXInitTexObjLOD(&sprite->texObj, GX_NEAR, GX_NEAR, 0.0f, 0.0f, 0.0f, GX_FALSE, GX_FALSE, GX_ANISO_1);
    GXLoadTexObj(&sprite->texObj, GX_TEXMAP0);
    GXSetNumChans(1);
    GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_REG, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetChanMatColor(GX_COLOR0A0, color);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
    GXSetNumTevStages(1);
    GXSetTevOp(GX_TEVSTAGE0, GX_MODULATE);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_F32, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
    GXPosition2f32(x, y);
    GXTexCoord2f32(sprite->offsetX, sprite->offsetY);
    GXPosition2f32(right, y);
    GXTexCoord2f32(sprite->offsetX + u, sprite->offsetY);
    GXPosition2f32(right, bottom);
    GXTexCoord2f32(sprite->offsetX + u, sprite->offsetY + v);
    GXPosition2f32(x, bottom);
    GXTexCoord2f32(sprite->offsetX, sprite->offsetY + v);
    GXEnd();
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    return 1;
}

// Scaled around the center
s32 DrawSpriteScaledCentered(Sprite* sprite, f32 x, f32 y, f32 scaleX, f32 scaleY) {
    s16 descriptor;
    f32 sx;
    f32 sy;
    f32 scaledWidth;
    f32 scaledHeight;
    f32 width;
    f32 height;
    f32 u;
    f32 v;
    f32 right;
    f32 bottom;
    GXColor color;

    if (sprite == NULL) {
        return 0;
    }
    if (sprite->alpha == 0) {
        return 1;
    }
    if (sprite->descriptor < 0) {
        return 1;
    }
    if (sprite->texNumDescriptors == 0) {
        return 1;
    }
    y += Menu2DYOffset;
    GXSetZMode(GX_FALSE, GX_ALWAYS, GX_FALSE);
    if (GetSpriteDescriptor(sprite, &descriptor)) {
        TEXGetGXTexObjFromPalette(sprite->texPalette, &sprite->texObj, descriptor);
    } else {
        return 0;
    }
    if (scaleX <= 0.0f) {
        sx = 0.1f;
    } else {
        sx = scaleX;
    }
    if (scaleY <= 0.0f) {
        sy = 0.1f;
    } else {
        sy = scaleY;
    }
    scaledWidth = sx * sprite->texPalette->descriptorArray[descriptor].textureHeader->width;
    scaledHeight = sy * sprite->texPalette->descriptorArray[descriptor].textureHeader->height;
    sprite->texPalette->descriptorArray[descriptor].textureHeader->wrapS = GX_CLAMP;
    sprite->texPalette->descriptorArray[descriptor].textureHeader->wrapT = GX_CLAMP;
    if (sx != 1.0f) {
        u = 1.0f;
        width = scaledWidth;
        x -= 0.5f * (scaledWidth - sprite->texPalette->descriptorArray[descriptor].textureHeader->width);
    } else {
        u = 1.0f;
        width = sprite->texPalette->descriptorArray[descriptor].textureHeader->width;
    }
    if (sy != 1.0f) {
        v = 1.0f;
        height = scaledHeight;
        y -= 0.5f * (scaledHeight - sprite->texPalette->descriptorArray[descriptor].textureHeader->height);
    } else {
        v = 1.0f;
        height = sprite->texPalette->descriptorArray[descriptor].textureHeader->height;
    }
    right = x + width;
    if (right < 0.0f || x >= pRenderMode->fbWidth) {
        return 0;
    }
    bottom = y + height;
    if (bottom < 0.0f || y >= pRenderMode->xfbHeight) {
        return 0;
    }
    if (x >= pRenderMode->fbWidth || right - 1.0f < 0.0f) {
        return 0;
    }
    if (y >= pRenderMode->xfbHeight || bottom - 1.0f < 0.0f) {
        return 0;
    }

    color.r = color.g = color.b = 255;
    if (MenuFadeAlpha < 255) {
        if (sprite->alpha < 255) {
            color.a = MenuFadeAlpha * sprite->alpha / 255;
        } else {
            color.a = MenuFadeAlpha;
        }
    } else {
        color.a = sprite->alpha;
    }
    GXSetNumTexGens(1);
    GXInitTexObjLOD(&sprite->texObj, GX_NEAR, GX_NEAR, 0.0f, 0.0f, 0.0f, GX_FALSE, GX_FALSE, GX_ANISO_1);
    GXLoadTexObj(&sprite->texObj, GX_TEXMAP0);
    GXSetNumChans(1);
    GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_REG, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetChanMatColor(GX_COLOR0A0, color);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
    GXSetNumTevStages(1);
    GXSetTevOp(GX_TEVSTAGE0, GX_MODULATE);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_F32, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
    GXPosition2f32(x, y);
    GXTexCoord2f32(sprite->offsetX, sprite->offsetY);
    GXPosition2f32(right, y);
    GXTexCoord2f32(sprite->offsetX + u, sprite->offsetY);
    GXPosition2f32(right, bottom);
    GXTexCoord2f32(sprite->offsetX + u, sprite->offsetY + v);
    GXPosition2f32(x, bottom);
    GXTexCoord2f32(sprite->offsetX, sprite->offsetY + v);
    GXEnd();
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    return 1;
}

// data points to the HudData file: the number of files, their sizes, then the files
void InitHudData(u32** data) {
    s32 i;

    HudDataFile = *data;
    HudDataNumFiles = HudDataFile[0];
    HudDataHeaderSize = OSRoundUp32B((HudDataNumFiles + 1) * sizeof(u32));
    if (HudDataNumFiles != 7) {
        OSReport("snHudDataFiles %d != IMAGE_NUM_LIST %d\n", HudDataNumFiles, 7);
        OSPanic(__FILE__, 210, "HudData is invalid");
    }
    LoadHudSprites();
    for (i = 0; i < 32; i++) {
        LoadedSprites[i].loading = FALSE;
    }
    MenuFadeAlpha = 255;
    SpriteScale = 1.0f;
    Menu2DYOffset = 0;
}

void Setup2DRenderState(void) {
    GXLoadPosMtxImm(IdentityMtx, GX_PNMTX0);
    GXSetProjection(ScreenOrthoProjMtx, GX_ORTHOGRAPHIC);
    GXSetCullMode(GX_CULL_NONE);
    GXSetTexCoordGen(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY);
    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
}

// DrawSpriteTinted with a given blend mode, and pixels of alpha 0 discarded
s32 DrawSpriteWithBlendMode(Sprite* sprite, s32 x, s32 y, GXBlendMode type, GXBlendFactor srcFactor,
                            GXBlendFactor dstFactor, GXLogicOp op) {
    s16 descriptor;
    TEXHeaderPtr header;
    u16 width;
    u16 height;
    s32 scaledWidth;
    s32 scaledHeight;
    s32 right;
    s32 bottom;
    GXColor color;
    f32 u = 1.0f;
    f32 v = 1.0f;

    y += Menu2DYOffset;
    if (sprite == NULL) {
        return 0;
    }
    if (sprite->alpha == 0) {
        return 1;
    }
    if (sprite->descriptor < 0) {
        return 1;
    }
    if (sprite->texNumDescriptors == 0) {
        return 1;
    }
    GXSetZMode(GX_FALSE, GX_ALWAYS, GX_FALSE);
    if (GetSpriteDescriptor(sprite, &descriptor)) {
        TEXGetGXTexObjFromPalette(sprite->texPalette, &sprite->texObj, descriptor);
    } else {
        return 0;
    }
    sprite->texPalette->descriptorArray[descriptor].textureHeader->wrapS = GX_CLAMP;
    sprite->texPalette->descriptorArray[descriptor].textureHeader->wrapT = GX_CLAMP;
    if (SpriteScale == 1.0f) {
        header = sprite->texPalette->descriptorArray[descriptor].textureHeader;
        width = header->width;
        height = header->height;
    } else {
        header = sprite->texPalette->descriptorArray[descriptor].textureHeader;
        scaledWidth = SpriteScale * header->width;
        scaledHeight = SpriteScale * header->height;
        width = scaledWidth;
        height = scaledHeight;
        x -= 0.5f * (scaledWidth - header->width);
        y -= 0.5f * (scaledHeight - header->height);
    }
    right = x + width;
    if (right < 0 || x >= pRenderMode->fbWidth) {
        return 0;
    }
    bottom = y + height;
    if (bottom < 0 || y >= pRenderMode->xfbHeight) {
        return 0;
    }
    if (x >= pRenderMode->fbWidth || right - 1 < 0) {
        return 0;
    }
    if (y >= pRenderMode->xfbHeight || bottom - 1 < 0) {
        return 0;
    }

    color.r = (sprite->color1 >> 24) & 0xFF;
    color.g = (sprite->color1 >> 16) & 0xFF;
    color.b = (sprite->color1 >> 8) & 0xFF;
    if (MenuFadeAlpha < 255) {
        if (sprite->alpha < 255) {
            color.a = MenuFadeAlpha * sprite->alpha / 255;
        } else {
            color.a = MenuFadeAlpha;
        }
    } else {
        color.a = sprite->alpha;
    }
    GXSetNumTexGens(1);
    GXInitTexObjLOD(&sprite->texObj, GX_NEAR, GX_NEAR, 0.0f, 0.0f, 0.0f, GX_FALSE, GX_FALSE, GX_ANISO_1);
    GXLoadTexObj(&sprite->texObj, GX_TEXMAP0);
    GXSetAlphaCompare(GX_GREATER, 0, GX_AOP_AND, GX_ALWAYS, 0);
    GXSetNumChans(1);
    GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_REG, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetChanMatColor(GX_COLOR0A0, color);
    GXSetBlendMode(type, srcFactor, dstFactor, op);
    GXSetNumTevStages(1);
    GXSetTevOp(GX_TEVSTAGE0, GX_MODULATE);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_S16, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
    if (sprite->flags & 8) {
        GXBegin(GX_QUADS, GX_VTXFMT0, 4);
        GXPosition2s16(x, y);
        GXTexCoord2f32(sprite->offsetX + u, sprite->offsetY);
        GXPosition2s16(right, y);
        GXTexCoord2f32(sprite->offsetX, sprite->offsetY);
        GXPosition2s16(right, bottom);
        GXTexCoord2f32(sprite->offsetX, sprite->offsetY + v);
        GXPosition2s16(x, bottom);
        GXTexCoord2f32(sprite->offsetX + u, sprite->offsetY + v);
        GXEnd();
    } else {
        GXBegin(GX_QUADS, GX_VTXFMT0, 4);
        GXPosition2s16(x, y);
        GXTexCoord2f32(sprite->offsetX, sprite->offsetY);
        GXPosition2s16(right, y);
        GXTexCoord2f32(sprite->offsetX + u, sprite->offsetY);
        GXPosition2s16(right, bottom);
        GXTexCoord2f32(sprite->offsetX + u, sprite->offsetY + v);
        GXPosition2s16(x, bottom);
        GXTexCoord2f32(sprite->offsetX, sprite->offsetY + v);
        GXEnd();
    }
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    GXSetAlphaCompare(GX_ALWAYS, 0, GX_AOP_AND, GX_ALWAYS, 0);
    return 1;
}
