#include <dolphin.h>
#include <charPipeline/texPalette.h>

// Reward screen shown after a championship: the podium (3rd, 2nd, 1st place characters) with
// announcer voice lines, or the "championship lost" screen. The overlay draws the texts from a TPL.

typedef struct FileContents {
    void* addr;
    u32 length;
} FileContents;

typedef struct JetSki {
    u8 unk0[0xCD8];
    s32 unkCD8;
    s32 unkCDC;
    s32 unkCE0;
    u8 unkCE4[0x1170 - 0xCE4];
    s32 unk1170;
    u8 unk1174[0x119C - 0x1174];
} JetSki;

typedef struct GameKindInfo {
    u8 unk0[0xA];
    s16 unkA;
    u8 unkC[0x14 - 0xC];
} GameKindInfo;

extern GameKindInfo GameKind;
extern JetSki JetSkis[];
extern FileContents courseEnvFileContents[];
extern Mtx44 lbl_803462F4; // orthographic projection for the HUD
extern Mtx lbl_802500D0;
extern s16 CourseId;
extern s16 CourseDifficulty;
extern s16 ChampionshipLost;
extern s16 RaceControlModeMaybe;
extern s16 WeatherOrRaceIndex;
extern s16 CurrentShotIndex[];
extern s16 TransitionStateMaybe;
extern s32 NextGameState;
extern s32 lbl_80690FF0;
extern s32 FireworksActive;
extern u32 GameStateFrameCounter;
extern u32 ScreenTransitionFlags;
extern s8 MenuMusicTrackIdMaybe;

// Frame at which each reward step starts, by difficulty (5 steps), and when the lost screen ends
u32 lbl_802E4CA8[3][5] = {
    { 0x1C2, 0x276, 0x384, 0x4BF, 0x564 },
    { 0x1C2, 0x276, 0x384, 0x4BF, 0x564 },
    { 0x1C2, 0x276, 0x384, 0x4BF, 0x564 },
};
u32 lbl_802E4CE4[3][2] = {
    { 0x96, 0x258 },
    { 0x96, 0x258 },
    { 0x96, 0x258 },
};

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
s32 lbl_80691A4C;
s32 lbl_80691A48;
s32 lbl_80691A44;
s32 lbl_80691A40;

// Announcer voice lines per course (seconds), and per character
extern f32 lbl_8016E870[][9];
extern s32 lbl_8016DD08[];
extern s16 lbl_80632B10[][8];

void PlayMusicStream(s32 stream, s32 a, s32 b, s32 flags);
void FadeOutMusic(s32 frames);
void QueueVoiceSfx(u32 fxId, u16 sndFlag0Value, u16 priority, u16 delay, u16 timeout, u32 flags);
u32 PlaySfx(u16 fxId, s16 volume, u8 pan);
void SndVolume(s32 a, s32 b, s32 c);
void SndSilence(void);
void SndFXAssignVolGroup2FXId(s32 fxId, s32 group);
void RaceStateInit(JetSki* jetSkis);
void RaceStateUpdate(s16* shotIndex);
void DefaultStateEnd(void);
void DefaultStateDraw(void);
void UnpackTexPalette(TEXPalettePtr pal);

static void RewardOverlayFree(void);
static void RewardOverlayUpdate(void);
static void RewardOverlayDrawQuad(s32 x, s32 y, s32 w, s32 h);

