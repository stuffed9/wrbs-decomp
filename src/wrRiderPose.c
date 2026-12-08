#include <dolphin.h>
#include <placeholder.h>
#include <libc/math.h>
#include <libc/string.h>
#include <wr/camera.h>
#include <wr/jetski.h>
#include <wr/rideranim.h>
#include <wr/vecmacros.h>
#include <wr/wrAnim.h>
#include <wr/wrSoundQueue.h>

// The regular riding pose: the lean and crouch blended from the key poses of ANIM_JANKY,
// the head turned towards a racer that is catching up, and a bob with the speed.

extern JetSki JetSkis[];
extern Camera Cameras[];
extern s32 NumCharactersInRace;
extern s8 WallHitPredictedAhead[];
extern u8 MultiPitCrewLoaded;
extern const CharacterVoices CharacterVoiceSfx[];
extern f32 SinTable[4096];
extern const f32 SpeedLurchMinSpeed; // KMH_TO_UNITS(120.0f)
extern const u16 DebugHeadTurnEnabled; // 0: the debug buttons that force the head turn are off

// The tables below are [character].
// They are defined by another TU (see todo.md).
extern const f32 LeftLeanPoseSlip[8]; // the lean at which the left lean pose is reached
extern const f32 RightLeanPoseSlip[8]; // the lean at which the right lean pose is reached
extern const u16 SideSlipAvgLength[8]; // the length of the side slip average
extern const f32 RiderBobPeriod[8]; // the bob period, in frames
extern const f32 RiderBobAmplitude[8]; // the bob amplitude
extern const f32 PelvisSpringStiffness[8]; // sets the stiffness of the pelvis spring
extern const f32 PelvisStretchSoftness[8];
extern const f32 PelvisCompressSoftness[8];
extern const f32 PelvisMinLengthScale[8];
extern const f32 SpeedCrouchPoseScale[8];
extern const f32 HandlebarPelvisDamping[8];
extern const f32 LookAtRacerHeadTwist[8];
extern const u16 LookAtRacerTurnFrames[8]; // the frames to turn the head towards a racer
extern const u16 LookAtRacerHoldFrames[8]; // the frames to hold the head turned
extern const f32 PelvisSpringParams[3][8];

void SetRiderJointModesForAnimFrame(s32 playerId, RiderAnim anim, s32 frame, s32* outBlendA, s32* outBlendB);
int roundToInt(f32 x);

// TODO: names. The rider's bob, for [playerId].
// The original addresses them 0x2D0 bytes into the TU's bss, and nothing uses the bytes before them.
static u8 lbl_805B0B98[0x2D0]; // TODO: unknown, unused
static s32 RiderBobPhase[8]; // fabricated
static s32 RiderBobStep[8]; // fabricated
static f32 RiderBobAmp[8]; // fabricated
static u32 RiderBobSeed[8]; // fabricated

// fabricated: the original clears the sign bit through memory, in a copy of its own for each use
static inline f32 AbsF(f32 x) {
    *(s32*)&x &= 0x7FFFFFFF;
    return x;
}

// fabs and fabsf as the inline functions of MSL's math.h (as in SMS's copy of it; the game keeps their
// out-of-line copies fabs__Fd and fabsf__Ff), not our header's intrinsic macros: their temporaries fill
// the frames of ComputeRiderLeanPoseBlendMaybe and ApplyRiderBobMaybe.
// TODO: wrRider.c and wrRiderAnim.c match with the macros, and get a slot too many with these.
#undef fabs
#undef fabsf
inline double fabs(double f) { return __fabs(f); }
inline float fabsf(float f) { return __fabsf(f); }

// fabricated: the larger of two floats, in the shape of wrWater.c's MinF
static inline f32 MaxF(f32 a, f32 b) {
    return a > b ? a : b;
}

// fabricated: 1 from 20 km/h, down to 0 at rest, where the bones keep only the jet ski's yaw
static f32 RiderYawBlend(JetSki* jetSki) {
    f32 speed;
    f32 minSpeed;

    speed = sqrtf(jetSki->velocity.x * jetSki->velocity.x + jetSki->velocity.z * jetSki->velocity.z);
    minSpeed = 5.0f * AbsF(jetSki->leftDir.y);
    speed = MaxF(speed, minSpeed);
    if (jetSki->crouchFrames != 0) {
        speed += KMH_TO_UNITS(2.0f) * jetSki->crouchFrames;
    } else {
        speed += KMH_TO_UNITS(2.0f) * fabs(jetSki->shoulderLeanCounter);
    }
    return speed >= KMH_TO_UNITS(20.0f) ? 1.0f : speed / KMH_TO_UNITS(20.0f);
}

void ComputeRiderLeanPoseBlendMaybe(s32 playerId, s32* keyA, s32* keyB, f32* blend, s32* extraKey, f32* extraBlend) {
    s32 unusedA;
    s32 unusedB;
    JetSki* jetSki = &JetSkis[playerId];
    f32 leanScale;
    f32 flat;
    f32 limit;
    s32 n;
    s32 idx;
    s32 len;
    s32 phase;
    f32 sample;

    if (jetSki->isCpuControlled) {
        jetSki->sideSlipAvg.avg = jetSki->sideSlipMaybe;
    } else {
        idx = jetSki->sideSlipAvg.writeIdx;
        len = SideSlipAvgLength[jetSki->character];
        n = len;
        if (len > 30) {
            n = 30;
        }
        sample = jetSki->sideSlipMaybe / n;
        jetSki->sideSlipAvg.avg += sample - jetSki->sideSlipAvg.samples[idx];
        jetSki->sideSlipAvg.samples[idx++] = sample;
        jetSki->sideSlipAvg.writeIdx = idx % n;
        if (WallHitPredictedAhead[playerId] && jetSki->speedLurchPhaseMaybe == 0 && jetSki->crouchBlend < 0.3f &&
            jetSki->avgSpeed > SpeedLurchMinSpeed) {
            jetSki->speedLurchPhaseMaybe = 1;
            if (MultiPitCrewLoaded == 0) {
                QueueVoiceSfx(0x1A, 0, 7, 0, 2, 0xC);
            } else {
                QueueVoiceSfx(CharacterVoiceSfx[jetSki->character].unk10, 0, 8, 0, 1, 0xC);
            }
        }
    }

    *extraKey = 9;
    if (((jetSki->input.held & PAD_BUTTON_B) && jetSki->numSubmergedHullPoints > 0 && jetSki->shoulderLeanCounter == 0) ||
        jetSki->diveState == 5 || jetSki->turboFramesLeft > 0) {
        if (jetSki->crouchFrames < 15) {
            jetSki->crouchFrames++;
        }
    } else if (jetSki->crouchFrames > 0) {
        jetSki->crouchFrames--;
    }
    if (jetSki->isCpuControlled) {
        *extraBlend = jetSki->crouchBlend = 0.0f;
        leanScale = 1.0f;
    } else {
        *extraBlend = jetSki->crouchBlend = jetSki->crouchFrames / 15.0f;
        leanScale = 1.0 - 0.8f * *extraBlend;
    }

    if (jetSki->crouchFrames == 0) {
        if (!(jetSki->input.held & PAD_BUTTON_B) && (jetSki->input.held & PAD_TRIGGER_L) && !(jetSki->input.held & PAD_TRIGGER_R) &&
            jetSki->shoulderLeanCounter <= 0) {
            *extraKey = 11;
            if (jetSki->shoulderLeanCounter > -15) {
                jetSki->shoulderLeanCounter--;
            }
        } else if (!(jetSki->input.held & PAD_BUTTON_B) && (jetSki->input.held & PAD_TRIGGER_R) && !(jetSki->input.held & PAD_TRIGGER_L) &&
                   jetSki->shoulderLeanCounter >= 0) {
            *extraKey = 10;
            if (jetSki->shoulderLeanCounter < 15) {
                jetSki->shoulderLeanCounter++;
            }
        } else if (jetSki->shoulderLeanCounter > 0) {
            *extraKey = 10;
            jetSki->shoulderLeanCounter--;
        } else if (jetSki->shoulderLeanCounter < 0) {
            *extraKey = 11;
            jetSki->shoulderLeanCounter++;
        }
        flat = sqrtf(jetSki->velocity.x * jetSki->velocity.x + jetSki->velocity.z * jetSki->velocity.z);
        if (flat > KMH_TO_UNITS(200.0f)) {
            flat = 0.0f;
        } else {
            flat = 1.0f - flat / KMH_TO_UNITS(200.0f);
        }
        flat *= 1.0f - AbsF(jetSki->sideSlipAvg.avg);
        jetSki->shoulderLeanAmount = flat * jetSki->shoulderLeanCounter / 15.0f;
        *extraBlend = fabs(jetSki->shoulderLeanAmount);
    }

    if (jetSki->sideSlipAvg.avg < 0.0f) {
        limit = LeftLeanPoseSlip[jetSki->character];
        if (limit < 0.0001f || limit > 0.9999f) {
            *keyA = 0;
            *keyB = 3;
            *blend = -jetSki->sideSlipAvg.avg;
            jetSki->riderJoints[JOINT_RIGHT_TOE].mode = 4;
        } else {
            if (jetSki->sideSlipAvg.avg > -limit) {
                *keyA = 0;
                *keyB = 13;
                *blend = -jetSki->sideSlipAvg.avg / LeftLeanPoseSlip[jetSki->character];
            } else {
                *keyA = 13;
                *keyB = 3;
                limit = LeftLeanPoseSlip[jetSki->character];
                *blend = -(jetSki->sideSlipAvg.avg + limit) / (1.0f - limit);
            }
        }
        jetSki->riderJoints[JOINT_LEFT_ANKLE].mode = 1;
        if (*blend > 0.1f) {
            jetSki->riderJoints[JOINT_LEFT_TOE].mode = 1;
        } else {
            jetSki->riderJoints[JOINT_LEFT_TOE].mode = 4;
        }
    } else {
        limit = RightLeanPoseSlip[jetSki->character];
        if (limit < 0.0001f || limit > 0.9999f) {
            *keyA = 0;
            *keyB = 2;
            *blend = jetSki->sideSlipAvg.avg;
            jetSki->riderJoints[JOINT_LEFT_TOE].mode = 4;
        } else {
            if (jetSki->sideSlipAvg.avg < limit) {
                *keyA = 0;
                *keyB = 17;
                *blend = jetSki->sideSlipAvg.avg / RightLeanPoseSlip[jetSki->character];
            } else {
                *keyA = 17;
                *keyB = 2;
                limit = RightLeanPoseSlip[jetSki->character];
                *blend = (jetSki->sideSlipAvg.avg - limit) / (1.0f - limit);
            }
            jetSki->riderJoints[JOINT_RIGHT_ANKLE].mode = 1;
            if (*blend > 0.1f) {
                jetSki->riderJoints[JOINT_RIGHT_TOE].mode = 1;
            } else {
                jetSki->riderJoints[JOINT_RIGHT_TOE].mode = 4;
            }
        }
    }
    *blend *= leanScale;
    if (*blend > 1.0f) {
        *blend = 1.0f;
    }

    if (jetSki->speedLurchPhaseMaybe != 0) {
        SetRiderJointModesForAnimFrame(playerId, ANIM_JANKY, 14, &unusedA, &unusedB);
        *extraKey = 14;
        *extraBlend = fabsf((f32)jetSki->speedLurchPhaseMaybe) / 5.0f;
        if (*extraBlend > 1.0f) {
            *extraBlend = 1.0f;
        }
        phase = jetSki->speedLurchPhaseMaybe;
        if (phase < 0) {
            jetSki->speedLurchPhaseMaybe = phase + 1;
        } else if (jetSki->avgSpeed > 0.8f * SpeedLurchMinSpeed && phase < 20) {
            jetSki->speedLurchPhaseMaybe = phase + 1;
        } else if (phase > 5) {
            jetSki->speedLurchPhaseMaybe = -5;
        } else {
            jetSki->speedLurchPhaseMaybe = -phase;
        }
    }
}

