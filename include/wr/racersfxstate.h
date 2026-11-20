#ifndef WR_RACERSFXSTATE_H
#define WR_RACERSFXSTATE_H

#include <dolphin.h>

typedef struct SfxGroup SfxGroup;

// Per-racer sound state: 4 human slots and 1 for the nearest CPU racer
typedef struct RacerSfxState {
    s8 speedLevel; // 0x0: 2.16 * JetSki+0xD04 (speed)
    s8 prevSpeedLevel; // 0x1
    char landingLevel; // 0x2
    char landingCooldown; // 0x3: set to 10 frames
    char prevLandingLevel; // 0x4
    s8 impactCooldown; // 0x5: set to 7 frames
    s8 impactKind; // 0x6
    s8 prevImpactKind; // 0x7
    char crashSfxState; // 0x8
    u8 crashSfxTimer; // 0x9: set to 0x78
    s8 rank; // 0xA
    s8 prevRank; // 0xB
    u8 rankJingleCooldown; // 0xC
    s8 prevFlag_0xe; // 0xD
    s8 flag_0xe; // 0xE: JetSki+0xDDE != 0
    s8 flagRisingEdge_0xe; // 0xF
    u8 unk_0x10; // 0x10: championship, player 0 only
    u8 prevUnk_0x10; // 0x11
    s16 engineCrossfade; // 0x12: 0..0x7F, +-9 per frame
    f32 unk_0x14; // 0x14: 0..1, fades engineInput out above a threshold
    f32 impactVolume; // 0x18: 0..127
    f32 prevUnk_0xdac; // 0x1C: copy of JetSki+0xDAC
    f32 prevUnk_0xdb4; // 0x20: copy of JetSki+0xDB4
    f32 prevUnk_0xdb0; // 0x24: copy of JetSki+0xDB0
    f32 ambientZoneLevel; // 0x28
    u16 prevUnk_0x10a0; // 0x2C: copy of JetSki+0x10A0
    u16 prevUnk_0xee6; // 0x2E: copy of JetSki+0xEE6
    s32 unk_0x30; // 0x30: copy of JetSki+0xE74, 3 selects landingGroupAlt
    s32 champTimer_0x34; // 0x34: reset to 0x1C2
    s32 champTimer_0x38; // 0x38
    s32 prevCharState_0xdcc; // 0x3C
    f32 prevEngineInput; // 0x40
    f32 engineInput; // 0x44: 0..1, 0 when throttle is not held
    u32 countdownRevVoice; // 0x48: revving SFX during the start countdown, 0xFFFFFFFF = none
    u8 unk4C[0x50 - 0x4C];
    f32 prevUnk_0xcf0; // 0x50
    f32 prevVec_0x84[3]; // 0x54: copy of JetSki+0x84..0x8C
    f32 prevInput_0x90; // 0x60
    f32 input_0x90; // 0x64
    f32 prevInput_0x94; // 0x68
    f32 input_0x94; // 0x6C
    f32 rate_0x94; // 0x70
    f32 target_0x94; // 0x74
    f32 input_0x98; // 0x78
    f32 target_0x98; // 0x7C
    f32 unk_0x80; // 0x80
    s32 timer_0x84; // 0x84
    SfxGroup* engineGroup; // 0x88
    SfxGroup* engineGroupAlt; // 0x8C: humans only
    SfxGroup* loopGroup_0x90; // 0x90
    SfxGroup* loopGroup_0x94; // 0x94
    SfxGroup* loopGroup_0x98; // 0x98
    SfxGroup* landingGroup; // 0x9C: one-shot
    SfxGroup* landingGroupAlt; // 0xA0: one-shot, used when unk_0x30 == 3
} RacerSfxState;

// Fails to compile (negative array size) when the size is wrong
typedef char RacerSfxStateSizeCheck[sizeof(RacerSfxState) == 0xA4 ? 1 : -1];

extern RacerSfxState RacerSfxStates[];

#endif // WR_RACERSFXSTATE_H
