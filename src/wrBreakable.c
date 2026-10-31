#include <dolphin.h>

// Breakable objects (fences, windows, ice walls...) shatter into fragments that fly off, fall, and
// splash into the water. Each breakable type has a list of fragment start positions.

typedef struct QvStruct QvStruct;

typedef struct Breakable {
    Vec position;
    u8 unkC[0x30 - 0xC];
    Quaternion quat; // 0x30
    f32 sphereRadius;
    f32 unk44;
    u8 unk48[0x4E - 0x48];
    s16 type; // 0x4E: index into BreakableDefinitions
    u8 unk50[0x64 - 0x50];
    Mtx matrix; // 0x64
    QvStruct* qv;
    s16 objIdx; // 0x98
    u8 unk9A[0xA0 - 0x9A];
} Breakable;

typedef struct BreakableDefinition {
    f32 unk0;
    f32 unk4;
    f32 unk8;
    f32 unkC;
    s16 unk10;
    s16 unk12;
    s16 unk14;
    s16 unk16;
    s16 numFragments; // 0x18
    s16 splashSize;   // 0x1A
    Vec* fragmentPos; // 0x1C
    char* name;       // 0x20
    u32 unk24;        // these look like sound ids
    u32 unk28;
} BreakableDefinition;

typedef struct BreakableFragment {
    Vec pos;
    Vec vel;
    s16 splashSize; // 0x18: 0 for no splash
    s16 active;
    s16 age; // frames
    s16 objIdx;
    Mtx mtx; // 0x20
    Breakable* breakable; // 0x50
} BreakableFragment;

#define MAX_FRAGMENTS 30

void BuildAxisAngleRotationMtx(Mtx m, f32 angle, f32 axisX, f32 axisY, f32 axisZ, f32 x, f32 y, f32 z);
void PSCreate(void* system, Vec* pos, Vec* scale);
void LoadWaterClipTexMtxs(Mtx m);
void DrawQvMeshObject(QvStruct* qv, s32 idx);
void DrawQvMeshObjectReflectionVariant(QvStruct* qv, s32 idx);

extern s16 CurrentWaterLevel;
extern s16 PlayerWindowToRender;
extern s16 IsDrawingReflection;
extern Mtx CurViewMtx;
extern Mtx lbl_8039E134;
extern void* lbl_802DFD38[];
extern QvStruct BreakableGeometryQvStruct;

s16 MaxBreakableType = 80;

static Vec WindowFragmentPos[29] = {
    { -50.0f, 40.0f, 130.0f },
    { 12.0f, -30.0f, 130.0f },
    { -34.0f, 18.0f, 130.0f },
    { -50.0f, 30.0f, 130.0f },
    { -40.0f, 25.0f, 130.0f },
    { -44.0f, -25.0f, 130.0f },
    { -40.0f, -20.0f, 130.0f },
    { -20.0f, -14.0f, 130.0f },
    { 50.0f, -30.0f, 130.0f },
    { 16.0f, 24.0f, 130.0f },
    { 40.0f, -26.0f, 130.0f },
    { 50.0f, -10.0f, 130.0f },
    { 16.0f, -25.0f, 130.0f },
    { -14.0f, -10.0f, 130.0f },
    { -8.0f, 30.0f, 130.0f },
    { -4.0f, 40.0f, 130.0f },
    { 16.0f, 42.0f, 130.0f },
    { 60.0f, 60.0f, 130.0f },
    { 6.0f, 19.0f, 130.0f },
    { 24.0f, 22.0f, 130.0f },
    { 20.0f, 18.0f, 130.0f },
    { -14.0f, -10.0f, 130.0f },
    { 20.0f, -10.0f, 130.0f },
    { -26.0f, -13.0f, 130.0f },
    { -26.0f, -10.0f, 130.0f },
    { -20.0f, -14.0f, 130.0f },
    { 10.0f, 10.0f, 130.0f },
    { 15.0f, 13.0f, 130.0f },
    { -60.0f, 29.0f, 130.0f },
};

static Vec BoardsFragmentPos[11] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { 12.0f, -10.0f, 5.0f },
    { 15.0f, 10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
};

