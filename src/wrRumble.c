#include <dolphin.h>
#include <string.h>

// Controller rumble. Each pad has a rumble intensity (0-256) that decays every frame; the motor is
// switched on and off so that it runs for intensity/256 of the frames.

typedef struct RumbleChannel {
    s32 accum;     // the motor runs on the frames where this overflows 255
    s32 intensity; // 0-256
    s32 decay;     // subtracted from intensity every frame
    s32 motorOn;
} RumbleChannel;

typedef struct SurfaceRumble {
    s16 intensity;
    s16 duration; // frames
} SurfaceRumble;

typedef struct HullPoint {
    u32 flags; // bit 2: touching the ground
    u8 unk4[0x14 - 0x4];
    s16 groundSurfaceType; // 0x14
    u8 unk16[0x34 - 0x16];
} HullPoint;

typedef struct JetSkiInput {
    u16 held;
    u16 pressed;
} JetSkiInput;

typedef struct JetSki {
    u8 unk0[0xAC];
    HullPoint hullPoints[12]; // 0xAC
    u8 unk31C[0xCA8 - 0x31C];
    JetSkiInput input; // 0xCA8
    u8 unkCAC[0xCF8 - 0xCAC];
    Vec acceleration; // 0xCF8
    f32 curSpeed;     // 0xD04
    u8 unkD08[0xDAC - 0xD08];
    f32 impactMagWithBuoys;          // 0xDAC
    f32 impactMagWithCourseOutBuoys; // 0xDB0
    f32 impactMagWithOtherJetSki;    // 0xDB4
    f32 impactMagWithWallsMaybe;     // 0xDB8
    f32 impactMagWithRamps;          // 0xDBC
    u8 unkDC0[0x4];
    f32 impactMagWithBreakables; // 0xDC4
    u8 unkDC8[0x4];
    s32 anim; // 0xDCC
    u8 unkDD0[0xDF0 - 0xDD0];
    s32 numSubmergedHullPoints; // 0xDF0
    u8 unkDF4[0xE90 - 0xDF4];
    Vec collNormal; // 0xE90
    u8 unkE9C[0x10BA - 0xE9C];
    s16 rumbleContactLatch; // 0x10BA
    u8 unk10BC[0x119C - 0x10BC];
} JetSki;

typedef struct RaceContext {
    u8 unk0[0x2FD];
    s8 retireStatus; // 0x2FD
    u8 unk2FE;
    s8 raceFinished; // 0x2FF
    u8 unk300[0x33C - 0x300];
} RaceContext;

#define ANIM_GET_UP_FAST 1
#define ANIM_GET_UP_STRUGGLE 0x18

extern s32 PlayerPadChan[4]; // pad channel of each player
extern JetSki JetSkis[];
extern RaceContext RaceContexts[];
extern f32 HullBuoyancyForceTotal[];
extern u32 ButtonDownBitfield[];
extern s32 NextGameState;
extern s32 RacePhaseMaybe;
extern s16 RaceControlModeMaybe;
extern s8 IntroCameraActive;

void StopAllRumble(void);

static const SurfaceRumble SurfaceRumbles[18] = {
    { 50, 30 },  { 70, 50 }, { 50, 30 }, { 50, 50 },  { 50, 30 }, { 50, 30 },  { 64, 30 }, { 100, 70 }, { 50, 70 },
    { 100, 30 }, { 50, 30 }, { 256, 25 }, { 80, 60 }, { 50, 30 }, { 65, 30 }, { 256, 30 }, { 50, 30 }, { 0, 0 },
};

static RumbleChannel RumbleChannels[4];
static u32 MotorCommands[4];

s32 RumbleEnabledMaybe = TRUE;
s32 IsPaused;

void InitRumble(void) {
    memset(RumbleChannels, 0, sizeof(RumbleChannels));
    IsPaused = FALSE;
}

void UpdateRumble(void) {
    RumbleChannel* ch;
    s32 i;

    if (IsPaused == TRUE && !RumbleEnabledMaybe) {
        return;
    }
    for (i = 0; i < 4; i++) {
        ch = &RumbleChannels[i];
        ch->accum += ch->intensity;
        if ((ch->intensity -= ch->decay) < 0) {
            ch->intensity = 0;
        }
        if (ch->accum > 255) {
            ch->accum -= 256;
            if (ch->motorOn == FALSE) {
                PADControlMotor(i, PAD_MOTOR_RUMBLE);
                ch->motorOn = TRUE;
            }
        } else if (ch->motorOn == TRUE) {
            PADControlMotor(i, PAD_MOTOR_STOP);
            ch->motorOn = FALSE;
        }
    }
}

void PauseGame(void) {
    StopAllRumble();
    IsPaused = TRUE;
}

void ResumeRumbleAfterPause(void) {
    s32 i;

    for (i = 0; i < 4; i++) {
        if (RumbleChannels[i].motorOn == TRUE) {
            PADControlMotor(i, PAD_MOTOR_RUMBLE);
        }
    }
    IsPaused = FALSE;
}

void StopAllRumble(void) {
    s32 i;

    for (i = 0; i < 4; i++) {
        MotorCommands[i] = PAD_MOTOR_STOP_HARD;
    }
    PADControlAllMotors(MotorCommands);
    memset(RumbleChannels, 0, sizeof(RumbleChannels));
    IsPaused = FALSE;
}

