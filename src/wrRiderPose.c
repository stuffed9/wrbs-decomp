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
extern u8 lbl_806912F0;
extern const CharacterVoices lbl_8016DC28[];
extern f32 SinTable[4096];
extern const f32 lbl_80692FC4; // TODO: name. KMH_TO_UNITS(120.0f), shared by several TUs
extern const u16 lbl_80692FD8; // TODO: name. 0: the debug buttons that force the head turn are off

// The tables below are [character].
// TODO: names. They are defined by another TU (see todo.md).
extern const f32 lbl_8016F720[8]; // the lean at which the left lean pose is reached
extern const f32 lbl_8016F740[8]; // the lean at which the right lean pose is reached
extern const u16 lbl_8016F760[8]; // the length of the side slip average
extern const f32 lbl_8016F870[8]; // the bob period, in frames
extern const f32 lbl_8016F890[8]; // the bob amplitude
extern const f32 lbl_8016F7B0[8]; // sets the stiffness of the chest spring
extern const f32 lbl_8016F7D0[8];
extern const f32 lbl_8016F7F0[8];
extern const f32 lbl_8016F810[8];
extern const f32 lbl_8016F830[8];
extern const f32 lbl_8016F850[8];
extern const f32 lbl_8016F8E0[8];
extern const u16 lbl_8016F900[8]; // the frames to turn the head towards a racer
extern const u16 lbl_8016F910[8]; // the frames to hold the head turned
extern const f32 lbl_8016FAA0[3][8];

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