static Vec BoardNFragmentPos[11] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { 12.0f, -10.0f, 5.0f },
    { 15.0f, 10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
};

static Vec PipeFragmentPos[8] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { 12.0f, -10.0f, 5.0f },
    { 15.0f, 10.0f, 5.0f },
};

static Vec TikiFrontFragmentPos[11] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { 12.0f, -10.0f, 5.0f },
    { 15.0f, 10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
};

static Vec TikiFrontStmFragmentPos[11] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { 12.0f, -10.0f, 5.0f },
    { 15.0f, 10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
};

static Vec TikiBackFragmentPos[13] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { 12.0f, -10.0f, 5.0f },
    { 15.0f, 10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { 12.0f, -10.0f, 5.0f },
    { 12.0f, -10.0f, 5.0f },
};

static Vec TikiBackStmFragmentPos[13] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { 12.0f, -10.0f, 5.0f },
    { 15.0f, 10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { 12.0f, -10.0f, 5.0f },
    { 12.0f, -10.0f, 5.0f },
};

static Vec WallFragmentPos[8] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { 12.0f, -10.0f, 5.0f },
    { 15.0f, 10.0f, 5.0f },
};

static Vec WalNFragmentPos[8] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { 12.0f, -10.0f, 5.0f },
    { 15.0f, 10.0f, 5.0f },
};

static Vec SignFragmentPos[9] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
};

static Vec PoleFragmentPos[1] = {
    { 10.0f, 20.0f, 5.0f },
};

static Vec NoAdmitFragmentPos[5] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
};

static Vec Railing01FragmentPos[3] = {
    { 5.0f, 10.0f, 130.0f },
    { 0.0f, 20.0f, 190.0f },
    { -5.0f, 10.0f, 75.0f },
};

static Vec StSignFragmentPos[4] = {
    { 5.0f, 100.0f, 225.0f },
    { 0.0f, 150.0f, 275.0f },
    { 5.0f, 75.0f, 250.0f },
    { -5.0f, 100.0f, 200.0f },
};

static Vec Xsign2FragmentPos[8] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
};

static Vec PipesFragmentPos[22] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
};

static Vec TfenceFragmentPos[52] = { // only the first 20 are used
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
};

static Vec WhitepostFragmentPos[12] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
};

static Vec OldWallFragmentPos[14] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
};

static Vec TikiFrameLFragmentPos[6] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
};

static Vec TikiFrameLStmFragmentPos[6] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
};

static Vec TikiFrameRFragmentPos[6] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
};

static Vec TikiFrameRStmFragmentPos[6] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
};

static Vec TikiSideLFragmentPos[3] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
};

static Vec TikiSideLStmFragmentPos[3] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
};

static Vec TikiSideRFragmentPos[6] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
};

static Vec TikiSideRStmFragmentPos[6] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
};

static Vec FenceFLFragmentPos[3] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
};

static Vec FenceFLStmFragmentPos[3] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
};

static Vec FenceFRFragmentPos[3] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
};

static Vec FenceFRStmFragmentPos[3] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
};

static Vec FenceLFragmentPos[3] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
};

static Vec FenceLStmFragmentPos[3] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
};

static Vec FenceRFragmentPos[3] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
};

static Vec FenceRStmFragmentPos[3] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
};

static Vec WallbrkFragmentPos[24] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -50.0f, 30.0f, 130.0f },
    { -40.0f, 25.0f, 130.0f },
    { -44.0f, -25.0f, 130.0f },
    { -40.0f, -20.0f, 130.0f },
    { -20.0f, -14.0f, 130.0f },
    { 50.0f, -30.0f, 130.0f },
    { 16.0f, 24.0f, 130.0f },
    { 40.0f, -26.0f, 130.0f },
    { 50.0f, -10.0f, 130.0f },
    { 16.0f, -25.0f, 130.0f },
    { 10.0f, -21.0f, 130.0f },
    { -8.0f, 30.0f, 130.0f },
    { -4.0f, 40.0f, 130.0f },
    { 16.0f, 42.0f, 130.0f },
    { 60.0f, 60.0f, 130.0f },
    { 6.0f, 19.0f, 130.0f },
    { 24.0f, 22.0f, 130.0f },
    { 20.0f, 18.0f, 130.0f },
    { 36.0f, -12.0f, 130.0f },
    { 20.0f, -10.0f, 130.0f },
    { -26.0f, -13.0f, 130.0f },
};