void UpdateLookAtNearestRacerMaybe(s32 playerId) {
    Vec forward;
    Vec nearest;
    Vec toOther;
    Vec cross;
    JetSki* jetSki = &JetSkis[playerId];
    s32 i;
    f32 dist;
    f32 nearestDist = 1000.0f;

    if (jetSki->isCpuControlled) {
        return;
    }
    if (DebugHeadTurnEnabled != 0) {
        if ((jetSki->input.held & PAD_BUTTON_X) && (jetSki->input.held & PAD_BUTTON_A) && (jetSki->input.held & PAD_TRIGGER_R)) {
            jetSki->lookAtRacerState = 1;
            jetSki->lookAtRacerTimer = 0;
            return;
        }
        if ((jetSki->input.held & PAD_BUTTON_X) && (jetSki->input.held & PAD_BUTTON_A) && (jetSki->input.held & PAD_TRIGGER_L)) {
            jetSki->lookAtRacerState = -1;
            jetSki->lookAtRacerTimer = 0;
            return;
        }
    }
    if (jetSki->lookAtRacerState == 0) {
        for (i = 0; i < NumCharactersInRace; i++) {
            if (Cameras[playerId].racerCatchingUp[i]) {
                VEC3_SUB(toOther, JetSkis[i].position, jetSki->position);
                dist = VECMag(&toOther);
                if (dist < nearestDist) {
                    nearestDist = dist;
                    VEC3_SET(nearest, toOther);
                }
            }
        }
        if (nearestDist < 1000.0f) {
            VEC3_SET(forward, jetSki->forwardDir);
            PSVECCrossProduct(&forward, &nearest, &cross);
            if (cross.y < 0.0f) {
                jetSki->lookAtRacerState = -1;
            } else {
                jetSki->lookAtRacerState = 1;
            }
        }
    } else if (jetSki->lookAtRacerState == -1 || jetSki->lookAtRacerState == 1) {
        jetSki->lookAtRacerTimer++;
        if (jetSki->lookAtRacerTimer >= LookAtRacerTurnFrames[jetSki->character] + LookAtRacerHoldFrames[jetSki->character]) {
            jetSki->lookAtRacerState *= 2;
        }
    } else if (jetSki->lookAtRacerState == -2 || jetSki->lookAtRacerState == 2) {
        jetSki->lookAtRacerTimer--;
        if (jetSki->lookAtRacerTimer <= 0) {
            jetSki->lookAtRacerState = 4;
        }
    } else if (jetSki->lookAtRacerState == 4) {
        jetSki->lookAtRacerTimer++;
        if (jetSki->lookAtRacerTimer >= 60) {
            jetSki->lookAtRacerState = 0;
            jetSki->lookAtRacerTimer = 0;
        }
    }
}

void InitRiderBobMaybe(s32 playerId) {
    JetSki* jetSki = &JetSkis[playerId];

    RiderBobPhase[playerId] = 0;
    RiderBobStep[playerId] = 4096.0f / RiderBobPeriod[jetSki->character];
    RiderBobAmp[playerId] = RiderBobAmplitude[jetSki->character];
    RiderBobSeed[playerId] = playerId + 0x506;
}

// fabricated: 1 less k times the side slip, in ApplyRiderBobMaybe and BuildRegularPose. Its double result
// fills 8 bytes of the frame of each.
static inline double SlipScale(JetSki* jetSki, f32 k) {
    return 1.0 - k * fabsf(jetSki->sideSlipMaybe);
}

f32 ApplyRiderBobMaybe(s32 playerId, f32 vel) {
    JetSki* jetSki = &JetSkis[playerId];
    f32 speedScale;
    f32 bobWeight;
    f32 bob;

    speedScale = 1.0f + 1.5f * jetSki->curSpeed / KMH_TO_UNITS(100.0f);
    if (speedScale > 2.5f) {
        speedScale = 2.5f;
    }
    RiderBobPhase[playerId] = RiderBobPhase[playerId] + speedScale * RiderBobStep[playerId];
    if (RiderBobPhase[playerId] > 0xFFF) {
        RiderBobPhase[playerId] = 0;
        RiderBobSeed[playerId] = RiderBobSeed[playerId] * 1103515245 + 12345;
        RiderBobStep[playerId] = 2048.0f / RiderBobPeriod[jetSki->character];
        RiderBobAmp[playerId] = 2.0f * RiderBobAmplitude[jetSki->character];
        if (RiderBobAmp[playerId] > 2.0f) {
            RiderBobAmp[playerId] = 2.0f;
        }
    }
    bobWeight = 1.0f - vel * vel / 6.25f;
    if (bobWeight < 0.0f || jetSki->numSubmergedHullPoints <= 0) {
        bobWeight = 0.0f;
    }
    bob = (speedScale - 1.0f) * (bobWeight * (f32)SlipScale(jetSki, 0.7f));
    return (1.0f - bobWeight) * vel + bob * RiderBobAmp[playerId] * SinTable[RiderBobPhase[playerId] & 0xFFF] -
           0.2f * bobWeight * RiderBobAmp[playerId];
}