// TODO: nonmatching, frame-only (6 wrong lines): the inline sqrtf and AbsF temporaries sit 16 bytes lower than
// the original's. The original has them right below unusedA and unusedB, and 16 more bytes below them, so
// they are the temporaries of some inline expanded after the AbsF, not a declared local: PAD_STACK(16) stands
// in for them (without it the frame is 0x60, not 0x70).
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
    PAD_STACK(16);

    if (jetSki->isCpuControlled) {
        jetSki->sideSlipAvg.avg = jetSki->sideSlipMaybe;
    } else {
        idx = jetSki->sideSlipAvg.writeIdx;
        len = lbl_8016F760[jetSki->character];
        n = len;
        if (len > 30) {
            n = 30;
        }
        sample = jetSki->sideSlipMaybe / n;
        jetSki->sideSlipAvg.avg += sample - jetSki->sideSlipAvg.samples[idx];
        jetSki->sideSlipAvg.samples[idx++] = sample;
        jetSki->sideSlipAvg.writeIdx = idx % n;
        if (WallHitPredictedAhead[playerId] && jetSki->speedLurchPhaseMaybe == 0 && jetSki->crouchBlend < 0.3f &&
            jetSki->avgSpeed > lbl_80692FC4) {
            jetSki->speedLurchPhaseMaybe = 1;
            if (lbl_806912F0 == 0) {
                QueueVoiceSfx(0x1A, 0, 7, 0, 2, 0xC);
            } else {
                QueueVoiceSfx(lbl_8016DC28[jetSki->character].unk10, 0, 8, 0, 1, 0xC);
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
        limit = lbl_8016F720[jetSki->character];
        if (limit < 0.0001f || limit > 0.9999f) {
            *keyA = 0;
            *keyB = 3;
            *blend = -jetSki->sideSlipAvg.avg;
            jetSki->riderJoints[20].mode = 4;
        } else {
            if (jetSki->sideSlipAvg.avg > -limit) {
                *keyA = 0;
                *keyB = 13;
                *blend = -jetSki->sideSlipAvg.avg / lbl_8016F720[jetSki->character];
            } else {
                *keyA = 13;
                *keyB = 3;
                limit = lbl_8016F720[jetSki->character];
                *blend = -(jetSki->sideSlipAvg.avg + limit) / (1.0f - limit);
            }
        }
        jetSki->riderJoints[11].mode = 1;
        if (*blend > 0.1f) {
            jetSki->riderJoints[12].mode = 1;
        } else {
            jetSki->riderJoints[12].mode = 4;
        }
    } else {
        limit = lbl_8016F740[jetSki->character];
        if (limit < 0.0001f || limit > 0.9999f) {
            *keyA = 0;
            *keyB = 2;
            *blend = jetSki->sideSlipAvg.avg;
            jetSki->riderJoints[12].mode = 4;
        } else {
            if (jetSki->sideSlipAvg.avg < limit) {
                *keyA = 0;
                *keyB = 17;
                *blend = jetSki->sideSlipAvg.avg / lbl_8016F740[jetSki->character];
            } else {
                *keyA = 17;
                *keyB = 2;
                limit = lbl_8016F740[jetSki->character];
                *blend = (jetSki->sideSlipAvg.avg - limit) / (1.0f - limit);
            }
            jetSki->riderJoints[19].mode = 1;
            if (*blend > 0.1f) {
                jetSki->riderJoints[20].mode = 1;
            } else {
                jetSki->riderJoints[20].mode = 4;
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
        } else if (jetSki->avgSpeed > 0.8f * lbl_80692FC4 && phase < 20) {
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
    if (lbl_80692FD8 != 0) {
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
        if (jetSki->lookAtRacerTimer >= lbl_8016F900[jetSki->character] + lbl_8016F910[jetSki->character]) {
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
    RiderBobStep[playerId] = 4096.0f / lbl_8016F870[jetSki->character];
    RiderBobAmp[playerId] = lbl_8016F890[jetSki->character];
    RiderBobSeed[playerId] = playerId + 0x506;
}

// TODO: about 24 wrong lines, all in the return expression: the original loads 0.7f after the fabs and keeps
// speedScale in f6 (ours f5), so the float registers of the tail differ.
// The bob local gives the original's operand order of the RiderBobAmp and sine multiplies (24 wrong lines, 22 without
// it but with those multiplies reversed). Tried: every declaration order, double 0.7 (fmul), other operand orders,
// locals for the amplitude, the sine or the side-slip factor, rewrite_search.
f32 ApplyRiderBobMaybe(s32 playerId, f32 vel) {
    JetSki* jetSki = &JetSkis[playerId];
    f32 speedScale;
    f32 bobWeight;
    f32 bob;
    PAD_STACK(16);

    speedScale = 1.0f + 1.5f * jetSki->curSpeed / KMH_TO_UNITS(100.0f);
    if (speedScale > 2.5f) {
        speedScale = 2.5f;
    }
    RiderBobPhase[playerId] = RiderBobPhase[playerId] + speedScale * RiderBobStep[playerId];
    if (RiderBobPhase[playerId] > 0xFFF) {
        RiderBobPhase[playerId] = 0;
        RiderBobSeed[playerId] = RiderBobSeed[playerId] * 1103515245 + 12345;
        RiderBobStep[playerId] = 2048.0f / lbl_8016F870[jetSki->character];
        RiderBobAmp[playerId] = 2.0f * lbl_8016F890[jetSki->character];
        if (RiderBobAmp[playerId] > 2.0f) {
            RiderBobAmp[playerId] = 2.0f;
        }
    }
    bobWeight = 1.0f - vel * vel / 6.25f;
    if (bobWeight < 0.0f || jetSki->numSubmergedHullPoints <= 0) {
        bobWeight = 0.0f;
    }
    bob = (speedScale - 1.0f) * (bobWeight * (f32)(1.0 - 0.7f * fabsf(jetSki->sideSlipMaybe)));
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
        BoneFrame full;                                                                                        \
        BoneFrame yawOnly;                                                                                     \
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

#define DIMS lbl_805A4640.dims[skeleton]

// TODO: nonmatching, 89 lines differ with registers and stack offsets masked, all scheduling and
// registers (same instructions); left: the chest spring before and after ApplyRiderBobMaybe and the arm
// IK setup are scheduled differently (the y, z, x orders of the shoulders and of the leg cross product
// are what scored best), and the frame is 0x38 bytes short at its bottom (below the inline
// sqrtf and AbsF temporaries, so not a declared local).
// The original has 0x70 bytes between the BoneFrame temporaries and the keys: rel, rest and mid0..mid2 as
// Vec (they also improve the registers), the four scalars that keep a slot, and PAD_STACK(36). The pad
// stands for 3 Vecs' worth: side, prevChest and hint0 as Vec filled it, with the same code, so their only
// evidence was the frame. The stiffness and upScale ternaries each add 4 bytes there (8 too many) but
// improve the registers (540 to 491 wrong lines with stack offsets masked), so the pad or those ternaries
// are probably wrong. hint1 as a Vec makes the arm IK worse (136).
// The leg loop keeps the inline sqrtf's copy only with one named sum (written twice it matches), and the
// root of the forward and left lengths needs a reused local.
void BuildRegularPose(s32 playerId, PoseSlot* slot) {
    const f32 (*chestSpring)[8] = lbl_8016FAA0; // the original sets its address up first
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
    Vec* chestPos;
    BoneFrame* bone0;
    BoneFrame* bone3;
    BoneFrame* bone6;
    BoneFrame* bone8;
    BoneFrame* bone10;
    BoneFrame* bone9;
    BoneFrame* boneA;
    BoneFrame* boneB;
    BoneFrame* boneC;
    s32 i;
    s32 iter;
    s32 savedExtraKey;
    s32 angle;
    f32 savedExtraBlend;
    f32 savedBlend;
    f32 speed;
    f32 minSpeed;
    f32 yawBlend;
    f32 t;
    f32 stiffness;
    f32 invStiffness;
    f32 gain;
    f32 keep;
    f32 lookBlend;
    f32 sideX;
    f32 sideY;
    f32 sideZ;
    f32 prevChestX;
    f32 prevChestY;
    f32 prevChestZ;
    f32 vertSway;
    f32 dotUp;
    f32 dotFwd;
    f32 sx;
    f32 sy;
    f32 sz;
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
    f32 unusedLen; // computed, then not used
    f32 spring;
    f32 follow;
    f32 lift;
    f32 hint0x;
    f32 hint0y;
    f32 hint0z;
    f32 hint1x;
    f32 hint1y;
    f32 hint1z;
    f32 baseX;
    f32 baseY;
    f32 baseZ;
    f32 maxLenSq;
    f32 upScale;
    f32 sinA;
    f32 cosA;
    f32 k;
    PAD_STACK(36);

    ComputeRiderLeanPoseBlendMaybe(playerId, &keyA, &keyB, &blend, &extraKey, &extraBlend);
    UpdateLookAtNearestRacerMaybe(playerId);
    if (!jetSki->isCpuControlled && jetSki->lookAtRacerState != 0 && jetSki->lookAtRacerState != 4) {
        if (jetSki->lookAtRacerState > 0) {
            extraKey = 15;
        } else {
            extraKey = 16;
        }
        extraBlend = (f32)jetSki->lookAtRacerTimer / (f32)lbl_8016F900[jetSki->character];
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

    speed = sqrtf(jetSki->velocity.x * jetSki->velocity.x + jetSki->velocity.z * jetSki->velocity.z);
    minSpeed = 5.0f * AbsF(jetSki->leftDir.y);
    speed = speed > minSpeed ? speed : minSpeed;
    if (jetSki->crouchFrames != 0) {
        speed += KMH_TO_UNITS(2.0f) * jetSki->crouchFrames;
    } else {
        speed += KMH_TO_UNITS(2.0) * fabs(jetSki->shoulderLeanCounter);
    }
    yawBlend = speed >= KMH_TO_UNITS(20.0f) ? 1.0f : speed / KMH_TO_UNITS(20.0f);
    if (yawBlend < 1.0f) {
        t = 5.0f * yawBlend;
        if (t > 1.0f) {
            t = 1.0f;
        }
        blend *= t * t;
    }

    // The jetski, the hips on the seat and the spine
    BLEND_KEY_POSES(19);
    BLEND_KEY_POSES(18);
    vertSway = jetSki->riderVertSwayRatio;
    dotUp = slot->bones[18].dir.x * slot->bones[19].up.x + slot->bones[18].dir.y * slot->bones[19].up.y +
            slot->bones[18].dir.z * slot->bones[19].up.z;
    dotFwd = slot->bones[18].dir.x * slot->bones[19].dir.x + slot->bones[18].dir.y * slot->bones[19].dir.y +
             slot->bones[18].dir.z * slot->bones[19].dir.z;
    slot->bones[18].dir.x = vertSway * dotUp * jetSki->upDir.x + dotFwd * jetSki->forwardDir.x;
    slot->bones[18].dir.y = vertSway * dotUp * jetSki->upDir.y + dotFwd * jetSki->forwardDir.y;
    slot->bones[18].dir.z = vertSway * dotUp * jetSki->upDir.z + dotFwd * jetSki->forwardDir.z;
    VEC3_SET(slot->bones[18].up, jetSki->upDir);
    slot->bones[18].pos.x = jetSki->position.x + jetSki->forwardDir.x * lbl_805A4880[jetSki->character][3].x +
                            jetSki->upDir.x * lbl_805A4880[jetSki->character][3].z;
    slot->bones[18].pos.y = jetSki->position.y + jetSki->forwardDir.y * lbl_805A4880[jetSki->character][3].x +
                            jetSki->upDir.y * lbl_805A4880[jetSki->character][3].z;
    slot->bones[18].pos.z = jetSki->position.z + jetSki->forwardDir.z * lbl_805A4880[jetSki->character][3].x +
                            jetSki->upDir.z * lbl_805A4880[jetSki->character][3].z;
    OrthonormalizeBoneFrame(&slot->bones[18]);
    VEC3_SET(slot->bones[19].pos, jetSki->position);
    VEC3_SET(slot->bones[19].dir, jetSki->forwardDir);
    VEC3_SET(slot->bones[19].up, jetSki->upDir);
    BLEND_KEY_POSES(17);

    stiffness = lbl_8016F7B0[jetSki->character] < 250.0f ? 5.0f * (25.0f + (250.0f - lbl_8016F7B0[jetSki->character])) : 125.0f;

    // The chest relative to the hands, in three poses
    bone0 = &slot->bones[0];
    bone3 = &slot->bones[3];
    bone6 = &slot->bones[6];
    savedExtraBlend = extraBlend;
    savedBlend = blend;
    extraBlend = 0.0f;
    savedExtraKey = extraKey;
    blend = 0.0f;
    BLEND_KEY_POSES(6);
    BLEND_KEY_POSES(0);
    BLEND_KEY_POSES(3);
    mid0.x = bone6->pos.x - 0.5 * (bone0->pos.x + bone3->pos.x);
    mid0.y = bone6->pos.y - 0.5 * (bone0->pos.y + bone3->pos.y);
    mid0.z = bone6->pos.z - 0.5 * (bone0->pos.z + bone3->pos.z);
    extraKey = 9;
    extraBlend = 1.0f;
    blend = 0.0f;
    BLEND_KEY_POSES(6);
    BLEND_KEY_POSES(0);
    BLEND_KEY_POSES(3);
    mid1.x = bone6->pos.x - 0.5 * (bone0->pos.x + bone3->pos.x);
    mid1.y = bone6->pos.y - 0.5 * (bone0->pos.y + bone3->pos.y);
    mid1.z = bone6->pos.z - 0.5 * (bone0->pos.z + bone3->pos.z);
    extraKey = savedExtraKey;
    blend = savedBlend;
    extraBlend = jetSki->numSubmergedHullPoints * 0.125f * jetSki->curSpeed / KMH_TO_UNITS(120.0f);
    if (extraBlend > 1.0f) {
        extraBlend = 1.0f;
    }
    extraBlend *= lbl_8016F830[jetSki->character];
    if (extraBlend < savedExtraBlend && savedExtraKey == 9) {
        extraBlend = savedExtraBlend;
    }
    extraKey = 9;
    BLEND_KEY_POSES(6);
    mid2.x = bone6->pos.x - 0.5 * (bone0->pos.x + bone3->pos.x);
    mid2.y = bone6->pos.y - 0.5 * (bone0->pos.y + bone3->pos.y);
    mid2.z = bone6->pos.z - 0.5 * (bone0->pos.z + bone3->pos.z);
    extraKey = savedExtraKey;
    extraBlend = savedExtraBlend;
    blend = savedBlend;
    BLEND_KEY_POSES(0);
    BLEND_KEY_POSES(3);

    // The chest follows riderJoints[4] like a spring
    chestPos = &jetSki->riderJoints[4].pos;
    gain = 20.0f * chestSpring[0][jetSki->character] / stiffness;
    invStiffness = 250.0f / stiffness;
    rest.x = jetSki->riderJoints[4].pos.x - 0.5 * (jetSki->riderJoints[11].pos.x + jetSki->riderJoints[19].pos.x);
    rest.y = jetSki->riderJoints[4].pos.y - 0.5 * (jetSki->riderJoints[11].pos.y + jetSki->riderJoints[19].pos.y);
    rest.z = jetSki->riderJoints[4].pos.z - 0.5 * (jetSki->riderJoints[11].pos.z + jetSki->riderJoints[19].pos.z);
    sx = gain * (mid2.x - rest.x) +
         (jetSki->riderJoints[4].delta.x + invStiffness * ((slot->bones[19].pos.x - jetSki->riderJoints[21].pos.x) - jetSki->riderJoints[21].delta.x));
    sy = gain * (mid2.y - rest.y) +
         (jetSki->riderJoints[4].delta.y + invStiffness * ((slot->bones[19].pos.y - jetSki->riderJoints[21].pos.y) - jetSki->riderJoints[21].delta.y));
    sz = gain * (mid2.z - rest.z) +
         (jetSki->riderJoints[4].delta.z + invStiffness * ((slot->bones[19].pos.z - jetSki->riderJoints[21].pos.z) - jetSki->riderJoints[21].delta.z));
    sy = ApplyRiderBobMaybe(playerId, sy);
    follow = chestSpring[1][jetSki->character];
    prevChestX = bone6->pos.x;
    prevChestY = bone6->pos.y;
    prevChestZ = bone6->pos.z;
    dx = (chestPos->x + (0.1f * sx + 0.9f * (slot->bones[6].pos.x - jetSki->riderJoints[4].pos.x))) - prevChestX;
    dy = (chestPos->y + (sy * follow + (slot->bones[6].pos.y - jetSki->riderJoints[4].pos.y) * (1.0f - follow))) - prevChestY;
    dz = (chestPos->z + (0.1f * sz + 0.9f * (slot->bones[6].pos.z - jetSki->riderJoints[4].pos.z))) - prevChestZ;
    rel.x = (prevChestX + dx) - 0.5 * (bone0->pos.x + bone3->pos.x);
    rel.y = (prevChestY + dy) - 0.5 * (bone0->pos.y + bone3->pos.y);
    rel.z = (prevChestZ + dz) - 0.5 * (bone0->pos.z + bone3->pos.z);
    restLen = sqrtf(rest.x * rest.x + rest.y * rest.y + rest.z * rest.z);
    len = sqrtf(rel.x * rel.x + rel.y * rel.y + rel.z * rel.z);
    unusedLen = sqrtf(mid2.x * mid2.x + mid2.y * mid2.y + mid2.z * mid2.z);
    t = len - restLen;
    if (t <= 0.0f) {
        spring = t * (t * (-0.1f * (1.0f - lbl_8016F7F0[jetSki->character]))) / len;
    } else {
        spring = t * (t * (0.2f * (1.0f - lbl_8016F7D0[jetSki->character]))) / len;
    }
    dx -= spring * rel.x;
    dy -= spring * rel.y;
    dz -= spring * rel.z;
    t = lbl_8016F810[jetSki->character] * sqrtf(mid1.x * mid1.x + mid1.y * mid1.y + mid1.z * mid1.z);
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
    k = k * k * (1.0 - 0.4f * fabsf(jetSki->sideSlipMaybe));
    cx = dx * k;
    cy = dy * k;
    cz = dz * k;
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
    cy = cy > lim * chestSpring[2][jetSki->character]     ? lim * chestSpring[2][jetSki->character]
       : cy < -lim * chestSpring[2][jetSki->character] ? -lim * chestSpring[2][jetSki->character]
                                                         : cy;
    cz = cz > KMH_TO_UNITS(20.0f) ? KMH_TO_UNITS(20.0f) : cz < -KMH_TO_UNITS(20.0f) ? -KMH_TO_UNITS(20.0f) : cz;
    len = sqrtf(cx * cx + cy * cy + cz * cz);
    if (len > KMH_TO_UNITS(60.0f)) {
        t = KMH_TO_UNITS(60.0f) / len;
        cx *= t;
        cy *= t;
        cz *= t;
    }
    bone6->pos.x = prevChestX + cx;
    bone6->pos.y = prevChestY + cy;
    bone6->pos.z = prevChestZ + cz;

    t = 1.0f - lbl_8016F850[jetSki->character];
    dx = (slot->bones[17].pos.x + cx * t) - slot->bones[18].pos.x;
    dy = (slot->bones[17].pos.y + cy * t) - slot->bones[18].pos.y;
    dz = (slot->bones[17].pos.z + cz * t) - slot->bones[18].pos.z;
    t = 1.0f / sqrtf(dx * dx + dy * dy + dz * dz);
    slot->bones[18].dir.x = t * dx;
    slot->bones[18].dir.y = t * dy;
    slot->bones[18].dir.z = t * dz;
    lift = 0.8f * blend * cy;
    if (jetSki->riderJoints[12].mode == 1 && cy > 0.0f) {
        slot->bones[0].pos.y += lift;
    }
    if (jetSki->riderJoints[20].mode == 1 && cy > 0.0f) {
        slot->bones[3].pos.y += lift;
    }
    BLEND_KEY_POSES_YAW(7);
    VEC3_SET(slot->bones[7].pos, slot->bones[6].pos);
    VEC3_ADD_SCALED(slot->bones[17].pos, slot->bones[18].pos, slot->bones[18].dir, DIMS.unk38);
    dx = 0.4f * jetSki->smthLeftRightTurnVector.x - jetSki->throttleForwardComponent.x;
    dy = 0.4f * jetSki->smthLeftRightTurnVector.y - jetSki->throttleForwardComponent.y;
    dz = 0.4f * jetSki->smthLeftRightTurnVector.z - jetSki->throttleForwardComponent.z;
    ox = jetSki->upDir.z * dy - jetSki->upDir.y * dz;
    oy = jetSki->upDir.x * dz - jetSki->upDir.z * dx;
    oz = jetSki->upDir.y * dx - jetSki->upDir.x * dy;
    t = 1.0f / sqrtf(ox * ox + oy * oy + oz * oz);
    slot->bones[17].dir.x = t * ox;
    slot->bones[17].dir.y = t * oy;
    slot->bones[17].dir.z = t * oz;
    VEC3_SET(slot->bones[17].up, jetSki->upDir);
    BLEND_KEY_POSES(2);
    BLEND_KEY_POSES(1);
    BLEND_KEY_POSES(5);
    BLEND_KEY_POSES(4);

    // The arms: the shoulders on each side of the chest, then the elbows from IK
    hint1x = slot->bones[4].pos.x - 0.5 * (slot->bones[5].pos.x + slot->bones[3].pos.x);
    hint1y = slot->bones[4].pos.y - 0.5 * (slot->bones[5].pos.y + slot->bones[3].pos.y);
    hint1z = slot->bones[4].pos.z - 0.5 * (slot->bones[5].pos.z + slot->bones[3].pos.z);
    hint0x = slot->bones[1].pos.x - 0.5 * (slot->bones[2].pos.x + slot->bones[0].pos.x);
    hint0y = slot->bones[1].pos.y - 0.5 * (slot->bones[2].pos.y + slot->bones[0].pos.y);
    hint0z = slot->bones[1].pos.z - 0.5 * (slot->bones[2].pos.z + slot->bones[0].pos.z);
    baseY = slot->bones[6].pos.y + slot->bones[6].dir.y * DIMS.unk14;
    baseZ = slot->bones[6].pos.z + slot->bones[6].dir.z * DIMS.unk14;
    baseX = slot->bones[6].pos.x + slot->bones[6].dir.x * DIMS.unk14;
    sy = DIMS.unk18 * (slot->bones[6].up.z * slot->bones[6].dir.x - slot->bones[6].up.x * slot->bones[6].dir.z);
    sz = DIMS.unk18 * (slot->bones[6].up.x * slot->bones[6].dir.y - slot->bones[6].up.y * slot->bones[6].dir.x);
    sx = DIMS.unk18 * (slot->bones[6].up.y * slot->bones[6].dir.z - slot->bones[6].up.z * slot->bones[6].dir.y);
    slot->bones[2].pos.x = baseX + sx;
    slot->bones[2].pos.y = baseY + sy;
    slot->bones[2].pos.z = baseZ + sz;
    slot->bones[5].pos.x = baseX - sx;
    slot->bones[5].pos.y = baseY - sy;
    slot->bones[5].pos.z = baseZ - sz;
    SolveTwoBoneIkMaybe(&slot->bones[1].pos.x, &slot->bones[1].pos.y, &slot->bones[1].pos.z, slot->bones[2].pos.x,
                        slot->bones[2].pos.y, slot->bones[2].pos.z, slot->bones[0].pos.x, slot->bones[0].pos.y,
                        slot->bones[0].pos.z, DIMS.unk2C * DIMS.unk2C, DIMS.unk30 * DIMS.unk30, hint0x, hint0y, hint0z);
    SolveTwoBoneIkMaybe(&slot->bones[4].pos.x, &slot->bones[4].pos.y, &slot->bones[4].pos.z, slot->bones[5].pos.x,
                        slot->bones[5].pos.y, slot->bones[5].pos.z, slot->bones[3].pos.x, slot->bones[3].pos.y,
                        slot->bones[3].pos.z, DIMS.unk2C * DIMS.unk2C, DIMS.unk30 * DIMS.unk30, hint1x, hint1y, hint1z);
    VEC3_SUB(slot->bones[2].dir, slot->bones[1].pos, slot->bones[2].pos);
    OrthonormalizeBoneFrame(&slot->bones[2]);
    VEC3_SUB(slot->bones[1].dir, slot->bones[0].pos, slot->bones[1].pos);
    OrthonormalizeBoneFrame(&slot->bones[1]);
    VEC3_SUB(slot->bones[5].dir, slot->bones[4].pos, slot->bones[5].pos);
    OrthonormalizeBoneFrame(&slot->bones[5]);
    VEC3_SUB(slot->bones[4].dir, slot->bones[3].pos, slot->bones[4].pos);
    OrthonormalizeBoneFrame(&slot->bones[4]);

    // The legs: the feet on the jetski, the hips on each side of the pelvis, then the knees from IK
    if (jetSki->riderJoints[8].mode == 2) {
        slot->bones[11].dir.x = slot->bones[17].up.z * slot->bones[17].dir.y - slot->bones[17].up.y * slot->bones[17].dir.z;
        slot->bones[11].dir.y = slot->bones[17].up.x * slot->bones[17].dir.z - slot->bones[17].up.z * slot->bones[17].dir.x;
        slot->bones[11].dir.z = slot->bones[17].up.y * slot->bones[17].dir.x - slot->bones[17].up.x * slot->bones[17].dir.y;
    }
    if (jetSki->riderJoints[16].mode == 3) {
        slot->bones[14].dir.x = slot->bones[17].up.z * slot->bones[17].dir.y - slot->bones[17].up.y * slot->bones[17].dir.z;
        slot->bones[14].dir.y = slot->bones[17].up.x * slot->bones[17].dir.z - slot->bones[17].up.z * slot->bones[17].dir.x;
        slot->bones[14].dir.z = slot->bones[17].up.y * slot->bones[17].dir.x - slot->bones[17].up.x * slot->bones[17].dir.y;
    }
    t = DIMS.unk3C + DIMS.unk28;
    baseX = slot->bones[17].pos.x - t * slot->bones[11].dir.x;
    baseY = slot->bones[17].pos.y - t * slot->bones[11].dir.y;
    baseZ = slot->bones[17].pos.z - t * slot->bones[11].dir.z;
    sx = slot->bones[17].dir.x * DIMS.unk40;
    sy = slot->bones[17].dir.y * DIMS.unk40;
    sz = slot->bones[17].dir.z * DIMS.unk40;
    if (jetSki->riderJoints[8].mode == 2) {
        slot->bones[11].pos.x = baseX + sx;
        slot->bones[11].pos.y = baseY + sy;
        slot->bones[11].pos.z = baseZ + sz;
        VEC3_SET(slot->bones[11].up, slot->bones[17].up);
    } else {
        BLEND_KEY_POSES(11);
        slot->bones[11].pos.x += cx;
        slot->bones[11].pos.y += cy;
        slot->bones[11].pos.z += cz;
    }
    if (jetSki->riderJoints[16].mode == 3) {
        slot->bones[14].pos.x = baseX - sx;
        slot->bones[14].pos.y = baseY - sy;
        slot->bones[14].pos.z = baseZ - sz;
        VEC3_SET(slot->bones[14].up, slot->bones[17].up);
    } else {
        BLEND_KEY_POSES(14);
        slot->bones[14].pos.x += cx;
        slot->bones[14].pos.y += cy;
        slot->bones[14].pos.z += cz;
    }
    BLEND_KEY_POSES_YAW(8);
    VEC3_ADD_SCALED(slot->bones[8].pos, slot->bones[7].pos, slot->bones[7].dir, DIMS.unk10);
    baseX = slot->bones[8].pos.x + slot->bones[8].dir.x * DIMS.unkC;
    baseY = slot->bones[8].pos.y + slot->bones[8].dir.y * DIMS.unkC;
    baseZ = slot->bones[8].pos.z + slot->bones[8].dir.z * DIMS.unkC;
    sx = DIMS.unk1C * (slot->bones[8].up.y * slot->bones[8].dir.z - slot->bones[8].up.z * slot->bones[8].dir.y);
    sy = DIMS.unk1C * (slot->bones[8].up.z * slot->bones[8].dir.x - slot->bones[8].up.x * slot->bones[8].dir.z);
    sz = DIMS.unk1C * (slot->bones[8].up.x * slot->bones[8].dir.y - slot->bones[8].up.y * slot->bones[8].dir.x);
    slot->bones[13].pos.x = baseX - sx;
    slot->bones[13].pos.y = baseY - sy;
    slot->bones[13].pos.z = baseZ - sz;
    slot->bones[16].pos.x = baseX + sx;
    slot->bones[16].pos.y = baseY + sy;
    slot->bones[16].pos.z = baseZ + sz;
    maxLenSq = (DIMS.unk24 + DIMS.unk20) * (DIMS.unk24 + DIMS.unk20);
    for (iter = 0; iter < 3; iter++) {
        dx = slot->bones[13].pos.x - slot->bones[11].pos.x;
        dy = slot->bones[13].pos.y - slot->bones[11].pos.y;
        dz = slot->bones[13].pos.z - slot->bones[11].pos.z;
        if (dx * dx + dy * dy + dz * dz > maxLenSq) {
            t = (DIMS.unk24 + DIMS.unk20) / sqrtf(dx * dx + dy * dy + dz * dz);
            slot->bones[13].pos.x = slot->bones[11].pos.x + t * dx;
            slot->bones[13].pos.y = slot->bones[11].pos.y + t * dy;
            slot->bones[13].pos.z = slot->bones[11].pos.z + t * dz;
        }
        dx = slot->bones[16].pos.x - slot->bones[14].pos.x;
        dy = slot->bones[16].pos.y - slot->bones[14].pos.y;
        dz = slot->bones[16].pos.z - slot->bones[14].pos.z;
        if (dx * dx + dy * dy + dz * dz > maxLenSq) {
            t = (DIMS.unk24 + DIMS.unk20) / sqrtf(dx * dx + dy * dy + dz * dz);
            slot->bones[16].pos.x = slot->bones[14].pos.x + t * dx;
            slot->bones[16].pos.y = slot->bones[14].pos.y + t * dy;
            slot->bones[16].pos.z = slot->bones[14].pos.z + t * dz;
        }
        dx = slot->bones[13].pos.x - slot->bones[8].pos.x;
        dy = slot->bones[13].pos.y - slot->bones[8].pos.y;
        dz = slot->bones[13].pos.z - slot->bones[8].pos.z;
        t = DIMS.unk44 / sqrtf(dx * dx + dy * dy + dz * dz);
        slot->bones[13].pos.x = slot->bones[8].pos.x + t * dx;
        slot->bones[13].pos.y = slot->bones[8].pos.y + t * dy;
        slot->bones[13].pos.z = slot->bones[8].pos.z + t * dz;
        dx = slot->bones[16].pos.x - slot->bones[8].pos.x;
        dy = slot->bones[16].pos.y - slot->bones[8].pos.y;
        dz = slot->bones[16].pos.z - slot->bones[8].pos.z;
        t = DIMS.unk44 / sqrtf(dx * dx + dy * dy + dz * dz);
        slot->bones[16].pos.x = slot->bones[8].pos.x + t * dx;
        slot->bones[16].pos.y = slot->bones[8].pos.y + t * dy;
        slot->bones[16].pos.z = slot->bones[8].pos.z + t * dz;
        dx = slot->bones[13].pos.x - slot->bones[16].pos.x;
        dy = slot->bones[13].pos.y - slot->bones[16].pos.y;
        dz = slot->bones[13].pos.z - slot->bones[16].pos.z;
        t = DIMS.unk1C / sqrtf(dx * dx + dy * dy + dz * dz);
        dx *= t;
        dy *= t;
        dz *= t;
        ox = 0.5 * (slot->bones[13].pos.x + slot->bones[16].pos.x);
        slot->bones[13].pos.x = ox + dx;
        oy = 0.5 * (slot->bones[13].pos.y + slot->bones[16].pos.y);
        slot->bones[13].pos.y = oy + dy;
        oz = 0.5 * (slot->bones[13].pos.z + slot->bones[16].pos.z);
        slot->bones[13].pos.z = oz + dz;
        slot->bones[16].pos.x = ox - dx;
        slot->bones[16].pos.y = oy - dy;
        slot->bones[16].pos.z = oz - dz;
    }
    dx = 0.5 * (slot->bones[13].pos.x + slot->bones[16].pos.x) - slot->bones[8].pos.x;
    dy = 0.5 * (slot->bones[13].pos.y + slot->bones[16].pos.y) - slot->bones[8].pos.y;
    dz = 0.5 * (slot->bones[13].pos.z + slot->bones[16].pos.z) - slot->bones[8].pos.z;
    t = 1.0f / sqrtf(dx * dx + dy * dy + dz * dz);
    slot->bones[8].dir.x = t * dx;
    slot->bones[8].dir.y = t * dy;
    slot->bones[8].dir.z = t * dz;
    rx = (slot->bones[16].pos.z - slot->bones[8].pos.z) * (slot->bones[13].pos.y - slot->bones[8].pos.y) - (slot->bones[16].pos.y - slot->bones[8].pos.y) * (slot->bones[13].pos.z - slot->bones[8].pos.z);
    ry = (slot->bones[16].pos.x - slot->bones[8].pos.x) * (slot->bones[13].pos.z - slot->bones[8].pos.z) - (slot->bones[16].pos.z - slot->bones[8].pos.z) * (slot->bones[13].pos.x - slot->bones[8].pos.x);
    rz = (slot->bones[16].pos.y - slot->bones[8].pos.y) * (slot->bones[13].pos.x - slot->bones[8].pos.x) - (slot->bones[16].pos.x - slot->bones[8].pos.x) * (slot->bones[13].pos.y - slot->bones[8].pos.y);
    t = 1.0f / sqrtf(rx * rx + ry * ry + rz * rz);
    slot->bones[8].up.x = t * rx;
    slot->bones[8].up.y = t * ry;
    slot->bones[8].up.z = t * rz;
    if (jetSki->riderJoints[8].mode == 2) {
        boneB = &slot->bones[13];
        boneA = &slot->bones[12];
        boneC = &slot->bones[11];
        hint0x = 1.5f * jetSki->leftDir.x + (-jetSki->forwardDir.x - jetSki->upDir.x);
        hint0y = 1.5f * jetSki->leftDir.y + (-jetSki->forwardDir.y - jetSki->upDir.y);
        hint0z = 1.5f * jetSki->leftDir.z + (-jetSki->forwardDir.z - jetSki->upDir.z);
        SolveTwoBoneIkMaybe(&boneA->pos.x, &boneA->pos.y, &boneA->pos.z, boneB->pos.x, boneB->pos.y, boneB->pos.z,
                            boneC->pos.x, boneC->pos.y, boneC->pos.z, DIMS.unk20 * DIMS.unk20, DIMS.unk24 * DIMS.unk24,
                            hint0x, hint0y, hint0z);
        VEC3_SUB(boneB->dir, boneA->pos, boneB->pos);
        VEC3_SET(boneB->up, jetSki->forwardDir);
        OrthonormalizeBoneFrame(boneB);
        VEC3_SUB(boneA->dir, boneC->pos, boneA->pos);
        VEC3_SET(boneA->up, jetSki->upDir);
        OrthonormalizeBoneFrame(boneA);
    } else {
        BLEND_KEY_POSES_YAW(13);
        BLEND_KEY_POSES(12);
        BLEND_KEY_POSES(11);
    }
    if (jetSki->riderJoints[16].mode == 3) {
        boneB = &slot->bones[16];
        boneA = &slot->bones[15];
        boneC = &slot->bones[14];
        hint1x = (-jetSki->forwardDir.x - jetSki->upDir.x) - 1.5f * jetSki->leftDir.x;
        hint1y = (-jetSki->forwardDir.y - jetSki->upDir.y) - 1.5f * jetSki->leftDir.y;
        hint1z = (-jetSki->forwardDir.z - jetSki->upDir.z) - 1.5f * jetSki->leftDir.z;
        SolveTwoBoneIkMaybe(&boneA->pos.x, &boneA->pos.y, &boneA->pos.z, boneB->pos.x, boneB->pos.y, boneB->pos.z,
                            boneC->pos.x, boneC->pos.y, boneC->pos.z, DIMS.unk20 * DIMS.unk20, DIMS.unk24 * DIMS.unk24,
                            hint1x, hint1y, hint1z);
        VEC3_SUB(boneB->dir, boneA->pos, boneB->pos);
        VEC3_SET(boneB->up, jetSki->forwardDir);
        OrthonormalizeBoneFrame(boneB);
        VEC3_SUB(boneA->dir, boneC->pos, boneA->pos);
        VEC3_SET(boneA->up, jetSki->upDir);
        OrthonormalizeBoneFrame(boneA);
    } else {
        BLEND_KEY_POSES_YAW(16);
        BLEND_KEY_POSES(15);
        BLEND_KEY_POSES(14);
    }

    // The neck and the head, which turns with the stick and towards a racer that is catching up
    BLEND_KEY_POSES_YAW(9);
    BLEND_KEY_POSES_YAW(10);
    bone8 = &slot->bones[8];
    bone10 = &slot->bones[10];
    bone9 = &slot->bones[9];
    t = DIMS.unkC + DIMS.unk8;
    bone9->pos.x = bone8->pos.x + t * bone8->dir.x;
    bone9->pos.y = bone8->pos.y + t * bone8->dir.y;
    bone9->pos.z = bone8->pos.z + t * bone8->dir.z;
    VEC3_ADD_SCALED(bone10->pos, bone9->pos, bone9->dir, DIMS.unk4);
    if (extraKey != 14) {
        angle = roundToInt(1.2f * jetSki->smoothedStickX) + 0x400;
        k = jetSki->forwardDir.x * jetSki->forwardDir.x + jetSki->forwardDir.z * jetSki->forwardDir.z;
        t = jetSki->leftDir.x * jetSki->leftDir.x + jetSki->leftDir.z * jetSki->leftDir.z;
        upScale = jetSki->upDir.y > 0.0f ? 0.1f : 1.0f;
        if (AbsF(k) > 0.0001f) {
            if (AbsF(t) > 0.0001f) {
                sinA = SinTable[angle & 0xFFF] / sqrtf(k);
                cosA = SinTable[(angle + 0x400) & 0xFFF] / sqrtf(t);
                bone10->dir.x = sinA * jetSki->forwardDir.x + cosA * jetSki->leftDir.x;
                bone10->dir.y = upScale * (sinA * jetSki->forwardDir.y + cosA * jetSki->leftDir.y);
                bone10->dir.z = sinA * jetSki->forwardDir.z + cosA * jetSki->leftDir.z;
                bone10->up.x = upScale * jetSki->upDir.x;
                bone10->up.y = 1.0f + upScale * jetSki->upDir.y - upScale;
                bone10->up.z = upScale * jetSki->upDir.z;
                OrthonormalizeBoneFrame(bone10);
            }
        }
    }
    if (!jetSki->isCpuControlled && jetSki->lookAtRacerState != 0 && jetSki->lookAtRacerState != 4) {
        lookBlend = (f32)jetSki->lookAtRacerTimer / (f32)lbl_8016F900[jetSki->character];
        if (lookBlend > 1.0f) {
            lookBlend = 1.0f;
        }
        keep = 1.0f - lookBlend;
        if (jetSki->lookAtRacerState > 0) {
            lookBlend = -lookBlend;
        }
        OrthonormalizeBoneFrame(bone8);
        sideX = bone8->up.y * bone8->dir.z - bone8->up.z * bone8->dir.y;
        sideY = bone8->up.z * bone8->dir.x - bone8->up.x * bone8->dir.z;
        sideZ = bone8->up.x * bone8->dir.y - bone8->up.y * bone8->dir.x;
        if (jetSki->lookAtRacerState > 0) {
            sideX -= bone10->dir.x * lbl_8016F8E0[jetSki->character];
            sideZ -= bone10->dir.z * lbl_8016F8E0[jetSki->character];
        } else {
            sideX += bone10->dir.x * lbl_8016F8E0[jetSki->character];
            sideZ += bone10->dir.z * lbl_8016F8E0[jetSki->character];
        }
        bone10->dir.x = keep * bone10->dir.x - lookBlend * sideX;
        bone10->dir.y = keep * bone10->dir.y - lookBlend * sideY;
        bone10->dir.z = keep * bone10->dir.z - lookBlend * sideZ;
        OrthonormalizeBoneFrame(bone10);
    }
}