// TODO: registers and frame differ (ours 8 bytes smaller, JetSkis base kept in r4, saved registers rotated)
void RewardStateInit(void) {
    s16 i;
    s16 j;
    s8 character;

    for (i = 0; i < 8; i++) {
        if (lbl_80632B10[GameKind.unkA][i] <= 2) {
            PodiumCharacters[lbl_80632B10[GameKind.unkA][i]] = JetSkis[i].unkCD8;
        }
    }
    lbl_80691A40 = JetSkis[0].unkCD8;
    lbl_80691A44 = JetSkis[0].unk1170;
    lbl_80691A48 = JetSkis[0].unkCDC;
    lbl_80691A4C = JetSkis[0].unkCE0;
    RaceStateInit(JetSkis);
    RaceControlModeMaybe = 0;
    if (ChampionshipLost != 0) {
        PlayMusicStream(0x1E, -1, 0, 1);
        RewardStepCount = 1;
        RewardStepFrameTable = lbl_802E4CE4[CourseDifficulty];
    } else {
        PlayMusicStream(0x18, -1, 0, 0);
        QueueVoiceSfx(0x2C, GameKind.unkA, 0xFFFF, 30.0f * lbl_8016E870[CourseId][0], 0, 0x14);
        RewardStepCount = 4;
        RewardStepFrameTable = lbl_802E4CA8[CourseDifficulty];
        for (j = 2; j >= 0; j--) {
            character = PodiumCharacters[j];
            if ((u32)character >= 8) {
                character = 7;
            }
            QueueVoiceSfx(0x2D, j, 0xFFFE - (2 - j) * 2, 30.0f * lbl_8016E870[CourseId][(2 - j) * 2 + 2], 0, 0x14);
            QueueVoiceSfx(lbl_8016DD08[character], 0, 0xFFFD - (2 - j) * 2,
                          30.0f * lbl_8016E870[CourseId][(2 - j) * 2 + 3], 0, 0x14);
        }
        QueueVoiceSfx(0x2E, 0, 0xFFF7, 30.0f * lbl_8016E870[CourseId][8], 0, 0x14);
    }
    SndVolume(0, 0, 4);
}

void RewardStateEnd(void) {
    WeatherOrRaceIndex = 0;
    DefaultStateEnd();
    RewardOverlayFree();
    JetSkis[0].unkCD8 = lbl_80691A40;
    JetSkis[0].unk1170 = lbl_80691A44;
    JetSkis[0].unkCDC = lbl_80691A48;
    JetSkis[0].unkCE0 = lbl_80691A4C;
    SndSilence();
    MenuMusicTrackIdMaybe = 0;
}

// TODO: the original passes the CurrentShotIndex address in r3 without an extra mr
void RewardStateUpdate(void) {
    s16 prevShotIndex = CurrentShotIndex[0];

    RaceStateUpdate(CurrentShotIndex);
    RewardOverlayUpdate();
    if (FireworksActive != 0 && prevShotIndex != CurrentShotIndex[0] && CurrentShotIndex[0] == 1) {
        SndFXAssignVolGroup2FXId(0xCF, 0xFE);
        PlaySfx(0xCF, 0x54, 0x40);
        SndFXAssignVolGroup2FXId(0xCF, 4);
    }
    if (NextGameState == 0xA && GameStateFrameCounter >= RewardStepFrameTable[RewardStepCount]) {
        if (CourseDifficulty == 2 && ChampionshipLost == 0) {
            lbl_80690FF0 = 0xC;
        } else {
            lbl_80690FF0 = 0;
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

// TODO: case 3 uses r3/r0 the other way round for the zero and the incremented phase
static void RewardOverlayUpdate(void) {
    s32 step = RewardOverlayStep;

    if (step < RewardStepCount && GameStateFrameCounter == RewardStepFrameTable[step]) {
        RewardOverlayStep = step + 1;
        RewardOverlayFadePhase = 1;
        RewardOverlayPhaseTimer = 0;
        RewardOverlayPodiumRank = 2 - step;
        if (RewardOverlayStep == RewardStepCount) {
            SndVolume(0, 500, 0xFE);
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
                RewardOverlayPhaseTimer = 0;
                RewardOverlayFadePhase++;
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
    u8 _[8];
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
    GXSetProjection(lbl_803462F4, GX_ORTHOGRAPHIC);
    GXLoadPosMtxImm(lbl_802500D0, GX_PNMTX0);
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
            switch (lbl_80632B10[CourseDifficulty][0]) {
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
