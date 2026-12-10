#ifndef WR_WRGUIDRAWTEXT_H
#define WR_WRGUIDRAWTEXT_H

// Functions of wrGuiDrawText.c.

#include <dolphin.h>
#include <charPipeline/texPalette.h>

void UnpackTexPalette_wrGuiDrawText(TEXPalettePtr pal);
void SetupFont(TEXPalettePtr pal, s32 id);
void StringToGlyphs_Enc0(volatile char* str, s8* glyphs);
void StringToGlyphs_Enc1(volatile char* str, s8* glyphs);
void StringToGlyphs_Enc7(volatile char* str, s8* glyphs);
void StringToGlyphs_Enc2(volatile char* str, s8* glyphs);
void StringToGlyphs_Enc8(volatile char* str, s8* glyphs);
void StringToGlyphs_Enc5(volatile char* str, s8* glyphs);
void StringToGlyphs_Enc9(volatile char* str, s8* glyphs);

extern s32 TextUseCustomTevMaybe;

#endif // WR_WRGUIDRAWTEXT_H
