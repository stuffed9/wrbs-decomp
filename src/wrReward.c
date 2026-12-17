#include <dolphin.h>
#include <charPipeline/texPalette.h>
#include <placeholder.h>
#include <wr/filecontents.h>
#include <wr/gamekind.h>
#include <wr/jetski.h>
#include <wr/quickview.h>
#include <wr/soundstack.h>
#include <wr/wrEffects.h>
#include <wr/wrjetski.h>
#include <wr/wrJetSkiCpu.h>
#include <wr/wrMain.h>
#include <musyx.h>
#include <wr/wrMusic.h>
#include <wr/wrRace.h>
#include <wr/wrRaceSfx.h>
#include <wr/wrReplay.h>
#include <wr/wrReward.h>
#include <wr/wrSound.h>
#include <wr/wrSoundQueue.h>
#include <wr/wrTransition.h>
#include <version.h>

// Reward screen shown after a championship: the podium (3rd, 2nd, 1st place characters) with
// announcer voice lines, or the "championship lost" screen. The overlay draws the texts from a TPL.

// Frame at which each reward step starts, by difficulty (5 steps), and when the lost screen ends
#if VERSION == VERSION_PAL
// The same times at 25 frames a second, rounded
u32 RewardStepFrames[3][5] = {
    { 375, 525, 750, 1013, 1150 },
    { 375, 525, 750, 1013, 1150 },
    { 375, 525, 750, 1013, 1150 },
};
u32 RewardLostStepFrames[3][2] = {
    { 125, 500 },
    { 125, 500 },
    { 125, 500 },
};
#else
u32 RewardStepFrames[3][5] = {
    { 450, 630, 900, 1215, 1380 },
    { 450, 630, 900, 1215, 1380 },
    { 450, 630, 900, 1215, 1380 },
};
u32 RewardLostStepFrames[3][2] = {
    { 150, 600 },
    { 150, 600 },
    { 150, 600 },
};
#endif

// Global .sbss comes out in reverse declaration order
s32 RewardOverlayStep;
u8 RewardOverlayAlpha;
s32 RewardOverlayPodiumRank;
s32 RewardOverlayPhaseTimer;
s32 RewardOverlayFadePhase;
TEXPalettePtr RewardOverlayTexFile;
u8 NewBestChampRank;
u32* RewardStepFrameTable;
s32 RewardStepCount;
s8 PodiumCharacters[3];
s32 SavedPlayerAccelSpeed;
s32 SavedPlayerLooseTight;
s32 SavedPlayerColorIdx;
s32 SavedPlayerCharacter;

static void RewardOverlayFree(void);
static void RewardOverlayUpdate(void);
static void RewardOverlayDrawQuad(s32 x, s32 y, s32 w, s32 h);

void RewardStateInit(void) {
    s16 i;
    s16 j;
    s32 character;
    s32 c;
    s32 k;

    for (i = 0; i < 8; i++) {
        if (ChampionshipStandings[GameKind.difficulty][i] <= 2) {
            PodiumCharacters[ChampionshipStandings[GameKind.difficulty][i]] = JetSkis[i].character;
        }
    }
    SavedPlayerCharacter = JetSkis[0].character;
    SavedPlayerColorIdx = JetSkis[0].customColorIdx;
    SavedPlayerLooseTight = JetSkis[0].looseTight;
    SavedPlayerAccelSpeed = JetSkis[0].accelSpeed;
    RaceStateInit();
    RaceControlModeMaybe = 0;
    if (ChampionshipLost != 0) {
#if VERSION >= VERSION_USA
        PlayMusicStream(0x1E, -1, 0, 1);
#else
        PlayMusicStream(0x1D, -1, 0, 1);
#endif
        RewardStepFrameTable = RewardLostStepFrames[CourseDifficulty];
        RewardStepCount = 1;
    } else {
        PlayMusicStream(0x18, -1, 0, 0);
        QueueVoiceSfx(0x2C, GameKind.difficulty, 0xFFFF, FRAMES_PER_SEC * RewardVoiceLineTimes[CourseId][0], 0, 0x14);
        RewardStepFrameTable = RewardStepFrames[CourseDifficulty];
        RewardStepCount = 4;
        for (j = 2; j >= 0; j--) {
            PAD_STACK(8);
            k = 2 - j;
            c = PodiumCharacters[j];
            character = c;
            if ((u32)c >= 8) {
                character = 7;
            }
            QueueVoiceSfx(0x2D, j, 0xFFFE - k * 2, FRAMES_PER_SEC * RewardVoiceLineTimes[CourseId][k * 2 + 2], 0, 0x14);
            QueueVoiceSfx(CharacterNameVoices[character], 0, 0xFFFD - k * 2, FRAMES_PER_SEC * RewardVoiceLineTimes[CourseId][k * 2 + 3], 0, 0x14);
        }
        QueueVoiceSfx(0x2E, 0, 0xFFF7, FRAMES_PER_SEC * RewardVoiceLineTimes[CourseId][8], 0, 0x14);
    }
    sndVolume(0, 0, 4);
}