static Vec WallbrNFragmentPos[153] = { // only the first 24 are used
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -50.0f, 30.0f, 130.0f },
    { -40.0f, 25.0f, 130.0f },
    { -44.0f, -25.0f, 130.0f },
    { -40.0f, -20.0f, 130.0f },
    { -20.0f, -14.0f, 130.0f },
    { 50.0f, -30.0f, 130.0f },
    { 16.0f, 24.0f, 130.0f },
    { 40.0f, -26.0f, 130.0f },
    { 50.0f, -10.0f, 130.0f },
    { 16.0f, -25.0f, 130.0f },
    { 10.0f, -21.0f, 130.0f },
    { -8.0f, 30.0f, 130.0f },
    { -4.0f, 40.0f, 130.0f },
    { 16.0f, 42.0f, 130.0f },
    { 60.0f, 60.0f, 130.0f },
    { 6.0f, 19.0f, 130.0f },
    { 24.0f, 22.0f, 130.0f },
    { 20.0f, 18.0f, 130.0f },
    { 36.0f, -12.0f, 130.0f },
    { 20.0f, -10.0f, 130.0f },
    { -26.0f, -13.0f, 130.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -50.0f, 30.0f, 130.0f },
    { -40.0f, 25.0f, 130.0f },
    { -44.0f, -25.0f, 130.0f },
    { -40.0f, -20.0f, 130.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -50.0f, 30.0f, 130.0f },
    { -40.0f, 25.0f, 130.0f },
    { -44.0f, -25.0f, 130.0f },
    { -40.0f, -20.0f, 130.0f },
};

static Vec StmWallFragmentPos[20] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
};

static Vec BBoxFragmentPos[22] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
};

static Vec BigIceFragmentPos[9] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
};

static Vec Icewall1FragmentPos[15] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
};

static Vec Icewall2FragmentPos[16] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
};

static Vec Icewall3FragmentPos[29] = { // only the first 16 are used
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
};

static Vec BustpipeFragmentPos[5] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
};

static Vec GateFragmentPos[1] = {
    { 10.0f, 20.0f, 5.0f },
};

static Vec LntrnFragmentPos[7] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
};

static Vec BreaktableFragmentPos[26] = { // only the first 13 are used
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
};

static Vec BreaktablebFragmentPos[13] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
};

static Vec BreaktablNFragmentPos[13] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
};

static Vec GibenchFragmentPos[6] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
};

static Vec GibencNFragmentPos[6] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
};

static Vec GichairFragmentPos[4] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
};

static Vec GichaiNFragmentPos[4] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
};

static Vec GipoleFragmentPos[2] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
};

static Vec GipolNFragmentPos[2] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
};

static Vec GiBigdoorFragmentPos[12] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
};

static Vec GiBigdooNFragmentPos[12] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
};

static Vec GiBoxFragmentPos[6] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
};

static Vec GiGondolaFragmentPos[6] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
};

static Vec GiGondolNFragmentPos[6] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
};

static Vec SpoleFragmentPos[1] = {
    { 10.0f, 20.0f, 5.0f },
};

static Vec Icewall1StmFragmentPos[15] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
};

static Vec Icewall2StmFragmentPos[16] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
};

static Vec Icewall3StmFragmentPos[16] = {
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { 10.0f, 20.0f, 5.0f },
    { -10.0f, 20.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -10.0f, -15.0f, 5.0f },
    { 10.0f, -15.0f, 5.0f },
    { -12.0f, -10.0f, 5.0f },
    { -15.0f, 10.0f, 5.0f },
};

