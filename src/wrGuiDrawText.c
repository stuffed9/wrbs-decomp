#include <dolphin.h>
#include <charPipeline/texPalette.h>
#include <wr/guitext.h>
#include "placeholder.h"
#include <wr/wrGuiDrawText.h>

// Bitmap fonts: each font is one or two textures of a TPL, with a table of UVs and advances per glyph.
// A string is first converted to glyph indices (one converter per font encoding), then drawn as quads.

typedef struct Font {
    GXTexObj texObjs[2]; // 0x0: the second one is used when flags & 1
    TEXHeaderPtr texHeader; // 0x40
    f32 (*glyphUVs)[4]; // 0x44: u0, u1, v0, v1
    u16* glyphAdvances; // 0x48
    s32 descriptorId; // 0x4C
    s32 encoding; // 0x50
    u16 glyphCount; // 0x54
    u16 flags; // 0x56
    u16 glyphHeight; // 0x58
} Font;

extern GXRenderModeObj* pRenderMode;
extern s32 MenuFadeAlpha;
extern s32 Menu2DYOffset;

// Punctuation of encodings 8 and 9, after the letters and digits
static char PunctuationGlyphs8[] = "'\"/\\-+ .,<>?;:=()*&^%$#@!~`";

#include "wrGuiDrawTextData.h"

// Punctuation of the other encodings, after the digits
static char PunctuationGlyphs0[4] = "'\"- ";
static char PunctuationGlyphs7[] = "'\"/\\-+ ";
static char PunctuationGlyphs1[] = "'\"-/+ ";
static char PunctuationGlyphs5[] = "'\"/\\-+!";

static Font Fonts[10];

// Global .sbss comes out in reverse declaration order
s32 TextUseCustomTevMaybe; // set by wrResult: skips the TEV setup, so the caller's applies
Font* CurFont;
TEXPalettePtr FontTexPalettePtr;

