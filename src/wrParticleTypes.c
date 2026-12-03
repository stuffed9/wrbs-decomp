#include <dolphin.h>
#include <stdlib.h>
#include <string.h>
#include "placeholder.h"
#include <wr/camera.h>
#include <wr/jetski.h>
#include <wr/particle.h>
#include <wr/scene.h>
#include <math.h>
#include <wr/wrParticleTypes.h>

// The particle types: the weather (rain, snow, tumbling particles), the sparkles on a jetski, the fireworks
// and the splashes. Each one is a PSDescriptor, see PSDescriptorsByType.

#define M_PI 3.14159265358979323846

extern s16 CourseId;
extern s16 CurrentWaterLevel;
extern s16 NumHumanPlayers;
extern s16 PlayerWindowToRender;
extern s32 NextGameState;
extern s16 PlayerCamOverrideMaybe[];
extern Camera Cameras[];
extern JetSki JetSkis[];
extern Mtx CurViewMtx;
extern GXTexObj ProjectedOverlayTexObj;
extern Mtx WorldToCourseMapTexMtx;
extern Vec WeatherWind;
extern QvStruct JetSkiSparkleQvPerWindow[];
extern Mtx sJetSkiViewPosMtx[][20];
extern u32 GXPosMtxIds[];
extern u8 lbl_80691BC0[]; // set by wrWeather

// All 0: DrawTumblingParticles divides by the entry of the course, and doesn't use the result
static u32 lbl_802DFB80[20] = { 0 };

// TODO: nothing uses it, and its 4th word points to itself: a list head?
static void* lbl_802DFBD0[14] = { 0, 0, 0, lbl_802DFBD0 };

static PSDescriptor RainPSDescriptor = {
    UnknownEmptyParticleFunction, RespawnRainParticles, MoveRainParticles, 1, 0x800, DrawRainParticles,
};
static Vec RainVelocity = { 0.0f, -96.0f, 0.0f };
// The alpha of each pair is set by DrawRainParticles
static GXColor RainColors[8] = {
    { 0xFF, 0xFF, 0xFF, 0x28 }, { 0xFF, 0xFF, 0xFF, 0x30 }, { 0xA0, 0xA0, 0xA0, 0x18 }, { 0xA0, 0xA0, 0xA0, 0x20 },
    { 0xC0, 0xC0, 0xC0, 0x38 }, { 0xC0, 0xC0, 0xC0, 0x40 }, { 0xE0, 0xE0, 0xE0, 0x20 }, { 0xE0, 0xE0, 0xE0, 0x28 },
};

static PSDescriptor SnowPSDescriptor = {
    NULL, RespawnSnowParticles, MoveSnowParticles, 1, 0x800, DrawSnowParticles,
};
static Vec SnowVelocity = { 0.0f, -2.0f, 0.0f };

static PSDescriptor TumblingPSDescriptor = {
    NULL, RespawnTumblingParticles, MoveTumblingParticles, 1, 8, DrawTumblingParticles,
};

static PSDescriptor JetSkiSparklePSDescriptor = {
    NULL, SpawnJetSkiSparkleParticles, AgeJetSkiSparkleParticles, 1, 0x80, DrawJetSkiSparkleParticles,
};
static s32 JetSkiSparkleMeshIds[8] = { 4, 3, 4, 4, 3, 4, 4, 4 };

static PSDescriptor PSFireworksDescriptor ATTRIBUTE_ALIGN(32) = {
    NULL, LaunchPSFireworkShells, UpdatePSFireworks, 1, 0x100, DrawPSFireworks,
};
static Vec PSFireworkGravity = { 0.0f, -0.5f, 0.0f };
static GXColor PSFireworkColors[8] ATTRIBUTE_ALIGN(32) = {
    { 0xFF, 0x00, 0x00, 0xFF }, { 0x00, 0xFF, 0x00, 0xFF }, { 0x00, 0x00, 0xFF, 0xFF }, { 0x00, 0xFF, 0xFF, 0xFF },
    { 0x80, 0x00, 0xFF, 0xFF }, { 0xFF, 0xFF, 0x00, 0xFF }, { 0xFF, 0x80, 0x00, 0xFF }, { 0xFF, 0x00, 0xFF, 0xFF },
};

static PSDescriptor SplashPSDescriptor = {
    InitSplashParticles, CopyPrevSplashParticleBufs, UpdateSplashParticles, 1, 4, DrawSplashParticles,
};

PSDescriptor* PSDescriptorsByType[] = {
    NULL,
    &RainPSDescriptor,
    &SnowPSDescriptor,
    &TumblingPSDescriptor,
    &JetSkiSparklePSDescriptor,
    &SplashPSDescriptor,
    &PSFireworksDescriptor,
    NULL,
};

// Indexed in turn by DrawSnowParticles
static u8 SnowTexCoords[4][2] = { { 0, 0 }, { 1, 0 }, { 2, 0 }, { 3, 0 } };

s32 PSFireworkLaunchTimer;

void UnknownEmptyParticleFunction(ParticleSystem* ps) {
}