void RewardStateEnd(void) {
    WeatherOrRaceIndex = 0;
    DefaultStateEnd();
    RewardOverlayFree();
    JetSkis[0].character = SavedPlayerCharacter;
    JetSkis[0].customColorIdx = SavedPlayerColorIdx;
    JetSkis[0].looseTight = SavedPlayerLooseTight;
    JetSkis[0].accelSpeed = SavedPlayerAccelSpeed;
    sndSilence();
    MenuMusicTrackIdMaybe = 0;
}

void RewardStateUpdate(void) {
    s16 prevShotIndex = CurrentShotIndex[0];

    RaceStateUpdate();
    RewardOverlayUpdate();
    if (FireworksActive != 0 && prevShotIndex != CurrentShotIndex[0] && CurrentShotIndex[0] == 1) {
        sndFXAssignVolGroup2FXId(0xCF, 0xFE);
        PlaySfx(0xCF, 0x54, 0x40);
        sndFXAssignVolGroup2FXId(0xCF, 4);
    }
    if (NextGameState == 0xA && GameStateFrameCounter >= RewardStepFrameTable[RewardStepCount]) {
        if (CourseDifficulty == 2 && ChampionshipLost == 0) {
            GameStateAfterTransition = 0xC;
        } else {
            GameStateAfterTransition = 0;
        }
        ScreenTransitionFlags = 0x40000000;
        TransitionStateMaybe = 0xC;
        if (ChampionshipLost != 0) {
            FadeOutMusic(0xF);
        }
    }
}

void RewardStateDraw(void) {
    DefaultStateDraw();
}

void RewardOverlayInit(void) {
    RewardOverlayTexFile = courseEnvFileContents[11].addr;
    UnpackTexPalette(RewardOverlayTexFile);
    RewardOverlayFadePhase = 0;
    RewardOverlayPodiumRank = 0;
    RewardOverlayPhaseTimer = 0;
    RewardOverlayStep = 0;
}

static void RewardOverlayFree(void) {
    if (courseEnvFileContents[11].addr != NULL) {
        OSFreeToHeap(__OSCurrHeap, courseEnvFileContents[11].addr);
    }
    courseEnvFileContents[11].addr = NULL;
    RewardOverlayTexFile = NULL;
}

static void RewardOverlayUpdate(void) {
    s32 step = RewardOverlayStep;

    if (step < RewardStepCount && GameStateFrameCounter == RewardStepFrameTable[step]) {
        RewardOverlayStep = step + 1;
        RewardOverlayFadePhase = 1;
        RewardOverlayPhaseTimer = 0;
        RewardOverlayPodiumRank = 2 - step;
        if (RewardOverlayStep == RewardStepCount) {
            sndVolume(0, 500, 0xFE);
        }
    }
    if (RewardOverlayFadePhase != 0) {
        RewardOverlayPhaseTimer++;
        switch (RewardOverlayFadePhase) {
        case 1:
            if (RewardOverlayPhaseTimer > 5) {
                RewardOverlayFadePhase++;
                RewardOverlayPhaseTimer = 0;
            }
            RewardOverlayAlpha = RewardOverlayPhaseTimer * 255 / 5;
            return;
        case 2:
            if (RewardOverlayPhaseTimer > 10) {
                RewardOverlayFadePhase++;
                RewardOverlayPhaseTimer = 0;
            }
            RewardOverlayAlpha = RewardOverlayPhaseTimer * 255 / 10;
            return;
        case 3:
            RewardOverlayAlpha = 255;
            if (RewardOverlayStep < RewardStepCount && RewardOverlayPhaseTimer > 90) {
                RewardOverlayFadePhase++;
                RewardOverlayPhaseTimer = 0;
                RewardOverlayAlpha = 0;
                return;
            }
            break;
        case 4:
            if (RewardOverlayPhaseTimer > 15) {
                RewardOverlayFadePhase = 0;
                RewardOverlayPhaseTimer = 0;
            }
            RewardOverlayAlpha = RewardOverlayPhaseTimer * 255 / 15;
            break;
        }
    }
}