BreakableDefinition BreakableDefinitions[] = {
    { 200.0f, 160.0f, 14.0f, 0.0f, 3, 15, 0, 33, 29, 0, WindowFragmentPos, "window", 0x8000004A, 0xFFFFFFFF },
    { 200.0f, 130.0f, 14.0f, 0.0f, 3, 30, 0, 64, 11, 0, BoardsFragmentPos, "boards", 0x80000063, 0x4000000D },
    { 75.0f, 75.0f, 14.0f, 0.3f, 3, 90, 0, 8, 8, 0, PipeFragmentPos, "pipe", 0x80000066, 0x40000079 },
    { 90.0f, 41.0f, 14.0f, 0.0f, 3, 5, 0, 127, 11, 0, TikiFrontFragmentPos, "tikiFront", 0x80000063, 0x4000000D },
    { 120.0f, 50.0f, 14.0f, 0.0f, 3, 5, 0, 97, 13, 0, TikiBackFragmentPos, "tikiBack", 0x80000064, 0x4000000D },
    { 112.0f, 40.0f, 28.0f, 0.0f, 3, 45, 0, 10, 8, 0, WallFragmentPos, "wall", 0x8000006E, 0x4000005B },
    { 95.0f, 45.0f, 14.0f, 0.3f, 3, 60, 0, 28, 9, 0, SignFragmentPos, "sign", 0x80000073, 0x4000000D },
    { 25.0f, 90.0f, 14.0f, 0.5f, 4, 90, 0, 0, 1, 0, PoleFragmentPos, "pole", 0x80000073, 0x4000000D },
    { 115.0f, 30.0f, 14.0f, 0.0f, 3, 15, 0, 0, 5, 0, NoAdmitFragmentPos, "noAdmit", 0x80000072, 0x4000000A },
    { 206.0f, 23.0f, 14.0f, 0.4f, 3, 15, 0, 18, 3, 0, Railing01FragmentPos, "railing01", 0x80000074, 0x4000000D },
    { 206.0f, 23.0f, 14.0f, 0.4f, 3, 15, 0, 23, 3, 0, Railing01FragmentPos, "railing02", 0x80000073, 0x4000000D },
    { 282.0f, 53.0f, 14.0f, 0.3f, 3, 15, 0, 6, 4, 50, StSignFragmentPos, "StSign", 0x800000A1, 0x4000000D },
    { 95.0f, 45.0f, 14.0f, 0.3f, 3, 60, 0, 153, 8, 0, Xsign2FragmentPos, "xsign2", 0x80000073, 0x4000000D },
    { 195.0f, 182.0f, 14.0f, 0.3f, 3, 60, 0, 34, 22, 0, PipesFragmentPos, "pipes", 0x80000072, 0x4000000A },
    { 195.0f, 196.0f, 14.0f, 0.3f, 3, 60, 0, 58, 20, 0, TfenceFragmentPos, "tfence", 0x80000066, 0x4000000A },
    { 0 },
    { 0 },
    { 0 },
    { 0 },
    { 50.0f, 58.0f, 49.0f, 0.3f, 3, 30, 0, 199, 12, 0, WhitepostFragmentPos, "whitepost", 0x80000063, 0x4000000D },
    { 320.0f, 49.0f, 61.0f, 0.3f, 3, 30, 0, 0, 14, 0, OldWallFragmentPos, "OldWall", 0x8000006E, 0x4000005B },
    { 51.0f, 50.0f, 14.0f, 0.3f, 3, 30, 0, 39, 6, 0, TikiFrameLFragmentPos, "TikiFrameL", 0x800000AB, 0x4000000D },
    { 60.0f, 61.0f, 14.0f, 0.3f, 3, 30, 0, 55, 6, 0, TikiFrameRFragmentPos, "TikiFrameR", 0x800000AB, 0x4000000D },
    { 49.0f, 55.0f, 14.0f, 0.3f, 3, 30, 0, 71, 3, 0, TikiSideLFragmentPos, "TikiSideL", 0x80000073, 0x4000000D },
    { 69.0f, 51.0f, 14.0f, 0.3f, 3, 30, 0, 81, 6, 0, TikiSideRFragmentPos, "TikiSideR", 0x80000073, 0x4000000D },
    { 96.0f, 41.0f, 14.0f, 0.3f, 3, 30, 0, 163, 3, 0, FenceFLFragmentPos, "fenceFL", 0x800000A1, 0x4000000D },
    { 36.0f, 15.0f, 14.0f, 0.3f, 3, 30, 0, 171, 3, 0, FenceFRFragmentPos, "fenceFR", 0x800000A1, 0x4000000D },
    { 31.0f, 15.0f, 14.0f, 0.3f, 3, 30, 0, 179, 3, 0, FenceLFragmentPos, "fenceL", 0x800000AC, 0x4000000D },
    { 53.0f, 15.0f, 14.0f, 0.3f, 3, 30, 0, 189, 3, 0, FenceRFragmentPos, "fenceR", 0x800000AC, 0x4000000D },
    { 165.0f, 50.0f, 14.0f, 0.3f, 3, 30, 0, 103, 24, 0, WallbrkFragmentPos, "wallbrk", 0x8000006E, 0x4000005B },
    { 0 },
    { 0 },
    { 320.0f, 49.0f, 61.0f, 0.3f, 3, 30, 0, 22, 20, 0, StmWallFragmentPos, "StmWall", 0x8000006E, 0x40000034 },
    { 0 },
    { 0 },
    { 0 },
    { 0 },
    { 0 },
    { 0 },
    { 41.0f, 41.0f, 41.0f, 0.3f, 2, 30, 1, 0, 22, 0, BBoxFragmentPos, "BBox", 0x80000073, 0x4000000D },
    { 62.0f, 287.0f, 14.0f, 0.3f, 3, 30, 0, 0, 9, 0, BigIceFragmentPos, "BigIce", 0x800000D5, 0x40000034 },
    { 139.0f, 168.0f, 14.0f, 0.3f, 3, 30, 0, 11, 15, 0, Icewall1FragmentPos, "Icewall1", 0x800000D5, 0x40000034 },
    { 134.0f, 96.0f, 14.0f, 0.3f, 3, 30, 0, 45, 16, 0, Icewall2FragmentPos, "Icewall2", 0x800000D5, 0x40000034 },
    { 156.0f, 169.0f, 14.0f, 0.3f, 3, 30, 0, 81, 16, 0, Icewall3FragmentPos, "Icewall3", 0x800000D5, 0x40000034 },
    { 0 },
    { 157.0f, 8.0f, 14.0f, 0.3f, 3, 30, 0, 24, 5, 0, BustpipeFragmentPos, "Bustpipe", 0x80000066, 0x40000079 },
    { 53.0f, 68.0f, 14.0f, 0.3f, 3, 30, 0, 31, 1, 0, GateFragmentPos, "Gate", 0x80000066, 0x40000079 },
    { 13.0f, 26.0f, 14.0f, 0.3f, 2, 10, 0, 52, 7, 0, LntrnFragmentPos, "lntrn", 0x80000066, 0x40000079 },
    { 34.0f, 47.0f, 14.0f, 0.3f, 2, 10, 0, 29, 13, 0, BreaktableFragmentPos, "breaktable", 0x800000A1, 0x4000000D },
    { 34.0f, 47.0f, 14.0f, 0.3f, 2, 10, 0, 43, 13, 0, BreaktablebFragmentPos, "breaktableb", 0x800000A1, 0x4000000D },
    { 35.0f, 17.0f, 14.0f, 0.3f, 2, 10, 0, 66, 6, 0, GibenchFragmentPos, "gibench", 0x800000A1, 0x4000000D },
    { 44.0f, 80.0f, 18.0f, 0.3f, 3, 20, 0, 88, 12, 0, GiBigdoorFragmentPos, "giBigdoor", 0x80000073, 0x4000000D },
    { 12.0f, 19.0f, 14.0f, 0.3f, 2, 10, 0, 108, 4, 0, GichairFragmentPos, "gichair", 0x800000A1, 0x40000008 },
    { 10.0f, 10.0f, 14.0f, 0.3f, 2, 10, 0, 134, 2, 0, GipoleFragmentPos, "gipole", 0x80000073, 0x4000000D },
    { 15.0f, 15.0f, 14.0f, 0.3f, 2, 10, 0, 44, 6, 0, GiBoxFragmentPos, "giBox", 0x800000AC, 0x4000000D },
    { 120.0f, 35.0f, 14.0f, 0.5f, 2, 10, 1, 122, 6, 0, GiGondolaFragmentPos, "giGondola", 0x80000073, 0x4000000D },
    { 35.0f, 122.0f, 14.0f, 0.5f, 2, 90, 0, 3, 1, 0, SpoleFragmentPos, "Spole", 0x80000073, 0x4000000D },
    { 139.0f, 168.0f, 14.0f, 0.3f, 3, 30, 0, 28, 15, 0, Icewall1StmFragmentPos, "Icewall1_Stm", 0x8000006E, 0x40000034 },
    { 134.0f, 96.0f, 14.0f, 0.3f, 3, 30, 0, 63, 16, 0, Icewall2StmFragmentPos, "Icewall2_Stm", 0x8000006E, 0x40000034 },
    { 156.0f, 169.0f, 14.0f, 0.3f, 3, 30, 0, 99, 16, 0, Icewall3StmFragmentPos, "Icewall3_Stm", 0x8000006E, 0x40000034 },
    { 90.0f, 41.0f, 14.0f, 0.0f, 3, 5, 0, 140, 11, 0, TikiFrontStmFragmentPos, "tikiFront_stm", 0x80000063, 0x4000000D },
    { 120.0f, 50.0f, 14.0f, 0.0f, 3, 5, 0, 112, 13, 0, TikiBackStmFragmentPos, "tikiBack_stm", 0x80000064, 0x4000000D },
    { 51.0f, 50.0f, 14.0f, 0.3f, 3, 30, 0, 47, 6, 0, TikiFrameLStmFragmentPos, "TikiFrameL_stm", 0x800000AB, 0x4000000D },
    { 60.0f, 61.0f, 14.0f, 0.3f, 3, 30, 0, 63, 6, 0, TikiFrameRStmFragmentPos, "TikiFrameR_stm", 0x800000AB, 0x4000000D },
    { 49.0f, 55.0f, 14.0f, 0.3f, 3, 30, 0, 76, 3, 0, TikiSideLStmFragmentPos, "TikiSideL_stm", 0x80000073, 0x4000000D },
    { 69.0f, 51.0f, 14.0f, 0.3f, 3, 30, 0, 89, 6, 0, TikiSideRStmFragmentPos, "TikiSideR_stm", 0x80000073, 0x4000000D },
    { 96.0f, 41.0f, 14.0f, 0.3f, 3, 30, 0, 167, 3, 0, FenceFLStmFragmentPos, "fenceFL_stm", 0x800000A1, 0x4000000D },
    { 36.0f, 15.0f, 14.0f, 0.3f, 3, 30, 0, 175, 3, 0, FenceFRStmFragmentPos, "fenceFR_stm", 0x800000A1, 0x4000000D },
    { 31.0f, 15.0f, 14.0f, 0.3f, 3, 30, 0, 184, 3, 0, FenceLStmFragmentPos, "fenceL_stm", 0x800000AC, 0x4000000D },
    { 53.0f, 15.0f, 14.0f, 0.3f, 3, 30, 0, 194, 3, 0, FenceRStmFragmentPos, "fenceR_stm", 0x800000AC, 0x4000000D },
    { 200.0f, 130.0f, 14.0f, 0.0f, 3, 30, 0, 20, 11, 0, BoardNFragmentPos, "boardN", 0x80000063, 0x4000000D },
    { 112.0f, 40.0f, 28.0f, 0.0f, 3, 45, 0, 0, 8, 0, WalNFragmentPos, "walN", 0x8000006E, 0x4000005B },
    { 165.0f, 50.0f, 14.0f, 0.3f, 3, 30, 0, 77, 24, 0, WallbrNFragmentPos, "wallbrN", 0x8000006E, 0x4000005B },
    { 34.0f, 47.0f, 14.0f, 0.3f, 2, 10, 0, 15, 13, 0, BreaktablNFragmentPos, "breaktablN", 0x800000A1, 0x4000000D },
    { 34.0f, 47.0f, 14.0f, 0.3f, 2, 10, 0, 0, 13, 0, BreaktablNFragmentPos, "breaktableN", 0x800000A1, 0x4000000D },
    { 35.0f, 17.0f, 14.0f, 0.3f, 2, 10, 0, 58, 6, 0, GibencNFragmentPos, "gibencN", 0x800000A1, 0x4000000D },
    { 44.0f, 80.0f, 18.0f, 0.3f, 3, 20, 0, 74, 12, 0, GiBigdooNFragmentPos, "giBigdooN", 0x80000073, 0x4000000D },
    { 12.0f, 19.0f, 14.0f, 0.3f, 2, 10, 0, 102, 4, 0, GichaiNFragmentPos, "gichaiN", 0x800000A1, 0x40000008 },
    { 10.0f, 10.0f, 14.0f, 0.3f, 2, 10, 0, 130, 2, 0, GipolNFragmentPos, "gipolN", 0x80000073, 0x4000000D },
    { 120.0f, 35.0f, 14.0f, 0.5f, 2, 10, 1, 114, 6, 0, GiGondolNFragmentPos, "giGondolN", 0x80000073, 0x4000000D },
    { -1.0f, -1.0f, -1.0f, -1.0f, -1, -1, 0, 0, 0, 0, NULL, NULL, 0x0, 0x0 },
};