void RespawnRainParticles(ParticleSystem* ps) {
    Vec forward;
    Vec up;
    Vec side;
    u32 i;
    PSParticle* particles;
    Vec* positions = ps->posBufs[PSPosBufferIdx];
    s32 perPlayer;
    s32 start;
    s32 end;
    u32 player;
    u16 vtx;

    perPlayer = ps->desc.maxParticles / NumHumanPlayers;
    particles = ps->particles;
    start = 0;
    end = perPlayer;
    for (player = 0; player < NumHumanPlayers; player++) {
        forward.x = Cameras[player].camForward.x;
        forward.y = Cameras[player].camForward.y;
        forward.z = Cameras[player].camForward.z;
        up.x = Cameras[player].camUp.x;
        up.y = Cameras[player].camUp.y;
        up.z = Cameras[player].camUp.z;
        PSVECCrossProduct(&forward, &up, &side);
        if (0.0f == side.x && 0.0f == side.z) {
            side = up;
        }
        side.y = 0.0f;
        PSVECNormalize(&side, &side);
        forward.y = 0.0f;
        PSVECNormalize(&forward, &forward);

        for (i = start; i < end; i++) {
            vtx = particles[i].vtxIdx;
            if (particles[i].alive) {
                positions[vtx] = ps->posBufs[PSPosBufferIdx ^ 1][vtx];
            } else {
                positions[vtx].x = forward.x * (f32)(s32)(rand() & 0x7FF) + side.x * (f32)(s32)((rand() & 0x7FF) - 0x400);
                positions[vtx].y = (s32)((rand() & 0x1FF) + 0x100);
                positions[vtx].z = forward.z * (f32)(s32)(rand() & 0x7FF) + side.z * (f32)(s32)((rand() & 0x7FF) - 0x400);
                positions[vtx].x += Cameras[player].camPos.x;
                positions[vtx].y += Cameras[player].camPos.y;
                positions[vtx].z += Cameras[player].camPos.z;
                positions[vtx + 1] = positions[vtx];
                positions[vtx + 1].y += 48.0f;
                particles[i].velocity.x = (s32)((rand() & 7) - 4);
                particles[i].velocity.y = 0.0f;
                particles[i].velocity.z = (s32)((rand() & 7) - 4);
                particles[i].alive = 1;
            }
        }
        start += perPlayer;
        end += perPlayer;
    }
}

void MoveRainParticles(ParticleSystem* ps) {
    u32 i;
    s32 perPlayer;
    PSParticle* particles;
    u32 player;
    s32 start;
    s32 end;
    Vec* positions;
    f32 moveX;
    f32 moveZ;
    f32 dx;
    f32 dy;
    f32 dz;
    f32 fwdX;
    f32 fwdY;
    f32 fwdZ;
    f32 camX;
    f32 camY;
    f32 camZ;

    perPlayer = ps->desc.maxParticles / NumHumanPlayers;
    particles = ps->particles;
    positions = ps->posBufs[PSPosBufferIdx];
    start = 0;
    end = perPlayer;
    for (player = 0; player < NumHumanPlayers; player++) {
        moveX = moveZ = 0.0f;
        if (NextGameState != 8 && NextGameState != 2 && PlayerCamOverrideMaybe[player] == -1) {
            moveX = 2.0f * JetSkis[player].velocity.x;
            moveZ = 2.0f * JetSkis[player].velocity.z;
        }
        fwdX = Cameras[player].camForward.x;
        fwdY = Cameras[player].camForward.y;
        fwdZ = Cameras[player].camForward.z;
        camX = Cameras[player].camPos.x;
        camY = Cameras[player].camPos.y;
        camZ = Cameras[player].camPos.z;
        for (i = start; i < end; i++) {
            positions[particles[i].vtxIdx + 1] = positions[particles[i].vtxIdx];
            dx = (positions[particles[i].vtxIdx].x += RainVelocity.x + WeatherWind.x + particles[i].velocity.x - moveX) - camX;
            dy = (positions[particles[i].vtxIdx].y += RainVelocity.y + WeatherWind.y + particles[i].velocity.y) - camY;
            dz = (positions[particles[i].vtxIdx].z += RainVelocity.z + WeatherWind.z + particles[i].velocity.z - moveZ) - camZ;
            if (positions[particles[i].vtxIdx].y <= CurrentWaterLevel) {
                particles[i].alive = 0;
            } else if (dx < -1024.0f || dx > 1024.0f || dz < -1024.0f || dz > 1024.0f) {
                particles[i].alive = 0;
            } else if (dz * fwdZ + (dx * fwdX + dy * fwdY) < 0.0f) {
                particles[i].alive = 0;
            }
        }
        start += perPlayer;
        end += perPlayer;
    }
    DCStoreRangeNoSync(ps->posBufs[PSPosBufferIdx], 2 * sizeof(Vec) * ps->desc.maxParticles);
}

// TODO: the frame padding is a guess: 0x90 bytes above view and 0x4C below the locals are unexplained.
void DrawRainParticles(ParticleSystem* ps) {
    u8 _[0x90]; // TODO: unexplained frame space, like PAD_STACK
    Mtx view;
    Vec eye;
    Vec up = { 0.0f, 1.0f, 0.0f };
    Vec target;
    int color;
    s32 perPlayer;
    u32 start;
    u32 end;
    s32 count;
    int i;
    PAD_STACK(0x4C);

    RainColors[0].a = lbl_80691BC0[0];
    RainColors[1].a = lbl_80691BC0[4];
    RainColors[2].a = lbl_80691BC0[1];
    RainColors[3].a = lbl_80691BC0[5];
    RainColors[4].a = lbl_80691BC0[2];
    RainColors[5].a = lbl_80691BC0[6];
    RainColors[6].a = lbl_80691BC0[3];
    RainColors[7].a = lbl_80691BC0[7];
    DCStoreRange(RainColors, sizeof(RainColors));

    GXSetNumTexGens(1);
    GXSetTexCoordGen2(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_POS, GX_TEXMTX0, GX_FALSE, GX_PTIDENTITY);
    GXLoadTexObj(&ProjectedOverlayTexObj, GX_TEXMAP0);
    GXSetNumChans(1);
    GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_REG, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetNumTevStages(1);
    GXSetTevColorIn(GX_TEVSTAGE0, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_RASC);
    GXSetTevAlphaIn(GX_TEVSTAGE0, GX_CA_ZERO, GX_CA_TEXA, GX_CA_RASA, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
    GXSetLineWidth(6, GX_TO_ONE);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_INDEX16);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_F32, 0);
    GXSetArray(GX_VA_POS, ps->posBufs[PSPosBufferIdx], sizeof(Vec));
    GXSetVtxDesc(GX_VA_CLR0, GX_INDEX8);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_CLR0, GX_CLR_RGBA, GX_RGBA8, 0);
    GXSetArray(GX_VA_CLR0, RainColors, sizeof(GXColor));
    GXSetZMode(GX_TRUE, GX_LESS, GX_FALSE);
    GXSetZCompLoc(GX_FALSE);
    GXSetAlphaCompare(GX_GREATER, 0, GX_AOP_AND, GX_ALWAYS, 0);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);

    perPlayer = ps->desc.maxParticles / NumHumanPlayers;
    perPlayer *= 2;
    start = perPlayer * PlayerWindowToRender;
    count = ps->numToDraw / NumHumanPlayers;
    count *= 2;
    end = start + count;
    if (NextGameState != 8 && NextGameState != 2 && NextGameState != 9) {
        eye.x = Cameras[PlayerWindowToRender].camPos.x;
        eye.y = 0.0f;
        eye.z = Cameras[PlayerWindowToRender].camPos.z;
        target.x = JetSkis[PlayerWindowToRender].position.x;
        target.y = 0.0f;
        target.z = JetSkis[PlayerWindowToRender].position.z;
        C_MTXLookAt(view, &eye, &up, &target);
        GXLoadPosMtxImm(view, GX_PNMTX0);
    } else {
        GXLoadPosMtxImm(CurViewMtx, GX_PNMTX0);
    }
    GXLoadTexMtxImm(WorldToCourseMapTexMtx, GX_TEXMTX0, GX_MTX2x4);

    color = 0;
    GXBegin(GX_LINES, GX_VTXFMT0, count);
    for (i = start; i < end; i += 2) {
        GXPosition1x16(i + 1);
        GXColor1x8(color);
        GXPosition1x16(i);
        GXColor1x8(color + 1);
        color = (color + 2) & 7;
    }

    GXSetZCompLoc(GX_TRUE);
    GXSetAlphaCompare(GX_ALWAYS, 0, GX_AOP_AND, GX_ALWAYS, 0);
    GXSetBlendMode(GX_BM_NONE, GX_BL_ONE, GX_BL_ZERO, GX_LO_NOOP);
    GXSetTexCoordGen2(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY, GX_FALSE, GX_PTIDENTITY);
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    GXTexModeSync();
}

