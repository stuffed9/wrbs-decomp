#ifndef WR_GUITEXT_H
#define WR_GUITEXT_H

#include <dolphin.h>
#include <charPipeline/texPalette.h>

// Bitmap font text, from wrGuiDrawText.c.
// rgba is 0xRRGGBBAA; the alpha is scaled by MenuFadeAlpha, and y is moved by Menu2DYOffset.

void SetupFonts(TEXPalettePtr pal);
void SetFont(s32 font);
void DrawText(s16 x, s16 y, u32 rgba, char* str);
void DrawTextScaled(f32 scale, s16 x, s16 y, u32 rgba, char* str);
void DrawTextScaledCentered(f32 scale, s16 x, s16 y, u32 rgba, char* str);
void DrawTextScaledRightAligned(f32 scale, s16 x, s16 y, u32 rgba, char* str);
void DrawTextRightAligned(s16 x, s16 y, u32 rgba, char* str);
void DrawTextCenteredX(s16 x, s16 y, u32 rgba, char* str);

// Glyph strings: one glyph index per byte, ended by -1
void StringToGlyphs(char* str, s8* glyphs);
void ConvertStringToGlyphs(char* str, s8* glyphs, s32 encoding);
int GetGlyphStringWidth(s8* glyphs);

#endif // WR_GUITEXT_H