// Copy of the static one in the SDK's texPalette.c
void UnpackTexPalette_wrGuiDrawText(TEXPalettePtr pal) {
    u16 i;

    if (pal->versionNumber != 0x20AF30) {
        OSPanic(__FILE__, 1286, "invalid version number for texture palette");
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

void SetupFont(TEXPalettePtr pal, s32 id) {
    switch (id) {
    case 1:
        TEXGetGXTexObjFromPalette(pal, &Fonts[1].texObjs[0], id);
        Fonts[1].texHeader = pal->descriptorArray[id].textureHeader;
        Fonts[1].glyphUVs = Font1GlyphUVs;
        Fonts[1].glyphAdvances = Font1GlyphAdvances;
        Fonts[1].descriptorId = id;
        Fonts[1].encoding = 1;
        Fonts[1].glyphCount = 16;
        Fonts[1].glyphHeight = 50;
        Fonts[1].flags = 0;
        break;
    case 2:
        TEXGetGXTexObjFromPalette(pal, &Fonts[2].texObjs[0], id);
        Fonts[2].texHeader = pal->descriptorArray[id].textureHeader;
        Fonts[2].glyphUVs = Font2GlyphUVs;
        Fonts[2].glyphAdvances = Font2GlyphAdvances;
        Fonts[2].descriptorId = id;
        Fonts[2].encoding = 1;
        Fonts[2].glyphCount = 16;
        Fonts[2].glyphHeight = 41;
        Fonts[2].flags = 0;
        break;
    case 3:
        TEXGetGXTexObjFromPalette(pal, &Fonts[3].texObjs[0], id);
        Fonts[3].texHeader = pal->descriptorArray[id].textureHeader;
        Fonts[3].glyphUVs = Font3GlyphUVs;
        Fonts[3].glyphAdvances = Font3GlyphAdvances;
        Fonts[3].descriptorId = id;
        Fonts[3].encoding = 8;
        Fonts[3].glyphCount = 40;
        Fonts[3].glyphHeight = 26;
        Fonts[3].flags = 0;
        break;
    case 0:
        TEXGetGXTexObjFromPalette(pal, &Fonts[0].texObjs[0], id);
        Fonts[0].texHeader = pal->descriptorArray[id].textureHeader;
        Fonts[0].glyphUVs = Font0GlyphUVs;
        Fonts[0].glyphAdvances = Font0GlyphAdvances;
        Fonts[0].descriptorId = id;
        Fonts[0].encoding = 8;
        Fonts[0].glyphCount = 63;
        Fonts[0].glyphHeight = 27;
        Fonts[0].flags = 0;
        break;
    case 4:
        TEXGetGXTexObjFromPalette(pal, &Fonts[4].texObjs[0], id);
        Fonts[4].texHeader = pal->descriptorArray[id].textureHeader;
        Fonts[4].glyphUVs = Font4GlyphUVs;
        Fonts[4].glyphAdvances = Font4GlyphAdvances;
        Fonts[4].descriptorId = id;
        Fonts[4].encoding = 7;
        Fonts[4].glyphCount = 17;
        Fonts[4].glyphHeight = 30;
        Fonts[4].flags = 0;
        break;
    case 5:
        TEXGetGXTexObjFromPalette(pal, &Fonts[5].texObjs[0], id);
        Fonts[5].texHeader = pal->descriptorArray[id].textureHeader;
        Fonts[5].glyphUVs = Font5GlyphUVs;
        Fonts[5].glyphAdvances = Font5GlyphAdvances;
        Fonts[5].descriptorId = id;
        Fonts[5].encoding = 7;
        Fonts[5].glyphCount = 17;
        Fonts[5].glyphHeight = 30;
        Fonts[5].flags = 0;
        break;
    case 6:
        TEXGetGXTexObjFromPalette(pal, &Fonts[6].texObjs[0], id);
        Fonts[6].texHeader = pal->descriptorArray[id].textureHeader;
        Fonts[6].glyphUVs = Font6GlyphUVs;
        Fonts[6].glyphAdvances = Font6GlyphAdvances;
        Fonts[6].descriptorId = id;
        Fonts[6].encoding = 5;
        Fonts[6].glyphCount = 43;
        Fonts[6].glyphHeight = 23;
        Fonts[6].flags = 0;
        break;
    case 7:
        TEXGetGXTexObjFromPalette(pal, &Fonts[7].texObjs[0], id);
        Fonts[7].texHeader = pal->descriptorArray[id].textureHeader;
        Fonts[7].glyphUVs = Font7GlyphUVs;
        Fonts[7].glyphAdvances = Font7GlyphAdvances;
        Fonts[7].descriptorId = id;
        Fonts[7].encoding = 1;
        Fonts[7].glyphCount = 6;
        Fonts[7].glyphHeight = 43;
        Fonts[7].flags = 0;
        break;
    case 8:
        TEXGetGXTexObjFromPalette(pal, &Fonts[8].texObjs[0], id);
        Fonts[8].texHeader = pal->descriptorArray[id].textureHeader;
        Fonts[8].glyphUVs = Font8GlyphUVs;
        Fonts[8].glyphAdvances = Font8GlyphAdvances;
        Fonts[8].descriptorId = id;
        Fonts[8].encoding = 8;
        Fonts[8].glyphCount = 63;
        Fonts[8].glyphHeight = 42;
        Fonts[8].flags = 0;
        break;
    case 9:
        TEXGetGXTexObjFromPalette(pal, &Fonts[9].texObjs[0], id);
        Fonts[9].texHeader = pal->descriptorArray[id].textureHeader;
        Fonts[9].glyphUVs = Font9GlyphUVs;
        Fonts[9].glyphAdvances = Font9GlyphAdvances;
        Fonts[9].descriptorId = id;
        Fonts[9].encoding = 0;
        Fonts[9].glyphCount = 14;
        Fonts[9].glyphHeight = 31;
        Fonts[9].flags = 0;
        break;
    }
}

// Width in pixels of a glyph string in the current font
int GetGlyphStringWidth(s8* glyphs) {
    u16 i = 0;
    u16 width = 0;

    while (glyphs[i] != -1) {
        width += CurFont->glyphAdvances[glyphs[i++]];
    }
    return width;
}

// Digits and punctuation; letters are skipped
// TODO: `volatile` on str is a guess: the StringToGlyphs_Enc functions load *str again for the value
// they store, which volatile gives (a `*(s8*)str` cast does too).
void StringToGlyphs_Enc0(volatile char* str, s8* glyphs) {
    u16 n = 0;
    s8 c;
    int i;

    while ((c = *str) != 0) {
        if (c >= 'A' && c <= 'Z') {
            str++;
        } else if (c >= 'a' && c <= 'z') {
            str++;
        } else if (c >= '0' && c <= '9') {
            glyphs[n++] = *str - '0';
            str++;
        } else {
            for (i = 0; i < 4; i++) {
                if (c == PunctuationGlyphs0[i]) {
                    glyphs[n++] = i + 10;
                    break;
                }
            }
            str++;
        }
    }
    glyphs[n] = -1;
}

// Digits and punctuation; letters are skipped
void StringToGlyphs_Enc1(volatile char* str, s8* glyphs) {
    u16 n = 0;
    s8 c;
    int i;

    while ((c = *str) != 0) {
        if (c >= 'A' && c <= 'Z') {
            str++;
        } else if (c >= 'a' && c <= 'z') {
            str++;
        } else if (c >= '0' && c <= '9') {
            glyphs[n++] = *str - '0';
            str++;
        } else {
            for (i = 0; i < 6; i++) {
                if (c == PunctuationGlyphs1[i]) {
                    glyphs[n++] = i + 10;
                    break;
                }
            }
            str++;
        }
    }
    glyphs[n] = -1;
}

// Digits and punctuation; letters are skipped
void StringToGlyphs_Enc7(volatile char* str, s8* glyphs) {
    u16 n = 0;
    s8 c;
    int i;

    while ((c = *str) != 0) {
        if (c >= 'A' && c <= 'Z') {
            str++;
        } else if (c >= 'a' && c <= 'z') {
            str++;
        } else if (c >= '0' && c <= '9') {
            glyphs[n++] = *str - '0';
            str++;
        } else {
            for (i = 0; i < 7; i++) {
                if (c == PunctuationGlyphs7[i]) {
                    glyphs[n++] = i + 10;
                    break;
                }
            }
            str++;
        }
    }
    glyphs[n] = -1;
}

// Letters only, upper and lower case alike
void StringToGlyphs_Enc2(volatile char* str, s8* glyphs) {
    u16 n = 0;
    s8 c;

    while ((c = *str) != 0) {
        if (c >= 'A' && c <= 'Z') {
            glyphs[n++] = *str - 'A';
            str++;
        } else if (c >= 'a' && c <= 'z') {
            glyphs[n++] = *str - 'a';
            str++;
        } else {
            str++;
        }
    }
    glyphs[n] = -1;
}

// Letters (upper and lower case alike), digits and punctuation
void StringToGlyphs_Enc8(volatile char* str, s8* glyphs) {
    u16 n = 0;
    s8 c;
    int i;

    while ((c = *str) != 0) {
        if (c >= 'A' && c <= 'Z') {
            glyphs[n++] = *str - 'A';
            str++;
        } else if (c >= 'a' && c <= 'z') {
            glyphs[n++] = *str - 'a';
            str++;
        } else if (c >= '0' && c <= '9') {
            glyphs[n++] = *str - '0' + 26;
            str++;
        } else {
            for (i = 0; i < 27; i++) {
                if (c == PunctuationGlyphs8[i]) {
                    glyphs[n++] = i + 36;
                    break;
                }
            }
            str++;
        }
    }
    glyphs[n] = -1;
}

// Letters (upper and lower case alike), digits and punctuation
void StringToGlyphs_Enc5(volatile char* str, s8* glyphs) {
    u16 n = 0;
    s8 c;
    int i;

    while ((c = *str) != 0) {
        if (c >= 'A' && c <= 'Z') {
            glyphs[n++] = *str - 'A';
            str++;
        } else if (c >= 'a' && c <= 'z') {
            glyphs[n++] = *str - 'a';
            str++;
        } else if (c >= '0' && c <= '9') {
            glyphs[n++] = *str - '0' + 26;
            str++;
        } else {
            for (i = 0; i < 7; i++) {
                if (c == PunctuationGlyphs5[i]) {
                    glyphs[n++] = i + 36;
                    break;
                }
            }
            str++;
        }
    }
    glyphs[n] = -1;
}

// Same as encoding 8
void StringToGlyphs_Enc9(volatile char* str, s8* glyphs) {
    u16 n = 0;
    s8 c;
    int i;

    while ((c = *str) != 0) {
        if (c >= 'A' && c <= 'Z') {
            glyphs[n++] = *str - 'A';
            str++;
        } else if (c >= 'a' && c <= 'z') {
            glyphs[n++] = *str - 'a';
            str++;
        } else if (c >= '0' && c <= '9') {
            glyphs[n++] = *str - '0' + 26;
            str++;
        } else {
            for (i = 0; i < 27; i++) {
                if (c == PunctuationGlyphs8[i]) {
                    glyphs[n++] = i + 36;
                    break;
                }
            }
            str++;
        }
    }
    glyphs[n] = -1;
}

void StringToGlyphs(char* str, s8* glyphs) {
    switch (CurFont->encoding) {
    case 0:
        StringToGlyphs_Enc0(str, glyphs);
        break;
    case 1:
        StringToGlyphs_Enc1(str, glyphs);
        break;
    case 7:
        StringToGlyphs_Enc7(str, glyphs);
        break;
    case 2:
        StringToGlyphs_Enc2(str, glyphs);
        break;
    case 5:
        StringToGlyphs_Enc5(str, glyphs);
        break;
    case 8:
        StringToGlyphs_Enc8(str, glyphs);
        break;
    case 9:
        StringToGlyphs_Enc9(str, glyphs);
        break;
    }
}

void SetFont(s32 font) {
    switch (font) {
    case 1:
        CurFont = &Fonts[1];
        break;
    case 2:
        CurFont = &Fonts[2];
        break;
    case 3:
        CurFont = &Fonts[3];
        break;
    case 0:
        CurFont = &Fonts[0];
        break;
    case 4:
        CurFont = &Fonts[4];
        break;
    case 5:
        CurFont = &Fonts[5];
        break;
    case 6:
        CurFont = &Fonts[6];
        break;
    case 7:
        CurFont = &Fonts[7];
        break;
    case 8:
        CurFont = &Fonts[8];
        break;
    case 9:
        CurFont = &Fonts[9];
        break;
    }
}

void DrawText(s16 x, s16 y, u32 rgba, char* str) {
    s8 glyphs[512];
    GXColor color;
    s8* g = glyphs;
    u16 height = CurFont->glyphHeight;
    u16* advances;
    f32* uv;

    y += Menu2DYOffset;
    advances = CurFont->glyphAdvances;
    StringToGlyphs(str, g);

    color.r = rgba >> 24;
    color.g = rgba >> 16;
    color.b = rgba >> 8;
    if (MenuFadeAlpha < 255) {
        if ((rgba & 0xFF) < 255) {
            color.a = MenuFadeAlpha * (rgba & 0xFF) / 255;
        } else {
            color.a = MenuFadeAlpha;
        }
    } else {
        color.a = rgba;
    }

    if (TextUseCustomTevMaybe == 0) {
        if (CurFont->flags & 1) {
            GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
            GXSetTevOrder(GX_TEVSTAGE1, GX_TEXCOORD1, GX_TEXMAP1, GX_COLOR0A0);
            GXSetNumChans(1);
            GXSetNumTexGens(2);
            GXSetNumTevStages(2);
            GXSetTevOp(GX_TEVSTAGE0, GX_REPLACE);
            GXSetTevColorIn(GX_TEVSTAGE1, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_CPREV);
            GXSetTevAlphaIn(GX_TEVSTAGE1, GX_CA_ZERO, GX_CA_RASA, GX_CA_TEXA, GX_CA_ZERO);
            GXSetTevColorOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            GXSetTevAlphaOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            GXSetTexCoordGen(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY);
            GXSetTexCoordGen(GX_TEXCOORD1, GX_TG_MTX2x4, GX_TG_TEX1, GX_IDENTITY);
            GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_REG, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
            GXSetChanMatColor(GX_COLOR0A0, color);
            GXClearVtxDesc();
            GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
            GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
            GXSetVtxDesc(GX_VA_TEX1, GX_DIRECT);
            GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_S16, 0);
            GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
            GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX1, GX_TEX_ST, GX_F32, 0);
            GXLoadTexObj(&CurFont->texObjs[0], GX_TEXMAP0);
            GXLoadTexObj(&CurFont->texObjs[1], GX_TEXMAP1);
            GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
            GXSetZMode(GX_FALSE, GX_LESS, GX_FALSE);
            while (*g != -1) {
                uv = CurFont->glyphUVs[*g];
                if (x < pRenderMode->fbWidth && x + advances[*g] >= 0) {
                    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
                    GXPosition2s16(x, y);
                    GXTexCoord2f32(uv[0], uv[2]);
                    GXTexCoord2f32(uv[0], uv[2]);
                    GXPosition2s16(x + advances[*g], y);
                    GXTexCoord2f32(uv[1], uv[2]);
                    GXTexCoord2f32(uv[1], uv[2]);
                    GXPosition2s16(x + advances[*g], y + height);
                    GXTexCoord2f32(uv[1], uv[3]);
                    GXTexCoord2f32(uv[1], uv[3]);
                    GXPosition2s16(x, y + height);
                    GXTexCoord2f32(uv[0], uv[3]);
                    GXTexCoord2f32(uv[0], uv[3]);
                }
                x += advances[*g++];
            }
            GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
        } else {
            GXSetNumTexGens(1);
            GXSetTexCoordGen(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY);
            GXSetNumTevStages(1);
            GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
            GXSetTevOp(GX_TEVSTAGE0, GX_MODULATE);
            GXSetNumChans(1);
            GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_REG, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
            GXSetChanMatColor(GX_COLOR0A0, color);
            GXClearVtxDesc();
            GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
            GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
            GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_S16, 0);
            GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
            GXLoadTexObj(&CurFont->texObjs[0], GX_TEXMAP0);
            GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
            GXSetZMode(GX_FALSE, GX_LESS, GX_FALSE);
            while (*g != -1) {
                uv = CurFont->glyphUVs[*g];
                if (x < pRenderMode->fbWidth && x + advances[*g] >= 0) {
                    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
                    GXPosition2s16(x, y);
                    GXTexCoord2f32(uv[0], uv[2]);
                    GXPosition2s16(x + advances[*g], y);
                    GXTexCoord2f32(uv[1], uv[2]);
                    GXPosition2s16(x + advances[*g], y + height);
                    GXTexCoord2f32(uv[1], uv[3]);
                    GXPosition2s16(x, y + height);
                    GXTexCoord2f32(uv[0], uv[3]);
                }
                x += advances[*g++];
            }
            GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
        }
    } else {
        GXSetNumChans(1);
        GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_REG, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
        GXSetChanMatColor(GX_COLOR0A0, color);
        GXClearVtxDesc();
        GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
        GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
        GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_S16, 0);
        GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
        GXLoadTexObj(&CurFont->texObjs[0], GX_TEXMAP0);
        GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
        GXSetZMode(GX_FALSE, GX_LESS, GX_FALSE);
        while (*g != -1) {
            uv = CurFont->glyphUVs[*g];
            if (x < pRenderMode->fbWidth && x + advances[*g] >= 0) {
                GXBegin(GX_QUADS, GX_VTXFMT0, 4);
                GXPosition2s16(x, y);
                GXTexCoord2f32(uv[0], uv[2]);
                GXPosition2s16(x + advances[*g], y);
                GXTexCoord2f32(uv[1], uv[2]);
                GXPosition2s16(x + advances[*g], y + height);
                GXTexCoord2f32(uv[1], uv[3]);
                GXPosition2s16(x, y + height);
                GXTexCoord2f32(uv[0], uv[3]);
            }
            x += advances[*g++];
        }
        GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    }
}