void RespawnSnowParticles(ParticleSystem* ps) {
    Vec forward;
    Vec up;
    Vec side;
    u32 i;
    PSParticle* particles;
    Vec* positions = ps->posBufs[PSPosBufferIdx];
    s32 perPlayer;
    s32 start;
    s32 end;
    u32 player;

    perPlayer = ps->desc.maxParticles / NumHumanPlayers;
    particles = ps->particles;
    // TODO: is this a bug? The original never sets start, so the first player starts at whatever is in its register
    end = perPlayer;
    for (player = 0; player < NumHumanPlayers; player++) {
        forward.x = Cameras[player].camForward.x;
        forward.y = Cameras[player].camForward.y;
        forward.z = Cameras[player].camForward.z;
        up.x = Cameras[player].camUp.x;
        up.y = Cameras[player].camUp.y;
        up.z = Cameras[player].camUp.z;
        PSVECCrossProduct(&forward, &up, &side);
        if (0.0f == side.x && 0.0f == side.z) {
            side = up;
        }
        side.y = 0.0f;
        PSVECNormalize(&side, &side);
        forward.y = 0.0f;
        PSVECNormalize(&forward, &forward);

        for (i = start; i < end; i++) {
            if (particles[i].alive) {
                positions[particles[i].vtxIdx] = ps->posBufs[PSPosBufferIdx ^ 1][particles[i].vtxIdx];
            } else {
                if (i & 1) {
                    positions[particles[i].vtxIdx].x = forward.x * (f32)(s32)(rand() & 0xFF) + side.x * (f32)(s32)((rand() & 0x1FF) - 0x100);
                    if (NextGameState == 9) {
                        positions[particles[i].vtxIdx].y = (s32)((rand() & 0x1FF) - 0x100);
                    } else {
                        positions[particles[i].vtxIdx].y = (s32)((rand() & 0xFF) - 0x80);
                    }
                    positions[particles[i].vtxIdx].z = forward.z * (f32)(s32)(rand() & 0xFF) + side.z * (f32)(s32)((rand() & 0x1FF) - 0x100);
                } else {
                    positions[particles[i].vtxIdx].x = forward.x * (f32)(s32)((rand() & 0x1FF) + 0x80) + side.x * (f32)(s32)((rand() & 0x3FF) - 0x200);
                    if (NextGameState == 9) {
                        positions[particles[i].vtxIdx].y = (s32)((rand() & 0x1FF) - 0x100);
                    } else {
                        positions[particles[i].vtxIdx].y = (s32)((rand() & 0xFF) - 0x80);
                    }
                    positions[particles[i].vtxIdx].z = forward.z * (f32)(s32)((rand() & 0x1FF) + 0x80) + side.z * (f32)(s32)((rand() & 0x3FF) - 0x200);
                }
                positions[particles[i].vtxIdx].x += Cameras[player].camPos.x;
                positions[particles[i].vtxIdx].y += Cameras[player].camPos.y;
                positions[particles[i].vtxIdx].z += Cameras[player].camPos.z;
                particles[i].velocity.x = (s32)((rand() & 3) - 2);
                particles[i].velocity.y = 0.0f;
                particles[i].velocity.z = (s32)((rand() & 3) - 2);
                particles[i].alive = 1;
            }
        }
        start += perPlayer;
        end += perPlayer;
    }
}

void MoveSnowParticles(ParticleSystem* ps) {
    s32 i;
    s32 perPlayer;
    PSParticle* particles;
    Vec* positions = ps->posBufs[PSPosBufferIdx];
    s32 player;
    s32 start;
    s32 end;
    f32 dx;
    f32 dy;
    f32 dz;
    Vec forward;
    Vec camPos;

    perPlayer = ps->desc.maxParticles / NumHumanPlayers;
    particles = ps->particles;
    start = 0;
    end = perPlayer;
    for (player = 0; player < NumHumanPlayers; player++) {
        forward.x = Cameras[player].camForward.x;
        forward.y = Cameras[player].camForward.y;
        forward.z = Cameras[player].camForward.z;
        camPos.x = Cameras[player].camPos.x;
        camPos.y = Cameras[player].camPos.y;
        camPos.z = Cameras[player].camPos.z;
        for (i = start; i < end; i++) {
            dx = (positions[particles[i].vtxIdx].x += SnowVelocity.x + WeatherWind.x + particles[i].velocity.x) - camPos.x;
            dy = (positions[particles[i].vtxIdx].y += SnowVelocity.y + WeatherWind.y + particles[i].velocity.y) - camPos.y;
            dz = (positions[particles[i].vtxIdx].z += SnowVelocity.z + WeatherWind.z + particles[i].velocity.z) - camPos.z;
            if (positions[particles[i].vtxIdx].y < CurrentWaterLevel) {
                particles[i].alive = 0;
            } else if (dx > 512.0f || dx < -512.0f || dz > 512.0f || dz < -512.0f) {
                particles[i].alive = 0;
            } else if (forward.z * dz + (forward.x * dx + forward.y * dy) < 0.0f) {
                particles[i].alive = 0;
            }
        }
        start += perPlayer;
        end += perPlayer;
    }
    DCStoreRangeNoSync(positions, 2 * sizeof(Vec) * ps->desc.maxParticles);
}

