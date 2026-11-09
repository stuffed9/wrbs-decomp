#ifndef WR_WRGUIDRAWTEXT_H
#define WR_WRGUIDRAWTEXT_H

// Functions of wrGuiDrawText.c.

#include <dolphin.h>
#include <charPipeline/texPalette.h>

void UnpackTexPalette_wrGuiDrawText(TEXPalettePtr pal);
void SetupFont(TEXPalettePtr pal, s32 id);
void StringToGlyphs_Enc0(char* str, s8* glyphs);
void StringToGlyphs_Enc1(char* str, s8* glyphs);
void StringToGlyphs_Enc7(char* str, s8* glyphs);
void StringToGlyphs_Enc2(char* str, s8* glyphs);
void StringToGlyphs_Enc8(char* str, s8* glyphs);
void StringToGlyphs_Enc5(char* str, s8* glyphs);
void StringToGlyphs_Enc9(char* str, s8* glyphs);

#endif // WR_WRGUIDRAWTEXT_H