void DrawTextScaled(f32 scale, s16 x, s16 y, u32 rgba, char* str) {
    s8 glyphs[512];
    GXColor color = {0xFF, 0xFF, 0xFF, 0xFF};
    s8* g = glyphs;
    int height;
    u16* advances;
    f32* uv;

    y += Menu2DYOffset;
    scale = scale <= 0.0f ? 0.1f : scale;
    height = CurFont->glyphHeight;
    advances = CurFont->glyphAdvances;
    StringToGlyphs(str, glyphs);

    color.r = rgba >> 24;
    color.g = rgba >> 16;
    color.b = rgba >> 8;
    if (MenuFadeAlpha < 255) {
        if ((rgba & 0xFF) < 255) {
            color.a = MenuFadeAlpha * (rgba & 0xFF) / 255;
        } else {
            color.a = MenuFadeAlpha;
        }
    } else {
        color.a = rgba;
    }

    if (TextUseCustomTevMaybe == 0) {
        if (CurFont->flags & 1) {
            GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
            GXSetTevOrder(GX_TEVSTAGE1, GX_TEXCOORD1, GX_TEXMAP1, GX_COLOR0A0);
            GXSetNumChans(1);
            GXSetNumTexGens(2);
            GXSetNumTevStages(2);
            GXSetTevOp(GX_TEVSTAGE0, GX_REPLACE);
            GXSetTevColorIn(GX_TEVSTAGE1, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_CPREV);
            GXSetTevAlphaIn(GX_TEVSTAGE1, GX_CA_ZERO, GX_CA_RASA, GX_CA_TEXA, GX_CA_ZERO);
            GXSetTevColorOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            GXSetTevAlphaOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            GXSetTexCoordGen(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY);
            GXSetTexCoordGen(GX_TEXCOORD1, GX_TG_MTX2x4, GX_TG_TEX1, GX_IDENTITY);
            GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_REG, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
            GXSetChanMatColor(GX_COLOR0A0, color);
            GXClearVtxDesc();
            GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
            GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
            GXSetVtxDesc(GX_VA_TEX1, GX_DIRECT);
            GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_S16, 0);
            GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
            GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX1, GX_TEX_ST, GX_F32, 0);
            GXLoadTexObj(&CurFont->texObjs[0], GX_TEXMAP0);
            GXLoadTexObj(&CurFont->texObjs[1], GX_TEXMAP1);
            GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
            GXSetZMode(GX_FALSE, GX_LESS, GX_FALSE);
            while (*g != -1) {
                uv = CurFont->glyphUVs[*g];
                if (x < pRenderMode->fbWidth && x + advances[*g] >= 0) {
                    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
                    GXPosition2s16(x, y);
                    GXTexCoord2f32(uv[0], uv[2]);
                    GXTexCoord2f32(uv[0], uv[2]);
                    GXPosition2s16(x + scale * advances[*g], y);
                    GXTexCoord2f32(uv[1], uv[2]);
                    GXTexCoord2f32(uv[1], uv[2]);
                    GXPosition2s16(x + scale * advances[*g], y + height * scale);
                    GXTexCoord2f32(uv[1], uv[3]);
                    GXTexCoord2f32(uv[1], uv[3]);
                    GXPosition2s16(x, y + height * scale);
                    GXTexCoord2f32(uv[0], uv[3]);
                    GXTexCoord2f32(uv[0], uv[3]);
                }
                x += scale * advances[*g++];
            }
            GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
        } else {
            GXSetNumTexGens(1);
            GXSetTexCoordGen(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY);
            GXSetNumTevStages(1);
            GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
            GXSetTevOp(GX_TEVSTAGE0, GX_MODULATE);
            GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_REG, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
            GXSetChanMatColor(GX_COLOR0A0, color);
            GXClearVtxDesc();
            GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
            GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
            GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_S16, 0);
            GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
            GXLoadTexObj(&CurFont->texObjs[0], GX_TEXMAP0);
            GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
            GXSetZMode(GX_FALSE, GX_LESS, GX_FALSE);
            while (*g != -1) {
                uv = CurFont->glyphUVs[*g];
                if (x < pRenderMode->fbWidth && x + advances[*g] >= 0) {
                    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
                    GXPosition2s16(x, y);
                    GXTexCoord2f32(uv[0], uv[2]);
                    GXPosition2s16(x + scale * advances[*g], y);
                    GXTexCoord2f32(uv[1], uv[2]);
                    GXPosition2s16(x + scale * advances[*g], y + height * scale);
                    GXTexCoord2f32(uv[1], uv[3]);
                    GXPosition2s16(x, y + height * scale);
                    GXTexCoord2f32(uv[0], uv[3]);
                }
                x += scale * advances[*g++];
            }
            GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
        }
    } else {
        GXSetNumChans(1);
        GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_REG, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
        GXSetChanMatColor(GX_COLOR0A0, color);
        GXClearVtxDesc();
        GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
        GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
        GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_S16, 0);
        GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
        GXLoadTexObj(&CurFont->texObjs[0], GX_TEXMAP0);
        GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
        GXSetZMode(GX_FALSE, GX_LESS, GX_FALSE);
        while (*g != -1) {
            uv = CurFont->glyphUVs[*g];
            if (x < pRenderMode->fbWidth && x + advances[*g] >= 0) {
                GXBegin(GX_QUADS, GX_VTXFMT0, 4);
                GXPosition2s16(x, y);
                GXTexCoord2f32(uv[0], uv[2]);
                GXPosition2s16(x + scale * advances[*g], y);
                GXTexCoord2f32(uv[1], uv[2]);
                GXPosition2s16(x + scale * advances[*g], y + height * scale);
                GXTexCoord2f32(uv[1], uv[3]);
                GXPosition2s16(x, y + height * scale);
                GXTexCoord2f32(uv[0], uv[3]);
            }
            x += scale * advances[*g++];
        }
        GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    }
}

