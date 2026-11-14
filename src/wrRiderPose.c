#include <dolphin.h>
#include <placeholder.h>
#include <libc/math.h>
#include <libc/string.h>
#include <wr/camera.h>
#include <wr/jetski.h>
#include <wr/rideranim.h>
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

void BlendRiderPoseMaybe(s32 playerId, RiderAnim anim, s32 frame, s32* outA, s32* outB);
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

// TODO: nonmatching, about 20 wrong lines: the original clamps the average length with cmpwi on a copy (ours
// cmplwi), multiplies shoulderLeanAmount by the counter last, keeps speedLurchPhaseMaybe in a register for the
// final negation, and its locals sit 16 bytes higher above the PAD_STACK.
void ComputeRiderLeanPoseBlendMaybe(s32 playerId, s32* keyA, s32* keyB, f32* blend, s32* extraKey, f32* extraBlend) {
    s32 unusedA;
    s32 unusedB;
    JetSki* jetSki = &JetSkis[playerId];
    f32 leanScale;
    f32 flat;
    f32 limit;
    s32 idx;
    s32 n;
    f32 sample;
    PAD_STACK(16);

    if (jetSki->isCpuControlled) {
        jetSki->sideSlipAvg.avg = jetSki->sideSlipMaybe;
    } else {
        idx = jetSki->sideSlipAvg.writeIdx;
        n = lbl_8016F760[jetSki->character] > 30 ? 30 : lbl_8016F760[jetSki->character];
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
        jetSki->shoulderLeanAmount = flat * (1.0f - AbsF(jetSki->sideSlipAvg.avg)) * jetSki->shoulderLeanCounter / 15.0f;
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
        BlendRiderPoseMaybe(playerId, ANIM_JANKY, 14, &unusedA, &unusedB);
        *extraKey = 14;
        *extraBlend = fabsf((f32)jetSki->speedLurchPhaseMaybe) / 5.0f;
        if (*extraBlend > 1.0f) {
            *extraBlend = 1.0f;
        }
        if (jetSki->speedLurchPhaseMaybe < 0) {
            jetSki->speedLurchPhaseMaybe++;
        } else if (jetSki->avgSpeed > 0.8f * lbl_80692FC4 && jetSki->speedLurchPhaseMaybe < 20) {
            jetSki->speedLurchPhaseMaybe++;
        } else if (jetSki->speedLurchPhaseMaybe > 5) {
            jetSki->speedLurchPhaseMaybe = -5;
        } else {
            jetSki->speedLurchPhaseMaybe = -jetSki->speedLurchPhaseMaybe;
        }
    }
}