static BreakableFragment Fragments[MAX_FRAGMENTS];
static Mtx FragmentViewMtx[4][MAX_FRAGMENTS];
static s16 FragmentDrawList[4][MAX_FRAGMENTS];
static Mtx FragmentReflectionMtx[4][MAX_FRAGMENTS];
static Vec MirroredFragmentPos[MAX_FRAGMENTS];

s16 NumActiveBreakableFragments;
static s16 NextFragment;
static s16 FragmentDrawCount[4];
static f32 FragmentSinkLevel;

void InitBreakableFragments(void) {
    s16 i;

    NextFragment = 0;
    for (i = 0; i < MAX_FRAGMENTS; i++) {
        Fragments[i].active = FALSE;
        MirroredFragmentPos[i].x = MirroredFragmentPos[i].y = MirroredFragmentPos[i].z = 0.0f;
    }
    NumActiveBreakableFragments = 0;
    FragmentSinkLevel = CurrentWaterLevel - 2.0f;
}

void ApplyImpactVelocityToFragmentsMaybe(f32 velX, f32 velY, f32 velZ, Breakable* breakable) {
    BreakableFragment* frag;
    Vec* pos;
    s16 i;
    s16 numFragments;
    s16 splashSize;
    s16 objIdx;
    s16 mirror;
    BOOL splash;

    if (breakable->type < MaxBreakableType) {
        numFragments = BreakableDefinitions[breakable->type].numFragments;
        pos = BreakableDefinitions[breakable->type].fragmentPos;
        splashSize = BreakableDefinitions[breakable->type].splashSize;
        objIdx = breakable->objIdx + 2;
    } else {
        OSReport("UNKNOWN BREAKABLE TYPE (coP->tp :%d)\n", breakable->type);
        return;
    }

    // Hit from the other side: mirror the fragments
    mirror = velX * breakable->quat.x + velZ * breakable->quat.y > 0.0f ? TRUE : FALSE;
    if (mirror == TRUE) {
        for (i = 0; i < numFragments; i++) {
            MirroredFragmentPos[i].x = -pos[i].x;
            MirroredFragmentPos[i].y = pos[i].y;
            MirroredFragmentPos[i].z = -pos[i].z;
        }
        pos = MirroredFragmentPos;
    }

    for (i = 0; i < numFragments; i++) {
        frag = &Fragments[NextFragment];
        splash = TRUE;
        frag->active = TRUE;
        frag->age = 0;
        // Only every fourth fragment splashes when there are many
        if (numFragments >= 5 && (i & 3) != 0) {
            splash = FALSE;
        }
        frag->splashSize = splash ? splashSize : 0;
        frag->objIdx = objIdx + i;
        frag->breakable = breakable;
        frag->pos.x = pos->x;
        frag->pos.y = pos->y;
        frag->pos.z = pos->z;
        frag->vel.x = pos->x + velX;
        frag->vel.y = pos->y + velY;
        frag->vel.z = pos->z + velZ;
        pos++;
        NextFragment = ++NextFragment % MAX_FRAGMENTS;
    }
}

