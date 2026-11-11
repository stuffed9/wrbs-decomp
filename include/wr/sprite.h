#ifndef WR_SPRITE_H
#define WR_SPRITE_H

#include <dolphin.h>
#include <charPipeline/texPalette.h>

// A loaded 2D sprite sheet (a TPL). `descriptor` picks what the Draw functions draw.
typedef struct Sprite {
    char filename[64]; // 0x0
    GXTexObj texObj; // 0x40
    TEXPalettePtr texPalette; // 0x60
    u16 flags; // 0x64: 8 mirrors it horizontally, in the Draw functions that check it
    u16 alpha; // 0x66
    u16 texNumDescriptors; // 0x68
    s16 descriptor; // 0x6A
    u32 color1; // 0x6C: RGBA, the tint of the Tinted Draw functions and the dark end of DrawSpriteDuotone
    u32 color2; // 0x70: RGBA, the light end of DrawSpriteDuotone
    f32 offsetX; // 0x74: added to the texture coordinates
    f32 offsetY; // 0x78
} Sprite;

// flags of a SpriteDrawEntry
#define SPRITE_REVERSE 0x8 // play the frames backwards
#define SPRITE_MULTIPLY 0x10 // multiply with the framebuffer
#define SPRITE_HIDDEN 0x80000000

// One textured quad of a menu screen, drawn with the texture texObjs[texIdx + frame].
// A list of them ends with x == -1 or y == -1.
typedef struct SpriteDrawEntry {
    s16 x; // 0x0
    s16 y; // 0x2
    s32 texIdx; // 0x4
    s32 frame; // 0x8
    s32 numFrames; // 0xC
    u32 flags; // 0x10
    GXColor color; // 0x14
    s32 unused[4]; // 0x18
} SpriteDrawEntry;

#endif // WR_SPRITE_H