void DrawSnowParticles(ParticleSystem* ps) {
    PSParticle* particles;
    s32 perPlayer;
    u32 start;
    u32 end;
    s32 count;
    int i;
    u8 corner;
    PAD_STACK(0x94);

    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
    GXSetZMode(GX_TRUE, GX_LESS, GX_FALSE);
    GXSetNumChans(0);
    GXSetNumTexGens(2);
    GXSetTexCoordGen2(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY, GX_FALSE, GX_PTIDENTITY);
    GXSetTexCoordGen2(GX_TEXCOORD1, GX_TG_MTX2x4, GX_TG_POS, GX_TEXMTX0, GX_FALSE, GX_PTIDENTITY);
    GXEnableTexOffsets(GX_TEXCOORD0, GX_FALSE, GX_TRUE);
    GXSetNumTevStages(2);
    GXSetTevColorIn(GX_TEVSTAGE0, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_TEXC);
    GXSetTevAlphaIn(GX_TEVSTAGE0, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_TEXA);
    GXSetTevColorOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevColorIn(GX_TEVSTAGE1, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_CPREV);
    GXSetTevAlphaIn(GX_TEVSTAGE1, GX_CA_ZERO, GX_CA_TEXA, GX_CA_APREV, GX_CA_ZERO);
    GXSetTevColorOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE1, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_INDEX16);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_F32, 0);
    GXSetArray(GX_VA_POS, ps->posBufs[PSPosBufferIdx], sizeof(Vec));
    GXSetVtxDesc(GX_VA_TEX0, GX_INDEX8);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_U8, 2);
    GXSetArray(GX_VA_TEX0, SnowTexCoords, sizeof(SnowTexCoords[0]));
    GXLoadPosMtxImm(CurViewMtx, GX_PNMTX0);
    GXLoadTexMtxImm(WorldToCourseMapTexMtx, GX_TEXMTX0, GX_MTX2x4);
    PSLoadTexObj(GX_TEXMAP0, 0);
    GXLoadTexObj(&ProjectedOverlayTexObj, GX_TEXMAP1);
    GXSetZCompLoc(GX_FALSE);
    GXSetAlphaCompare(GX_GREATER, 0, GX_AOP_AND, GX_ALWAYS, 255);

    particles = ps->particles;
    perPlayer = ps->desc.maxParticles / NumHumanPlayers;
    start = perPlayer * PlayerWindowToRender;
    count = ps->numToDraw / NumHumanPlayers;
    end = start + count;
    if (NumHumanPlayers == 1) {
        GXSetPointSize(60, GX_TO_ONE - 2);
    } else {
        GXSetPointSize(30, GX_TO_ONE - 2);
    }

    corner = 0;
    GXBegin(GX_POINTS, GX_VTXFMT0, count);
    for (i = start; i < end; i++) {
        GXPosition1x16(particles[i].vtxIdx);
        GXTexCoord1x8(corner);
        corner = (corner + 1) & 3;
    }

    GXSetZCompLoc(GX_TRUE);
    GXSetAlphaCompare(GX_ALWAYS, 0, GX_AOP_AND, GX_ALWAYS, 255);
    GXSetBlendMode(GX_BM_NONE, GX_BL_ONE, GX_BL_ZERO, GX_LO_NOOP);
    GXEnableTexOffsets(GX_TEXCOORD0, GX_FALSE, GX_FALSE);
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
}

void RespawnTumblingParticles(ParticleSystem* ps) {
    PSParticle* p;
    s32 i;
    Vec* positions;
    f32 x;
    f32 y;
    f32 z;
    PAD_STACK(0x10);

    memcpy(ps->posBufs[PSPosBufferIdx], ps->posBufs[PSPosBufferIdx ^ 1], 2 * sizeof(Vec) * ps->desc.maxParticles);
    p = ps->particles;
    positions = ps->posBufs[PSPosBufferIdx];
    x = 100.0f * JetSkis[PlayerWindowToRender].forwardDir.x;
    y = 100.0f * JetSkis[PlayerWindowToRender].forwardDir.y;
    z = 100.0f * JetSkis[PlayerWindowToRender].forwardDir.z;
    for (i = 0; i < ps->desc.maxParticles; i++) {
        if (!p->alive) {
            p->alive = 1;
            p->unk19 = 0;
            positions[p->vtxIdx].x = x + JetSkis[PlayerWindowToRender].position.x;
            positions[p->vtxIdx].y = 50.0f + (y + JetSkis[PlayerWindowToRender].position.y);
            positions[p->vtxIdx].z = z + JetSkis[PlayerWindowToRender].position.z;
            p->velocity.x = rand() % 360;
            p->velocity.y = rand() % 360;
            p->velocity.z = rand() % 360;
            p->unk1C = 0x20;
        }
        p++;
    }
}