// TODO: nonmatching, 4 wrong lines: the original builds the JetSkis address for the loop pointer with one addi
// (ours adds an mr), and steps the camera pointer before `other`.
void UpdateLookAtNearestRacerMaybe(s32 playerId) {
    Vec forward;
    Vec nearest;
    Vec toOther;
    Vec cross;
    JetSki* jetSki = &JetSkis[playerId];
    JetSki* other;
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
        other = JetSkis;
        for (i = 0; i < NumCharactersInRace; other++, i++) {
            if (Cameras[playerId].racerCatchingUp[i]) {
                toOther.x = other->position.x - jetSki->position.x;
                toOther.y = other->position.y - jetSki->position.y;
                toOther.z = other->position.z - jetSki->position.z;
                dist = VECMag(&toOther);
                if (dist < nearestDist) {
                    nearestDist = dist;
                    nearest.x = toOther.x;
                    nearest.y = toOther.y;
                    nearest.z = toOther.z;
                }
            }
        }
        if (nearestDist < 1000.0f) {
            forward.x = jetSki->forwardDir.x;
            forward.y = jetSki->forwardDir.y;
            forward.z = jetSki->forwardDir.z;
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

// TODO: nonmatching, about 22 wrong lines, all in the return expression: the original multiplies by
// RiderBobAmp and the sine last (ours puts them first), and schedules the constant loads differently.
f32 ApplyRiderBobMaybe(s32 playerId, f32 vel) {
    JetSki* jetSki = &JetSkis[playerId];
    f32 speedScale;
    f32 bobWeight;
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
    return (1.0f - bobWeight) * vel +
           (speedScale - 1.0f) * (bobWeight * (f32)(1.0 - 0.7f * fabsf(jetSki->sideSlipMaybe))) * RiderBobAmp[playerId] *
               SinTable[RiderBobPhase[playerId] & 0xFFF] -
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

// TODO: nonmatching. Same length as the original, about 350 lines differ with registers and stack offsets
// masked. The frame is 0xC8 bytes smaller than the original's (about 0x60 bytes below the sqrtf temporaries
// and 0x70 between the BoneFrame temporaries and the key locals are unexplained), the original keeps two
// copies of the jetSki pointer (r25 for the skeleton and the first isCpuControlled test, r30 after), and
// several blocks are scheduled differently.
void BuildRegularPose(s32 playerId, PoseSlot* slot) {
    f32 blend;
    f32 extraBlend;
    s32 keyA;
    s32 keyB;
    s32 extraKey;
    JetSki* jetSki = &JetSkis[playerId];
    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;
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
    f32 mid0x;
    f32 mid0y;
    f32 mid0z;
    f32 mid1x;
    f32 mid1y;
    f32 mid1z;
    f32 mid2x;
    f32 mid2y;
    f32 mid2z;
    f32 restX;
    f32 restY;
    f32 restZ;
    f32 relX;
    f32 relY;
    f32 relZ;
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
    f32 fwdLenSq;
    f32 leftLenSq;
    f32 upScale;
    f32 sinA;
    f32 cosA;
    f32 ax;
    f32 az;
    f32 k;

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
    if (speed <= minSpeed) {
        speed = minSpeed;
    }
    if (jetSki->crouchFrames != 0) {
        speed += KMH_TO_UNITS(2.0f) * jetSki->crouchFrames;
    } else {
        speed += KMH_TO_UNITS(2.0) * fabs(jetSki->shoulderLeanCounter);
    }
    if (speed >= KMH_TO_UNITS(20.0f)) {
        yawBlend = 1.0f;
    } else {
        yawBlend = speed / KMH_TO_UNITS(20.0f);
    }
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
    slot->bones[18].up.x = jetSki->upDir.x;
    slot->bones[18].up.y = jetSki->upDir.y;
    slot->bones[18].up.z = jetSki->upDir.z;
    slot->bones[18].pos.x = jetSki->position.x + jetSki->forwardDir.x * lbl_805A4880[jetSki->character][3].x +
                            jetSki->upDir.x * lbl_805A4880[jetSki->character][3].z;
    slot->bones[18].pos.y = jetSki->position.y + jetSki->forwardDir.y * lbl_805A4880[jetSki->character][3].x +
                            jetSki->upDir.y * lbl_805A4880[jetSki->character][3].z;
    slot->bones[18].pos.z = jetSki->position.z + jetSki->forwardDir.z * lbl_805A4880[jetSki->character][3].x +
                            jetSki->upDir.z * lbl_805A4880[jetSki->character][3].z;
    OrthonormalizeBoneFrame(&slot->bones[18]);
    slot->bones[19].pos.x = jetSki->position.x;
    slot->bones[19].pos.y = jetSki->position.y;
    slot->bones[19].pos.z = jetSki->position.z;
    slot->bones[19].dir.x = jetSki->forwardDir.x;
    slot->bones[19].dir.y = jetSki->forwardDir.y;
    slot->bones[19].dir.z = jetSki->forwardDir.z;
    slot->bones[19].up.x = jetSki->upDir.x;
    slot->bones[19].up.y = jetSki->upDir.y;
    slot->bones[19].up.z = jetSki->upDir.z;
    BLEND_KEY_POSES(17);

    if (lbl_8016F7B0[jetSki->character] < 250.0f) {
        stiffness = 5.0f * (25.0f + (250.0f - lbl_8016F7B0[jetSki->character]));
    } else {
        stiffness = 125.0f;
    }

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
    mid0x = bone6->pos.x - 0.5 * (bone0->pos.x + bone3->pos.x);
    mid0y = bone6->pos.y - 0.5 * (bone0->pos.y + bone3->pos.y);
    mid0z = bone6->pos.z - 0.5 * (bone0->pos.z + bone3->pos.z);
    extraKey = 9;
    extraBlend = 1.0f;
    blend = 0.0f;
    BLEND_KEY_POSES(6);
    BLEND_KEY_POSES(0);
    BLEND_KEY_POSES(3);
    mid1x = bone6->pos.x - 0.5 * (bone0->pos.x + bone3->pos.x);
    mid1y = bone6->pos.y - 0.5 * (bone0->pos.y + bone3->pos.y);
    mid1z = bone6->pos.z - 0.5 * (bone0->pos.z + bone3->pos.z);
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
    mid2x = bone6->pos.x - 0.5 * (bone0->pos.x + bone3->pos.x);
    mid2y = bone6->pos.y - 0.5 * (bone0->pos.y + bone3->pos.y);
    mid2z = bone6->pos.z - 0.5 * (bone0->pos.z + bone3->pos.z);
    extraKey = savedExtraKey;
    extraBlend = savedExtraBlend;
    blend = savedBlend;
    BLEND_KEY_POSES(0);
    BLEND_KEY_POSES(3);

    // The chest follows riderJoints[4] like a spring
    chestPos = &jetSki->riderJoints[4].pos;
    invStiffness = 250.0f / stiffness;
    restX = jetSki->riderJoints[4].pos.x - 0.5 * (jetSki->riderJoints[11].pos.x + jetSki->riderJoints[19].pos.x);
    restY = jetSki->riderJoints[4].pos.y - 0.5 * (jetSki->riderJoints[11].pos.y + jetSki->riderJoints[19].pos.y);
    restZ = jetSki->riderJoints[4].pos.z - 0.5 * (jetSki->riderJoints[11].pos.z + jetSki->riderJoints[19].pos.z);
    gain = 20.0f * lbl_8016FAA0[0][jetSki->character] / stiffness;
    sx = gain * (mid2x - restX) +
         (jetSki->riderJoints[4].delta.x + invStiffness * ((slot->bones[19].pos.x - jetSki->riderJoints[21].pos.x) - jetSki->riderJoints[21].delta.x));
    sy = gain * (mid2y - restY) +
         (jetSki->riderJoints[4].delta.y + invStiffness * ((slot->bones[19].pos.y - jetSki->riderJoints[21].pos.y) - jetSki->riderJoints[21].delta.y));
    sz = gain * (mid2z - restZ) +
         (jetSki->riderJoints[4].delta.z + invStiffness * ((slot->bones[19].pos.z - jetSki->riderJoints[21].pos.z) - jetSki->riderJoints[21].delta.z));
    sy = ApplyRiderBobMaybe(playerId, sy);
    follow = lbl_8016FAA0[1][jetSki->character];
    restLen = restX * restX + restY * restY + restZ * restZ;
    dx = (chestPos->x + (0.1f * sx + 0.9f * (slot->bones[6].pos.x - jetSki->riderJoints[4].pos.x))) - bone6->pos.x;
    dy = (chestPos->y + (sy * follow + (slot->bones[6].pos.y - jetSki->riderJoints[4].pos.y) * (1.0f - follow))) - bone6->pos.y;
    dz = (chestPos->z + (0.1f * sz + 0.9f * (slot->bones[6].pos.z - jetSki->riderJoints[4].pos.z))) - bone6->pos.z;
    relX = (bone6->pos.x + dx) - 0.5 * (bone0->pos.x + bone3->pos.x);
    relY = (bone6->pos.y + dy) - 0.5 * (bone0->pos.y + bone3->pos.y);
    relZ = (bone6->pos.z + dz) - 0.5 * (bone0->pos.z + bone3->pos.z);
    restLen = sqrtf(restLen);
    len = sqrtf(relX * relX + relY * relY + relZ * relZ);
    unusedLen = sqrtf(mid2x * mid2x + mid2y * mid2y + mid2z * mid2z);
    t = len - restLen;
    if (t <= 0.0f) {
        spring = t * (t * (-0.1f * (1.0f - lbl_8016F7F0[jetSki->character]))) / len;
    } else {
        spring = t * (t * (0.2f * (1.0f - lbl_8016F7D0[jetSki->character]))) / len;
    }
    t = lbl_8016F810[jetSki->character] * sqrtf(mid1x * mid1x + mid1y * mid1y + mid1z * mid1z);
    if (len < t) {
        k = len / t;
    } else {
        t = 1.2f * sqrtf(mid0x * mid0x + mid0y * mid0y + mid0z * mid0z);
        if (len > t) {
            k = t / len;
        } else {
            k = 1.0f;
        }
    }
    k = k * k * (1.0 - 0.4f * fabsf(jetSki->sideSlipMaybe));
    ox = (dx - spring * relX) * k;
    oy = (dy - spring * relY) * k;
    oz = (dz - spring * relZ) * k;
    if (extraKey == 9) {
        lim = 1.0f - jetSki->crouchFrames / 15.0f;
        if (lim < 0.2f) {
            lim = 0.2f;
        }
    } else {
        lim = 1.0f;
    }
    cx = ox > KMH_TO_UNITS(20.0f) ? KMH_TO_UNITS(20.0f) : ox < -KMH_TO_UNITS(20.0f) ? -KMH_TO_UNITS(20.0f) : ox;
    cy = oy > lim * lbl_8016FAA0[2][jetSki->character]     ? lim * lbl_8016FAA0[2][jetSki->character]
       : oy < -lim * lbl_8016FAA0[2][jetSki->character] ? -lim * lbl_8016FAA0[2][jetSki->character]
                                                         : oy;
    cz = oz > KMH_TO_UNITS(20.0f) ? KMH_TO_UNITS(20.0f) : oz < -KMH_TO_UNITS(20.0f) ? -KMH_TO_UNITS(20.0f) : oz;
    len = sqrtf(cx * cx + cy * cy + cz * cz);
    if (len > KMH_TO_UNITS(60.0f)) {
        t = KMH_TO_UNITS(60.0f) / len;
        cx *= t;
        cy *= t;
        cz *= t;
    }
    bone6->pos.x += cx;
    bone6->pos.y += cy;
    bone6->pos.z += cz;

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
    slot->bones[7].pos.x = slot->bones[6].pos.x;
    slot->bones[7].pos.y = slot->bones[6].pos.y;
    slot->bones[7].pos.z = slot->bones[6].pos.z;
    slot->bones[17].pos.x = slot->bones[18].pos.x + slot->bones[18].dir.x * DIMS.unk38;
    slot->bones[17].pos.y = slot->bones[18].pos.y + slot->bones[18].dir.y * DIMS.unk38;
    slot->bones[17].pos.z = slot->bones[18].pos.z + slot->bones[18].dir.z * DIMS.unk38;
    dy = 0.4f * jetSki->smthLeftRightTurnVector.y - jetSki->throttleForwardComponent.y;
    dx = 0.4f * jetSki->smthLeftRightTurnVector.x - jetSki->throttleForwardComponent.x;
    dz = 0.4f * jetSki->smthLeftRightTurnVector.z - jetSki->throttleForwardComponent.z;
    ox = jetSki->upDir.z * dy - jetSki->upDir.y * dz;
    oy = jetSki->upDir.x * dz - jetSki->upDir.z * dx;
    oz = jetSki->upDir.y * dx - jetSki->upDir.x * dy;
    t = 1.0f / sqrtf(ox * ox + oy * oy + oz * oz);
    slot->bones[17].dir.x = t * ox;
    slot->bones[17].dir.y = t * oy;
    slot->bones[17].dir.z = t * oz;
    slot->bones[17].up.x = jetSki->upDir.x;
    slot->bones[17].up.y = jetSki->upDir.y;
    slot->bones[17].up.z = jetSki->upDir.z;
    BLEND_KEY_POSES(2);
    BLEND_KEY_POSES(1);
    BLEND_KEY_POSES(5);
    BLEND_KEY_POSES(4);

    // The arms: the shoulders on each side of the chest, then the elbows from IK
    hint0x = slot->bones[1].pos.x - 0.5 * (slot->bones[2].pos.x + slot->bones[0].pos.x);
    hint0y = slot->bones[1].pos.y - 0.5 * (slot->bones[2].pos.y + slot->bones[0].pos.y);
    hint0z = slot->bones[1].pos.z - 0.5 * (slot->bones[2].pos.z + slot->bones[0].pos.z);
    hint1x = slot->bones[4].pos.x - 0.5 * (slot->bones[5].pos.x + slot->bones[3].pos.x);
    hint1y = slot->bones[4].pos.y - 0.5 * (slot->bones[5].pos.y + slot->bones[3].pos.y);
    hint1z = slot->bones[4].pos.z - 0.5 * (slot->bones[5].pos.z + slot->bones[3].pos.z);
    baseX = slot->bones[6].pos.x + slot->bones[6].dir.x * DIMS.unk14;
    baseY = slot->bones[6].pos.y + slot->bones[6].dir.y * DIMS.unk14;
    baseZ = slot->bones[6].pos.z + slot->bones[6].dir.z * DIMS.unk14;
    sx = DIMS.unk18 * (slot->bones[6].up.y * slot->bones[6].dir.z - slot->bones[6].up.z * slot->bones[6].dir.y);
    sy = DIMS.unk18 * (slot->bones[6].up.z * slot->bones[6].dir.x - slot->bones[6].up.x * slot->bones[6].dir.z);
    sz = DIMS.unk18 * (slot->bones[6].up.x * slot->bones[6].dir.y - slot->bones[6].up.y * slot->bones[6].dir.x);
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
    slot->bones[2].dir.x = slot->bones[1].pos.x - slot->bones[2].pos.x;
    slot->bones[2].dir.y = slot->bones[1].pos.y - slot->bones[2].pos.y;
    slot->bones[2].dir.z = slot->bones[1].pos.z - slot->bones[2].pos.z;
    OrthonormalizeBoneFrame(&slot->bones[2]);
    slot->bones[1].dir.x = slot->bones[0].pos.x - slot->bones[1].pos.x;
    slot->bones[1].dir.y = slot->bones[0].pos.y - slot->bones[1].pos.y;
    slot->bones[1].dir.z = slot->bones[0].pos.z - slot->bones[1].pos.z;
    OrthonormalizeBoneFrame(&slot->bones[1]);
    slot->bones[5].dir.x = slot->bones[4].pos.x - slot->bones[5].pos.x;
    slot->bones[5].dir.y = slot->bones[4].pos.y - slot->bones[5].pos.y;
    slot->bones[5].dir.z = slot->bones[4].pos.z - slot->bones[5].pos.z;
    OrthonormalizeBoneFrame(&slot->bones[5]);
    slot->bones[4].dir.x = slot->bones[3].pos.x - slot->bones[4].pos.x;
    slot->bones[4].dir.y = slot->bones[3].pos.y - slot->bones[4].pos.y;
    slot->bones[4].dir.z = slot->bones[3].pos.z - slot->bones[4].pos.z;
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
        slot->bones[11].up.x = slot->bones[17].up.x;
        slot->bones[11].up.y = slot->bones[17].up.y;
        slot->bones[11].up.z = slot->bones[17].up.z;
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
        slot->bones[14].up.x = slot->bones[17].up.x;
        slot->bones[14].up.y = slot->bones[17].up.y;
        slot->bones[14].up.z = slot->bones[17].up.z;
    } else {
        BLEND_KEY_POSES(14);
        slot->bones[14].pos.x += cx;
        slot->bones[14].pos.y += cy;
        slot->bones[14].pos.z += cz;
    }
    BLEND_KEY_POSES_YAW(8);
    slot->bones[8].pos.x = slot->bones[7].pos.x + slot->bones[7].dir.x * DIMS.unk10;
    slot->bones[8].pos.y = slot->bones[7].pos.y + slot->bones[7].dir.y * DIMS.unk10;
    slot->bones[8].pos.z = slot->bones[7].pos.z + slot->bones[7].dir.z * DIMS.unk10;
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
        len = dx * dx + dy * dy + dz * dz;
        if (len > maxLenSq) {
            t = (DIMS.unk24 + DIMS.unk20) / sqrtf(len);
            slot->bones[13].pos.x = slot->bones[11].pos.x + t * dx;
            slot->bones[13].pos.y = slot->bones[11].pos.y + t * dy;
            slot->bones[13].pos.z = slot->bones[11].pos.z + t * dz;
        }
        dx = slot->bones[16].pos.x - slot->bones[14].pos.x;
        dy = slot->bones[16].pos.y - slot->bones[14].pos.y;
        dz = slot->bones[16].pos.z - slot->bones[14].pos.z;
        len = dx * dx + dy * dy + dz * dz;
        if (len > maxLenSq) {
            t = (DIMS.unk24 + DIMS.unk20) / sqrtf(len);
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
    dx = slot->bones[13].pos.x - slot->bones[8].pos.x;
    dy = slot->bones[13].pos.y - slot->bones[8].pos.y;
    dz = slot->bones[13].pos.z - slot->bones[8].pos.z;
    ox = slot->bones[16].pos.x - slot->bones[8].pos.x;
    oy = slot->bones[16].pos.y - slot->bones[8].pos.y;
    oz = slot->bones[16].pos.z - slot->bones[8].pos.z;
    rx = oz * dy - oy * dz;
    ry = ox * dz - oz * dx;
    rz = oy * dx - ox * dy;
    t = 1.0f / sqrtf(rx * rx + ry * ry + rz * rz);
    slot->bones[8].up.x = t * rx;
    slot->bones[8].up.y = t * ry;
    slot->bones[8].up.z = t * rz;
    if (jetSki->riderJoints[8].mode == 2) {
        boneA = &slot->bones[12];
        boneB = &slot->bones[13];
        boneC = &slot->bones[11];
        SolveTwoBoneIkMaybe(&boneA->pos.x, &boneA->pos.y, &boneA->pos.z, boneB->pos.x, boneB->pos.y, boneB->pos.z,
                            boneC->pos.x, boneC->pos.y, boneC->pos.z, DIMS.unk20 * DIMS.unk20, DIMS.unk24 * DIMS.unk24,
                            1.5f * jetSki->leftDir.x + (-jetSki->forwardDir.x - jetSki->upDir.x),
                            1.5f * jetSki->leftDir.y + (-jetSki->forwardDir.y - jetSki->upDir.y),
                            1.5f * jetSki->leftDir.z + (-jetSki->forwardDir.z - jetSki->upDir.z));
        boneB->dir.x = boneA->pos.x - boneB->pos.x;
        boneB->dir.y = boneA->pos.y - boneB->pos.y;
        boneB->dir.z = boneA->pos.z - boneB->pos.z;
        boneB->up.x = jetSki->forwardDir.x;
        boneB->up.y = jetSki->forwardDir.y;
        boneB->up.z = jetSki->forwardDir.z;
        OrthonormalizeBoneFrame(boneB);
        boneA->dir.x = boneC->pos.x - boneA->pos.x;
        boneA->dir.y = boneC->pos.y - boneA->pos.y;
        boneA->dir.z = boneC->pos.z - boneA->pos.z;
        boneA->up.x = jetSki->upDir.x;
        boneA->up.y = jetSki->upDir.y;
        boneA->up.z = jetSki->upDir.z;
        OrthonormalizeBoneFrame(boneA);
    } else {
        BLEND_KEY_POSES_YAW(13);
        BLEND_KEY_POSES(12);
        BLEND_KEY_POSES(11);
    }
    if (jetSki->riderJoints[16].mode == 3) {
        boneA = &slot->bones[15];
        boneB = &slot->bones[16];
        boneC = &slot->bones[14];
        SolveTwoBoneIkMaybe(&boneA->pos.x, &boneA->pos.y, &boneA->pos.z, boneB->pos.x, boneB->pos.y, boneB->pos.z,
                            boneC->pos.x, boneC->pos.y, boneC->pos.z, DIMS.unk20 * DIMS.unk20, DIMS.unk24 * DIMS.unk24,
                            (-jetSki->forwardDir.x - jetSki->upDir.x) - 1.5f * jetSki->leftDir.x,
                            (-jetSki->forwardDir.y - jetSki->upDir.y) - 1.5f * jetSki->leftDir.y,
                            (-jetSki->forwardDir.z - jetSki->upDir.z) - 1.5f * jetSki->leftDir.z);
        boneB->dir.x = boneA->pos.x - boneB->pos.x;
        boneB->dir.y = boneA->pos.y - boneB->pos.y;
        boneB->dir.z = boneA->pos.z - boneB->pos.z;
        boneB->up.x = jetSki->forwardDir.x;
        boneB->up.y = jetSki->forwardDir.y;
        boneB->up.z = jetSki->forwardDir.z;
        OrthonormalizeBoneFrame(boneB);
        boneA->dir.x = boneC->pos.x - boneA->pos.x;
        boneA->dir.y = boneC->pos.y - boneA->pos.y;
        boneA->dir.z = boneC->pos.z - boneA->pos.z;
        boneA->up.x = jetSki->upDir.x;
        boneA->up.y = jetSki->upDir.y;
        boneA->up.z = jetSki->upDir.z;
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
    t = DIMS.unkC + DIMS.unk8;
    slot->bones[9].pos.x = slot->bones[8].pos.x + t * slot->bones[8].dir.x;
    slot->bones[9].pos.y = slot->bones[8].pos.y + t * slot->bones[8].dir.y;
    slot->bones[9].pos.z = slot->bones[8].pos.z + t * slot->bones[8].dir.z;
    slot->bones[10].pos.x = slot->bones[9].pos.x + slot->bones[9].dir.x * DIMS.unk4;
    slot->bones[10].pos.y = slot->bones[9].pos.y + slot->bones[9].dir.y * DIMS.unk4;
    slot->bones[10].pos.z = slot->bones[9].pos.z + slot->bones[9].dir.z * DIMS.unk4;
    if (extraKey != 14) {
        angle = roundToInt(1.2f * jetSki->smoothedStickX) + 0x400;
        fwdLenSq = jetSki->forwardDir.x * jetSki->forwardDir.x + jetSki->forwardDir.z * jetSki->forwardDir.z;
        leftLenSq = jetSki->leftDir.x * jetSki->leftDir.x + jetSki->leftDir.z * jetSki->leftDir.z;
        if (jetSki->upDir.y > 0.0f) {
            upScale = 0.1f;
        } else {
            upScale = 1.0f;
        }
        if (AbsF(fwdLenSq) > 0.0001f) {
            if (AbsF(leftLenSq) > 0.0001f) {
                sinA = SinTable[angle & 0xFFF] / sqrtf(fwdLenSq);
                cosA = SinTable[(angle + 0x400) & 0xFFF] / sqrtf(leftLenSq);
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
        t = (f32)jetSki->lookAtRacerTimer / (f32)lbl_8016F900[jetSki->character];
        if (t > 1.0f) {
            t = 1.0f;
        }
        keep = 1.0f - t;
        if (jetSki->lookAtRacerState > 0) {
            t = -t;
        }
        OrthonormalizeBoneFrame(bone8);
        rx = bone8->up.y * bone8->dir.z - bone8->up.z * bone8->dir.y;
        rz = bone8->up.x * bone8->dir.y - bone8->up.y * bone8->dir.x;
        if (jetSki->lookAtRacerState > 0) {
            ax = rx - bone10->dir.x * lbl_8016F8E0[jetSki->character];
            az = rz - bone10->dir.z * lbl_8016F8E0[jetSki->character];
        } else {
            ax = rx + bone10->dir.x * lbl_8016F8E0[jetSki->character];
            az = rz + bone10->dir.z * lbl_8016F8E0[jetSki->character];
        }
        bone10->dir.x = keep * bone10->dir.x - t * ax;
        bone10->dir.y = keep * bone10->dir.y - t * (bone8->up.z * bone8->dir.x - bone8->up.x * bone8->dir.z);
        bone10->dir.z = keep * bone10->dir.z - t * az;
        OrthonormalizeBoneFrame(bone10);
    }
}