void RewardOverlayDraw(void) {
    GXColor color;
    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK
    GXTexObj lostTex;
    GXTexObj podiumTex;
    GXTexObj placeTex;
    GXTexObj texC;
    GXTexObj texD;
    GXTexObj texE;
    GXTexObj texF;

    if (RewardOverlayFadePhase == 0) {
        return;
    }
    GXSetProjection(ScreenOrthoProjMtx, GX_ORTHOGRAPHIC);
    GXLoadPosMtxImm(IdentityMtx, GX_PNMTX0);
    GXSetBlendMode(GX_BM_BLEND, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_CLEAR);
    GXSetCullMode(GX_CULL_NONE);
    GXSetZMode(GX_FALSE, GX_ALWAYS, GX_FALSE);
    GXSetZCompLoc(GX_TRUE);
    GXSetAlphaCompare(GX_GREATER, 0, GX_AOP_AND, GX_GREATER, 0);
    GXClearVtxDesc();
    GXSetVtxDesc(GX_VA_POS, GX_DIRECT);
    GXSetVtxDesc(GX_VA_TEX0, GX_DIRECT);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_POS, GX_POS_XY, GX_S16, 0);
    GXSetVtxAttrFmt(GX_VTXFMT0, GX_VA_TEX0, GX_TEX_ST, GX_F32, 0);
    GXSetNumChans(1);
    GXSetChanCtrl(GX_COLOR0A0, GX_DISABLE, GX_SRC_REG, GX_SRC_REG, GX_LIGHT_NULL, GX_DF_NONE, GX_AF_NONE);
    color.b = 255;
    color.g = 255;
    color.r = 255;
    color.a = RewardOverlayAlpha;
    GXSetChanMatColor(GX_COLOR0A0, color);
    GXSetNumTexGens(1);
    GXSetNumTevStages(1);
    GXSetTevOrder(GX_TEVSTAGE0, GX_TEXCOORD0, GX_TEXMAP0, GX_COLOR0A0);
    switch (RewardOverlayFadePhase) {
    case 1:
        GXSetTevColorIn(GX_TEVSTAGE0, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ONE);
        GXSetTevAlphaIn(GX_TEVSTAGE0, GX_CA_ZERO, GX_CA_TEXA, GX_CA_RASA, GX_CA_ZERO);
        break;
    case 2:
        GXSetTevColorIn(GX_TEVSTAGE0, GX_CC_ONE, GX_CC_TEXC, GX_CC_RASA, GX_CC_ZERO);
        GXSetTevAlphaIn(GX_TEVSTAGE0, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_TEXA);
        break;
    case 3:
        GXSetTevColorIn(GX_TEVSTAGE0, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_TEXC);
        GXSetTevAlphaIn(GX_TEVSTAGE0, GX_CA_ZERO, GX_CA_ZERO, GX_CA_ZERO, GX_CA_TEXA);
        break;
    case 4:
        GXSetTevColorIn(GX_TEVSTAGE0, GX_CC_ZERO, GX_CC_ZERO, GX_CC_ZERO, GX_CC_TEXC);
        GXSetTevAlphaIn(GX_TEVSTAGE0, GX_CA_TEXA, GX_CA_ZERO, GX_CA_RASA, GX_CA_ZERO);
        break;
    }
    GXSetTevColorOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTevAlphaOp(GX_TEVSTAGE0, GX_TEV_ADD, GX_TB_ZERO, GX_CS_SCALE_1, GX_TRUE, GX_TEVPREV);
    GXSetTexCoordGen2(GX_TEXCOORD0, GX_TG_MTX2x4, GX_TG_TEX0, GX_IDENTITY, GX_FALSE, GX_PTIDENTITY);
    if (ChampionshipLost != 0) {
        TEXGetGXTexObjFromPalette(RewardOverlayTexFile, &lostTex, 14);
        GXLoadTexObj(&lostTex, GX_TEXMAP0);
        RewardOverlayDrawQuad(0x131, 0x83, GXGetTexObjWidth(&lostTex), GXGetTexObjHeight(&lostTex));
    } else if (RewardOverlayStep <= 3) {
        TEXGetGXTexObjFromPalette(RewardOverlayTexFile, &podiumTex, PodiumCharacters[RewardOverlayPodiumRank]);
        TEXGetGXTexObjFromPalette(RewardOverlayTexFile, &placeTex, RewardOverlayPodiumRank + 8);
        GXLoadTexObj(&podiumTex, GX_TEXMAP0);
        RewardOverlayDrawQuad(0xF9, 0x161, GXGetTexObjWidth(&podiumTex), GXGetTexObjHeight(&podiumTex));
        GXLoadTexObj(&placeTex, GX_TEXMAP0);
        RewardOverlayDrawQuad(0x86, 0x148, GXGetTexObjWidth(&placeTex), GXGetTexObjHeight(&placeTex));
    } else {
        TEXGetGXTexObjFromPalette(RewardOverlayTexFile, &texC, 11);
        TEXGetGXTexObjFromPalette(RewardOverlayTexFile, &texD, 12);
        GXLoadTexObj(&texC, GX_TEXMAP0);
        RewardOverlayDrawQuad(0, 0x30, GXGetTexObjWidth(&texC), GXGetTexObjHeight(&texC));
        if (CourseDifficulty != 2) {
            GXLoadTexObj(&texD, GX_TEXMAP0);
            RewardOverlayDrawQuad(0xDD, 0x91, GXGetTexObjWidth(&texD), GXGetTexObjHeight(&texD));
            TEXGetGXTexObjFromPalette(RewardOverlayTexFile, &texE, 13);
            GXLoadTexObj(&texE, GX_TEXMAP0);
            RewardOverlayDrawQuad(0, 0x172, GXGetTexObjWidth(&texE), GXGetTexObjHeight(&texE));
        } else {
            switch (ChampionshipStandings[CourseDifficulty][0]) {
            case 0:
                TEXGetGXTexObjFromPalette(RewardOverlayTexFile, &texE, 15);
                TEXGetGXTexObjFromPalette(RewardOverlayTexFile, &texF, 16);
                break;
            case 1:
                TEXGetGXTexObjFromPalette(RewardOverlayTexFile, &texE, 17);
                TEXGetGXTexObjFromPalette(RewardOverlayTexFile, &texF, 18);
                break;
            default:
                TEXGetGXTexObjFromPalette(RewardOverlayTexFile, &texE, 19);
                TEXGetGXTexObjFromPalette(RewardOverlayTexFile, &texF, 20);
                break;
            }
            if (NewBestChampRank != 0) {
                GXLoadTexObj(&texD, GX_TEXMAP0);
                RewardOverlayDrawQuad(0xDD, 0x73, GXGetTexObjWidth(&texD), GXGetTexObjHeight(&texD));
                GXLoadTexObj(&texE, GX_TEXMAP0);
                RewardOverlayDrawQuad(0, 0x140, GXGetTexObjWidth(&texE), GXGetTexObjHeight(&texE));
                GXLoadTexObj(&texF, GX_TEXMAP0);
                RewardOverlayDrawQuad(0, 0x172, GXGetTexObjWidth(&texF), GXGetTexObjHeight(&texF));
            } else {
                GXLoadTexObj(&texD, GX_TEXMAP0);
                RewardOverlayDrawQuad(0xDD, 0x91, GXGetTexObjWidth(&texD), GXGetTexObjHeight(&texD));
                GXLoadTexObj(&texE, GX_TEXMAP0);
                RewardOverlayDrawQuad(0, 0x172, GXGetTexObjWidth(&texE), GXGetTexObjHeight(&texE));
            }
        }
    }
    GXSetCullMode(GX_CULL_FRONT);
    GXSetBlendMode(GX_BM_NONE, GX_BL_SRCALPHA, GX_BL_INVSRCALPHA, GX_LO_CLEAR);
    GXSetZMode(GX_TRUE, GX_LESS, GX_TRUE);
    GXSetAlphaCompare(GX_ALWAYS, 0, GX_AOP_AND, GX_ALWAYS, 0);
}

static void RewardOverlayDrawQuad(s32 x, s32 y, s32 w, s32 h) {
    GXBegin(GX_QUADS, GX_VTXFMT0, 4);
    GXPosition2s16(x, y);
    GXTexCoord2f32(0.0f, 0.0f);
    GXPosition2s16(x, y + h);
    GXTexCoord2f32(0.0f, 1.0f);
    GXPosition2s16(x + w, y + h);
    GXTexCoord2f32(1.0f, 1.0f);
    GXPosition2s16(x + w, y);
    GXTexCoord2f32(1.0f, 0.0f);
}
