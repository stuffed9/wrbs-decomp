#include <dolphin.h>
#include <placeholder.h>
#include <wr/breakable.h>
#include <wr/particle.h>
#include <wr/quickview.h>

// Breakable objects (fences, windows, ice walls...) shatter into fragments that fly off, fall, and
// splash into the water. Each breakable type has a list of fragment start positions.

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

// Global .sbss comes out in reverse declaration order
f32 FragmentSinkLevel;
s16 FragmentDrawCount[4];
s16 NextFragment;
s16 NumActiveBreakableFragments;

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
    s16 objIdx;
    s16 splashSize;
    s16 mirror;
    BOOL splash;
    f32 x;
    f32 y;
    f32 z;
    PAD_STACK(0x10);

    if (breakable->type < MaxBreakableType) {
        objIdx = breakable->objIdx + 2;
        numFragments = BreakableDefinitions[breakable->type].numFragments;
        pos = BreakableDefinitions[breakable->type].fragmentPos;
        splashSize = BreakableDefinitions[breakable->type].splashSize;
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
        frag->active = TRUE;
        frag->age = 0;
        splash = numFragments < 5 || (i & 3) == 0;
        frag->splashSize = splash ? splashSize : 0;
        frag->objIdx = objIdx + i;
        frag->breakable = breakable;
        x = pos[i].x;
        frag->pos.x = x;
        y = pos[i].y;
        frag->pos.y = y;
        z = pos[i].z;
        frag->pos.z = z;
        frag->vel.x = x + velX;
        frag->vel.y = y + velY;
        frag->vel.z = z + velZ;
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