// TODO: only the registers of the PlayerWindowToRender and PSPosBufferIdx loads differ (r0/r5 swapped);
// rewrite_search, every order of the jetSki/p/x/z/positions statements, JetSkis[...] without jetSki, the bounds
// written in the compare, and particles[i] indexing didn't help; nor did bound locals (maxX...) set before the loop,
// moving the statements above the wind test, every order of the i/p/positions/jetSki declarations, a player local,
// or 3 minutes of permuter
void MoveTumblingParticles(ParticleSystem* ps) {
    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK
    Vec wind = { 0.0f, 0.0f, 0.0f };
    s32 i;
    PSParticle* p;
    Vec* positions;
    JetSki* jetSki;
    f32 x;
    f32 z;
    PAD_STACK(0x10);

    if (0.0f != WeatherWind.z + (WeatherWind.x + WeatherWind.y)) {
        wind.x = 0.25f * WeatherWind.x;
        wind.y = 0.25f * WeatherWind.y;
        wind.z = 0.25f * WeatherWind.z;
    }
    jetSki = &JetSkis[PlayerWindowToRender];
    p = ps->particles;
    x = jetSki->position.x;
    z = jetSki->position.z;
    positions = ps->posBufs[PSPosBufferIdx];
    for (i = 0; i < ps->desc.maxParticles; i++) {
        p->velocity.x += 3.4f;
        p->velocity.y += 2.8f;
        p->velocity.z += 2.1f;
        positions[p->vtxIdx].x += wind.x;
        positions[p->vtxIdx].y += wind.y;
        positions[p->vtxIdx].z += wind.z;
        if (positions[p->vtxIdx].x > 512.0f + x || positions[p->vtxIdx].x < -512.0f + x
            || positions[p->vtxIdx].z > 512.0f + z || positions[p->vtxIdx].z < -512.0f + z)
        {
            p->alive = 0;
        }
        p++;
    }
    DCStoreRange(ps->posBufs[PSPosBufferIdx], 2 * sizeof(Vec) * ps->desc.maxParticles);
}

// TODO: the original keeps the i % n compare (divw/mullw/subf.) with no branch: the if survived the IR optimizer and
// its body became a no-op only in the backend. The body `p = &particles[i];` is a stand-in that does this (a copy of
// the strength-reduced p into itself); an empty body, a dead store, a self-assignment or `i % n;` drop it all.
// Left: the preheader computes p's start as particles + i * 0x28 (`li i, 0; mulli; add`); ours folds it to
// particles. That start is the IR strength reduction's `particles + i * 0x28` with `i = 0` not propagated into it,
// which happens when the first read of particles[i] in the loop is in a call's arguments (see "Start of the
// pointer" in loop-pointer-steps.md): `MTXRotRad(rotX, 'x', ... * particles[i].velocity.x)` with no p before it
// gives the original's start, but our stand-in needs p assigned first. So the original read particles[i] in
// MTXRotRad's argument, and its if body read neither p nor particles[i] before it; that body is still unknown.
// The declaration order gives the original's saved registers (23 masked wrong lines without it, 26 with it, the
// same with registers masked). Also tried: `i = 0;` before n, `p = particles + i;` in the if,
// `p = &ps->particles[i];`, p stepped with p++ and reset in the if (with or without `p = particles;`); an empty
// inline call, an inline with a dead local, or `;` as the if body drop the compare too.
void DrawTumblingParticles(ParticleSystem* ps) {
    Mtx rotX;
    Mtx rotY;
    Mtx rotZ;
    Mtx m;
    u8 _[0x18]; // TODO: unexplained frame space, like PAD_STACK
    Vec corners[4] = {
        { -5.0f, 5.0f, -5.0f }, { -5.0f, 5.0f, -5.0f }, { 5.0f, 5.0f, 0.0f }, { 0.0f, 0.0f, 0.0f },
    };
    Vec out[4];
    PSParticle* p;
    Vec* positions;
    s32 i;
    s32 n;
    PSParticle* particles;
    PAD_STACK(0x14);

    GXSetCullMode(GX_CULL_NONE);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
    GXSetAlphaCompare(GX_GREATER, 0, GX_AOP_AND, GX_ALWAYS, 0);
    GXSetZCompLoc(GX_FALSE);
    GXSetNumChans(0);
    GXSetNumTexGens(1);
    GXSetNumTevStages(1);
    GXSetTevOp(GX_TEVSTAGE0, GX_REPLACE);
    GXLoadPosMtxImm(CurViewMtx, GX_PNMTX0);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_F32, 0);
    GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_U8, 0);

    n = ps->desc.maxParticles / lbl_802DFB80[CourseId];
    particles = ps->particles;
    positions = ps->posBufs[PSPosBufferIdx];
    for (i = 0; i < ps->desc.maxParticles; i++) {
        p = &particles[i];
        if (i % n == 0) {
            p = &particles[i]; // fabricated: a stand-in for a body that the backend removes, see the TODO
        }
        MTXRotRad(rotX, 'x', (f32)(M_PI / 180.0) * p->velocity.x);
        MTXRotRad(rotY, 'y', (f32)(M_PI / 180.0) * p->velocity.y);
        MTXRotRad(rotZ, 'z', (f32)(M_PI / 180.0) * p->velocity.z);
        PSMTXConcat(rotY, rotX, m);
        PSMTXConcat(rotZ, m, m);
        m[0][3] = positions[p->vtxIdx].x;
        m[1][3] = positions[p->vtxIdx].y;
        m[2][3] = positions[p->vtxIdx].z;
        PSMTXMultVecArray(m, corners, out, 4);
        PSLoadTexObj(GX_TEXMAP0, 1);
        GXBegin(GX_QUADS, GX_VTXFMT0, 4);
        GXPosition3f32(out[0].x, out[0].y, out[0].z);
        GXTexCoord2u8(0, 0);
        GXPosition3f32(out[1].x, out[1].y, out[1].z);
        GXTexCoord2u8(0, 1);
        GXPosition3f32(out[2].x, out[2].y, out[2].z);
        GXTexCoord2u8(1, 1);
        GXPosition3f32(out[3].x, out[3].y, out[3].z);
        GXTexCoord2u8(1, 0);
    }

    GXSetZCompLoc(GX_TRUE);
    GXSetAlphaCompare(GX_ALWAYS, 0, GX_AOP_AND, GX_ALWAYS, 0);
    GXSetBlendMode(GX_BM_NONE, GX_BL_ONE, GX_BL_ZERO, GX_LO_NOOP);
    GXSetCullMode(GX_CULL_FRONT);
}

