// BuildStandingPose as the Japanese build (GWRJ01, 80077530) has it, for version_diff.py --against.
// An earlier version: no event-frame weight, the chest set before the loop, four tracks (the data at 8016C620 is
// 9, 10, 13, 16), no NULL checks in the loop, and the abdomen blended once with a weight of 0.5.
// The pelvis block is the same code as GWRE01's. This file matches GWRJ01's copy (0 wrong lines, frame 0xD0).
s32 BuildStandingPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {
    JetSki* jetSki = &JetSkis[playerId];
    s32 track;
    s32 i;
    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;
    s32 trackIds[4] = { BONE_NECK, BONE_HEAD, BONE_LEFT_UPPER_ARM, BONE_RIGHT_UPPER_ARM };
    AnimData* animData = RiderAnimSets[skeleton][ANIM_STANDING];
    BoneFrame full;
    BoneFrame yawOnly;
    AnimFrame* animFrame;
    s32 nextFrame;
    f32 pelvisX;
    f32 pelvisY;
    f32 pelvisZ;
    f32 k;
    f32 lean;
    f32 offX;
    f32 offY;
    f32 offZ;
    f32 moveX;
    f32 moveY;
    f32 moveZ;

    nextFrame = SampleAnimFrameToPoseSlot(playerId, slot, anim, frame);
    pelvisX = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;
    pelvisY = slot->bones[BONE_PELVIS].pos.y - jetSki->position.y;
    pelvisZ = slot->bones[BONE_PELVIS].pos.z - jetSki->position.z;
    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];
    offX = lean * jetSki->leftDir.x;
    offY = lean * jetSki->leftDir.y;
    offZ = lean * jetSki->leftDir.z;
    DEBUG_PRINT("off %f %f %f\n", (f64)offX, (f64)offY, (f64)offZ);
    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *
        (pelvisX * jetSki->upDir.x + pelvisY * jetSki->upDir.y + pelvisZ * jetSki->upDir.z);
    pelvisX += offX + (jetSki->position.x + k * jetSki->upDir.x);
    moveX = pelvisX - slot->bones[BONE_PELVIS].pos.x;
    pelvisY += offY + (jetSki->position.y + k * jetSki->upDir.y);
    moveY = pelvisY - slot->bones[BONE_PELVIS].pos.y;
    pelvisZ += offZ + (jetSki->position.z + k * jetSki->upDir.z);
    moveZ = pelvisZ - slot->bones[BONE_PELVIS].pos.z;
    slot->bones[BONE_PELVIS].pos.x = pelvisX;
    slot->bones[BONE_PELVIS].pos.y = pelvisY;
    slot->bones[BONE_PELVIS].pos.z = pelvisZ;
    slot->bones[BONE_ABDOMEN].pos.x = pelvisX;
    slot->bones[BONE_ABDOMEN].pos.y = pelvisY;
    slot->bones[BONE_ABDOMEN].pos.z = pelvisZ;
    slot->bones[BONE_LEFT_THIGH].pos.x += moveX;
    slot->bones[BONE_LEFT_THIGH].pos.y += moveY;
    slot->bones[BONE_LEFT_THIGH].pos.z += moveZ;
    slot->bones[BONE_RIGHT_THIGH].pos.x += moveX;
    slot->bones[BONE_RIGHT_THIGH].pos.y += moveY;
    slot->bones[BONE_RIGHT_THIGH].pos.z += moveZ;

    // The legs, bent towards the up direction of the thighs
    SolveTwoBoneIkMaybe(&slot->bones[BONE_LEFT_SHIN].pos.x, &slot->bones[BONE_LEFT_SHIN].pos.y, &slot->bones[BONE_LEFT_SHIN].pos.z, slot->bones[BONE_LEFT_THIGH].pos.x,
                        slot->bones[BONE_LEFT_THIGH].pos.y, slot->bones[BONE_LEFT_THIGH].pos.z, slot->bones[BONE_LEFT_FOOT].pos.x, slot->bones[BONE_LEFT_FOOT].pos.y,
                        slot->bones[BONE_LEFT_FOOT].pos.z, DIMS.thighLength * DIMS.thighLength, DIMS.shinLength * DIMS.shinLength, slot->bones[BONE_LEFT_THIGH].up.x,
                        slot->bones[BONE_LEFT_THIGH].up.y, slot->bones[BONE_LEFT_THIGH].up.z);
    SolveTwoBoneIkMaybe(&slot->bones[BONE_RIGHT_SHIN].pos.x, &slot->bones[BONE_RIGHT_SHIN].pos.y, &slot->bones[BONE_RIGHT_SHIN].pos.z, slot->bones[BONE_RIGHT_THIGH].pos.x,
                        slot->bones[BONE_RIGHT_THIGH].pos.y, slot->bones[BONE_RIGHT_THIGH].pos.z, slot->bones[BONE_RIGHT_FOOT].pos.x, slot->bones[BONE_RIGHT_FOOT].pos.y,
                        slot->bones[BONE_RIGHT_FOOT].pos.z, DIMS.thighLength * DIMS.thighLength, DIMS.shinLength * DIMS.shinLength, slot->bones[BONE_RIGHT_THIGH].up.x,
                        slot->bones[BONE_RIGHT_THIGH].up.y, slot->bones[BONE_RIGHT_THIGH].up.z);
    VEC3_SUB(slot->bones[BONE_LEFT_THIGH].dir, slot->bones[BONE_LEFT_SHIN].pos, slot->bones[BONE_LEFT_THIGH].pos);
    VEC3_SUB(slot->bones[BONE_RIGHT_THIGH].dir, slot->bones[BONE_RIGHT_SHIN].pos, slot->bones[BONE_RIGHT_THIGH].pos);
    VEC3_SUB(slot->bones[BONE_LEFT_SHIN].dir, slot->bones[BONE_LEFT_FOOT].pos, slot->bones[BONE_LEFT_SHIN].pos);
    VEC3_SUB(slot->bones[BONE_RIGHT_SHIN].dir, slot->bones[BONE_RIGHT_FOOT].pos, slot->bones[BONE_RIGHT_SHIN].pos);
    OrthonormalizeBoneFrame(&slot->bones[BONE_LEFT_THIGH]);
    OrthonormalizeBoneFrame(&slot->bones[BONE_RIGHT_THIGH]);
    OrthonormalizeBoneFrame(&slot->bones[BONE_LEFT_SHIN]);
    OrthonormalizeBoneFrame(&slot->bones[BONE_RIGHT_SHIN]);

    animFrame = &animData->tracks[BONE_CHEST]->frames[frame];
    AnimFrameLocalToWorldYawOnly(jetSki, animFrame, &slot->bones[BONE_CHEST]);
    moveX = slot->bones[BONE_PELVIS].pos.x + slot->bones[BONE_ABDOMEN].dir.x * DIMS.abdomenLength - slot->bones[BONE_CHEST].pos.x;
    moveY = slot->bones[BONE_PELVIS].pos.y + slot->bones[BONE_ABDOMEN].dir.y * DIMS.abdomenLength - slot->bones[BONE_CHEST].pos.y;
    moveZ = slot->bones[BONE_PELVIS].pos.z + slot->bones[BONE_ABDOMEN].dir.z * DIMS.abdomenLength - slot->bones[BONE_CHEST].pos.z;
    slot->bones[BONE_CHEST].pos.x += moveX;
    slot->bones[BONE_CHEST].pos.y += moveY;
    slot->bones[BONE_CHEST].pos.z += moveZ;
    for (i = 0; i < 4; i++) {
        track = trackIds[i];
        DEBUG_PRINT("track %d\n", (int)track);
        animFrame = &animData->tracks[track]->frames[frame];
        AnimFrameLocalToWorldYawOnly(jetSki, animFrame, &slot->bones[track]);
        slot->bones[track].pos.x += moveX;
        slot->bones[track].pos.y += moveY;
        slot->bones[track].pos.z += moveZ;
    }
    if (animData->tracks[BONE_ABDOMEN] != NULL) {
        animFrame = &animData->tracks[BONE_ABDOMEN]->frames[frame];
        JetSkiLocalToWorldForAnimation(jetSki, animFrame, &full);
        AnimFrameLocalToWorldYawOnly(jetSki, animFrame, &yawOnly);
        LerpBoneFrame(&slot->bones[BONE_ABDOMEN], &full, &yawOnly, 0.5f);
    }

    // The arms, bent away from the up direction of the upper arms
    SolveTwoBoneIkMaybe(&slot->bones[BONE_LEFT_FOREARM].pos.x, &slot->bones[BONE_LEFT_FOREARM].pos.y, &slot->bones[BONE_LEFT_FOREARM].pos.z, slot->bones[BONE_LEFT_UPPER_ARM].pos.x,
                        slot->bones[BONE_LEFT_UPPER_ARM].pos.y, slot->bones[BONE_LEFT_UPPER_ARM].pos.z, slot->bones[BONE_LEFT_HAND].pos.x, slot->bones[BONE_LEFT_HAND].pos.y,
                        slot->bones[BONE_LEFT_HAND].pos.z, DIMS.upperArmLength * DIMS.upperArmLength, DIMS.forearmLength * DIMS.forearmLength, -slot->bones[BONE_LEFT_UPPER_ARM].up.x,
                        -slot->bones[BONE_LEFT_UPPER_ARM].up.y, -slot->bones[BONE_LEFT_UPPER_ARM].up.z);
    SolveTwoBoneIkMaybe(&slot->bones[BONE_RIGHT_FOREARM].pos.x, &slot->bones[BONE_RIGHT_FOREARM].pos.y, &slot->bones[BONE_RIGHT_FOREARM].pos.z, slot->bones[BONE_RIGHT_UPPER_ARM].pos.x,
                        slot->bones[BONE_RIGHT_UPPER_ARM].pos.y, slot->bones[BONE_RIGHT_UPPER_ARM].pos.z, slot->bones[BONE_RIGHT_HAND].pos.x, slot->bones[BONE_RIGHT_HAND].pos.y,
                        slot->bones[BONE_RIGHT_HAND].pos.z, DIMS.upperArmLength * DIMS.upperArmLength, DIMS.forearmLength * DIMS.forearmLength, -slot->bones[BONE_RIGHT_UPPER_ARM].up.x,
                        -slot->bones[BONE_RIGHT_UPPER_ARM].up.y, -slot->bones[BONE_RIGHT_UPPER_ARM].up.z);
    VEC3_SUB(slot->bones[BONE_LEFT_UPPER_ARM].dir, slot->bones[BONE_LEFT_FOREARM].pos, slot->bones[BONE_LEFT_UPPER_ARM].pos);
    VEC3_SUB(slot->bones[BONE_LEFT_FOREARM].dir, slot->bones[BONE_LEFT_HAND].pos, slot->bones[BONE_LEFT_FOREARM].pos);
    VEC3_SUB(slot->bones[BONE_RIGHT_UPPER_ARM].dir, slot->bones[BONE_RIGHT_FOREARM].pos, slot->bones[BONE_RIGHT_UPPER_ARM].pos);
    VEC3_SUB(slot->bones[BONE_RIGHT_FOREARM].dir, slot->bones[BONE_RIGHT_HAND].pos, slot->bones[BONE_RIGHT_FOREARM].pos);
    OrthonormalizeBoneFrame(&slot->bones[BONE_LEFT_UPPER_ARM]);
    OrthonormalizeBoneFrame(&slot->bones[BONE_LEFT_FOREARM]);
    OrthonormalizeBoneFrame(&slot->bones[BONE_RIGHT_UPPER_ARM]);
    OrthonormalizeBoneFrame(&slot->bones[BONE_RIGHT_FOREARM]);
    if (frame == RiderAnimEventFrames[jetSki->character][11]) {
        nextFrame = -1;
    }
    return nextFrame;
}