// TODO: same as DrawTextCenteredX: the color bytes get other temps (r6, r5, r4 in the original),
// which changes the scheduling of the centering (26 lines, registers and order only).
// The original has 0x14 bytes between color and glyphs: width, glyphHeight, halfWidth and halfHeight
// fill 16 of them (each gets a slot without a register), and `_` the 4 left, unknown.
// `u8 _[16]` in place of the three named locals gives the same code too.
void DrawTextScaledCentered(f32 scale, s16 x, s16 y, u32 rgba, char* str) {
    s8 glyphs[512];
    s8* g = glyphs;
    f32 height;
    u16* advances;
    int width;
    u16 glyphHeight;
    f32 halfWidth;
    f32 halfHeight;
    u8 _[4];
    f32* uv;
    GXColor color;

    y += Menu2DYOffset;
    scale = scale <= 0.0f ? 0.1f : scale;
    height = CurFont->glyphHeight;
    advances = CurFont->glyphAdvances;
    StringToGlyphs(str, glyphs);
    width = GetGlyphStringWidth(glyphs);
    glyphHeight = CurFont->glyphHeight;
    halfWidth = scale * width * 0.5f;
    halfHeight = glyphHeight * scale * 0.5f;
    x -= halfWidth;
    y -= halfHeight;

    color.r = rgba >> 24;
    color.g = rgba >> 16;
    color.b = rgba >> 8;
    if (MenuFadeAlpha < 255) {
        if ((rgba & 0xFF) < 255) {
            color.a = MenuFadeAlpha * (rgba & 0xFF) / 255;
        } else {
            color.a = MenuFadeAlpha;
        }
    } else {
        color.a = rgba;
    }

    if (TextUseCustomTevMaybe == 0) {
        if (CurFont->flags & 1) {
            GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
            GXSetTevOrder(GX_TEVSTAGE1, GX_TEXCOORD1, GX_TEXMAP1, GX_COLOR0A0);
            GXSetNumChans(1);
            GXSetNumTexGens(2);
            GXSetNumTevStages(2);
            GXSetTevOp(GX_TEVSTAGE0, GX_REPLACE);
            GXSetTevColorIn(GX_TEVSTAGE1, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_CPREV);
            GXSetTevAlphaIn(GX_TEVSTAGE1, GX_CA_ZERO, GX_CA_RASA, GX_CA_TEXA, GX_CA_ZERO);
            GXSetTevColorOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            GXSetTevAlphaOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            GXSetTexCoordGen(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY);
            GXSetTexCoordGen(GX_TEXCOORD1, GX_TG_MTX2x4, GX_TG_TEX1, GX_IDENTITY);
            GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_REG, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
            GXSetChanMatColor(GX_COLOR0A0, color);
            GXClearVtxDesc();
            GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
            GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
            GXSetVtxDesc(GX_VA_TEX1, GX_DIRECT);
            GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_F32, 0);
            GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
            GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX1, GX_TEX_ST, GX_F32, 0);
            GXLoadTexObj(&CurFont->texObjs[0], GX_TEXMAP0);
            GXLoadTexObj(&CurFont->texObjs[1], GX_TEXMAP1);
            GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
            GXSetZMode(GX_FALSE, GX_LESS, GX_FALSE);
            while (*g != -1) {
                uv = CurFont->glyphUVs[*g];
                if (x < pRenderMode->fbWidth && x + advances[*g] >= 0) {
                    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
                    GXPosition2f32(x, y);
                    GXTexCoord2f32(uv[0], uv[2]);
                    GXTexCoord2f32(uv[0], uv[2]);
                    GXPosition2f32(x + scale * advances[*g], y);
                    GXTexCoord2f32(uv[1], uv[2]);
                    GXTexCoord2f32(uv[1], uv[2]);
                    GXPosition2f32(x + scale * advances[*g], y + height * scale);
                    GXTexCoord2f32(uv[1], uv[3]);
                    GXTexCoord2f32(uv[1], uv[3]);
                    GXPosition2f32(x, y + height * scale);
                    GXTexCoord2f32(uv[0], uv[3]);
                    GXTexCoord2f32(uv[0], uv[3]);
                }
                x += scale * advances[*g++];
            }
            GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
        } else {
            GXSetNumTexGens(1);
            GXSetTexCoordGen(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY);
            GXSetNumTevStages(1);
            GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
            GXSetTevOp(GX_TEVSTAGE0, GX_MODULATE);
            GXSetNumChans(1);
            GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_REG, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
            GXSetChanMatColor(GX_COLOR0A0, color);
            GXClearVtxDesc();
            GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
            GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
            GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_F32, 0);
            GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
            GXLoadTexObj(&CurFont->texObjs[0], GX_TEXMAP0);
            GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
            GXSetZMode(GX_FALSE, GX_LESS, GX_FALSE);
            while (*g != -1) {
                uv = CurFont->glyphUVs[*g];
                if (x < pRenderMode->fbWidth && x + advances[*g] >= 0) {
                    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
                    GXPosition2f32(x, y);
                    GXTexCoord2f32(uv[0], uv[2]);
                    GXPosition2f32(x + scale * advances[*g], y);
                    GXTexCoord2f32(uv[1], uv[2]);
                    GXPosition2f32(x + scale * advances[*g], y + height * scale);
                    GXTexCoord2f32(uv[1], uv[3]);
                    GXPosition2f32(x, y + height * scale);
                    GXTexCoord2f32(uv[0], uv[3]);
                }
                x += scale * advances[*g++];
            }
            GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
        }
    } else {
        GXSetNumChans(1);
        GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_REG, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
        GXSetChanMatColor(GX_COLOR0A0, color);
        GXClearVtxDesc();
        GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
        GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
        GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_F32, 0);
        GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
        GXLoadTexObj(&CurFont->texObjs[0], GX_TEXMAP0);
        GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
        GXSetZMode(GX_FALSE, GX_LESS, GX_FALSE);
        while (*g != -1) {
            uv = CurFont->glyphUVs[*g];
            if (x < pRenderMode->fbWidth && x + advances[*g] >= 0) {
                GXBegin(GX_QUADS, GX_VTXFMT0, 4);
                GXPosition2f32(x, y);
                GXTexCoord2f32(uv[0], uv[2]);
                GXPosition2f32(x + scale * advances[*g], y);
                GXTexCoord2f32(uv[1], uv[2]);
                GXPosition2f32(x + scale * advances[*g], y + height * scale);
                GXTexCoord2f32(uv[1], uv[3]);
                GXPosition2f32(x, y + height * scale);
                GXTexCoord2f32(uv[0], uv[3]);
            }
            x += scale * advances[*g++];
        }
        GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    }
}