void SpawnJetSkiSparkleParticles(ParticleSystem* ps) {
    s32 numVerts[5]; // one per mesh: the frames of this and DrawJetSkiSparkleParticles both give 5
    PSParticle* particles;
    Scene* scene;
    Vec* normals;
    s32 i;
    s32 v;
    s32 slot;
    s32 mesh;
    PAD_STACK(4);

    particles = ps->particles;
    scene = JetSkiSparkleQvPerWindow[PlayerWindowToRender].scenePtr;
    normals = ((GeomStruct*)scene->objectPtrArray[0])->nrm.data;
    for (i = 0; i < scene->numObjects; i++) {
        numVerts[i] = ((GeomStruct*)scene->objectPtrArray[i])->numVerts;
    }

    // The first half sits on the vertices of the first mesh that point up
    i = 0;
    v = 0;
    while (i < ps->desc.maxParticles / 2) {
        if (particles[i].alive) {
            i++;
            continue;
        }
        for (; v < numVerts[0]; v++) {
            if (normals[v].y > cosf(75.0f * (f32)(M_PI / 180.0))) {
                break;
            }
        }
        if (v >= numVerts[0]) {
            break;
        }
        if ((rand() & 3) == 0) {
            particles[i].alive = 1;
            particles[i].unk19 = 1;
            particles[i].unk10 = v;
            i++;
        }
        v++;
    }

    // The second half sits on any vertex of the other meshes
    slot = 0;
    i = ps->desc.maxParticles / 2;
    while (i < ps->desc.maxParticles) {
        if (particles[i].alive) {
            i++;
        } else if ((rand() & 3) == 0) {
            mesh = JetSkiSparkleMeshIds[slot];
            particles[i].alive = 1;
            particles[i].unk19 = 1;
            particles[i].unk1A = mesh;
            particles[i].unk10 = rand() % numVerts[mesh];
            slot++;
            slot %= 7;
            i++;
        }
    }
}

void AgeJetSkiSparkleParticles(ParticleSystem* ps) {
    PSParticle* p;
    s32 i;

    p = ps->particles;
    for (i = 0; i < ps->desc.maxParticles; i++) {
        if (p->alive) {
            if (--p->unk19 < 0) {
                p->alive = 0;
            }
        }
        p++;
    }
}

void DrawJetSkiSparkleParticles(ParticleSystem* ps) {
    S16Vec* verts[5]; // the same 5 meshes as numVerts in SpawnJetSkiSparkleParticles
    u8 _[sizeof(Mtx)]; // TODO: an unused Mtx?
    Mtx m;
    Vec* verts0;
    Scene* scene;
    GeomStruct* geom;
    PSParticle* particles;
    Vec* v;
    S16Vec* sv;
    s32 i;
    f32 x;
    f32 y;
    f32 z;
    s16 sx;
    s16 sy;
    s16 sz;

    GXLoadPosMtxImm(CurViewMtx, GX_PNMTX0);
    PSMTXConcat(CurViewMtx, sJetSkiViewPosMtx[PlayerWindowToRender][10], m);
    GXLoadPosMtxImm(m, GX_PNMTX1);
    PSMTXConcat(CurViewMtx, sJetSkiViewPosMtx[PlayerWindowToRender][17], m);
    GXLoadPosMtxImm(m, GX_PNMTX2);
    PSMTXConcat(CurViewMtx, sJetSkiViewPosMtx[PlayerWindowToRender][18], m);
    GXLoadPosMtxImm(m, GX_PNMTX3);
    PSMTXConcat(CurViewMtx, sJetSkiViewPosMtx[PlayerWindowToRender][19], m);
    GXLoadPosMtxImm(m, GX_PNMTX4);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
    GXSetZCompLoc(GX_FALSE);
    GXSetAlphaCompare(GX_GREATER, 0, GX_AOP_AND, GX_ALWAYS, 0);
    PSLoadTexObj(GX_TEXMAP0, 3);
    GXSetNumChans(0);
    GXSetNumTexGens(1);
    GXEnableTexOffsets(GX_TEXCOORD0, GX_FALSE, GX_TRUE);
    GXSetPointSize(48, GX_TO_ONE);
    GXSetNumTevStages(1);
    GXSetTevOp(GX_TEVSTAGE0, GX_REPLACE);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_F32, 0);
    GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_U8, 0);

    scene = JetSkiSparkleQvPerWindow[PlayerWindowToRender].scenePtr;
    for (i = 0; i < scene->numObjects; i++) {
        geom = (GeomStruct*)scene->objectPtrArray[i];
        if (i == 0) {
            verts0 = geom->verts.f32;
        } else {
            verts[i] = geom->verts.s16;
        }
    }

    particles = ps->particles;
    for (i = 0; i < ps->desc.maxParticles / 2; i++) {
        if (particles[i].alive) {
            v = &verts0[particles[i].unk10];
            x = v->x;
            y = v->y;
            z = v->z;
            GXBegin(GX_POINTS, GX_VTXFMT0, 1);
            GXPosition3f32(x, y, z);
            GXTexCoord2u8(0, 0);
        }
    }

    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_S16, 6);
    for (; i < ps->desc.maxParticles; i++) {
        if (particles[i].alive) {
            GXSetCurrentMtx(GXPosMtxIds[particles[i].unk1A]);
            sv = &verts[particles[i].unk1A][particles[i].unk10];
            sx = sv->x;
            sy = sv->y + 0x40;
            sz = sv->z;
            GXBegin(GX_POINTS, GX_VTXFMT0, 1);
            GXPosition3s16(sx, sy, sz);
            GXTexCoord2u8(0, 0);
        }
    }

    GXSetCurrentMtx(GX_PNMTX0);
    GXEnableTexOffsets(GX_TEXCOORD0, GX_FALSE, GX_FALSE);
    GXSetPointSize(6, GX_TO_ONE);
    GXSetBlendMode(GX_BM_NONE, GX_BL_ONE, GX_BL_ZERO, GX_LO_NOOP);
    GXSetZCompLoc(GX_TRUE);
    GXSetAlphaCompare(GX_ALWAYS, 0, GX_AOP_AND, GX_ALWAYS, 0);
}