void AddRumble(s32 player, s32 intensity, s32 decay) {
    RumbleChannel* ch = &RumbleChannels[PlayerPadChan[player]];

    if (RumbleEnabledMaybe && intensity > ch->intensity) {
        ch->intensity = intensity;
        ch->decay = decay;
    }
}

void StartTurboRumble(s32 player) {
    RumbleChannel* ch = &RumbleChannels[PlayerPadChan[player]];

    if (!RumbleEnabledMaybe) {
        return;
    }
    if (NextGameState == 5 || NextGameState == 14) {
        if (RacePhaseMaybe == 0) {
            return;
        }
        ch->intensity = 256;
        ch->decay = 3;
    }
}

void UpdateRumbleFromImpacts(s32 player, JetSki* jetSki) {
    s32 intensity;
    s32 duration;
    int v; // int, not s32 (long): converting a float to a long stores it twice, as with buoyancy
    s16 i;
    s16 surface;
    f32 f;
    s32 buoyancy; // see v
    f32 ax;
    f32 ay;
    f32 az;

    if (!RumbleEnabledMaybe || RaceContexts[player].raceFinished || RaceContexts[player].retireStatus) {
        return;
    }

    intensity = 0;
    duration = 1;
    if (jetSki->collNormal.x != 0.0f || jetSki->collNormal.y != 0.0f || jetSki->collNormal.z != 0.0f) {
        if (jetSki->rumbleContactLatch == 0) {
            v = (s32)(25.0f * jetSki->impactMagWithBuoys);
            if (v > intensity) {
                intensity = v;
                duration = 30;
            }
            v = (s32)(25.0f * jetSki->impactMagWithCourseOutBuoys);
            if (v > intensity) {
                intensity = v;
                duration = 30;
            }
            v = (s32)(256.0f * jetSki->impactMagWithWallsMaybe);
            if (v > intensity) {
                intensity = v;
                duration = 40;
            }
            v = (s32)(256.0f * jetSki->impactMagWithRamps);
            if (v > intensity) {
                intensity = v;
                duration = 40;
            }
            v = (s32)(30.0f * jetSki->impactMagWithBreakables);
            if (v > intensity) {
                intensity = v;
                duration = 15;
            }
            if ((f32)intensity > 0.0f) {
                RumbleChannels[PlayerPadChan[player]].accum = 255;
            }
        } else {
            intensity = 0;
            duration = 1;
        }
        jetSki->rumbleContactLatch = 1;
    } else {
        jetSki->rumbleContactLatch = 0;
    }

    if (jetSki->collNormal.x != 0.0f || jetSki->collNormal.y != 0.0f || jetSki->collNormal.z != 0.0f) {
        surface = -1;
        for (i = 0; i < 12; i++) {
            if ((JetSkis[player].hullPoints[i].flags & 4) && JetSkis[player].hullPoints[i].groundSurfaceType < 17 &&
                JetSkis[player].hullPoints[i].groundSurfaceType >= 0) {
                surface = JetSkis[player].hullPoints[i].groundSurfaceType;
                break;
            }
        }
        if (surface != -1) {
            f = JetSkis[player].curSpeed / 10.0f;
            if (f > 1.0f) {
                f = 1.0f;
            }
            v = (s32)(f * SurfaceRumbles[surface].intensity);
            if (v > intensity) {
                intensity = v;
                duration = SurfaceRumbles[surface].duration;
            }
        }
        v = (s32)(240.0f * jetSki->impactMagWithOtherJetSki);
        if (v > intensity) {
            intensity = v;
            duration = 10;
        }
    }

    if ((jetSki->input.pressed & PAD_BUTTON_A) && jetSki->curSpeed <= 5.0f && jetSki->anim != ANIM_GET_UP_FAST &&
        jetSki->anim != ANIM_GET_UP_STRUGGLE && !IntroCameraActive) {
        v = 200;
        if (v > intensity) {
            intensity = v;
            duration = 40;
        }
    }

    if (jetSki->numSubmergedHullPoints != 0) {
        f = HullBuoyancyForceTotal[player] / 20.0f > 1.0f ? 1.0f : HullBuoyancyForceTotal[player] / 20.0f;
        buoyancy = (s32)(256.0f * f);
        if (buoyancy > intensity) {
            intensity = buoyancy;
            duration = 7;
        }
        ax = 3.0f * jetSki->acceleration.x;
        ay = 3.0f * jetSki->acceleration.y;
        az = 3.0f * jetSki->acceleration.z;
        // Only y is squared; maybe meant to be the squared length
        v = (s32)(ax + ay * ay + az);
        if (v > intensity) {
            intensity = v;
            duration = 5;
        }
    }

    if (RaceControlModeMaybe != 3 && (ButtonDownBitfield[player] & PAD_BUTTON_A)) {
        if (intensity < 100) {
            intensity = 100;
            duration = 30;
        }
    }

    if (intensity > 256) {
        intensity = 256;
    }
    AddRumble(player, intensity, intensity / duration + 1);
    HullBuoyancyForceTotal[player] = 0.0f;
}