void DrawTextScaledRightAligned(f32 scale, s16 rightX, s16 y, u32 rgba, char* str) {
    s16 x;
    s8 glyphs[512];
    GXColor color = {0xFF, 0xFF, 0xFF, 0xFF};
    s8* g = glyphs;
    int height;
    u16* advances;
    f32* uv;

    y += Menu2DYOffset;
    scale = scale <= 0.0f ? 0.1f : scale;
    height = CurFont->glyphHeight;
    advances = CurFont->glyphAdvances;
    StringToGlyphs(str, glyphs);
    x = rightX - GetGlyphStringWidth(glyphs);

    color.r = rgba >> 24;
    color.g = rgba >> 16;
    color.b = rgba >> 8;
    if (MenuFadeAlpha < 255) {
        if ((rgba & 0xFF) < 255) {
            color.a = MenuFadeAlpha * (rgba & 0xFF) / 255;
        } else {
            color.a = MenuFadeAlpha;
        }
    } else {
        color.a = rgba;
    }

    if (TextUseCustomTevMaybe == 0) {
        if (CurFont->flags & 1) {
            GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
            GXSetTevOrder(GX_TEVSTAGE1, GX_TEXCOORD1, GX_TEXMAP1, GX_COLOR0A0);
            GXSetNumChans(1);
            GXSetNumTexGens(2);
            GXSetNumTevStages(2);
            GXSetTevOp(GX_TEVSTAGE0, GX_REPLACE);
            GXSetTevColorIn(GX_TEVSTAGE1, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_CPREV);
            GXSetTevAlphaIn(GX_TEVSTAGE1, GX_CA_ZERO, GX_CA_RASA, GX_CA_TEXA, GX_CA_ZERO);
            GXSetTevColorOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            GXSetTevAlphaOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            GXSetTexCoordGen(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY);
            GXSetTexCoordGen(GX_TEXCOORD1, GX_TG_MTX2x4, GX_TG_TEX1, GX_IDENTITY);
            GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_REG, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
            GXSetChanMatColor(GX_COLOR0A0, color);
            GXClearVtxDesc();
            GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
            GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
            GXSetVtxDesc(GX_VA_TEX1, GX_DIRECT);
            GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_S16, 0);
            GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
            GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX1, GX_TEX_ST, GX_F32, 0);
            GXLoadTexObj(&CurFont->texObjs[0], GX_TEXMAP0);
            GXLoadTexObj(&CurFont->texObjs[1], GX_TEXMAP1);
            GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
            GXSetZMode(GX_FALSE, GX_LESS, GX_FALSE);
            while (*g != -1) {
                uv = CurFont->glyphUVs[*g];
                if (x < pRenderMode->fbWidth && x + advances[*g] >= 0) {
                    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
                    GXPosition2s16(x, y);
                    GXTexCoord2f32(uv[0], uv[2]);
                    GXTexCoord2f32(uv[0], uv[2]);
                    GXPosition2s16(x + scale * advances[*g], y);
                    GXTexCoord2f32(uv[1], uv[2]);
                    GXTexCoord2f32(uv[1], uv[2]);
                    GXPosition2s16(x + scale * advances[*g], y + height * scale);
                    GXTexCoord2f32(uv[1], uv[3]);
                    GXTexCoord2f32(uv[1], uv[3]);
                    GXPosition2s16(x, y + height * scale);
                    GXTexCoord2f32(uv[0], uv[3]);
                    GXTexCoord2f32(uv[0], uv[3]);
                }
                x += scale * advances[*g++];
            }
            GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
        } else {
            GXSetNumTexGens(1);
            GXSetTexCoordGen(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY);
            GXSetNumTevStages(1);
            GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
            GXSetTevOp(GX_TEVSTAGE0, GX_MODULATE);
            GXSetNumChans(1);
            GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_REG, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
            GXSetChanMatColor(GX_COLOR0A0, color);
            GXClearVtxDesc();
            GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
            GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
            GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_S16, 0);
            GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
            GXLoadTexObj(&CurFont->texObjs[0], GX_TEXMAP0);
            GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
            GXSetZMode(GX_FALSE, GX_LESS, GX_FALSE);
            while (*g != -1) {
                uv = CurFont->glyphUVs[*g];
                if (x < pRenderMode->fbWidth && x + advances[*g] >= 0) {
                    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
                    GXPosition2s16(x, y);
                    GXTexCoord2f32(uv[0], uv[2]);
                    GXPosition2s16(x + scale * advances[*g], y);
                    GXTexCoord2f32(uv[1], uv[2]);
                    GXPosition2s16(x + scale * advances[*g], y + height * scale);
                    GXTexCoord2f32(uv[1], uv[3]);
                    GXPosition2s16(x, y + height * scale);
                    GXTexCoord2f32(uv[0], uv[3]);
                }
                x += scale * advances[*g++];
            }
            GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
        }
    } else {
        GXSetNumChans(1);
        GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_REG, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
        GXSetChanMatColor(GX_COLOR0A0, color);
        GXClearVtxDesc();
        GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
        GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
        GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_S16, 0);
        GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
        GXLoadTexObj(&CurFont->texObjs[0], GX_TEXMAP0);
        GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
        GXSetZMode(GX_FALSE, GX_LESS, GX_FALSE);
        while (*g != -1) {
            uv = CurFont->glyphUVs[*g];
            if (x < pRenderMode->fbWidth && x + advances[*g] >= 0) {
                GXBegin(GX_QUADS, GX_VTXFMT0, 4);
                GXPosition2s16(x, y);
                GXTexCoord2f32(uv[0], uv[2]);
                GXPosition2s16(x + scale * advances[*g], y);
                GXTexCoord2f32(uv[1], uv[2]);
                GXPosition2s16(x + scale * advances[*g], y + height * scale);
                GXTexCoord2f32(uv[1], uv[3]);
                GXPosition2s16(x, y + height * scale);
                GXTexCoord2f32(uv[0], uv[3]);
            }
            x += scale * advances[*g++];
        }
        GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    }
}

