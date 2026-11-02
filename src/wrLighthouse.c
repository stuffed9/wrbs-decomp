#include <dolphin.h>
#include <charPipeline/texPalette.h>
#include <math.h>
#include "placeholder.h"
#include <wr/camera.h>
#include <wr/qvstruct.h>

// The rotating lighthouse beam of the courses with a lighthouse (Strongwater Keep...).

#define M_PI 3.14159265358979323846

typedef struct FileContents {
    void* addr;
    u32 length;
} FileContents;

typedef struct WeatherParams {
    u8 unk0[0x175];
    u8 skyId;   // 0x175
    u8 fogType; // 0x176
} WeatherParams;

extern s16 CourseId;
extern s16 NumHumanPlayers;
extern s16 PlayerWindowToRender;
extern s16 KeepCourseDataLoadedMaybe;
extern WeatherParams* CurWeatherParams;
extern Camera Cameras[];
extern Mtx CurViewMtx;
extern GXColor lbl_80690BA0;
extern f32 lbl_80691BC8;
extern f32 lbl_80691BCC;

void UnpackTexPalette(TEXPalettePtr pal);
s32 QvInitDynamicNODVDLOAD(QvStruct* qv);
void DrawQvObject(QvStruct* qv, s32 idx);

// Where the lighthouse of each course stands. Only courses 2, 3 and 7 have one.
static Vec LighthousePositions[11] = {
    { 0.0f, 0.0f, 0.0f },
    { 0.0f, 0.0f, 0.0f },
    { 1470.62f, 867.086f, 6980.919f },
    { -7386.0f, 1078.0f, 5897.0f },
    { 0.0f, 0.0f, 0.0f },
    { 0.0f, 0.0f, 0.0f },
    { 0.0f, 0.0f, 0.0f },
    { 2489.596f, 365.243f, -5537.734f },
    { 0.0f, 0.0f, 0.0f },
    { 0.0f, 0.0f, 0.0f },
    { 0.0f, 0.0f, 0.0f },
};

// (course, sky) pairs where the lighthouse is lit: the night skies.
// InitLighthouseEnabled only checks the first 12 pairs, so the last one (course 7) never matches.
static u32 LighthouseCourseSkyPairs[] = {
    2, 0, 2, 1, 2, 2, 2, 3, 2, 4, 2, 5, 2, 6, 2, 7, 2, 8, 2, 9, 3, 3, 3, 10, 7, 3,
};

// TODO: unused here; a 640x480 screen quad (-320..320, -240..240, z -10), probably for a stripped function
static s16 ScreenQuad[4][3] ATTRIBUTE_ALIGN(32) = {
    { -320, 240, -10 },
    { -320, -240, -10 },
    { 320, -240, -10 },
    { 320, 240, -10 },
};

// Globals are laid out in reverse declaration order.
TEXPalettePtr LighthouseGlareTexPalette;
u32 LighthouseEnabled;
f32 LighthouseBeamAngle;

QvStruct LighthouseQvStruct;
GXTexObj LighthouseGlareTexObj[1];
f32 LighthouseBeamToCamDot[5];

void InitLighthouse(FileContents* lightBin) {
    int i;

    LighthouseQvStruct.scenePtr = (Scene*)((u8*)lightBin->addr + ((s32*)lightBin->addr)[1]);
    LighthouseQvStruct.texPalette = (TEXPalettePtr)((u8*)lightBin->addr + ((s32*)lightBin->addr)[2]);
    LighthouseGlareTexPalette = (TEXPalettePtr)((u8*)lightBin->addr + ((s32*)lightBin->addr)[3]);
    LighthouseQvStruct.sceneSizeBytes = (u32)LighthouseQvStruct.texPalette - (u32)LighthouseQvStruct.scenePtr;
    UnpackTexPalette(LighthouseQvStruct.texPalette);
    UnpackTexPalette(LighthouseGlareTexPalette);
    if (LighthouseGlareTexPalette->numDescriptors < 1) {
        OSPanic(__FILE__, 148, "ERROR: LIGHT2.TPL DOESN't CONTAIN ENOUGH TEXTURES!\n");
    }
    for (i = 0; i < 1; i++) {
        TEXGetGXTexObjFromPalette(LighthouseGlareTexPalette, &LighthouseGlareTexObj[i], 0);
    }
    if (QvInitDynamicNODVDLOAD(&LighthouseQvStruct) < 0) {
        OSPanic(__FILE__, 155, "InitLighthouse: error loading lighthouse\n");
    }
}

void InitLighthouseEnabled(void) {
    int i;

    if (KeepCourseDataLoadedMaybe == 1) {
        return;
    }
    LighthouseEnabled = 0;
    for (i = 0; i < 24; i += 2) {
        if (CourseId == LighthouseCourseSkyPairs[i] && CurWeatherParams->skyId == LighthouseCourseSkyPairs[i + 1]) {
            LighthouseEnabled = 1;
            return;
        }
    }
}

extern Vec lbl_801736B0;