// Blends bone i from the key poses keyA, extraKey and keyB of ANIM_JANKY, whose track i is bone i.
// TODO: fabricated macro; the original repeats this code for each bone, maybe with a macro of its own.
#define BLEND_KEY_POSES(i) \
    if (anim->tracks[i] != NULL) { \
        frames = anim->tracks[i]->frames; \
        frameA = &frames[keyA]; \
        frameExtra = &frames[extraKey]; \
        frameB = &frames[keyB]; \
        BlendThreeKeyPosesToBoneMaybe(jetSki, &slot->bones[i], frameA, frameExtra, frameB, extraBlend, blend); \
    }

// The same, then the bone keeps only the yaw of the jetski as yawBlend goes to 0 at low speed
#define BLEND_KEY_POSES_YAW(i)                                                                                 \
    if (anim->tracks[i] != NULL) {                                                                             \
        BoneFrame yawOnly;                                                                                     \
        BoneFrame full;                                                                                        \
        frames = anim->tracks[i]->frames;                                                                      \
        frameA = &frames[keyA];                                                                                \
        frameExtra = &frames[extraKey];                                                                        \
        frameB = &frames[keyB];                                                                                \
        BlendThreeKeyPosesToBoneMaybe(jetSki, &slot->bones[i], frameA, frameExtra, frameB, extraBlend, blend); \
        if (yawBlend < 1.0f) {                                                                                 \
            memcpy(&full, &slot->bones[i], sizeof(BoneFrame));                                                 \
            BlendThreeKeyPosesToBoneYawOnly(jetSki, &yawOnly, frameA, frameExtra, frameB, extraBlend, blend);  \
            LerpBoneFrame(&slot->bones[i], &yawOnly, &full, yawBlend);                                         \
        }                                                                                                      \
    }

#define DIMS RiderSkeletonDims.dims[skeleton]

// fabricated: the squared length of a vector given as three floats
static inline f32 LenSq(f32 x, f32 y, f32 z) {
    return x * x + y * y + z * z;
}