void DrawTextRightAligned(s16 rightX, s16 y, u32 rgba, char* str) {
    s8 glyphs[512];
    GXColor color;
    s8* g = glyphs;
    s16 x;
    u16 height = CurFont->glyphHeight;
    u16* advances;
    f32* uv;

    y += Menu2DYOffset;
    advances = CurFont->glyphAdvances;
    StringToGlyphs(str, g);
    x = rightX - GetGlyphStringWidth(glyphs);

    color.r = rgba >> 24;
    color.g = rgba >> 16;
    color.b = rgba >> 8;
    if (MenuFadeAlpha < 255) {
        if ((rgba & 0xFF) < 255) {
            color.a = MenuFadeAlpha * (rgba & 0xFF) / 255;
        } else {
            color.a = MenuFadeAlpha;
        }
    } else {
        color.a = rgba;
    }

    if (TextUseCustomTevMaybe == 0) {
        if (CurFont->flags & 1) {
            GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
            GXSetTevOrder(GX_TEVSTAGE1, GX_TEXCOORD1, GX_TEXMAP1, GX_COLOR0A0);
            GXSetNumChans(1);
            GXSetNumTexGens(2);
            GXSetNumTevStages(2);
            GXSetTevOp(GX_TEVSTAGE0, GX_REPLACE);
            GXSetTevColorIn(GX_TEVSTAGE1, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_CPREV);
            GXSetTevAlphaIn(GX_TEVSTAGE1, GX_CA_ZERO, GX_CA_RASA, GX_CA_TEXA, GX_CA_ZERO);
            GXSetTevColorOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            GXSetTevAlphaOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            GXSetTexCoordGen(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY);
            GXSetTexCoordGen(GX_TEXCOORD1, GX_TG_MTX2x4, GX_TG_TEX1, GX_IDENTITY);
            GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_REG, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
            GXSetChanMatColor(GX_COLOR0A0, color);
            GXClearVtxDesc();
            GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
            GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
            GXSetVtxDesc(GX_VA_TEX1, GX_DIRECT);
            GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_S16, 0);
            GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
            GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX1, GX_TEX_ST, GX_F32, 0);
            GXLoadTexObj(&CurFont->texObjs[0], GX_TEXMAP0);
            GXLoadTexObj(&CurFont->texObjs[1], GX_TEXMAP1);
            GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
            GXSetZMode(GX_FALSE, GX_LESS, GX_FALSE);
            while (*g != -1) {
                uv = CurFont->glyphUVs[*g];
                if (x < pRenderMode->fbWidth && x + advances[*g] >= 0) {
                    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
                    GXPosition2s16(x, y);
                    GXTexCoord2f32(uv[0], uv[2]);
                    GXTexCoord2f32(uv[0], uv[2]);
                    GXPosition2s16(x + advances[*g], y);
                    GXTexCoord2f32(uv[1], uv[2]);
                    GXTexCoord2f32(uv[1], uv[2]);
                    GXPosition2s16(x + advances[*g], y + height);
                    GXTexCoord2f32(uv[1], uv[3]);
                    GXTexCoord2f32(uv[1], uv[3]);
                    GXPosition2s16(x, y + height);
                    GXTexCoord2f32(uv[0], uv[3]);
                    GXTexCoord2f32(uv[0], uv[3]);
                }
                x += advances[*g++];
            }
            GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
        } else {
            GXSetNumTexGens(1);
            GXSetTexCoordGen(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY);
            GXSetNumTevStages(1);
            GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
            GXSetTevOp(GX_TEVSTAGE0, GX_MODULATE);
            GXSetNumChans(1);
            GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_REG, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
            GXSetChanMatColor(GX_COLOR0A0, color);
            GXClearVtxDesc();
            GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
            GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
            GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_S16, 0);
            GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
            GXLoadTexObj(&CurFont->texObjs[0], GX_TEXMAP0);
            GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
            GXSetZMode(GX_FALSE, GX_LESS, GX_FALSE);
            while (*g != -1) {
                uv = CurFont->glyphUVs[*g];
                if (x < pRenderMode->fbWidth && x + advances[*g] >= 0) {
                    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
                    GXPosition2s16(x, y);
                    GXTexCoord2f32(uv[0], uv[2]);
                    GXPosition2s16(x + advances[*g], y);
                    GXTexCoord2f32(uv[1], uv[2]);
                    GXPosition2s16(x + advances[*g], y + height);
                    GXTexCoord2f32(uv[1], uv[3]);
                    GXPosition2s16(x, y + height);
                    GXTexCoord2f32(uv[0], uv[3]);
                }
                x += advances[*g++];
            }
            GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
        }
    } else {
        GXSetNumChans(1);
        GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_REG, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
        GXSetChanMatColor(GX_COLOR0A0, color);
        GXClearVtxDesc();
        GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
        GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
        GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_S16, 0);
        GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
        GXLoadTexObj(&CurFont->texObjs[0], GX_TEXMAP0);
        GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
        GXSetZMode(GX_FALSE, GX_LESS, GX_FALSE);
        while (*g != -1) {
            uv = CurFont->glyphUVs[*g];
            if (x < pRenderMode->fbWidth && x + advances[*g] >= 0) {
                GXBegin(GX_QUADS, GX_VTXFMT0, 4);
                GXPosition2s16(x, y);
                GXTexCoord2f32(uv[0], uv[2]);
                GXPosition2s16(x + advances[*g], y);
                GXTexCoord2f32(uv[1], uv[2]);
                GXPosition2s16(x + advances[*g], y + height);
                GXTexCoord2f32(uv[1], uv[3]);
                GXPosition2s16(x, y + height);
                GXTexCoord2f32(uv[0], uv[3]);
            }
            x += advances[*g++];
        }
        GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    }
}