// Turns the beam 2 degrees per frame and stores, per player, how much the camera faces the lighthouse.
void UpdateLighthouseBeam(void) {
    Vec camDir;
    Vec beamDir = lbl_801736B0;
    Mtx rot;
    int i;

    PAD_STACK(0xAC); // 172 bytes of unknown locals below rot
    if (LighthouseEnabled != 0) {
        LighthouseBeamAngle += -2.0f;
        MTXRotRad(rot, 'y', (f32)(M_PI / 180.0) * LighthouseBeamAngle);
        MTXMultVec(rot, &beamDir, &beamDir);
        beamDir.y = 0.0f;
        VECNormalize(&beamDir, &beamDir);
        for (i = 0; i < NumHumanPlayers; i++) {
            camDir.x = -Cameras[i].camForward.x;
            camDir.y = 0.0f;
            camDir.z = -Cameras[i].camForward.z;
            VECNormalize(&camDir, &camDir);
            LighthouseBeamToCamDot[i] = VECDotProduct(&beamDir, &camDir);
        }
    }
}

void DrawLighthouseGlare(void);

// TODO: the original has 4 more bytes of stack between camForward and tmp (its matrices sit 4 bytes higher)
void DrawLighthouse(void) {
    GXColor fogColor;
    GXColor fogColor2;
    Mtx rot;
    Mtx trans;
    Mtx tmp;
    Vec camForward;
    Vec toLight;

    if (LighthouseEnabled != 0) {
        camForward.x = Cameras[PlayerWindowToRender].camForward.x;
        camForward.y = Cameras[PlayerWindowToRender].camForward.y;
        camForward.z = Cameras[PlayerWindowToRender].camForward.z;
        toLight.x = LighthousePositions[CourseId].x - Cameras[PlayerWindowToRender].camPos.x;
        toLight.y = LighthousePositions[CourseId].y - Cameras[PlayerWindowToRender].camPos.y;
        toLight.z = LighthousePositions[CourseId].z - Cameras[PlayerWindowToRender].camPos.z;
        fogColor = lbl_80690BA0;
        GXSetFog(GX_FOG_NONE, lbl_80691BCC, lbl_80691BC8, Cameras[PlayerWindowToRender].nearZ,
                 Cameras[PlayerWindowToRender].farZ, fogColor);
        MTXRotRad(rot, 'y', (f32)(M_PI / 180.0) * LighthouseBeamAngle);
        MTXTrans(trans, LighthousePositions[CourseId].x, LighthousePositions[CourseId].y,
                 LighthousePositions[CourseId].z);
        MTXConcat(trans, rot, tmp);
        MTXConcat(CurViewMtx, tmp, rot);
        GXLoadPosMtxImm(rot, 0);
        GXSetZMode(GX_TRUE, GX_LESS, GX_FALSE);
        DrawQvObject(&LighthouseQvStruct, 0);
        GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
        if (VECDotProduct(&camForward, &toLight) > 0.0f
            && LighthouseBeamToCamDot[PlayerWindowToRender] > cosf((f32)(M_PI / 6.0))) {
            MTXRotRad(rot, 'y', (f32)(M_PI / 180.0) * LighthouseBeamAngle);
            MTXTrans(trans, LighthousePositions[CourseId].x,
                     40.0f + LighthousePositions[CourseId].y,
                     LighthousePositions[CourseId].z);
            MTXConcat(trans, rot, tmp);
            MTXConcat(CurViewMtx, tmp, rot);
            GXLoadPosMtxImm(rot, 0);
            DrawLighthouseGlare();
        }
        fogColor2 = lbl_80690BA0;
        GXSetFog(CurWeatherParams->fogType, lbl_80691BCC, lbl_80691BC8, Cameras[PlayerWindowToRender].nearZ,
                 Cameras[PlayerWindowToRender].farZ, fogColor2);
    }
}


// Texture coordinates of the glare quad
u8 LighthouseGlareTexCoords[4][2] = { { 0, 0 }, { 0, 1 }, { 1, 1 }, { 1, 0 } };

// Draws the glare as a quad that grows sharply as the camera lines up with the beam.
void DrawLighthouseGlare(void) {
    f32 size;
    s32 i;

    PAD_STACK(0x78); // 120 bytes of unknown locals
    size = 1.0f;
    for (i = 0; i < 24; i++) {
        size *= LighthouseBeamToCamDot[PlayerWindowToRender];
    }
    size *= 748.0f;
    GXLoadTexObj(&LighthouseGlareTexObj[0], GX_TEXMAP0);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
    GXSetNumChans(0);
    GXSetNumTexGens(1);
    GXSetTexCoordGen(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY);
    GXSetNumTevStages(1);
    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
    GXSetTevOp(GX_TEVSTAGE0, GX_REPLACE);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_F32, 0);
    GXSetVtxDesc(GX_VA_TEX0, GX_INDEX8);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_U8, 0);
    GXSetArray(GX_VA_TEX0, LighthouseGlareTexCoords, 2);
    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
    GXPosition3f32(-size, size, 120.0f);
    GXTexCoord1x8(0);
    GXPosition3f32(-size, -size, 120.0f);
    GXTexCoord1x8(1);
    GXPosition3f32(size, -size, 120.0f);
    GXTexCoord1x8(2);
    GXPosition3f32(size, size, 120.0f);
    GXTexCoord1x8(3);
    GXSetBlendMode(GX_BM_NONE, GX_BL_ONE, GX_BL_ZERO, GX_LO_NOOP);
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
}
