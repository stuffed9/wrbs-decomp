#include <dolphin.h>
#include "placeholder.h"

// Particle objects: scene objects of kind 4, a set of camera-facing quads (e.g. the sun sprites).

typedef struct Ptcl {
    Vec position;
    GXColor cornerColors[4]; // 0x0C: CLR0 array, one per quad corner
    f32 scaleX;              // 0x1C
    f32 scaleY;              // 0x20
    s16 materialIdx;         // 0x24
    s16 flags;               // 0x26: bit 0 = hidden
} Ptcl;

typedef struct PtclObj {
    u32 type; // same as GeomStruct.type; kind 4
    Vec position; // 0x4: 0 in the files
    void* setupDL; // 0x10
    u32 unk14; // 0x14
    u32 unk18; // 0x18
    u32 unk1C; // 0x1C
    Vec scaleMaybe; // 0x20: (1,1,1) in the files
    f32 unknown_0x2c[6]; // 0x2C: not an AABB, meaning unknown
    Ptcl* particles; // 0x44
    s32 numParticles;
} PtclObj;

void SetMaterialTevStages(s32 idx, s32 arg1);
void SetMaterialTextures(s32 idx, s32 arg1);

static u8 sPtclDL[0x100] ATTRIBUTE_ALIGN(32);
static s8 sPtclDLNeedsInit = TRUE;
static s32 sPtclDLDrawSize;

s32 PtclObjInit(PtclObj* obj, void* scene) {
    if (obj == NULL) {
        OSReport("BinObjParticle: error, invalid arguments\n");
        return -1;
    }

    obj->particles = (Ptcl*)((u32)obj->particles + (u32)scene);
    if (sPtclDLNeedsInit) {
        GXBeginDisplayList(sPtclDL, sizeof(sPtclDL));
        GXBegin(GX_QUADS, GX_VTXFMT0, 4);
        GXPosition3f32(-0.5f, 0.5f, 0.0f);
        GXColor1x8(0);
        GXTexCoord2f32(0.0f, 1.0f);
        GXPosition3f32(-0.5f, -0.5f, 0.0f);
        GXColor1x8(1);
        GXTexCoord2f32(0.0f, 0.0f);
        GXPosition3f32(0.5f, -0.5f, 0.0f);
        GXColor1x8(2);
        GXTexCoord2f32(1.0f, 0.0f);
        GXPosition3f32(0.5f, 0.5f, 0.0f);
        GXColor1x8(3);
        GXTexCoord2f32(1.0f, 1.0f);
        GXEnd();
        if ((sPtclDLDrawSize = GXEndDisplayList()) > 256) {
            OSPanic(__FILE__, 62, "PtclObjInit: sPtclDLDrawSize > 256\n");
        }
        sPtclDLNeedsInit = FALSE;
    }
    return 0;
}

void DrawPtclObj(PtclObj* obj, Mtx viewMtx) {
    u8 _[4]; // like PAD_STACK, but it has to be declared first (highest stack address)
    Mtx viewT;
    Mtx m;
    Mtx out;
    s32 curMaterial = 0x1000000;
    s32 i;
    Ptcl* p;

    PSMTXTranspose(viewMtx, viewT);
    PSMTXCopy(viewT, m);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_F32, 0);
    GXSetVtxDesc(GX_VA_CLR0, GX_INDEX8);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_CLR0, GX_CLR_RGBA, GX_RGBA8, 0);
    GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
    GXSetCurrentMtx(GX_PNMTX1);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_CLEAR);
    GXSetAlphaCompare(GX_GREATER, 0, GX_AOP_AND, GX_ALWAYS, 0);
    GXSetZCompLoc(GX_FALSE);
    GXSetCullMode(GX_CULL_FRONT);
    SetMaterialTevStages(-2, 0);
    SetMaterialTextures(-2, 0);

    for (i = 0; i < obj->numParticles; i++) {
        p = &obj->particles[i];
        if (!(p->flags & 1)) {
            if (curMaterial != p->materialIdx) {
                SetMaterialTextures(p->materialIdx, 0);
                SetMaterialTevStages(p->materialIdx, 0);
                curMaterial = p->materialIdx;
            }
            m[0][0] = p->scaleX * viewT[0][0];
            m[1][0] = p->scaleX * viewT[1][0];
            m[2][0] = p->scaleX * viewT[2][0];
            m[0][1] = p->scaleY * viewT[0][1];
            m[1][1] = p->scaleY * viewT[1][1];
            m[2][1] = p->scaleY * viewT[2][1];
            m[0][3] = p->position.x;
            m[1][3] = p->position.y;
            m[2][3] = p->position.z;
            PSMTXConcat(viewMtx, m, out);
            GXLoadPosMtxImm(out, GX_PNMTX1);
            GXSetArray(GX_VA_CLR0, p->cornerColors, sizeof(GXColor));
            GXCallDisplayList(sPtclDL, sPtclDLDrawSize);
        }
    }
    GXSetCurrentMtx(GX_PNMTX0);
}