// TODO: the color bytes get other temps (r6, r5, r4 in the original), which changes the scheduling.
// In the original all three are computed before the first stb, which comes after the last load of
// a conversion temp. Tried: x computed after the color (with or without an int width local),
// (u8) casts, `/ 2.0f`, `0.5f *` first, a SetTextColor(&color, rgba[, MenuFadeAlpha]) inline,
// and the decl orders of rewrite_search. `GXColor* c = &color; c->r = ...` moves the stbs after
// the conversions like the original, but also moves the MenuFadeAlpha load and reloads CurFont.
void DrawTextCenteredX(s16 centerX, s16 y, u32 rgba, char* str) {
    s8 glyphs[512];
    GXColor color;
    s8* g = glyphs;
    s16 x;
    u16 height = CurFont->glyphHeight;
    u16* advances;
    f32* uv;

    y += Menu2DYOffset;
    advances = CurFont->glyphAdvances;
    StringToGlyphs(str, g);
    x = centerX - GetGlyphStringWidth(glyphs) * 0.5f;

    color.r = rgba >> 24;
    color.g = rgba >> 16;
    color.b = rgba >> 8;
    if (MenuFadeAlpha < 255) {
        if ((rgba & 0xFF) < 255) {
            color.a = MenuFadeAlpha * (rgba & 0xFF) / 255;
        } else {
            color.a = MenuFadeAlpha;
        }
    } else {
        color.a = rgba;
    }

    if (TextUseCustomTevMaybe == 0) {
        if (CurFont->flags & 1) {
            GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
            GXSetTevOrder(GX_TEVSTAGE1, GX_TEXCOORD1, GX_TEXMAP1, GX_COLOR0A0);
            GXSetNumChans(1);
            GXSetNumTexGens(2);
            GXSetNumTevStages(2);
            GXSetTevOp(GX_TEVSTAGE0, GX_REPLACE);
            GXSetTevColorIn(GX_TEVSTAGE1, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_CPREV);
            GXSetTevAlphaIn(GX_TEVSTAGE1, GX_CA_ZERO, GX_CA_RASA, GX_CA_TEXA, GX_CA_ZERO);
            GXSetTevColorOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            GXSetTevAlphaOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
            GXSetTexCoordGen(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY);
            GXSetTexCoordGen(GX_TEXCOORD1, GX_TG_MTX2x4, GX_TG_TEX1, GX_IDENTITY);
            GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_REG, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
            GXSetChanMatColor(GX_COLOR0A0, color);
            GXClearVtxDesc();
            GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
            GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
            GXSetVtxDesc(GX_VA_TEX1, GX_DIRECT);
            GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_S16, 0);
            GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
            GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX1, GX_TEX_ST, GX_F32, 0);
            GXLoadTexObj(&CurFont->texObjs[0], GX_TEXMAP0);
            GXLoadTexObj(&CurFont->texObjs[1], GX_TEXMAP1);
            GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
            GXSetZMode(GX_FALSE, GX_LESS, GX_FALSE);
            while (*g != -1) {
                uv = CurFont->glyphUVs[*g];
                if (x < pRenderMode->fbWidth && x + advances[*g] >= 0) {
                    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
                    GXPosition2s16(x, y);
                    GXTexCoord2f32(uv[0], uv[2]);
                    GXTexCoord2f32(uv[0], uv[2]);
                    GXPosition2s16(x + advances[*g], y);
                    GXTexCoord2f32(uv[1], uv[2]);
                    GXTexCoord2f32(uv[1], uv[2]);
                    GXPosition2s16(x + advances[*g], y + height);
                    GXTexCoord2f32(uv[1], uv[3]);
                    GXTexCoord2f32(uv[1], uv[3]);
                    GXPosition2s16(x, y + height);
                    GXTexCoord2f32(uv[0], uv[3]);
                    GXTexCoord2f32(uv[0], uv[3]);
                }
                x += advances[*g++];
            }
            GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
        } else {
            GXSetNumTexGens(1);
            GXSetTexCoordGen(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY);
            GXSetNumTevStages(1);
            GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
            GXSetTevOp(GX_TEVSTAGE0, GX_MODULATE);
            GXSetNumChans(1);
            GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_REG, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
            GXSetChanMatColor(GX_COLOR0A0, color);
            GXClearVtxDesc();
            GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
            GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
            GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_S16, 0);
            GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
            GXLoadTexObj(&CurFont->texObjs[0], GX_TEXMAP0);
            GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
            GXSetZMode(GX_FALSE, GX_LESS, GX_FALSE);
            while (*g != -1) {
                uv = CurFont->glyphUVs[*g];
                if (x < pRenderMode->fbWidth && x + advances[*g] >= 0) {
                    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
                    GXPosition2s16(x, y);
                    GXTexCoord2f32(uv[0], uv[2]);
                    GXPosition2s16(x + advances[*g], y);
                    GXTexCoord2f32(uv[1], uv[2]);
                    GXPosition2s16(x + advances[*g], y + height);
                    GXTexCoord2f32(uv[1], uv[3]);
                    GXPosition2s16(x, y + height);
                    GXTexCoord2f32(uv[0], uv[3]);
                }
                x += advances[*g++];
            }
            GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
        }
    } else {
        GXSetNumChans(1);
        GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_VTX, GX_SRC_REG, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
        GXSetChanMatColor(GX_COLOR0A0, color);
        GXClearVtxDesc();
        GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
        GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
        GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_S16, 0);
        GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
        GXLoadTexObj(&CurFont->texObjs[0], GX_TEXMAP0);
        GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
        GXSetZMode(GX_FALSE, GX_LESS, GX_FALSE);
        while (*g != -1) {
            uv = CurFont->glyphUVs[*g];
            if (x < pRenderMode->fbWidth && x + advances[*g] >= 0) {
                GXBegin(GX_QUADS, GX_VTXFMT0, 4);
                GXPosition2s16(x, y);
                GXTexCoord2f32(uv[0], uv[2]);
                GXPosition2s16(x + advances[*g], y);
                GXTexCoord2f32(uv[1], uv[2]);
                GXPosition2s16(x + advances[*g], y + height);
                GXTexCoord2f32(uv[1], uv[3]);
                GXPosition2s16(x, y + height);
                GXTexCoord2f32(uv[0], uv[3]);
            }
            x += advances[*g++];
        }
        GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    }
}

