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
#include <wr/debugprint.h>

// 2D sprites: loading TPLs (from the disc, or from the HudData file) and drawing their textures as screen quads.

// A TPL being read asynchronously into a sprite
typedef struct LoadedSprite {
    Sprite* sprite; // 0x0
    DVDFileInfo fileInfo; // 0x4
    s32 loading; // 0x40
} LoadedSprite;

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
    u32* file = HudDataFile;
    u32 size;
    u32 rounded;
    u32 pad;

    for (i = 0; i < index; i++) {
        size = file[i + 1];
        rounded = OSRoundUp32B(size);
        pad = rounded - size;
        DEBUG_PRINT("file %d: size %d, padding %d\n", i, size, pad);
        offset += rounded;
    }
    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)file + offset);
    UnpackTexPalette_image(*pal);
}

// hudIndex >= 0 takes the TPL from the HudData file, otherwise it is read from Menus/path
// TODO: 4 registers left (17 masked, 0 left; was 51/10): file, the palette pointer, the walker and the first
// copy's rounded size are r11, r29, r27, r10 here and r29, r10, r11, r27 in the original.
// mwcc_explain --replay gives every register when the first copy's `rounded`, `file` and `offset` are numbered,
// in that order, among the IR common subexpressions (after the strength-reduced walker and before the later
// webs of size): IR objects made after strength reduction, not the inline's locals. A `file` CSE temp
// (`(u8*)HudDataFile` in the final address, a fakematch) or `file` and `offset` as inline parameters only move
// some of them (25 to 27). The ledger has the rest.
// `pad` is read only by the print: it blocks the IR's expression propagation of size and rounded before the
// unrolling (each is read twice in the body); dead-store removal then deletes it, so after the unrolling only
// the last copy's load and rounding become temps, as in the original. Without it (86/22), or with the print
// alone (dead prints don't count as reads there), they are propagated in every copy or none.
// TODO: `pad` may be a fakematch, kept by the user's decision (2026-12-11): a local that only a stripped print
// reads, like wrAnimal's `skipped`.
// TODO: mwcc_explain --bands (2026-12-16): the 4 registers need `rounded` (first copy) numbered below `file`, and
// `file` below `offset`, both below the walker. As inline objects they can't be; `file` and `offset` as IR CSE
// temps in that order fit, and a print before the call of `(u8*)HudDataFile + HudDataHeaderSize` gives exactly
// that (the locals propagate into the CSEs), but `rounded` stays an inline object above them (73/22; with it
// renumbered below them the replay gives every register). It would have to be a later web, a CSE or a named
// local of the caller: no plausible spelling found (prints of the rounding, rounded reused or set before the
// loop, size rounded in place; see the ledger).
// TODO: with that print, --replay "move <rounded's first copy> before <the file CSE>" leaves 1 wrong register
// (22 -> 1), so the first copy has to be a later web of `rounded`, numbered after the CSEs: that needs a web of
// `rounded` above the loop with a real use (`split_variable_range` keeps the name in the first web in the code).
// A stripped print that reads `rounded` (after the loop, at the loop top, before it, with `rounded = 0`) makes no
// such web (73/22, the print alone); a real one, `rounded = HudDataHeaderSize; offset = rounded;`, gives every
// instruction but frames 8 bytes larger (29/5), and `rounded` holding the header reads oddly (2026-12-16).
// --bands (2026-12-16 again): no exact order within the bands.
// 2026-12-17: the ledger replayed in pairs on today's source finds nothing below 17 without a fakematch.
// TODO (2026-12-17): --replay "move <offset> before <walker>; move <file> before <offset>; move <rounded> before
// <file>" gives every register: offset, file and the first copy's rounded must all be created after the
// strength-reduced walker, in that order (IR CSEs or later webs); the earliest web in the code keeps the name,
// so the first copy is a later web only if rounded has a def with its own use before the loop.
// The frame allows one unused inline local (inline locals keep a slot, the caller's don't): pad, or file
// propagated into a CSE, not both.
// Ruled out on today's source (ledger, 2026-12-17 wt1): the loop written in the caller (125, it loses pad's slot
// and i's shared zero), an inline returning the offset (not inlined when nested; 42-48 called from the caller),
// file or the header size as inline parameters (22-30), no file local with prints of the globals (45-73), all
// 720 declaration orders of the inline's locals, loop-local declarations, while and do-while, signed types.
// 2026-12-17 sweep (in the ledger): the final address given to an inline as `(u8*)file + offset` (substituted, no
// temp: 27/10), rounded as a ternary (125).
// 2026-12-17 (later-web sweep, in the ledger): rounded computed in two steps in place (`rounded = size + 31;
// rounded &= ~31;`, 78/23), `rounded = size; rounded = OSRoundUp32B(rounded);` (propagated: 17/0), the final
// address through `offset += (u32)file;` (18/2); none with the ledger's entries in pairs goes below 17.
// 2026-12-17 fresh rewrite from the asm: it gives the same shape (both branches set texNumDescriptors, a file
// local in the inline), without pad 86/22; a per-file inline returning the rounded size (64-83) and a header
// struct with a sizes array (17/0 with pad, 86/22 without) don't help either (in the ledger).
// TODO (2026-12-17): print_probe --casts --more-globals (cast reads of globals): nothing.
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