void LaunchPSFireworkShells(ParticleSystem* ps) {
    Vec forward;
    Vec up;
    Vec side;
    PSParticle* particles;
    s32 i;
    Vec* positions;
    s32 launched;
    s32 count;
    PAD_STACK(4);

    memcpy(ps->posBufs[PSPosBufferIdx], ps->posBufs[PSPosBufferIdx ^ 1], 2 * sizeof(Vec) * ps->desc.maxParticles);
    if (PSFireworkLaunchTimer > 0) {
        PSFireworkLaunchTimer--;
        return;
    }
    forward.x = Cameras[0].camForward.x;
    forward.y = Cameras[0].camForward.y;
    forward.z = Cameras[0].camForward.z;
    up.x = Cameras[0].camUp.x;
    up.y = Cameras[0].camUp.y;
    up.z = Cameras[0].camUp.z;
    PSVECCrossProduct(&forward, &up, &side);
    if (0.0f == side.x + side.z) {
        side = up;
    }
    side.y = 0.0f;
    PSVECNormalize(&side, &side);
    forward.y = 0.0f;
    PSVECNormalize(&forward, &forward);

    particles = ps->particles;
    positions = ps->posBufs[PSPosBufferIdx];
    count = rand() & 3;
    launched = 0;
    for (i = 0; i < ps->desc.maxParticles; i++) {
        if (!particles[i].alive) {
            particles[i].alive = 1;
            particles[i].unk19 = 1;
            particles[i].unk1A = rand() & 7;
            positions[particles[i].vtxIdx].x = forward.x * ((f32)(s32)(rand() & 0x3FF) + 1024.0f) + side.x * ((f32)(s32)(rand() & 0x3FF) - 512.0f);
            positions[particles[i].vtxIdx].y = 0.0f;
            positions[particles[i].vtxIdx].z = forward.z * ((f32)(s32)(rand() & 0x3FF) + 1024.0f) + side.z * ((f32)(s32)(rand() & 0x3FF) - 512.0f);
            particles[i].velocity.x = 0.0f;
            particles[i].velocity.y = (s32)((rand() & 0xF) + 12);
            particles[i].velocity.z = 0.0f;
            particles[i].unk10 = (rand() & 0xF) + 16;
            launched++;
            if (launched >= count) {
                break;
            }
        }
    }
    PSFireworkLaunchTimer = 60;
}

void UpdatePSFireworks(ParticleSystem* ps) {
    PSParticle* particles;
    s32 i;
    s32 j;
    Vec* positions;
    s32 n;

    particles = ps->particles;
    positions = ps->posBufs[PSPosBufferIdx];
    for (i = 0; i < ps->desc.maxParticles; i++) {
        if (particles[i].alive) {
            positions[particles[i].vtxIdx].x += particles[i].velocity.x;
            positions[particles[i].vtxIdx].y += particles[i].velocity.y;
            positions[particles[i].vtxIdx].z += particles[i].velocity.z;
            particles[i].velocity.x += PSFireworkGravity.x;
            particles[i].velocity.y += PSFireworkGravity.y;
            particles[i].velocity.z += PSFireworkGravity.z;
            particles[i].unk10--;
            if (particles[i].unk10 <= 0) {
                particles[i].alive = 0;
                if (particles[i].unk19 == 1) {
                    n = 0;
                    j = i + 1;
                    for (; j < ps->desc.maxParticles; j++) {
                        if (!particles[j].alive) {
                            particles[j].alive = 1;
                            particles[j].unk19 = 0;
                            particles[j].unk1A = particles[i].unk1A;
                            positions[particles[j].vtxIdx].x = positions[particles[i].vtxIdx].x;
                            positions[particles[j].vtxIdx].y = positions[particles[i].vtxIdx].y;
                            positions[particles[j].vtxIdx].z = positions[particles[i].vtxIdx].z;
                            particles[j].velocity.x = (s32)((rand() & 0xF) - 8);
                            particles[j].velocity.y = (s32)(rand() & 0xF);
                            particles[j].velocity.z = (s32)((rand() & 0xF) - 8);
                            particles[j].unk10 = (rand() & 0xF) + 8;
                            n++;
                            if (n >= 32) {
                                break;
                            }
                        }
                    }
                }
            }
        }
    }
    DCStoreRange(ps->posBufs[PSPosBufferIdx], 2 * sizeof(Vec) * ps->desc.maxParticles);
}

void DrawPSFireworks(ParticleSystem* ps) {
    Mtx trans;
    Mtx m;
    PSParticle* p;
    s32 i;
    PAD_STACK(4);

    ps->numToDraw = ps->desc.maxParticles;
    MTXTrans(trans, JetSkis[0].position.x, 0.0f, JetSkis[0].position.z);
    PSMTXConcat(CurViewMtx, trans, m);
    GXLoadPosMtxImm(m, GX_PNMTX0);
    GXSetZMode(GX_TRUE, GX_LESS, GX_FALSE);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
    PSLoadTexObj(GX_TEXMAP0, 5);
    GXSetPointSize(24, GX_TO_ONE);
    GXSetNumChans(1);
    GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_REG, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetNumTexGens(1);
    GXEnableTexOffsets(GX_TEXCOORD0, GX_FALSE, GX_TRUE);
    GXSetNumTevStages(1);
    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
    GXSetTevOp(GX_TEVSTAGE0, GX_MODULATE);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_INDEX16);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_F32, 0);
    GXSetArray(GX_VA_POS, ps->posBufs[PSPosBufferIdx], sizeof(Vec));
    GXSetVtxDesc(GX_VA_CLR0, GX_INDEX8);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_CLR0, GX_CLR_RGBA, GX_RGBA8, 0);
    GXSetArray(GX_VA_CLR0, PSFireworkColors, sizeof(GXColor));
    GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_U8, 0);

    p = ps->particles;
    for (i = 0; i < ps->numToDraw; i++) {
        if (p->alive) {
            GXBegin(GX_POINTS, GX_VTXFMT0, 1);
            GXPosition1x16(p->vtxIdx);
            GXColor1x8(p->unk1A);
            GXTexCoord2u8(0, 0);
        }
        p++;
    }

    GXEnableTexOffsets(GX_TEXCOORD0, GX_FALSE, GX_FALSE);
    GXSetPointSize(6, GX_TO_ONE);
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
}