void ConvertStringToGlyphs(char* str, s8* glyphs, s32 encoding) {
    switch (encoding) {
    case 0:
        StringToGlyphs_Enc0(str, glyphs);
        break;
    case 1:
        StringToGlyphs_Enc1(str, glyphs);
        break;
    case 7:
        StringToGlyphs_Enc7(str, glyphs);
        break;
    case 2:
        StringToGlyphs_Enc2(str, glyphs);
        break;
    case 5:
        StringToGlyphs_Enc5(str, glyphs);
        break;
    case 8:
        StringToGlyphs_Enc8(str, glyphs);
        break;
    case 9:
        StringToGlyphs_Enc9(str, glyphs);
        break;
    }
}

void SetupFonts(TEXPalettePtr pal) {
    FontTexPalettePtr = pal;
    UnpackTexPalette_wrGuiDrawText(FontTexPalettePtr);
    SetupFont(FontTexPalettePtr, 1);
    SetupFont(FontTexPalettePtr, 2);
    SetupFont(FontTexPalettePtr, 3);
    SetupFont(FontTexPalettePtr, 0);
    SetupFont(FontTexPalettePtr, 4);
    SetupFont(FontTexPalettePtr, 5);
    SetupFont(FontTexPalettePtr, 6);
    SetupFont(FontTexPalettePtr, 7);
    SetupFont(FontTexPalettePtr, 8);
    SetupFont(FontTexPalettePtr, 9);
    SetFont(0);
}