// fabricated: the sprite's alpha, faded with the menu.
static inline void SetSpriteFadeAlpha(GXColor* color, Sprite* sprite) {
    if (MenuFadeAlpha < 255) {
        if (sprite->alpha < 255) {
            color->a = MenuFadeAlpha * sprite->alpha / 255;
        } else {
            color->a = MenuFadeAlpha;
        }
    } else {
        color->a = sprite->alpha;
    }
}

// fabricated: the sprite's texture, tinted by color, blended over the screen.
static inline void SetupSpriteDraw(Sprite* sprite, GXColor* color) {
    GXSetNumTexGens(1);
    GXInitTexObjLOD(&sprite->texObj, GX_NEAR, GX_NEAR, 0.0f, 0.0f, 0.0f, GX_FALSE, GX_FALSE, GX_ANISO_1);
    GXLoadTexObj(&sprite->texObj, GX_TEXMAP0);
    GXSetNumChans(1);
    GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_REG, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetChanMatColor(GX_COLOR0A0, *color);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
    GXSetNumTevStages(1);
    GXSetTevOp(GX_TEVSTAGE0, GX_MODULATE);
}

// fabricated: the vertex format of a sprite quad: 2D positions of posType and f32 texture coordinates.
static inline void SetSpriteVtxFormat(GXCompType posType) {
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, posType, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
}

// fabricated: the sprite's texture, from its offset to offset + (u, v), on the screen rectangle (x, y) to (right, bottom).
static inline void DrawSpriteQuad(Sprite* sprite, f32 x, f32 y, f32 right, f32 bottom, f32 u, f32 v) {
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

// fabricated: DrawSpriteQuad mirrored left to right.
static inline void DrawSpriteQuadMirrored(Sprite* sprite, f32 x, f32 y, f32 right, f32 bottom, f32 u, f32 v) {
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
}

// fabricated: DrawSpriteQuad for integer screen coordinates.
static inline void DrawSpriteQuadS16(Sprite* sprite, s32 x, s32 y, s32 right, s32 bottom, f32 u, f32 v) {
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
    SetSpriteFadeAlpha(&color, sprite);
    SetupSpriteDraw(sprite, &color);
    SetSpriteVtxFormat(GX_F32);
    DrawSpriteQuad(sprite, x, y, right, bottom, u, v);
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
    SetSpriteFadeAlpha(&color, sprite);
    SetupSpriteDraw(sprite, &color);
    SetSpriteVtxFormat(GX_F32);
    DrawSpriteQuad(sprite, x, y, right, bottom, u, v);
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
    SetSpriteFadeAlpha(&color, sprite);
    SetupSpriteDraw(sprite, &color);
    SetSpriteVtxFormat(GX_S16);
    DrawSpriteQuadS16(sprite, x, y, right, bottom, u, v);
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
    SetSpriteFadeAlpha(&color, sprite);
    SetupSpriteDraw(sprite, &color);
    SetSpriteVtxFormat(GX_F32);
    if (sprite->flags & 8) {
        DrawSpriteQuadMirrored(sprite, x, y, right, bottom, u, v);
    } else {
        DrawSpriteQuad(sprite, x, y, right, bottom, u, v);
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
    SetSpriteFadeAlpha(&color, sprite);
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
    SetSpriteVtxFormat(GX_F32);
    if (sprite->flags & 8) {
        DrawSpriteQuadMirrored(sprite, x, y, right, bottom, u, v);
    } else {
        DrawSpriteQuad(sprite, x, y, right, bottom, u, v);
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
    SetSpriteFadeAlpha(&color, sprite);
    GXSetNumTexGens(1);
    GXInitTexObjLOD(&sprite->texObj, GX_NEAR, GX_NEAR, 0.0f, 0.0f, 0.0f, GX_FALSE, GX_FALSE, GX_ANISO_1);
    GXLoadTexObj(&sprite->texObj, GX_TEXMAP0);
    GXSetNumChans(1);
    GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_REG, GX_SRC_REG, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetChanMatColor(GX_COLOR0A0, color);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
    GXSetNumTevStages(1);
    GXSetTevOp(GX_TEVSTAGE0, GX_MODULATE);
    SetSpriteVtxFormat(GX_S16);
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
        DrawSpriteQuadS16(sprite, x, y, right, bottom, u, v);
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
    SetSpriteFadeAlpha(&color, sprite);
    SetupSpriteDraw(sprite, &color);
    SetSpriteVtxFormat(GX_F32);
    DrawSpriteQuad(sprite, x, y, right, bottom, u, v);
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
    SetSpriteFadeAlpha(&color, sprite);
    SetupSpriteDraw(sprite, &color);
    SetSpriteVtxFormat(GX_F32);
    DrawSpriteQuad(sprite, x, y, right, bottom, u, v);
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
    SetSpriteFadeAlpha(&color, sprite);
    SetupSpriteDraw(sprite, &color);
    SetSpriteVtxFormat(GX_F32);
    DrawSpriteQuad(sprite, x, y, right, bottom, u, v);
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
    SetSpriteFadeAlpha(&color, sprite);
    SetupSpriteDraw(sprite, &color);
    SetSpriteVtxFormat(GX_F32);
    DrawSpriteQuad(sprite, x, y, right, bottom, u, v);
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
    SetSpriteFadeAlpha(&color, sprite);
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
    SetSpriteVtxFormat(GX_S16);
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
        DrawSpriteQuadS16(sprite, x, y, right, bottom, u, v);
    }
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    GXSetAlphaCompare(GX_ALWAYS, 0, GX_AOP_AND, GX_ALWAYS, 0);
    return 1;
}