void UpdateBreakableFragments(void) {
    u8 _[8]; // like PAD_STACK, but it has to be declared first
    s16 i;
    s16 numActive;
    Vec pos;
    Vec scale;

    numActive = 0;
    FragmentSinkLevel = CurrentWaterLevel - 2.0f;
    for (i = 0; i < MAX_FRAGMENTS; i++) {
        if (Fragments[i].active) {
            Fragments[i].pos.x += 0.3f * Fragments[i].vel.x;
            Fragments[i].pos.y += 0.3f * Fragments[i].vel.y;
            Fragments[i].pos.z += 0.3f * Fragments[i].vel.z;
            Fragments[i].vel.y -= 6.0f;
            Fragments[i].age++;
            if (Fragments[i].pos.y + (Fragments[i].breakable->position.y + Fragments[i].breakable->unk44) <
                FragmentSinkLevel) {
                Fragments[i].active = FALSE;
                if (Fragments[i].splashSize != 0) {
                    scale.x = 1.0f;
                    scale.y = scale.z = Fragments[i].splashSize;
                    pos.x = Fragments[i].mtx[0][3];
                    pos.y = CurrentWaterLevel;
                    pos.z = Fragments[i].mtx[2][3];
                    PSCreate(lbl_802DFD38[5], &pos, &scale);
                }
            } else {
                numActive++;
            }
        }
    }
    NumActiveBreakableFragments = numActive;
}

