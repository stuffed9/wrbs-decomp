#include <dolphin.h>
#include <wr/particle.h>

// Breakable objects (fences, windows, ice walls...) shatter into fragments that fly off, fall, and
// splash into the water. Each breakable type has a list of fragment start positions.

typedef struct QvStruct QvStruct;
typedef struct WorldOBB WorldOBB;

// Wooden fences, boxes... and stunt mode rings
typedef struct Breakable {
    Vec position; // 0x0: current position, collision checks use this
    f32 angle1; // 0xC: degrees
    f32 angle2; // 0x10: degrees
    f32 angle3; // 0x14: degrees
    Vec velocity; // 0x18: or maybe acceleration
    Vec targetPosition; // 0x24: the object slowly approaches this position
    Quaternion quat; // 0x30
    f32 sphereRadius; // 0x40
    f32 float_0x44; // 0x44
    f32 angleDeg_0x48; // 0x48: degrees
    s16 kind; // 0x4C: 1 jump, 2-7, 9-11 misc objects, 8 ring, 12 breakable
    s16 type; // 0x4E: index into BreakableDefinitions, ::StuntRingType for rings
    u8 unk50[2]; // 0x50
    s16 enum_0x52; // 0x52: if 1, the object floats and slowly approaches targetPosition
    s16 field14_0x54; // 0x54
    s16 counter_0x56; // 0x56
    s16 sizeOf0x60; // 0x58
    s16 field17_0x5a; // 0x5A
    s16 turboRingCooldown; // 0x5C: non-stunt rings: frames until the ring can give turbo again
    u8 unk5E[2]; // 0x5E
    WorldOBB* arr_0x60; // 0x60
    Mtx matrix; // 0x64: used for drawing
    QvStruct* qv; // 0x94
    s16 objIdx; // 0x98
    u16 ringCollectedMask; // 0x9A: rings: bit N is set when human player N went through it
    s16 ringIdx; // 0x9C: rings: order in the course
    u8 pad_0x9e[2]; // 0x9E
} Breakable;

typedef struct BreakableDefinition {
    f32 unk0;
    f32 unk4;
    f32 unk8;
    f32 unkC;
    s16 unk10;
    s16 unk12;
    s16 enum_0x14;
    s16 unk16;
    s16 numFragments; // 0x18
    s16 splashSize;   // 0x1A
    Vec* fragmentPos; // 0x1C
    char* name;       // 0x20
    u32 breakSfx;     // 0x24: low 16 bits: sfx id, bits 30 and 31: flags, 0xFFFFFFFF = none
    u32 hitSfx;       // 0x28: same, when the object is hit but does not break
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
void LoadWaterClipTexMtxs(Mtx m);
void DrawQvMeshObject(QvStruct* qv, s32 idx);
void DrawQvMeshObjectReflectionVariant(QvStruct* qv, s32 idx);

extern s16 CurrentWaterLevel;
extern s16 PlayerWindowToRender;
extern s16 IsDrawingReflection;
extern Mtx CurViewMtx;
extern Mtx lbl_8039E134;
extern QvStruct BreakableGeometryQvStruct;

s16 MaxBreakableType = 80;

#include "wrBreakableFrags.h"

#include "wrBreakableDefinitions.h"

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
            if (Fragments[i].pos.y + (Fragments[i].breakable->position.y + Fragments[i].breakable->float_0x44) <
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