void InitSplashParticles(ParticleSystem* ps) {
    Vec pos;
    Vec* positions;
    PSParticle* particles;
    GXColor* colors;
    s32 i;
    f32 spread;

    ps->numToDraw = ps->desc.maxParticles * ps->params.x;
    ps->drawFraction = ps->params.x;
    if (ps->numToDraw < 1) {
        ps->numToDraw = 1;
        ps->drawFraction = 1.0f / ps->desc.maxParticles;
    }
    positions = ps->posBufs[PSPosBufferIdx];
    pos = ps->pos;
    particles = ps->particles;
    colors = ps->colorBufs[PSPosBufferIdx];
    for (i = 0; i < ps->numToDraw; i++) {
        positions[i].x = pos.x;
        positions[i].y = pos.y;
        positions[i].z = pos.z;
        if (i > 0) {
            spread = ps->params.z;
            positions[i].x += 1.4f * ((f32)(s32)(rand() % (s32)spread) - spread / 2.0f);
            spread = ps->params.z;
            positions[i].z += 1.4f * ((f32)(s32)(rand() % (s32)spread) - spread / 2.0f);
        }
        particles[i].velocity.x = 0.0f;
        particles[i].velocity.y = 0.0f;
        particles[i].velocity.z = 0.0f;
        particles[i].unk19 = (rand() & 7) + 16;
        particles[i].size = 10.0f;
        particles[i].unk10 = (s32)ps->params.z + rand() % (s32)ps->params.y;
        colors[i].a = 255;
        particles[i].alive = 1;
    }
}

void CopyPrevSplashParticleBufs(ParticleSystem* ps) {
    memcpy(ps->posBufs[PSPosBufferIdx], ps->posBufs[PSPosBufferIdx ^ 1], 2 * sizeof(Vec) * ps->numToDraw);
    memcpy(ps->colorBufs[PSPosBufferIdx], ps->colorBufs[PSPosBufferIdx ^ 1], ps->numToDraw * sizeof(GXColor));
}

void UpdateSplashParticles(ParticleSystem* ps) {
    PSParticle* particles;
    GXColor* colors;
    Vec* positions;
    s32 i;
    PAD_STACK(8);

    particles = ps->particles;
    positions = ps->posBufs[PSPosBufferIdx];
    colors = ps->colorBufs[PSPosBufferIdx];
    for (i = 0; i < ps->numToDraw; i++) {
        if (particles[i].alive) {
            particles[i].size += 0.1f * ((f32)particles[i].unk10 - particles[i].size);
            if (colors[i].a - 4 > 0) {
                colors[i].a -= 4;
            } else {
                particles[i].alive = 0;
                ps->numDead++;
            }
            positions[i].y += particles[i].velocity.y;
            particles[i].velocity.y -= 0.5f;
        }
    }
    DCStoreRange(positions, 2 * sizeof(Vec) * ps->numToDraw);
    DCStoreRange(colors, ps->numToDraw * sizeof(GXColor));
    if (ps->numDead == ps->numToDraw) {
        ps->numDead = ps->desc.maxParticles;
    }
    PSFreeIfFinished(ps);
}

void DrawSplashParticles(ParticleSystem* ps) {
    Mtx scale;
    Mtx billboard;
    Mtx m;
    Vec corners[4] = {
        { -1.0f, 1.0f, 0.0f }, { -1.0f, -1.0f, 0.0f }, { 1.0f, -1.0f, 0.0f }, { 1.0f, 1.0f, 0.0f },
    };
    Vec out[4];
    PSParticle* particles;
    Vec* positions;
    GXColor* colors;
    s32 i;

    particles = ps->particles;
    positions = ps->posBufs[PSPosBufferIdx];
    colors = ps->colorBufs[PSPosBufferIdx];
    GXSetZMode(GX_TRUE, GX_LESS, GX_FALSE);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_NOOP);
    GXSetNumChans(1);
    GXSetChanCtrl(GX_COLOR0A0, GX_FALSE, GX_SRC_REG, GX_SRC_VTX, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    GXSetNumTexGens(1);
    GXSetTexCoordGen2(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY, GX_FALSE, GX_PTIDENTITY);
    GXSetNumTevStages(1);
    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
    GXSetTevOp(GX_TEVSTAGE0, GX_MODULATE);
    PSLoadTexObj(GX_TEXMAP0, 4);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XYZ, GX_F32, 0);
    GXSetVtxDesc(GX_VA_CLR0, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_CLR0, GX_CLR_RGBA, GX_RGBA8, 0);
    GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_U8, 7);
    PSMTXTranspose(CurViewMtx, billboard);
    GXLoadPosMtxImm(CurViewMtx, GX_PNMTX0);

    for (i = 0; i < ps->numToDraw; i++) {
        if (particles[i].alive) {
            MTXScale(scale, particles[i].size, particles[i].size, 1.0f);
            PSMTXConcat(billboard, scale, m);
            m[0][3] = positions[i].x;
            m[1][3] = positions[i].y;
            m[2][3] = positions[i].z;
            PSMTXMultVecArray(m, corners, out, 4);
            GXBegin(GX_QUADS, GX_VTXFMT0, 4);
            GXPosition3f32(out[0].x, out[0].y, out[0].z);
            GXColor4u8(255, 255, 255, colors[i].a);
            GXTexCoord2u8(0, 0);
            GXPosition3f32(out[1].x, CurrentWaterLevel - 20, out[1].z);
            GXColor4u8(255, 255, 255, colors[i].a);
            GXTexCoord2u8(0, 128.0f - 128.0f * (CurrentWaterLevel - 20 - out[2].y) / (2.0f * particles[i].size));
            GXPosition3f32(out[2].x, CurrentWaterLevel - 20, out[2].z);
            GXColor4u8(255, 255, 255, colors[i].a);
            GXTexCoord2u8(128, 128.0f - 128.0f * (CurrentWaterLevel - 20 - out[2].y) / (2.0f * particles[i].size));
            GXPosition3f32(out[3].x, out[3].y, out[3].z);
            GXColor4u8(255, 255, 255, colors[i].a);
            GXTexCoord2u8(128, 0);
        }
    }

    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
}
