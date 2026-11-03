#ifndef WR_SPRITE_H
#define WR_SPRITE_H

#include <dolphin.h>
#include <charPipeline/texPalette.h>

// A loaded 2D sprite sheet (a TPL). `descriptor` picks what the Draw functions draw.
typedef struct Sprite {
    char filename[64]; // 0x0
    GXTexObj texObj; // 0x40
    TEXPalettePtr texPalette; // 0x60
    u16 flags; // 0x64: 8 probably mirrors (DrawPauseMenu draws the title twice, the second time with it)
    u16 alpha; // 0x66
    s16 texNumDescriptors; // 0x68
    s16 descriptor; // 0x6A
    u32 color1; // 0x6C
    u32 color2; // 0x70: set, but never used
    f32 offsetX; // 0x74
    f32 offsetY; // 0x78
} Sprite;

#endif // WR_SPRITE_H