void BuildFallingChunkMatricesMaybe_80091948(void) {
    s16 i;

    FragmentDrawCount[PlayerWindowToRender] = 0;
    for (i = 0; i < MAX_FRAGMENTS; i++) {
        if (Fragments[i].active) {
            // Tumble around the horizontal axis perpendicular to the velocity
            BuildAxisAngleRotationMtx(FragmentViewMtx[PlayerWindowToRender][i], -Fragments[i].age * 8,
                                      -Fragments[i].vel.z, 0.0f, Fragments[i].vel.x, Fragments[i].pos.x,
                                      Fragments[i].pos.y, Fragments[i].pos.z);
            PSMTXConcat(Fragments[i].breakable->matrix, FragmentViewMtx[PlayerWindowToRender][i], Fragments[i].mtx);
            PSMTXConcat(CurViewMtx, Fragments[i].mtx, FragmentViewMtx[PlayerWindowToRender][i]);
            PSMTXConcat(lbl_8039E134, Fragments[i].mtx, FragmentReflectionMtx[PlayerWindowToRender][i]);
            FragmentDrawList[PlayerWindowToRender][FragmentDrawCount[PlayerWindowToRender]] = i;
            FragmentDrawCount[PlayerWindowToRender]++;
        }
    }
}

void DrawAnimatedBreakableGeometry(void) {
    s16 i;
    s16 idx;
    Mtx* mtxs;

    if (IsDrawingReflection) {
        mtxs = FragmentReflectionMtx[PlayerWindowToRender];
        for (i = 0; i < FragmentDrawCount[PlayerWindowToRender]; i++) {
            idx = FragmentDrawList[PlayerWindowToRender][i];
            GXLoadPosMtxImm(mtxs[idx], GX_PNMTX0);
            LoadWaterClipTexMtxs(Fragments[idx].mtx);
            DrawQvMeshObjectReflectionVariant(&BreakableGeometryQvStruct, Fragments[idx].objIdx);
        }
    } else {
        mtxs = FragmentViewMtx[PlayerWindowToRender];
        for (i = 0; i < FragmentDrawCount[PlayerWindowToRender]; i++) {
            idx = FragmentDrawList[PlayerWindowToRender][i];
            GXLoadPosMtxImm(mtxs[idx], GX_PNMTX0);
            DrawQvMeshObject(&BreakableGeometryQvStruct, Fragments[idx].objIdx);
        }
    }
}