// TODO: nonmatching, 154 wrong lines; 45 differ with registers masked, nearly all the order
// of the pelvis spring after ApplyRiderBobMaybe and of the hips of the leg IK. mwcc_sched.py: with the
// original's registers the scheduler gives the original's order in both blocks, so the colouring is the cause.
// rel in the order x, z, y is mwcc_sched.py's best order of the spring block (244 to 239, 52 to 45 masked);
// of 3000 sampled orders of the lines from follow to restLen none does better. The band search (--bands 3000)
// finds no renumbering that gives the registers, nor a link set: a value has another kind in the original, or
// the graph differs. Tried on top of it, all worse or the same: the spring's sx, sy, sz as velocities vx, vy, vz
// at every declaration place (so that the hips' offsets are first webs), dx *= k with the clamps reading dx,
// follow read twice, the hints through wrAnim.c's KneeOffset, x, z, y orders elsewhere (cx, the spring step
// and the hints), and the operand orders of dx, dy, dz (the IR puts the commuted sums back).
// Before the call, rest before gain and invStiffness is the best of all 11340 statement orders, and with
// pelvisJoint read in rest that block matches but for `addi r3, r24, 0x0` where the original has `mr`: ours
// puts the copy next to the character index's rlwinm in the first scheduling (see "addi rX, rY, 0 vs mr" in
// docs/matching/regalloc-parameters.md). pelvisJoint read in dx, dy and dz too is worse.
// After the call, mwcc_sched.py finds no statement order that gives the original's; sy *= follow as a
// statement after the call is worse, and so is a struct copy of the pelvis into a Vec. dz declared before dx
// (anywhere) gives 278, not kept: nothing but the count for it.
// No order of the hips' bases and offsets does better than y, z, x, and the hints in any other place are worse;
// the cross products, the bases and the scaling by hipHalfWidth as separate statements are worse too.
// hint1 as a Vec like hint0 (with the pelvis in three floats, to keep eight Vecs) took 3 lines off, and
// lookBlend declared before keep 6.
// dz declared before dx, with savedBlend after sz (the declaration order search's best), gives 230, not kept:
// nothing but the count for it. mwcc_whatif.py: the first scheduling issuing dx's sum before dz's 0.9f product
// (a pick by height) gives 224, 37 with registers masked.
// The frame matches. The 0x50 bytes under the inline slots that no instruction touches are the dead temporaries
// of the value inlines (two for each AbsF, one for fabsf, a double for fabs, one for SlipScale, one for each
// LenSq in the shoulder loop's two ifs) and MaxF's two parameters, nested in RiderYawBlend. Measured: LenSq for
// the length of cx, cy, cz changes the code (244 to 259), and LenSq on a Vec's fields leaves a slot per field
// among the inline slots; a ClampF for the cx and cz clamps fills 8 bytes with the same code, but not for cy (the
// original computes -lim * spring after the first compare, a CLAMP macro or the code written out).
// The named slots are the eight Vecs and four scalars (stiffness, upScale, restLen, len): the ternaries for
// stiffness and upScale give the original's registers (upScale as BuildRegularPoseDolphinMode's if/else
// doesn't), and the unused length of mid2 goes to t (an unusedLen local would be one slot too many).
// The shoulder loop keeps the inline sqrtf's copy only with one named sum (written twice it matches), and the
// root of the forward and left lengths needs a reused local.
// Hips: the original colours the bases and offsets before the right leg's hint (baseX f19, sx f17, baseY f20,
// sy f18, hint1 f21 f25 f26), ours after. The hint in dx, dy, dz (or ox, oy, oz) gives hint1 f20 f21 f25 but 55
// masked lines; in named floats 55 too, at any declaration place; the left hint's fields are folded into the call.
// After the call: mwcc_whatif.py says the original's first scheduling also issues sy * follow before 0.1f * sx (a
// tie, so by source order); `sy *= follow;` after follow does that, 238 lines but 55 masked (224 with dz+sb).
// GC/1.0 and 1.1 give the same.
// 2026-12-08: the spring's correction written into cx, cy, cz (`cx = dx - spring * rel.x;`, then `cx *= k;`)
// instead of `dx -= spring * rel.x;` and `cx = dx * k;` took 239 to 166 (45 masked): dx keeps one value, which
// renumbers the float graph. Tried on top of it, no better: own locals for the reused dx/sx/baseX/t/len/k webs
// (handlebar, turn vector, hips, grip, shoulders, arms loop, chest; stretch, minLen/maxLen, scale, a crouch
// local, the bob result), gain/invStiffness/follow/lift/maxLenSq written out, maxLen as a local, prevX...
// read from the pelvis instead, prev as a Vec swapped with another Vec, the dead mid2 length in other locals,
// the hips as an inline helper (8 more bytes of frame) or a block, the hip offsets in `side`, the arms' hints
// in floats, and 1500 orders of the lines from follow to restLen (see the ledger). The band search before it
// still found no renumbering; mwcc_sched.py's verdicts are unchanged.
// 2026-12-08, later: a comparison of the expression trees of each block (masked counts can't see the operands
// of a commutative op swapped) found two differences, and no other in the function. extraBlend's division by 8
// was written as `* 0.125f` (the original's fmuls has the constant second); fixed, 166 to 157. And the original
// multiplies the pelvis offset by (1.0f - follow) in that order: with locals `oy = slot->bones[...].y - ...`
// (and ox, oz) the trees match, but the count goes to 162 and 48 masked (159 with savedBlend after sz), so it is
// not kept; written out, the front end swaps the operands (the difference costs more than 1.0f - follow).
// savedBlend declared after sz gives it f17, the original's (157 to 154, the same masked).
// Tried, no better (see the ledger): the legs' hint1 in fresh floats at every declaration place (at best
// 158, 51 masked), the hips' bases and offsets in each order, RiderYawBlend's return as if/else, every swap of two of
// the eight Vecs, 3000 more orders of the spring block, and fresh locals for the spring's offsets (they keep
// frame slots). mwcc_explain.py: the original colours the hips' sx, sy, baseX, baseY before hint1; the 0.1f
// constant is a degree-34 node in ours, coloured in the second pass.
void BuildRegularPose(s32 playerId, PoseSlot* slot) {
    const f32 (*pelvisSpring)[8] = PelvisSpringParams; // the original sets its address up first
    f32 blend;
    f32 extraBlend;
    s32 keyA;
    s32 keyB;
    s32 extraKey;
    JetSki* jetSki = &JetSkis[playerId];
    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;
    AnimData* anim = RiderAnimSets[skeleton][ANIM_JANKY];
    AnimFrame* frames;
    AnimFrame* frameA;
    AnimFrame* frameExtra;
    AnimFrame* frameB;
    Vec* pelvisJoint;
    BoneFrame* leftFoot;
    BoneFrame* rightFoot;
    BoneFrame* pelvis;
    BoneFrame* chest;
    BoneFrame* head;
    BoneFrame* neck;
    BoneFrame* boneB;
    BoneFrame* boneA;
    BoneFrame* boneC;
    s32 i;
    s32 iter;
    s32 savedExtraKey;
    s32 angle;
    f32 savedExtraBlend;
    f32 yawBlend;
    f32 t;
    f32 stiffness;
    f32 invStiffness;
    f32 gain;
    f32 lookBlend;
    f32 keep;
    Vec side;
    f32 prevX;
    f32 prevY;
    f32 prevZ;
    f32 dotUp;
    f32 dotFwd;
    f32 sx;
    f32 sy;
    f32 sz;
    f32 savedBlend;
    f32 rx;
    f32 ry;
    f32 rz;
    f32 dx;
    f32 dy;
    f32 dz;
    f32 ox;
    f32 oy;
    f32 oz;
    f32 cx;
    f32 cy;
    f32 cz;
    f32 lim;
    Vec mid0;
    Vec mid1;
    Vec mid2;
    Vec rest;
    Vec rel;
    f32 restLen;
    f32 len;
    f32 spring;
    f32 follow;
    f32 lift;
    Vec hint0;
    Vec hint1;
    f32 baseX;
    f32 baseY;
    f32 baseZ;
    f32 maxLenSq;
    f32 upScale;
    f32 sinA;
    f32 cosA;
    f32 k;

    ComputeRiderLeanPoseBlendMaybe(playerId, &keyA, &keyB, &blend, &extraKey, &extraBlend);
    UpdateLookAtNearestRacerMaybe(playerId);
    if (!jetSki->isCpuControlled && jetSki->lookAtRacerState != 0 && jetSki->lookAtRacerState != 4) {
        if (jetSki->lookAtRacerState > 0) {
            extraKey = 15;
        } else {
            extraKey = 16;
        }
        extraBlend = (f32)jetSki->lookAtRacerTimer / (f32)LookAtRacerTurnFrames[jetSki->character];
        if (extraBlend > 1.0f) {
            extraBlend = 1.0f;
        }
    }

    if (jetSki->diveState != 0 ||
        (jetSki->upDir.y < 0.3f && jetSki->numSubmergedHullPoints <= 0 && 0.0f == jetSki->impactMagWithCourseGround &&
         0.0f == jetSki->impactMagWithRamps) ||
        extraKey == 14) {
        for (i = 0; i < 20; i++) {
            BLEND_KEY_POSES(i);
        }
        return;
    }

    yawBlend = RiderYawBlend(jetSki);
    if (yawBlend < 1.0f) {
        t = 5.0f * yawBlend;
        if (t > 1.0f) {
            t = 1.0f;
        }
        blend *= t * t;
    }

    // The jetski, the steering column and the handlebar
    BLEND_KEY_POSES(BONE_JETSKI);
    BLEND_KEY_POSES(BONE_STEERING_COLUMN);
    dotUp = jetSki->riderVertSwayRatio * (slot->bones[BONE_STEERING_COLUMN].dir.x * slot->bones[BONE_JETSKI].up.x + slot->bones[BONE_STEERING_COLUMN].dir.y * slot->bones[BONE_JETSKI].up.y +
                        slot->bones[BONE_STEERING_COLUMN].dir.z * slot->bones[BONE_JETSKI].up.z);
    dotFwd = slot->bones[BONE_STEERING_COLUMN].dir.x * slot->bones[BONE_JETSKI].dir.x + slot->bones[BONE_STEERING_COLUMN].dir.y * slot->bones[BONE_JETSKI].dir.y +
             slot->bones[BONE_STEERING_COLUMN].dir.z * slot->bones[BONE_JETSKI].dir.z;
    slot->bones[BONE_STEERING_COLUMN].dir.x = dotUp * jetSki->upDir.x + dotFwd * jetSki->forwardDir.x;
    slot->bones[BONE_STEERING_COLUMN].dir.y = dotUp * jetSki->upDir.y + dotFwd * jetSki->forwardDir.y;
    slot->bones[BONE_STEERING_COLUMN].dir.z = dotUp * jetSki->upDir.z + dotFwd * jetSki->forwardDir.z;
    VEC3_SET(slot->bones[BONE_STEERING_COLUMN].up, jetSki->upDir);
    slot->bones[BONE_STEERING_COLUMN].pos.x = jetSki->position.x + jetSki->forwardDir.x * RiderRestOffsets[jetSki->character][3].x +
                            jetSki->upDir.x * RiderRestOffsets[jetSki->character][3].z;
    slot->bones[BONE_STEERING_COLUMN].pos.y = jetSki->position.y + jetSki->forwardDir.y * RiderRestOffsets[jetSki->character][3].x +
                            jetSki->upDir.y * RiderRestOffsets[jetSki->character][3].z;
    slot->bones[BONE_STEERING_COLUMN].pos.z = jetSki->position.z + jetSki->forwardDir.z * RiderRestOffsets[jetSki->character][3].x +
                            jetSki->upDir.z * RiderRestOffsets[jetSki->character][3].z;
    OrthonormalizeBoneFrame(&slot->bones[BONE_STEERING_COLUMN]);
    VEC3_SET(slot->bones[BONE_JETSKI].pos, jetSki->position);
    VEC3_SET(slot->bones[BONE_JETSKI].dir, jetSki->forwardDir);
    VEC3_SET(slot->bones[BONE_JETSKI].up, jetSki->upDir);
    BLEND_KEY_POSES(BONE_HANDLEBAR);

    stiffness = PelvisSpringStiffness[jetSki->character] < 250.0f ? 5.0f * (25.0f + (250.0f - PelvisSpringStiffness[jetSki->character])) : 125.0f;

    // The pelvis relative to the middle of the feet, in three poses
    leftFoot = &slot->bones[BONE_LEFT_FOOT];
    rightFoot = &slot->bones[BONE_RIGHT_FOOT];
    pelvis = &slot->bones[BONE_PELVIS];
    savedExtraBlend = extraBlend;
    savedBlend = blend;
    extraBlend = 0.0f;
    savedExtraKey = extraKey;
    blend = 0.0f;
    BLEND_KEY_POSES(BONE_PELVIS);
    BLEND_KEY_POSES(BONE_LEFT_FOOT);
    BLEND_KEY_POSES(BONE_RIGHT_FOOT);
    mid0.x = pelvis->pos.x - 0.5 * (leftFoot->pos.x + rightFoot->pos.x);
    mid0.y = pelvis->pos.y - 0.5 * (leftFoot->pos.y + rightFoot->pos.y);
    mid0.z = pelvis->pos.z - 0.5 * (leftFoot->pos.z + rightFoot->pos.z);
    extraKey = 9;
    extraBlend = 1.0f;
    blend = 0.0f;
    BLEND_KEY_POSES(BONE_PELVIS);
    BLEND_KEY_POSES(BONE_LEFT_FOOT);
    BLEND_KEY_POSES(BONE_RIGHT_FOOT);
    mid1.x = pelvis->pos.x - 0.5 * (leftFoot->pos.x + rightFoot->pos.x);
    mid1.y = pelvis->pos.y - 0.5 * (leftFoot->pos.y + rightFoot->pos.y);
    mid1.z = pelvis->pos.z - 0.5 * (leftFoot->pos.z + rightFoot->pos.z);
    extraKey = savedExtraKey;
    blend = savedBlend;
    extraBlend = jetSki->numSubmergedHullPoints / 8.0f * jetSki->curSpeed / KMH_TO_UNITS(120.0f);
    if (extraBlend > 1.0f) {
        extraBlend = 1.0f;
    }
    extraBlend *= SpeedCrouchPoseScale[jetSki->character];
    if (extraBlend < savedExtraBlend && savedExtraKey == 9) {
        extraBlend = savedExtraBlend;
    }
    extraKey = 9;
    BLEND_KEY_POSES(BONE_PELVIS);
    mid2.x = pelvis->pos.x - 0.5 * (leftFoot->pos.x + rightFoot->pos.x);
    mid2.y = pelvis->pos.y - 0.5 * (leftFoot->pos.y + rightFoot->pos.y);
    mid2.z = pelvis->pos.z - 0.5 * (leftFoot->pos.z + rightFoot->pos.z);
    extraKey = savedExtraKey;
    extraBlend = savedExtraBlend;
    blend = savedBlend;
    BLEND_KEY_POSES(BONE_LEFT_FOOT);
    BLEND_KEY_POSES(BONE_RIGHT_FOOT);

    // The pelvis follows its joint like a spring
    pelvisJoint = &jetSki->riderJoints[JOINT_PELVIS].pos;
    rest.x = pelvisJoint->x - 0.5 * (jetSki->riderJoints[JOINT_LEFT_ANKLE].pos.x + jetSki->riderJoints[JOINT_RIGHT_ANKLE].pos.x);
    rest.y = pelvisJoint->y - 0.5 * (jetSki->riderJoints[JOINT_LEFT_ANKLE].pos.y + jetSki->riderJoints[JOINT_RIGHT_ANKLE].pos.y);
    rest.z = pelvisJoint->z - 0.5 * (jetSki->riderJoints[JOINT_LEFT_ANKLE].pos.z + jetSki->riderJoints[JOINT_RIGHT_ANKLE].pos.z);
    gain = 20.0f * pelvisSpring[0][jetSki->character] / stiffness;
    invStiffness = 250.0f / stiffness;
    sx = gain * (mid2.x - rest.x) +
         (jetSki->riderJoints[JOINT_PELVIS].delta.x + invStiffness * ((slot->bones[BONE_JETSKI].pos.x - jetSki->riderJoints[JOINT_JETSKI].pos.x) - jetSki->riderJoints[JOINT_JETSKI].delta.x));
    sy = gain * (mid2.y - rest.y) +
         (jetSki->riderJoints[JOINT_PELVIS].delta.y + invStiffness * ((slot->bones[BONE_JETSKI].pos.y - jetSki->riderJoints[JOINT_JETSKI].pos.y) - jetSki->riderJoints[JOINT_JETSKI].delta.y));
    sz = gain * (mid2.z - rest.z) +
         (jetSki->riderJoints[JOINT_PELVIS].delta.z + invStiffness * ((slot->bones[BONE_JETSKI].pos.z - jetSki->riderJoints[JOINT_JETSKI].pos.z) - jetSki->riderJoints[JOINT_JETSKI].delta.z));
    sy = ApplyRiderBobMaybe(playerId, sy);
    follow = pelvisSpring[1][jetSki->character];
    prevX = pelvis->pos.x;
    prevY = pelvis->pos.y;
    prevZ = pelvis->pos.z;
    dx = (pelvisJoint->x + (0.1f * sx + 0.9f * (slot->bones[BONE_PELVIS].pos.x - jetSki->riderJoints[JOINT_PELVIS].pos.x))) - prevX;
    dy = (pelvisJoint->y + (sy * follow + (slot->bones[BONE_PELVIS].pos.y - jetSki->riderJoints[JOINT_PELVIS].pos.y) * (1.0f - follow))) - prevY;
    dz = (pelvisJoint->z + (0.1f * sz + 0.9f * (slot->bones[BONE_PELVIS].pos.z - jetSki->riderJoints[JOINT_PELVIS].pos.z))) - prevZ;
    rel.x = (prevX + dx) - 0.5 * (leftFoot->pos.x + rightFoot->pos.x);
    rel.z = (prevZ + dz) - 0.5 * (leftFoot->pos.z + rightFoot->pos.z);
    rel.y = (prevY + dy) - 0.5 * (leftFoot->pos.y + rightFoot->pos.y);
    restLen = sqrtf(rest.x * rest.x + rest.y * rest.y + rest.z * rest.z);
    len = sqrtf(rel.x * rel.x + rel.y * rel.y + rel.z * rel.z);
    t = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);
    t = len - restLen;
    if (t <= 0.0f) {
        spring = t * (t * (-0.1f * (1.0f - PelvisCompressSoftness[jetSki->character]))) / len;
    } else {
        spring = t * (t * (0.2f * (1.0f - PelvisStretchSoftness[jetSki->character]))) / len;
    }
    cx = dx - spring * rel.x;
    cy = dy - spring * rel.y;
    cz = dz - spring * rel.z;
    t = PelvisMinLengthScale[jetSki->character] * sqrtf(mid1.x * mid1.x + mid1.y * mid1.y + mid1.z * mid1.z);
    if (len < t) {
        k = len / t;
    } else {
        t = 1.2f * sqrtf(mid0.x * mid0.x + mid0.y * mid0.y + mid0.z * mid0.z);
        if (len > t) {
            k = t / len;
        } else {
            k = 1.0f;
        }
    }
    k = k * k * SlipScale(jetSki, 0.4f);
    cx *= k;
    cy *= k;
    cz *= k;
    lim = jetSki->crouchFrames / 15.0f;
    if (extraKey == 9) {
        lim = 1.0f - lim;
        if (lim < 0.2f) {
            lim = 0.2f;
        }
    } else {
        lim = 1.0f;
    }
    cx = cx > KMH_TO_UNITS(20.0f) ? KMH_TO_UNITS(20.0f) : cx < -KMH_TO_UNITS(20.0f) ? -KMH_TO_UNITS(20.0f) : cx;
    cy = cy > lim * pelvisSpring[2][jetSki->character]     ? lim * pelvisSpring[2][jetSki->character]
       : cy < -lim * pelvisSpring[2][jetSki->character] ? -lim * pelvisSpring[2][jetSki->character]
                                                         : cy;
    cz = cz > KMH_TO_UNITS(20.0f) ? KMH_TO_UNITS(20.0f) : cz < -KMH_TO_UNITS(20.0f) ? -KMH_TO_UNITS(20.0f) : cz;
    len = sqrtf(cx * cx + cy * cy + cz * cz);
    if (len > KMH_TO_UNITS(60.0f)) {
        t = KMH_TO_UNITS(60.0f) / len;
        cx *= t;
        cy *= t;
        cz *= t;
    }
    pelvis->pos.x = prevX + cx;
    pelvis->pos.y = prevY + cy;
    pelvis->pos.z = prevZ + cz;

    t = 1.0f - HandlebarPelvisDamping[jetSki->character];
    dx = (slot->bones[BONE_HANDLEBAR].pos.x + cx * t) - slot->bones[BONE_STEERING_COLUMN].pos.x;
    dy = (slot->bones[BONE_HANDLEBAR].pos.y + cy * t) - slot->bones[BONE_STEERING_COLUMN].pos.y;
    dz = (slot->bones[BONE_HANDLEBAR].pos.z + cz * t) - slot->bones[BONE_STEERING_COLUMN].pos.z;
    t = 1.0f / sqrtf(LenSq(dx, dy, dz));
    slot->bones[BONE_STEERING_COLUMN].dir.x = t * dx;
    slot->bones[BONE_STEERING_COLUMN].dir.y = t * dy;
    slot->bones[BONE_STEERING_COLUMN].dir.z = t * dz;
    lift = 0.8f * blend * cy;
    if (jetSki->riderJoints[JOINT_LEFT_TOE].mode == 1 && cy > 0.0f) {
        slot->bones[BONE_LEFT_FOOT].pos.y += lift;
    }
    if (jetSki->riderJoints[JOINT_RIGHT_TOE].mode == 1 && cy > 0.0f) {
        slot->bones[BONE_RIGHT_FOOT].pos.y += lift;
    }
    BLEND_KEY_POSES_YAW(BONE_ABDOMEN);
    VEC3_SET(slot->bones[BONE_ABDOMEN].pos, slot->bones[BONE_PELVIS].pos);
    VEC3_ADD_SCALED(slot->bones[BONE_HANDLEBAR].pos, slot->bones[BONE_STEERING_COLUMN].pos, slot->bones[BONE_STEERING_COLUMN].dir, DIMS.steeringColumnLength);
    dx = 0.4f * jetSki->smthLeftRightTurnVector.x - jetSki->throttleForwardComponent.x;
    dy = 0.4f * jetSki->smthLeftRightTurnVector.y - jetSki->throttleForwardComponent.y;
    dz = 0.4f * jetSki->smthLeftRightTurnVector.z - jetSki->throttleForwardComponent.z;
    ox = jetSki->upDir.z * dy - jetSki->upDir.y * dz;
    oy = jetSki->upDir.x * dz - jetSki->upDir.z * dx;
    oz = jetSki->upDir.y * dx - jetSki->upDir.x * dy;
    t = 1.0f / sqrtf(LenSq(ox, oy, oz));
    slot->bones[BONE_HANDLEBAR].dir.x = t * ox;
    slot->bones[BONE_HANDLEBAR].dir.y = t * oy;
    slot->bones[BONE_HANDLEBAR].dir.z = t * oz;
    VEC3_SET(slot->bones[BONE_HANDLEBAR].up, jetSki->upDir);
    BLEND_KEY_POSES(BONE_LEFT_THIGH);
    BLEND_KEY_POSES(BONE_LEFT_SHIN);
    BLEND_KEY_POSES(BONE_RIGHT_THIGH);
    BLEND_KEY_POSES(BONE_RIGHT_SHIN);

    // The legs: the hips on each side of the pelvis, then the knees from IK
    hint1.x = slot->bones[BONE_RIGHT_SHIN].pos.x - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.x + slot->bones[BONE_RIGHT_FOOT].pos.x);
    hint1.y = slot->bones[BONE_RIGHT_SHIN].pos.y - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.y + slot->bones[BONE_RIGHT_FOOT].pos.y);
    hint1.z = slot->bones[BONE_RIGHT_SHIN].pos.z - 0.5 * (slot->bones[BONE_RIGHT_THIGH].pos.z + slot->bones[BONE_RIGHT_FOOT].pos.z);
    hint0.x = slot->bones[BONE_LEFT_SHIN].pos.x - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.x + slot->bones[BONE_LEFT_FOOT].pos.x);
    hint0.y = slot->bones[BONE_LEFT_SHIN].pos.y - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.y + slot->bones[BONE_LEFT_FOOT].pos.y);
    hint0.z = slot->bones[BONE_LEFT_SHIN].pos.z - 0.5 * (slot->bones[BONE_LEFT_THIGH].pos.z + slot->bones[BONE_LEFT_FOOT].pos.z);
    baseY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_PELVIS].dir.y * DIMS.pelvisToHipLine;
    baseZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_PELVIS].dir.z * DIMS.pelvisToHipLine;
    baseX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_PELVIS].dir.x * DIMS.pelvisToHipLine;
    sy = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.x - slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.z);
    sz = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.x * slot->bones[BONE_PELVIS].dir.y - slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.x);
    sx = DIMS.hipHalfWidth * (slot->bones[BONE_PELVIS].up.y * slot->bones[BONE_PELVIS].dir.z - slot->bones[BONE_PELVIS].up.z * slot->bones[BONE_PELVIS].dir.y);
    slot->bones[BONE_LEFT_THIGH].pos.x = baseX + sx;
    slot->bones[BONE_LEFT_THIGH].pos.y = baseY + sy;
    slot->bones[BONE_LEFT_THIGH].pos.z = baseZ + sz;
    slot->bones[BONE_RIGHT_THIGH].pos.x = baseX - sx;
    slot->bones[BONE_RIGHT_THIGH].pos.y = baseY - sy;
    slot->bones[BONE_RIGHT_THIGH].pos.z = baseZ - sz;
    SolveTwoBoneIkMaybe(&slot->bones[BONE_LEFT_SHIN].pos.x, &slot->bones[BONE_LEFT_SHIN].pos.y, &slot->bones[BONE_LEFT_SHIN].pos.z, slot->bones[BONE_LEFT_THIGH].pos.x,
                        slot->bones[BONE_LEFT_THIGH].pos.y, slot->bones[BONE_LEFT_THIGH].pos.z, slot->bones[BONE_LEFT_FOOT].pos.x, slot->bones[BONE_LEFT_FOOT].pos.y,
                        slot->bones[BONE_LEFT_FOOT].pos.z, DIMS.thighLength * DIMS.thighLength, DIMS.shinLength * DIMS.shinLength, hint0.x, hint0.y, hint0.z);
    SolveTwoBoneIkMaybe(&slot->bones[BONE_RIGHT_SHIN].pos.x, &slot->bones[BONE_RIGHT_SHIN].pos.y, &slot->bones[BONE_RIGHT_SHIN].pos.z, slot->bones[BONE_RIGHT_THIGH].pos.x,
                        slot->bones[BONE_RIGHT_THIGH].pos.y, slot->bones[BONE_RIGHT_THIGH].pos.z, slot->bones[BONE_RIGHT_FOOT].pos.x, slot->bones[BONE_RIGHT_FOOT].pos.y,
                        slot->bones[BONE_RIGHT_FOOT].pos.z, DIMS.thighLength * DIMS.thighLength, DIMS.shinLength * DIMS.shinLength, hint1.x, hint1.y, hint1.z);
    VEC3_SUB(slot->bones[BONE_LEFT_THIGH].dir, slot->bones[BONE_LEFT_SHIN].pos, slot->bones[BONE_LEFT_THIGH].pos);
    OrthonormalizeBoneFrame(&slot->bones[BONE_LEFT_THIGH]);
    VEC3_SUB(slot->bones[BONE_LEFT_SHIN].dir, slot->bones[BONE_LEFT_FOOT].pos, slot->bones[BONE_LEFT_SHIN].pos);
    OrthonormalizeBoneFrame(&slot->bones[BONE_LEFT_SHIN]);
    VEC3_SUB(slot->bones[BONE_RIGHT_THIGH].dir, slot->bones[BONE_RIGHT_SHIN].pos, slot->bones[BONE_RIGHT_THIGH].pos);
    OrthonormalizeBoneFrame(&slot->bones[BONE_RIGHT_THIGH]);
    VEC3_SUB(slot->bones[BONE_RIGHT_SHIN].dir, slot->bones[BONE_RIGHT_FOOT].pos, slot->bones[BONE_RIGHT_SHIN].pos);
    OrthonormalizeBoneFrame(&slot->bones[BONE_RIGHT_SHIN]);

    // The arms: the hands on the grips, the shoulders on each side of the chest, then the elbows from IK
    if (jetSki->riderJoints[JOINT_LEFT_FINGERS].mode == 2) {
        slot->bones[BONE_LEFT_HAND].dir.x = slot->bones[BONE_HANDLEBAR].up.z * slot->bones[BONE_HANDLEBAR].dir.y - slot->bones[BONE_HANDLEBAR].up.y * slot->bones[BONE_HANDLEBAR].dir.z;
        slot->bones[BONE_LEFT_HAND].dir.y = slot->bones[BONE_HANDLEBAR].up.x * slot->bones[BONE_HANDLEBAR].dir.z - slot->bones[BONE_HANDLEBAR].up.z * slot->bones[BONE_HANDLEBAR].dir.x;
        slot->bones[BONE_LEFT_HAND].dir.z = slot->bones[BONE_HANDLEBAR].up.y * slot->bones[BONE_HANDLEBAR].dir.x - slot->bones[BONE_HANDLEBAR].up.x * slot->bones[BONE_HANDLEBAR].dir.y;
    }
    if (jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode == 3) {
        slot->bones[BONE_RIGHT_HAND].dir.x = slot->bones[BONE_HANDLEBAR].up.z * slot->bones[BONE_HANDLEBAR].dir.y - slot->bones[BONE_HANDLEBAR].up.y * slot->bones[BONE_HANDLEBAR].dir.z;
        slot->bones[BONE_RIGHT_HAND].dir.y = slot->bones[BONE_HANDLEBAR].up.x * slot->bones[BONE_HANDLEBAR].dir.z - slot->bones[BONE_HANDLEBAR].up.z * slot->bones[BONE_HANDLEBAR].dir.x;
        slot->bones[BONE_RIGHT_HAND].dir.z = slot->bones[BONE_HANDLEBAR].up.y * slot->bones[BONE_HANDLEBAR].dir.x - slot->bones[BONE_HANDLEBAR].up.x * slot->bones[BONE_HANDLEBAR].dir.y;
    }
    t = DIMS.gripOffset + DIMS.handLength;
    baseX = slot->bones[BONE_HANDLEBAR].pos.x - t * slot->bones[BONE_LEFT_HAND].dir.x;
    baseY = slot->bones[BONE_HANDLEBAR].pos.y - t * slot->bones[BONE_LEFT_HAND].dir.y;
    baseZ = slot->bones[BONE_HANDLEBAR].pos.z - t * slot->bones[BONE_LEFT_HAND].dir.z;
    sx = slot->bones[BONE_HANDLEBAR].dir.x * DIMS.gripHalfWidth;
    sy = slot->bones[BONE_HANDLEBAR].dir.y * DIMS.gripHalfWidth;
    sz = slot->bones[BONE_HANDLEBAR].dir.z * DIMS.gripHalfWidth;
    if (jetSki->riderJoints[JOINT_LEFT_FINGERS].mode == 2) {
        slot->bones[BONE_LEFT_HAND].pos.x = baseX + sx;
        slot->bones[BONE_LEFT_HAND].pos.y = baseY + sy;
        slot->bones[BONE_LEFT_HAND].pos.z = baseZ + sz;
        VEC3_SET(slot->bones[BONE_LEFT_HAND].up, slot->bones[BONE_HANDLEBAR].up);
    } else {
        BLEND_KEY_POSES(BONE_LEFT_HAND);
        slot->bones[BONE_LEFT_HAND].pos.x += cx;
        slot->bones[BONE_LEFT_HAND].pos.y += cy;
        slot->bones[BONE_LEFT_HAND].pos.z += cz;
    }
    if (jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode == 3) {
        slot->bones[BONE_RIGHT_HAND].pos.x = baseX - sx;
        slot->bones[BONE_RIGHT_HAND].pos.y = baseY - sy;
        slot->bones[BONE_RIGHT_HAND].pos.z = baseZ - sz;
        VEC3_SET(slot->bones[BONE_RIGHT_HAND].up, slot->bones[BONE_HANDLEBAR].up);
    } else {
        BLEND_KEY_POSES(BONE_RIGHT_HAND);
        slot->bones[BONE_RIGHT_HAND].pos.x += cx;
        slot->bones[BONE_RIGHT_HAND].pos.y += cy;
        slot->bones[BONE_RIGHT_HAND].pos.z += cz;
    }
    BLEND_KEY_POSES_YAW(BONE_CHEST);
    VEC3_ADD_SCALED(slot->bones[BONE_CHEST].pos, slot->bones[BONE_ABDOMEN].pos, slot->bones[BONE_ABDOMEN].dir, DIMS.abdomenLength);
    baseX = slot->bones[BONE_CHEST].pos.x + slot->bones[BONE_CHEST].dir.x * DIMS.chestToShoulderLine;
    baseY = slot->bones[BONE_CHEST].pos.y + slot->bones[BONE_CHEST].dir.y * DIMS.chestToShoulderLine;
    baseZ = slot->bones[BONE_CHEST].pos.z + slot->bones[BONE_CHEST].dir.z * DIMS.chestToShoulderLine;
    sx = DIMS.shoulderHalfWidth * (slot->bones[BONE_CHEST].up.y * slot->bones[BONE_CHEST].dir.z - slot->bones[BONE_CHEST].up.z * slot->bones[BONE_CHEST].dir.y);
    sy = DIMS.shoulderHalfWidth * (slot->bones[BONE_CHEST].up.z * slot->bones[BONE_CHEST].dir.x - slot->bones[BONE_CHEST].up.x * slot->bones[BONE_CHEST].dir.z);
    sz = DIMS.shoulderHalfWidth * (slot->bones[BONE_CHEST].up.x * slot->bones[BONE_CHEST].dir.y - slot->bones[BONE_CHEST].up.y * slot->bones[BONE_CHEST].dir.x);
    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = baseX - sx;
    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = baseY - sy;
    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = baseZ - sz;
    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = baseX + sx;
    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = baseY + sy;
    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = baseZ + sz;
    maxLenSq = (DIMS.forearmLength + DIMS.upperArmLength) * (DIMS.forearmLength + DIMS.upperArmLength);
    for (iter = 0; iter < 3; iter++) {
        dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - slot->bones[BONE_LEFT_HAND].pos.x;
        dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - slot->bones[BONE_LEFT_HAND].pos.y;
        dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - slot->bones[BONE_LEFT_HAND].pos.z;
        if (LenSq(dx, dy, dz) > maxLenSq) {
            t = (DIMS.forearmLength + DIMS.upperArmLength) / sqrtf(LenSq(dx, dy, dz));
            slot->bones[BONE_LEFT_UPPER_ARM].pos.x = slot->bones[BONE_LEFT_HAND].pos.x + t * dx;
            slot->bones[BONE_LEFT_UPPER_ARM].pos.y = slot->bones[BONE_LEFT_HAND].pos.y + t * dy;
            slot->bones[BONE_LEFT_UPPER_ARM].pos.z = slot->bones[BONE_LEFT_HAND].pos.z + t * dz;
        }
        dx = slot->bones[BONE_RIGHT_UPPER_ARM].pos.x - slot->bones[BONE_RIGHT_HAND].pos.x;
        dy = slot->bones[BONE_RIGHT_UPPER_ARM].pos.y - slot->bones[BONE_RIGHT_HAND].pos.y;
        dz = slot->bones[BONE_RIGHT_UPPER_ARM].pos.z - slot->bones[BONE_RIGHT_HAND].pos.z;
        if (LenSq(dx, dy, dz) > maxLenSq) {
            t = (DIMS.forearmLength + DIMS.upperArmLength) / sqrtf(LenSq(dx, dy, dz));
            slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = slot->bones[BONE_RIGHT_HAND].pos.x + t * dx;
            slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = slot->bones[BONE_RIGHT_HAND].pos.y + t * dy;
            slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = slot->bones[BONE_RIGHT_HAND].pos.z + t * dz;
        }
        dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - slot->bones[BONE_CHEST].pos.x;
        dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - slot->bones[BONE_CHEST].pos.y;
        dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - slot->bones[BONE_CHEST].pos.z;
        t = DIMS.chestToShoulder / sqrtf(LenSq(dx, dy, dz));
        slot->bones[BONE_LEFT_UPPER_ARM].pos.x = slot->bones[BONE_CHEST].pos.x + t * dx;
        slot->bones[BONE_LEFT_UPPER_ARM].pos.y = slot->bones[BONE_CHEST].pos.y + t * dy;
        slot->bones[BONE_LEFT_UPPER_ARM].pos.z = slot->bones[BONE_CHEST].pos.z + t * dz;
        dx = slot->bones[BONE_RIGHT_UPPER_ARM].pos.x - slot->bones[BONE_CHEST].pos.x;
        dy = slot->bones[BONE_RIGHT_UPPER_ARM].pos.y - slot->bones[BONE_CHEST].pos.y;
        dz = slot->bones[BONE_RIGHT_UPPER_ARM].pos.z - slot->bones[BONE_CHEST].pos.z;
        t = DIMS.chestToShoulder / sqrtf(LenSq(dx, dy, dz));
        slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = slot->bones[BONE_CHEST].pos.x + t * dx;
        slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = slot->bones[BONE_CHEST].pos.y + t * dy;
        slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = slot->bones[BONE_CHEST].pos.z + t * dz;
        dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - slot->bones[BONE_RIGHT_UPPER_ARM].pos.x;
        dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - slot->bones[BONE_RIGHT_UPPER_ARM].pos.y;
        dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - slot->bones[BONE_RIGHT_UPPER_ARM].pos.z;
        t = DIMS.shoulderHalfWidth / sqrtf(LenSq(dx, dy, dz));
        dx *= t;
        dy *= t;
        dz *= t;
        ox = 0.5 * (slot->bones[BONE_LEFT_UPPER_ARM].pos.x + slot->bones[BONE_RIGHT_UPPER_ARM].pos.x);
        slot->bones[BONE_LEFT_UPPER_ARM].pos.x = ox + dx;
        oy = 0.5 * (slot->bones[BONE_LEFT_UPPER_ARM].pos.y + slot->bones[BONE_RIGHT_UPPER_ARM].pos.y);
        slot->bones[BONE_LEFT_UPPER_ARM].pos.y = oy + dy;
        oz = 0.5 * (slot->bones[BONE_LEFT_UPPER_ARM].pos.z + slot->bones[BONE_RIGHT_UPPER_ARM].pos.z);
        slot->bones[BONE_LEFT_UPPER_ARM].pos.z = oz + dz;
        slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = ox - dx;
        slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = oy - dy;
        slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = oz - dz;
    }
    dx = 0.5 * (slot->bones[BONE_LEFT_UPPER_ARM].pos.x + slot->bones[BONE_RIGHT_UPPER_ARM].pos.x) - slot->bones[BONE_CHEST].pos.x;
    dy = 0.5 * (slot->bones[BONE_LEFT_UPPER_ARM].pos.y + slot->bones[BONE_RIGHT_UPPER_ARM].pos.y) - slot->bones[BONE_CHEST].pos.y;
    dz = 0.5 * (slot->bones[BONE_LEFT_UPPER_ARM].pos.z + slot->bones[BONE_RIGHT_UPPER_ARM].pos.z) - slot->bones[BONE_CHEST].pos.z;
    t = 1.0f / sqrtf(LenSq(dx, dy, dz));
    slot->bones[BONE_CHEST].dir.x = t * dx;
    slot->bones[BONE_CHEST].dir.y = t * dy;
    slot->bones[BONE_CHEST].dir.z = t * dz;
    rx = (slot->bones[BONE_RIGHT_UPPER_ARM].pos.z - slot->bones[BONE_CHEST].pos.z) * (slot->bones[BONE_LEFT_UPPER_ARM].pos.y - slot->bones[BONE_CHEST].pos.y) - (slot->bones[BONE_RIGHT_UPPER_ARM].pos.y - slot->bones[BONE_CHEST].pos.y) * (slot->bones[BONE_LEFT_UPPER_ARM].pos.z - slot->bones[BONE_CHEST].pos.z);
    ry = (slot->bones[BONE_RIGHT_UPPER_ARM].pos.x - slot->bones[BONE_CHEST].pos.x) * (slot->bones[BONE_LEFT_UPPER_ARM].pos.z - slot->bones[BONE_CHEST].pos.z) - (slot->bones[BONE_RIGHT_UPPER_ARM].pos.z - slot->bones[BONE_CHEST].pos.z) * (slot->bones[BONE_LEFT_UPPER_ARM].pos.x - slot->bones[BONE_CHEST].pos.x);
    rz = (slot->bones[BONE_RIGHT_UPPER_ARM].pos.y - slot->bones[BONE_CHEST].pos.y) * (slot->bones[BONE_LEFT_UPPER_ARM].pos.x - slot->bones[BONE_CHEST].pos.x) - (slot->bones[BONE_RIGHT_UPPER_ARM].pos.x - slot->bones[BONE_CHEST].pos.x) * (slot->bones[BONE_LEFT_UPPER_ARM].pos.y - slot->bones[BONE_CHEST].pos.y);
    t = 1.0f / sqrtf(LenSq(rx, ry, rz));
    slot->bones[BONE_CHEST].up.x = t * rx;
    slot->bones[BONE_CHEST].up.y = t * ry;
    slot->bones[BONE_CHEST].up.z = t * rz;
    if (jetSki->riderJoints[JOINT_LEFT_FINGERS].mode == 2) {
        boneB = &slot->bones[BONE_LEFT_UPPER_ARM];
        boneA = &slot->bones[BONE_LEFT_FOREARM];
        boneC = &slot->bones[BONE_LEFT_HAND];
        hint0.x = 1.5f * jetSki->leftDir.x + (-jetSki->forwardDir.x - jetSki->upDir.x);
        hint0.y = 1.5f * jetSki->leftDir.y + (-jetSki->forwardDir.y - jetSki->upDir.y);
        hint0.z = 1.5f * jetSki->leftDir.z + (-jetSki->forwardDir.z - jetSki->upDir.z);
        SolveTwoBoneIkMaybe(&boneA->pos.x, &boneA->pos.y, &boneA->pos.z, boneB->pos.x, boneB->pos.y, boneB->pos.z,
                            boneC->pos.x, boneC->pos.y, boneC->pos.z, DIMS.upperArmLength * DIMS.upperArmLength, DIMS.forearmLength * DIMS.forearmLength,
                            hint0.x, hint0.y, hint0.z);
        VEC3_SUB(boneB->dir, boneA->pos, boneB->pos);
        VEC3_SET(boneB->up, jetSki->forwardDir);
        OrthonormalizeBoneFrame(boneB);
        VEC3_SUB(boneA->dir, boneC->pos, boneA->pos);
        VEC3_SET(boneA->up, jetSki->upDir);
        OrthonormalizeBoneFrame(boneA);
    } else {
        BLEND_KEY_POSES_YAW(BONE_LEFT_UPPER_ARM);
        BLEND_KEY_POSES(BONE_LEFT_FOREARM);
        BLEND_KEY_POSES(BONE_LEFT_HAND);
    }
    if (jetSki->riderJoints[JOINT_RIGHT_FINGERS].mode == 3) {
        boneB = &slot->bones[BONE_RIGHT_UPPER_ARM];
        boneA = &slot->bones[BONE_RIGHT_FOREARM];
        boneC = &slot->bones[BONE_RIGHT_HAND];
        hint1.x = (-jetSki->forwardDir.x - jetSki->upDir.x) - 1.5f * jetSki->leftDir.x;
        hint1.y = (-jetSki->forwardDir.y - jetSki->upDir.y) - 1.5f * jetSki->leftDir.y;
        hint1.z = (-jetSki->forwardDir.z - jetSki->upDir.z) - 1.5f * jetSki->leftDir.z;
        SolveTwoBoneIkMaybe(&boneA->pos.x, &boneA->pos.y, &boneA->pos.z, boneB->pos.x, boneB->pos.y, boneB->pos.z,
                            boneC->pos.x, boneC->pos.y, boneC->pos.z, DIMS.upperArmLength * DIMS.upperArmLength, DIMS.forearmLength * DIMS.forearmLength,
                            hint1.x, hint1.y, hint1.z);
        VEC3_SUB(boneB->dir, boneA->pos, boneB->pos);
        VEC3_SET(boneB->up, jetSki->forwardDir);
        OrthonormalizeBoneFrame(boneB);
        VEC3_SUB(boneA->dir, boneC->pos, boneA->pos);
        VEC3_SET(boneA->up, jetSki->upDir);
        OrthonormalizeBoneFrame(boneA);
    } else {
        BLEND_KEY_POSES_YAW(BONE_RIGHT_UPPER_ARM);
        BLEND_KEY_POSES(BONE_RIGHT_FOREARM);
        BLEND_KEY_POSES(BONE_RIGHT_HAND);
    }

    // The neck and the head, which turns with the stick and towards a racer that is catching up
    BLEND_KEY_POSES_YAW(BONE_NECK);
    BLEND_KEY_POSES_YAW(BONE_HEAD);
    chest = &slot->bones[BONE_CHEST];
    head = &slot->bones[BONE_HEAD];
    neck = &slot->bones[BONE_NECK];
    t = DIMS.chestToShoulderLine + DIMS.shoulderLineToNeck;
    neck->pos.x = chest->pos.x + t * chest->dir.x;
    neck->pos.y = chest->pos.y + t * chest->dir.y;
    neck->pos.z = chest->pos.z + t * chest->dir.z;
    VEC3_ADD_SCALED(head->pos, neck->pos, neck->dir, DIMS.neckLength);
    if (extraKey != 14) {
        angle = roundToInt(1.2f * jetSki->smoothedStickX) + 0x400;
        k = jetSki->forwardDir.x * jetSki->forwardDir.x + jetSki->forwardDir.z * jetSki->forwardDir.z;
        t = jetSki->leftDir.x * jetSki->leftDir.x + jetSki->leftDir.z * jetSki->leftDir.z;
        upScale = jetSki->upDir.y > 0.0f ? 0.1f : 1.0f;
        if (AbsF(k) > 0.0001f) {
            if (AbsF(t) > 0.0001f) {
                sinA = SinTable[angle & 0xFFF] / sqrtf(k);
                cosA = SinTable[(angle + 0x400) & 0xFFF] / sqrtf(t);
                head->dir.x = sinA * jetSki->forwardDir.x + cosA * jetSki->leftDir.x;
                head->dir.y = upScale * (sinA * jetSki->forwardDir.y + cosA * jetSki->leftDir.y);
                head->dir.z = sinA * jetSki->forwardDir.z + cosA * jetSki->leftDir.z;
                head->up.x = upScale * jetSki->upDir.x;
                head->up.y = 1.0f + upScale * jetSki->upDir.y - upScale;
                head->up.z = upScale * jetSki->upDir.z;
                OrthonormalizeBoneFrame(head);
            }
        }
    }
    if (!jetSki->isCpuControlled && jetSki->lookAtRacerState != 0 && jetSki->lookAtRacerState != 4) {
        lookBlend = (f32)jetSki->lookAtRacerTimer / (f32)LookAtRacerTurnFrames[jetSki->character];
        if (lookBlend > 1.0f) {
            lookBlend = 1.0f;
        }
        keep = 1.0f - lookBlend;
        if (jetSki->lookAtRacerState > 0) {
            lookBlend = -lookBlend;
        }
        OrthonormalizeBoneFrame(chest);
        side.x = chest->up.y * chest->dir.z - chest->up.z * chest->dir.y;
        side.y = chest->up.z * chest->dir.x - chest->up.x * chest->dir.z;
        side.z = chest->up.x * chest->dir.y - chest->up.y * chest->dir.x;
        if (jetSki->lookAtRacerState > 0) {
            side.x -= head->dir.x * LookAtRacerHeadTwist[jetSki->character];
            side.z -= head->dir.z * LookAtRacerHeadTwist[jetSki->character];
        } else {
            side.x += head->dir.x * LookAtRacerHeadTwist[jetSki->character];
            side.z += head->dir.z * LookAtRacerHeadTwist[jetSki->character];
        }
        head->dir.x = keep * head->dir.x - lookBlend * side.x;
        head->dir.y = keep * head->dir.y - lookBlend * side.y;
        head->dir.z = keep * head->dir.z - lookBlend * side.z;
        OrthonormalizeBoneFrame(head);
    }
}
