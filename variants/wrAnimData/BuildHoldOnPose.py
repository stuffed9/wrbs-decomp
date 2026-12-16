# Spellings tried on wrAnimData:BuildHoldOnPose, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'right leg t': [('    vz = jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.z - slot->bones[BONE_RIGHT_THIGH].pos.z;\n'
                  '    lenSq = vx * vx + vy * vy + vz * vz;\n'
                  '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
                  '    if (lenSq > reach * reach) {\n'
                  '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(lenSq);\n',
                  '    vz = jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.z - slot->bones[BONE_RIGHT_THIGH].pos.z;\n'
                  '    t = vx * vx + vy * vy + vz * vz;\n'
                  '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
                  '    if (t > reach * reach) {\n'
                  '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(t);\n')],
 'fwd ternary': [('    fwd = dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * jetSki->forwardDir.z;\n'
                  '    if (fwd > -0.1f) {\n'
                  '        fwd = -0.1f;\n'
                  '    }\n',
                  '    fwd = dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * jetSki->forwardDir.z;\n'
                  '    fwd = fwd > -0.1f ? -0.1f : fwd;\n')],
 'lenSq16': [('    vz = jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.z - slot->bones[BONE_RIGHT_THIGH].pos.z;\n'
              '    lenSq = vx * vx + vy * vy + vz * vz;\n'
              '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
              '    if (lenSq > reach * reach) {\n'
              '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(lenSq);\n',
              '    vz = jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.z - slot->bones[BONE_RIGHT_THIGH].pos.z;\n'
              '    lenSq16 = vx * vx + vy * vy + vz * vz;\n'
              '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
              '    if (lenSq16 > reach * reach) {\n'
              '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(lenSq16);\n')],
 'up': [('    vz = jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.z - slot->bones[BONE_RIGHT_THIGH].pos.z;\n'
         '    lenSq = vx * vx + vy * vy + vz * vz;\n'
         '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
         '    if (lenSq > reach * reach) {\n'
         '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(lenSq);\n',
         '    vz = jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.z - slot->bones[BONE_RIGHT_THIGH].pos.z;\n'
         '    up = vx * vx + vy * vy + vz * vz;\n'
         '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
         '    if (up > reach * reach) {\n'
         '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(up);\n')],
 'fwd': [('    vz = jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.z - slot->bones[BONE_RIGHT_THIGH].pos.z;\n'
          '    lenSq = vx * vx + vy * vy + vz * vz;\n'
          '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
          '    if (lenSq > reach * reach) {\n'
          '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(lenSq);\n',
          '    vz = jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.z - slot->bones[BONE_RIGHT_THIGH].pos.z;\n'
          '    fwd = vx * vx + vy * vy + vz * vz;\n'
          '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
          '    if (fwd > reach * reach) {\n'
          '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(fwd);\n')],
 'cx': [('    vz = jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.z - slot->bones[BONE_RIGHT_THIGH].pos.z;\n'
         '    lenSq = vx * vx + vy * vy + vz * vz;\n'
         '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
         '    if (lenSq > reach * reach) {\n'
         '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(lenSq);\n',
         '    vz = jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.z - slot->bones[BONE_RIGHT_THIGH].pos.z;\n'
         '    cx = vx * vx + vy * vy + vz * vz;\n'
         '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
         '    if (cx > reach * reach) {\n'
         '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(cx);\n')],
 'reach div': [('    vz = jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.z - slot->bones[BONE_RIGHT_THIGH].pos.z;\n'
                '    lenSq = vx * vx + vy * vy + vz * vz;\n'
                '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
                '    if (lenSq > reach * reach) {\n'
                '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(lenSq);\n',
                '    vz = jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.z - slot->bones[BONE_RIGHT_THIGH].pos.z;\n'
                '    lenSq = vx * vx + vy * vy + vz * vz;\n'
                '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
                '    if (lenSq > reach * reach) {\n'
                '        t = reach / sqrtf(lenSq);\n')],
 'lenSq->cx': [('    f32 lenSq;\n', ''), ('lenSq', 'cx'), ('lenSq', 'cx'), ('lenSq', 'cx')],
 'lenSq->cy': [('    f32 lenSq;\n', ''), ('lenSq', 'cy'), ('lenSq', 'cy'), ('lenSq', 'cy')],
 'lenSq->cz': [('    f32 lenSq;\n', ''), ('lenSq', 'cz'), ('lenSq', 'cz'), ('lenSq', 'cz')],
 'lenSq->up': [('    f32 lenSq;\n', ''), ('lenSq', 'up'), ('lenSq', 'up'), ('lenSq', 'up')],
 'lenSq->fwd': [('    f32 lenSq;\n', ''), ('lenSq', 'fwd'), ('lenSq', 'fwd'), ('lenSq', 'fwd')],
 'lenSq->dx': [('    f32 lenSq;\n', ''), ('lenSq', 'dx'), ('lenSq', 'dx'), ('lenSq', 'dx')],
 'lenSq->dz': [('    f32 lenSq;\n', ''), ('lenSq', 'dz'), ('lenSq', 'dz'), ('lenSq', 'dz')],
 'lenSq->mx': [('    f32 lenSq;\n', ''), ('lenSq', 'mx'), ('lenSq', 'mx'), ('lenSq', 'mx')],
 'lenSq->reach': [('    f32 lenSq;\n', ''), ('lenSq', 'reach'), ('lenSq', 'reach'), ('lenSq', 'reach')],
 'block anim': [('    anim = RiderAnimSets[skeleton][1];\n'
                 '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_JETSKI]->frames, '
                 '&slot->bones[BONE_JETSKI]);\n'
                 '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_STEERING_COLUMN]->frames, '
                 '&slot->bones[BONE_STEERING_COLUMN]);\n'
                 '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_HANDLEBAR]->frames, '
                 '&slot->bones[BONE_HANDLEBAR]);\n',
                 '    {\n'
                 '        AnimData* anim = RiderAnimSets[skeleton][1];\n'
                 '        JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_JETSKI]->frames, '
                 '&slot->bones[BONE_JETSKI]);\n'
                 '        JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_STEERING_COLUMN]->frames, '
                 '&slot->bones[BONE_STEERING_COLUMN]);\n'
                 '        JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_HANDLEBAR]->frames, '
                 '&slot->bones[BONE_HANDLEBAR]);\n'
                 '    }\n')],
 'block jsAnim': [('    anim = RiderAnimSets[skeleton][1];\n'
                   '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_JETSKI]->frames, '
                   '&slot->bones[BONE_JETSKI]);\n'
                   '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_STEERING_COLUMN]->frames, '
                   '&slot->bones[BONE_STEERING_COLUMN]);\n'
                   '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_HANDLEBAR]->frames, '
                   '&slot->bones[BONE_HANDLEBAR]);\n',
                   '    {\n'
                   '        AnimData* jsAnim = RiderAnimSets[skeleton][1];\n'
                   '        JetSkiLocalToWorldForAnimation(jetSki, jsAnim->tracks[BONE_JETSKI]->frames, '
                   '&slot->bones[BONE_JETSKI]);\n'
                   '        JetSkiLocalToWorldForAnimation(jetSki, jsAnim->tracks[BONE_STEERING_COLUMN]->frames, '
                   '&slot->bones[BONE_STEERING_COLUMN]);\n'
                   '        JetSkiLocalToWorldForAnimation(jetSki, jsAnim->tracks[BONE_HANDLEBAR]->frames, '
                   '&slot->bones[BONE_HANDLEBAR]);\n'
                   '    }\n')],
 'track decl first': [('    Vec toHip;\n    AnimData* anim;\n    AnimTrack* track;\n',
                       '    AnimTrack* track;\n    Vec toHip;\n    AnimData* anim;\n')],
 'fwd->cx': [('    fwd = dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * jetSki->forwardDir.z;\n'
              '    if (fwd > -0.1f) {\n'
              '        fwd = -0.1f;\n'
              '    }\n'
              '    vx = fwd * jetSki->forwardDir.x;\n'
              '    vy = fwd * jetSki->forwardDir.y;\n'
              '    vz = fwd * jetSki->forwardDir.z;\n',
              '    cx = dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * jetSki->forwardDir.z;\n'
              '    if (cx > -0.1f) {\n'
              '        cx = -0.1f;\n'
              '    }\n'
              '    vx = cx * jetSki->forwardDir.x;\n'
              '    vy = cx * jetSki->forwardDir.y;\n'
              '    vz = cx * jetSki->forwardDir.z;\n')],
 'fwd->cy': [('    fwd = dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * jetSki->forwardDir.z;\n'
              '    if (fwd > -0.1f) {\n'
              '        fwd = -0.1f;\n'
              '    }\n'
              '    vx = fwd * jetSki->forwardDir.x;\n'
              '    vy = fwd * jetSki->forwardDir.y;\n'
              '    vz = fwd * jetSki->forwardDir.z;\n',
              '    cy = dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * jetSki->forwardDir.z;\n'
              '    if (cy > -0.1f) {\n'
              '        cy = -0.1f;\n'
              '    }\n'
              '    vx = cy * jetSki->forwardDir.x;\n'
              '    vy = cy * jetSki->forwardDir.y;\n'
              '    vz = cy * jetSki->forwardDir.z;\n')],
 'fwd->cz': [('    fwd = dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * jetSki->forwardDir.z;\n'
              '    if (fwd > -0.1f) {\n'
              '        fwd = -0.1f;\n'
              '    }\n'
              '    vx = fwd * jetSki->forwardDir.x;\n'
              '    vy = fwd * jetSki->forwardDir.y;\n'
              '    vz = fwd * jetSki->forwardDir.z;\n',
              '    cz = dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * jetSki->forwardDir.z;\n'
              '    if (cz > -0.1f) {\n'
              '        cz = -0.1f;\n'
              '    }\n'
              '    vx = cz * jetSki->forwardDir.x;\n'
              '    vy = cz * jetSki->forwardDir.y;\n'
              '    vz = cz * jetSki->forwardDir.z;\n')],
 'fwd->t': [('    fwd = dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * jetSki->forwardDir.z;\n'
             '    if (fwd > -0.1f) {\n'
             '        fwd = -0.1f;\n'
             '    }\n'
             '    vx = fwd * jetSki->forwardDir.x;\n'
             '    vy = fwd * jetSki->forwardDir.y;\n'
             '    vz = fwd * jetSki->forwardDir.z;\n',
             '    t = dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * jetSki->forwardDir.z;\n'
             '    if (t > -0.1f) {\n'
             '        t = -0.1f;\n'
             '    }\n'
             '    vx = t * jetSki->forwardDir.x;\n'
             '    vy = t * jetSki->forwardDir.y;\n'
             '    vz = t * jetSki->forwardDir.z;\n')],
 'fwd->lenSq': [('    fwd = dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * jetSki->forwardDir.z;\n'
                 '    if (fwd > -0.1f) {\n'
                 '        fwd = -0.1f;\n'
                 '    }\n'
                 '    vx = fwd * jetSki->forwardDir.x;\n'
                 '    vy = fwd * jetSki->forwardDir.y;\n'
                 '    vz = fwd * jetSki->forwardDir.z;\n',
                 '    lenSq = dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * jetSki->forwardDir.z;\n'
                 '    if (lenSq > -0.1f) {\n'
                 '        lenSq = -0.1f;\n'
                 '    }\n'
                 '    vx = lenSq * jetSki->forwardDir.x;\n'
                 '    vy = lenSq * jetSki->forwardDir.y;\n'
                 '    vz = lenSq * jetSki->forwardDir.z;\n')],
 'fwd->reach': [('    fwd = dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * jetSki->forwardDir.z;\n'
                 '    if (fwd > -0.1f) {\n'
                 '        fwd = -0.1f;\n'
                 '    }\n'
                 '    vx = fwd * jetSki->forwardDir.x;\n'
                 '    vy = fwd * jetSki->forwardDir.y;\n'
                 '    vz = fwd * jetSki->forwardDir.z;\n',
                 '    reach = dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * jetSki->forwardDir.z;\n'
                 '    if (reach > -0.1f) {\n'
                 '        reach = -0.1f;\n'
                 '    }\n'
                 '    vx = reach * jetSki->forwardDir.x;\n'
                 '    vy = reach * jetSki->forwardDir.y;\n'
                 '    vz = reach * jetSki->forwardDir.z;\n')],
 'fwd->sx': [('    fwd = dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * jetSki->forwardDir.z;\n'
              '    if (fwd > -0.1f) {\n'
              '        fwd = -0.1f;\n'
              '    }\n'
              '    vx = fwd * jetSki->forwardDir.x;\n'
              '    vy = fwd * jetSki->forwardDir.y;\n'
              '    vz = fwd * jetSki->forwardDir.z;\n',
              '    sx = dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * jetSki->forwardDir.z;\n'
              '    if (sx > -0.1f) {\n'
              '        sx = -0.1f;\n'
              '    }\n'
              '    vx = sx * jetSki->forwardDir.x;\n'
              '    vy = sx * jetSki->forwardDir.y;\n'
              '    vz = sx * jetSki->forwardDir.z;\n')],
 'fwd->mx': [('    fwd = dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * jetSki->forwardDir.z;\n'
              '    if (fwd > -0.1f) {\n'
              '        fwd = -0.1f;\n'
              '    }\n'
              '    vx = fwd * jetSki->forwardDir.x;\n'
              '    vy = fwd * jetSki->forwardDir.y;\n'
              '    vz = fwd * jetSki->forwardDir.z;\n',
              '    mx = dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * jetSki->forwardDir.z;\n'
              '    if (mx > -0.1f) {\n'
              '        mx = -0.1f;\n'
              '    }\n'
              '    vx = mx * jetSki->forwardDir.x;\n'
              '    vy = mx * jetSki->forwardDir.y;\n'
              '    vz = mx * jetSki->forwardDir.z;\n')],
 'steering store before d: z': [('    cz = jetSki->position.z + jetSki->upDir.z * '
                                 'RiderRestOffsets[jetSki->character][3].z + jetSki->forwardDir.z * '
                                 'RiderRestOffsets[jetSki->character][3].x;\n'
                                 '    dz = -4.0f * jetSki->upDir.z + (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z + '
                                 '0.94f * jetSki->riderJoints[JOINT_HANDLEBAR].delta.z) - cz;\n'
                                 '    slot->bones[BONE_STEERING_COLUMN].pos.z = cz;\n',
                                 '    cz = jetSki->position.z + jetSki->upDir.z * '
                                 'RiderRestOffsets[jetSki->character][3].z + jetSki->forwardDir.z * '
                                 'RiderRestOffsets[jetSki->character][3].x;\n'
                                 '    slot->bones[BONE_STEERING_COLUMN].pos.z = cz;\n'
                                 '    dz = -4.0f * jetSki->upDir.z + (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z + '
                                 '0.94f * jetSki->riderJoints[JOINT_HANDLEBAR].delta.z) - cz;\n')],
 'steering store before d: xyz': [('    cx = jetSki->position.x + jetSki->upDir.x * '
                                   'RiderRestOffsets[jetSki->character][3].z + jetSki->forwardDir.x * '
                                   'RiderRestOffsets[jetSki->character][3].x;\n'
                                   '    dx = -4.0f * jetSki->upDir.x + (jetSki->riderJoints[JOINT_HANDLEBAR].pos.x + '
                                   '0.94f * jetSki->riderJoints[JOINT_HANDLEBAR].delta.x) - cx;\n'
                                   '    slot->bones[BONE_STEERING_COLUMN].pos.x = cx;\n',
                                   '    cx = jetSki->position.x + jetSki->upDir.x * '
                                   'RiderRestOffsets[jetSki->character][3].z + jetSki->forwardDir.x * '
                                   'RiderRestOffsets[jetSki->character][3].x;\n'
                                   '    slot->bones[BONE_STEERING_COLUMN].pos.x = cx;\n'
                                   '    dx = -4.0f * jetSki->upDir.x + (jetSki->riderJoints[JOINT_HANDLEBAR].pos.x + '
                                   '0.94f * jetSki->riderJoints[JOINT_HANDLEBAR].delta.x) - cx;\n'),
                                  ('    cy = jetSki->position.y + jetSki->upDir.y * '
                                   'RiderRestOffsets[jetSki->character][3].z + jetSki->forwardDir.y * '
                                   'RiderRestOffsets[jetSki->character][3].x;\n'
                                   '    dy = -4.0f * jetSki->upDir.y + (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y + '
                                   '0.94f * jetSki->riderJoints[JOINT_HANDLEBAR].delta.y) - cy;\n'
                                   '    slot->bones[BONE_STEERING_COLUMN].pos.y = cy;\n',
                                   '    cy = jetSki->position.y + jetSki->upDir.y * '
                                   'RiderRestOffsets[jetSki->character][3].z + jetSki->forwardDir.y * '
                                   'RiderRestOffsets[jetSki->character][3].x;\n'
                                   '    slot->bones[BONE_STEERING_COLUMN].pos.y = cy;\n'
                                   '    dy = -4.0f * jetSki->upDir.y + (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y + '
                                   '0.94f * jetSki->riderJoints[JOINT_HANDLEBAR].delta.y) - cy;\n'),
                                  ('    cz = jetSki->position.z + jetSki->upDir.z * '
                                   'RiderRestOffsets[jetSki->character][3].z + jetSki->forwardDir.z * '
                                   'RiderRestOffsets[jetSki->character][3].x;\n'
                                   '    dz = -4.0f * jetSki->upDir.z + (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z + '
                                   '0.94f * jetSki->riderJoints[JOINT_HANDLEBAR].delta.z) - cz;\n'
                                   '    slot->bones[BONE_STEERING_COLUMN].pos.z = cz;\n',
                                   '    cz = jetSki->position.z + jetSki->upDir.z * '
                                   'RiderRestOffsets[jetSki->character][3].z + jetSki->forwardDir.z * '
                                   'RiderRestOffsets[jetSki->character][3].x;\n'
                                   '    slot->bones[BONE_STEERING_COLUMN].pos.z = cz;\n'
                                   '    dz = -4.0f * jetSki->upDir.z + (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z + '
                                   '0.94f * jetSki->riderJoints[JOINT_HANDLEBAR].delta.z) - cz;\n')],
 'steering store before d: yz': [('    cy = jetSki->position.y + jetSki->upDir.y * '
                                  'RiderRestOffsets[jetSki->character][3].z + jetSki->forwardDir.y * '
                                  'RiderRestOffsets[jetSki->character][3].x;\n'
                                  '    dy = -4.0f * jetSki->upDir.y + (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y + '
                                  '0.94f * jetSki->riderJoints[JOINT_HANDLEBAR].delta.y) - cy;\n'
                                  '    slot->bones[BONE_STEERING_COLUMN].pos.y = cy;\n',
                                  '    cy = jetSki->position.y + jetSki->upDir.y * '
                                  'RiderRestOffsets[jetSki->character][3].z + jetSki->forwardDir.y * '
                                  'RiderRestOffsets[jetSki->character][3].x;\n'
                                  '    slot->bones[BONE_STEERING_COLUMN].pos.y = cy;\n'
                                  '    dy = -4.0f * jetSki->upDir.y + (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y + '
                                  '0.94f * jetSki->riderJoints[JOINT_HANDLEBAR].delta.y) - cy;\n'),
                                 ('    cz = jetSki->position.z + jetSki->upDir.z * '
                                  'RiderRestOffsets[jetSki->character][3].z + jetSki->forwardDir.z * '
                                  'RiderRestOffsets[jetSki->character][3].x;\n'
                                  '    dz = -4.0f * jetSki->upDir.z + (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z + '
                                  '0.94f * jetSki->riderJoints[JOINT_HANDLEBAR].delta.z) - cz;\n'
                                  '    slot->bones[BONE_STEERING_COLUMN].pos.z = cz;\n',
                                  '    cz = jetSki->position.z + jetSki->upDir.z * '
                                  'RiderRestOffsets[jetSki->character][3].z + jetSki->forwardDir.z * '
                                  'RiderRestOffsets[jetSki->character][3].x;\n'
                                  '    slot->bones[BONE_STEERING_COLUMN].pos.z = cz;\n'
                                  '    dz = -4.0f * jetSki->upDir.z + (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z + '
                                  '0.94f * jetSki->riderJoints[JOINT_HANDLEBAR].delta.z) - cz;\n')],
 'leg cx reach_first': [('    f32 lenSq;\n', ''),
                        ('    lenSq = vx * vx + vy * vy + vz * vz;\n'
                         '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
                         '    if (lenSq > reach * reach) {\n'
                         '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(lenSq);\n',
                         '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
                         '    cx = vx * vx + vy * vy + vz * vz;\n'
                         '    if (cx > reach * reach) {\n'
                         '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(cx);\n')],
 'leg t reach_first': [('    f32 lenSq;\n', ''),
                       ('    lenSq = vx * vx + vy * vy + vz * vz;\n'
                        '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
                        '    if (lenSq > reach * reach) {\n'
                        '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(lenSq);\n',
                        '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
                        '    t = vx * vx + vy * vy + vz * vz;\n'
                        '    if (t > reach * reach) {\n'
                        '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(t);\n')],
 'leg lenSq reach_first': [('    lenSq = vx * vx + vy * vy + vz * vz;\n'
                            '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
                            '    if (lenSq > reach * reach) {\n'
                            '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(lenSq);\n',
                            '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
                            '    lenSq = vx * vx + vy * vy + vz * vz;\n'
                            '    if (lenSq > reach * reach) {\n'
                            '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(lenSq);\n')],
 'leg expr twice': [('    f32 lenSq;\n', ''),
                    ('    lenSq = vx * vx + vy * vy + vz * vz;\n'
                     '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
                     '    if (lenSq > reach * reach) {\n'
                     '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(lenSq);\n',
                     '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
                     '    if (vx * vx + vy * vy + vz * vz > reach * reach) {\n'
                     '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(vx * vx + vy * vy + vz * '
                     'vz);\n')],
 'leg expr twice, lenSq kept for sqrt': [('    lenSq = vx * vx + vy * vy + vz * vz;\n'
                                          '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
                                          '    if (lenSq > reach * reach) {\n'
                                          '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(lenSq);\n',
                                          '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
                                          '    if ((lenSq = vx * vx + vy * vy + vz * vz) > reach * reach) {\n'
                                          '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(lenSq);\n')],
 'leg LenSq inline': [('    f32 lenSq;\n', ''),
                      ('void BuildHoldOnPose(s32 playerId',
                       'static inline f32 LenSq(f32 x, f32 y, f32 z) {\n'
                       '    return x * x + y * y + z * z;\n'
                       '}\n'
                       '\n'
                       'void BuildHoldOnPose(s32 playerId'),
                      ('    lenSq = vx * vx + vy * vy + vz * vz;\n'
                       '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
                       '    if (lenSq > reach * reach) {\n'
                       '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(lenSq);\n',
                       '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
                       '    if (LenSq(vx, vy, vz) > reach * reach) {\n'
                       '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(LenSq(vx, vy, vz));\n')],
 'both legs lenSq': [('    t = vx * vx + vy * vy + vz * vz;\n'
                      '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
                      '    if (t > reach * reach) {\n'
                      '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(t);\n',
                      '    lenSq = vx * vx + vy * vy + vz * vz;\n'
                      '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
                      '    if (lenSq > reach * reach) {\n'
                      '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(lenSq);\n')],
 'jet ski bones helper anim param': [('void BuildHoldOnPose(s32 playerId',
                                      'static inline void PlaceJetSkiBones(JetSki* jetSki, PoseSlot* slot, AnimData* '
                                      'anim) {\n'
                                      '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_JETSKI]->frames, '
                                      '&slot->bones[BONE_JETSKI]);\n'
                                      '    JetSkiLocalToWorldForAnimation(jetSki, '
                                      'anim->tracks[BONE_STEERING_COLUMN]->frames, '
                                      '&slot->bones[BONE_STEERING_COLUMN]);\n'
                                      '    JetSkiLocalToWorldForAnimation(jetSki, '
                                      'anim->tracks[BONE_HANDLEBAR]->frames, &slot->bones[BONE_HANDLEBAR]);\n'
                                      '}\n'
                                      '\n'
                                      'void BuildHoldOnPose(s32 playerId'),
                                     ('    anim = RiderAnimSets[skeleton][1];\n'
                                      '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_JETSKI]->frames, '
                                      '&slot->bones[BONE_JETSKI]);\n'
                                      '    JetSkiLocalToWorldForAnimation(jetSki, '
                                      'anim->tracks[BONE_STEERING_COLUMN]->frames, '
                                      '&slot->bones[BONE_STEERING_COLUMN]);\n'
                                      '    JetSkiLocalToWorldForAnimation(jetSki, '
                                      'anim->tracks[BONE_HANDLEBAR]->frames, &slot->bones[BONE_HANDLEBAR]);\n',
                                      '    PlaceJetSkiBones(jetSki, slot, RiderAnimSets[skeleton][1]);\n')],
 'jet ski bones helper skeleton param': [('void BuildHoldOnPose(s32 playerId',
                                          'static inline void PlaceJetSkiBones(JetSki* jetSki, PoseSlot* slot, s32 '
                                          'skeleton) {\n'
                                          '    AnimData* anim = RiderAnimSets[skeleton][1];\n'
                                          '\n'
                                          '    JetSkiLocalToWorldForAnimation(jetSki, '
                                          'anim->tracks[BONE_JETSKI]->frames, &slot->bones[BONE_JETSKI]);\n'
                                          '    JetSkiLocalToWorldForAnimation(jetSki, '
                                          'anim->tracks[BONE_STEERING_COLUMN]->frames, '
                                          '&slot->bones[BONE_STEERING_COLUMN]);\n'
                                          '    JetSkiLocalToWorldForAnimation(jetSki, '
                                          'anim->tracks[BONE_HANDLEBAR]->frames, &slot->bones[BONE_HANDLEBAR]);\n'
                                          '}\n'
                                          '\n'
                                          'void BuildHoldOnPose(s32 playerId'),
                                         ('    anim = RiderAnimSets[skeleton][1];\n'
                                          '    JetSkiLocalToWorldForAnimation(jetSki, '
                                          'anim->tracks[BONE_JETSKI]->frames, &slot->bones[BONE_JETSKI]);\n'
                                          '    JetSkiLocalToWorldForAnimation(jetSki, '
                                          'anim->tracks[BONE_STEERING_COLUMN]->frames, '
                                          '&slot->bones[BONE_STEERING_COLUMN]);\n'
                                          '    JetSkiLocalToWorldForAnimation(jetSki, '
                                          'anim->tracks[BONE_HANDLEBAR]->frames, &slot->bones[BONE_HANDLEBAR]);\n',
                                          '    PlaceJetSkiBones(jetSki, slot, skeleton);\n')],
 'anim [0] first, inline [1]': [('    anim = RiderAnimSets[skeleton][1];\n'
                                 '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_JETSKI]->frames, '
                                 '&slot->bones[BONE_JETSKI]);\n'
                                 '    JetSkiLocalToWorldForAnimation(jetSki, '
                                 'anim->tracks[BONE_STEERING_COLUMN]->frames, &slot->bones[BONE_STEERING_COLUMN]);\n'
                                 '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_HANDLEBAR]->frames, '
                                 '&slot->bones[BONE_HANDLEBAR]);\n'
                                 '    anim = RiderAnimSets[skeleton][0];\n',
                                 '    anim = RiderAnimSets[skeleton][0];\n'
                                 '    JetSkiLocalToWorldForAnimation(jetSki, '
                                 'RiderAnimSets[skeleton][1]->tracks[BONE_JETSKI]->frames, '
                                 '&slot->bones[BONE_JETSKI]);\n'
                                 '    JetSkiLocalToWorldForAnimation(jetSki, '
                                 'RiderAnimSets[skeleton][1]->tracks[BONE_STEERING_COLUMN]->frames, '
                                 '&slot->bones[BONE_STEERING_COLUMN]);\n'
                                 '    JetSkiLocalToWorldForAnimation(jetSki, '
                                 'RiderAnimSets[skeleton][1]->tracks[BONE_HANDLEBAR]->frames, '
                                 '&slot->bones[BONE_HANDLEBAR]);\n')],
 'fwd MinF of dot': [('void BuildHoldOnPose(s32 playerId, PoseSlot* slot) {\n',
                      '// fabricated\n'
                      'static inline f32 MinF(f32 a, f32 b) {\n'
                      '    return a > b ? b : a;\n'
                      '}\n'
                      '\n'
                      '// fabricated\n'
                      'static inline f32 MaxF(f32 a, f32 b) {\n'
                      '    return a > b ? a : b;\n'
                      '}\n'
                      '\n'
                      'void BuildHoldOnPose(s32 playerId, PoseSlot* slot) {\n'),
                     ('    fwd = dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * jetSki->forwardDir.z;\n'
                      '    if (fwd > -0.1f) {\n'
                      '        fwd = -0.1f;\n'
                      '    }\n',
                      '    fwd = MinF(dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * '
                      'jetSki->forwardDir.z, -0.1f);\n')],
 'fwd MinF of fwd': [('void BuildHoldOnPose(s32 playerId, PoseSlot* slot) {\n',
                      '// fabricated\n'
                      'static inline f32 MinF(f32 a, f32 b) {\n'
                      '    return a > b ? b : a;\n'
                      '}\n'
                      '\n'
                      '// fabricated\n'
                      'static inline f32 MaxF(f32 a, f32 b) {\n'
                      '    return a > b ? a : b;\n'
                      '}\n'
                      '\n'
                      'void BuildHoldOnPose(s32 playerId, PoseSlot* slot) {\n'),
                     ('    fwd = dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * jetSki->forwardDir.z;\n'
                      '    if (fwd > -0.1f) {\n'
                      '        fwd = -0.1f;\n'
                      '    }\n',
                      '    fwd = dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * jetSki->forwardDir.z;\n'
                      '    fwd = MinF(fwd, -0.1f);\n')],
 'fwd and up MinF MaxF of dot': [('void BuildHoldOnPose(s32 playerId, PoseSlot* slot) {\n',
                                  '// fabricated\n'
                                  'static inline f32 MinF(f32 a, f32 b) {\n'
                                  '    return a > b ? b : a;\n'
                                  '}\n'
                                  '\n'
                                  '// fabricated\n'
                                  'static inline f32 MaxF(f32 a, f32 b) {\n'
                                  '    return a > b ? a : b;\n'
                                  '}\n'
                                  '\n'
                                  'void BuildHoldOnPose(s32 playerId, PoseSlot* slot) {\n'),
                                 ('    fwd = dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * '
                                  'jetSki->forwardDir.z;\n'
                                  '    if (fwd > -0.1f) {\n'
                                  '        fwd = -0.1f;\n'
                                  '    }\n',
                                  '    fwd = MinF(dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * '
                                  'jetSki->forwardDir.z, -0.1f);\n'),
                                 ('    up = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z;\n'
                                  '    if (up < 0.0f) {\n'
                                  '        up = 0.0f;\n'
                                  '    }\n',
                                  '    up = MaxF(dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z, '
                                  '0.0f);\n')],
 'fwd and up MinF MaxF of var': [('void BuildHoldOnPose(s32 playerId, PoseSlot* slot) {\n',
                                  '// fabricated\n'
                                  'static inline f32 MinF(f32 a, f32 b) {\n'
                                  '    return a > b ? b : a;\n'
                                  '}\n'
                                  '\n'
                                  '// fabricated\n'
                                  'static inline f32 MaxF(f32 a, f32 b) {\n'
                                  '    return a > b ? a : b;\n'
                                  '}\n'
                                  '\n'
                                  'void BuildHoldOnPose(s32 playerId, PoseSlot* slot) {\n'),
                                 ('    fwd = dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * '
                                  'jetSki->forwardDir.z;\n'
                                  '    if (fwd > -0.1f) {\n'
                                  '        fwd = -0.1f;\n'
                                  '    }\n',
                                  '    fwd = dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * '
                                  'jetSki->forwardDir.z;\n'
                                  '    fwd = MinF(fwd, -0.1f);\n'),
                                 ('    up = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z;\n'
                                  '    if (up < 0.0f) {\n'
                                  '        up = 0.0f;\n'
                                  '    }\n',
                                  '    up = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z;\n'
                                  '    up = MaxF(up, 0.0f);\n')],
 'fwd clamp ge': [('    fwd = dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * jetSki->forwardDir.z;\n'
                   '    if (fwd > -0.1f) {\n'
                   '        fwd = -0.1f;\n'
                   '    }\n',
                   '    fwd = dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * jetSki->forwardDir.z;\n'
                   '    if (fwd >= -0.1f) {\n'
                   '        fwd = -0.1f;\n'
                   '    }\n')],
 'fwd clamp lt rev': [('    fwd = dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * jetSki->forwardDir.z;\n'
                       '    if (fwd > -0.1f) {\n'
                       '        fwd = -0.1f;\n'
                       '    }\n',
                       '    fwd = dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * jetSki->forwardDir.z;\n'
                       '    if (-0.1f < fwd) {\n'
                       '        fwd = -0.1f;\n'
                       '    }\n')],
 'leg cx, reach first': [('    lenSq = vx * vx + vy * vy + vz * vz;\n'
                          '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
                          '    if (lenSq > reach * reach) {\n'
                          '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(lenSq);\n',
                          '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
                          '    cx = vx * vx + vy * vy + vz * vz;\n'
                          '    if (cx > reach * reach) {\n'
                          '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(cx);\n')],
 'leg cy, reach first': [('    lenSq = vx * vx + vy * vy + vz * vz;\n'
                          '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
                          '    if (lenSq > reach * reach) {\n'
                          '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(lenSq);\n',
                          '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
                          '    cy = vx * vx + vy * vy + vz * vz;\n'
                          '    if (cy > reach * reach) {\n'
                          '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(cy);\n')],
 'leg cz, reach first': [('    lenSq = vx * vx + vy * vy + vz * vz;\n'
                          '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
                          '    if (lenSq > reach * reach) {\n'
                          '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(lenSq);\n',
                          '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
                          '    cz = vx * vx + vy * vy + vz * vz;\n'
                          '    if (cz > reach * reach) {\n'
                          '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(cz);\n')],
 'leg dx, reach first': [('    lenSq = vx * vx + vy * vy + vz * vz;\n'
                          '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
                          '    if (lenSq > reach * reach) {\n'
                          '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(lenSq);\n',
                          '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
                          '    dx = vx * vx + vy * vy + vz * vz;\n'
                          '    if (dx > reach * reach) {\n'
                          '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(dx);\n')],
 'leg up, reach first': [('    lenSq = vx * vx + vy * vy + vz * vz;\n'
                          '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
                          '    if (lenSq > reach * reach) {\n'
                          '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(lenSq);\n',
                          '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
                          '    up = vx * vx + vy * vy + vz * vz;\n'
                          '    if (up > reach * reach) {\n'
                          '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(up);\n')],
 'leg fwd, reach first': [('    lenSq = vx * vx + vy * vy + vz * vz;\n'
                           '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
                           '    if (lenSq > reach * reach) {\n'
                           '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(lenSq);\n',
                           '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
                           '    fwd = vx * vx + vy * vy + vz * vz;\n'
                           '    if (fwd > reach * reach) {\n'
                           '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(fwd);\n')],
 'leg dx': [('    lenSq = vx * vx + vy * vy + vz * vz;\n'
             '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
             '    if (lenSq > reach * reach) {\n'
             '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(lenSq);\n',
             '    dx = vx * vx + vy * vy + vz * vz;\n'
             '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
             '    if (dx > reach * reach) {\n'
             '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(dx);\n')],
 'leg cy': [('    lenSq = vx * vx + vy * vy + vz * vz;\n'
             '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
             '    if (lenSq > reach * reach) {\n'
             '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(lenSq);\n',
             '    cy = vx * vx + vy * vy + vz * vz;\n'
             '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
             '    if (cy > reach * reach) {\n'
             '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(cy);\n')],
 'fwd fwd up up leg cz': [('    lenSq = vx * vx + vy * vy + vz * vz;\n'
                           '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
                           '    if (lenSq > reach * reach) {\n'
                           '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(lenSq);\n',
                           '    cz = vx * vx + vy * vy + vz * vz;\n'
                           '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
                           '    if (cz > reach * reach) {\n'
                           '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(cz);\n')],
 'fwd fwd up cx leg lenSq': [('    up = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z;\n'
                              '    if (up < 0.0f) {\n'
                              '        up = 0.0f;\n'
                              '    }\n'
                              '    vx += up * jetSki->upDir.x;\n'
                              '    vy += up * jetSki->upDir.y;\n'
                              '    vz += up * jetSki->upDir.z;\n',
                              '    cx = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z;\n'
                              '    if (cx < 0.0f) {\n'
                              '        cx = 0.0f;\n'
                              '    }\n'
                              '    vx += cx * jetSki->upDir.x;\n'
                              '    vy += cx * jetSki->upDir.y;\n'
                              '    vz += cx * jetSki->upDir.z;\n')],
 'fwd fwd up cz leg lenSq': [('    up = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z;\n'
                              '    if (up < 0.0f) {\n'
                              '        up = 0.0f;\n'
                              '    }\n'
                              '    vx += up * jetSki->upDir.x;\n'
                              '    vy += up * jetSki->upDir.y;\n'
                              '    vz += up * jetSki->upDir.z;\n',
                              '    cz = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z;\n'
                              '    if (cz < 0.0f) {\n'
                              '        cz = 0.0f;\n'
                              '    }\n'
                              '    vx += cz * jetSki->upDir.x;\n'
                              '    vy += cz * jetSki->upDir.y;\n'
                              '    vz += cz * jetSki->upDir.z;\n')],
 'fwd cx up cz leg cy': [('    fwd = dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * '
                          'jetSki->forwardDir.z;\n'
                          '    if (fwd > -0.1f) {\n'
                          '        fwd = -0.1f;\n'
                          '    }\n'
                          '    vx = fwd * jetSki->forwardDir.x;\n'
                          '    vy = fwd * jetSki->forwardDir.y;\n'
                          '    vz = fwd * jetSki->forwardDir.z;\n',
                          '    cx = dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * '
                          'jetSki->forwardDir.z;\n'
                          '    if (cx > -0.1f) {\n'
                          '        cx = -0.1f;\n'
                          '    }\n'
                          '    vx = cx * jetSki->forwardDir.x;\n'
                          '    vy = cx * jetSki->forwardDir.y;\n'
                          '    vz = cx * jetSki->forwardDir.z;\n'),
                         ('    up = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z;\n'
                          '    if (up < 0.0f) {\n'
                          '        up = 0.0f;\n'
                          '    }\n'
                          '    vx += up * jetSki->upDir.x;\n'
                          '    vy += up * jetSki->upDir.y;\n'
                          '    vz += up * jetSki->upDir.z;\n',
                          '    cz = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z;\n'
                          '    if (cz < 0.0f) {\n'
                          '        cz = 0.0f;\n'
                          '    }\n'
                          '    vx += cz * jetSki->upDir.x;\n'
                          '    vy += cz * jetSki->upDir.y;\n'
                          '    vz += cz * jetSki->upDir.z;\n'),
                         ('    lenSq = vx * vx + vy * vy + vz * vz;\n'
                          '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
                          '    if (lenSq > reach * reach) {\n'
                          '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(lenSq);\n',
                          '    cy = vx * vx + vy * vy + vz * vz;\n'
                          '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
                          '    if (cy > reach * reach) {\n'
                          '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(cy);\n')],
 'fwd t up up leg cx': [('    fwd = dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * '
                         'jetSki->forwardDir.z;\n'
                         '    if (fwd > -0.1f) {\n'
                         '        fwd = -0.1f;\n'
                         '    }\n'
                         '    vx = fwd * jetSki->forwardDir.x;\n'
                         '    vy = fwd * jetSki->forwardDir.y;\n'
                         '    vz = fwd * jetSki->forwardDir.z;\n',
                         '    t = dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * jetSki->forwardDir.z;\n'
                         '    if (t > -0.1f) {\n'
                         '        t = -0.1f;\n'
                         '    }\n'
                         '    vx = t * jetSki->forwardDir.x;\n'
                         '    vy = t * jetSki->forwardDir.y;\n'
                         '    vz = t * jetSki->forwardDir.z;\n'),
                        ('    lenSq = vx * vx + vy * vy + vz * vz;\n'
                         '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
                         '    if (lenSq > reach * reach) {\n'
                         '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(lenSq);\n',
                         '    cx = vx * vx + vy * vy + vz * vz;\n'
                         '    reach = DIMS.thighLength + DIMS.shinLength - 2.0f;\n'
                         '    if (cx > reach * reach) {\n'
                         '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(cx);\n')],
 'fwd t up cx leg lenSq': [('    fwd = dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * '
                            'jetSki->forwardDir.z;\n'
                            '    if (fwd > -0.1f) {\n'
                            '        fwd = -0.1f;\n'
                            '    }\n'
                            '    vx = fwd * jetSki->forwardDir.x;\n'
                            '    vy = fwd * jetSki->forwardDir.y;\n'
                            '    vz = fwd * jetSki->forwardDir.z;\n',
                            '    t = dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * '
                            'jetSki->forwardDir.z;\n'
                            '    if (t > -0.1f) {\n'
                            '        t = -0.1f;\n'
                            '    }\n'
                            '    vx = t * jetSki->forwardDir.x;\n'
                            '    vy = t * jetSki->forwardDir.y;\n'
                            '    vz = t * jetSki->forwardDir.z;\n'),
                           ('    up = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z;\n'
                            '    if (up < 0.0f) {\n'
                            '        up = 0.0f;\n'
                            '    }\n'
                            '    vx += up * jetSki->upDir.x;\n'
                            '    vy += up * jetSki->upDir.y;\n'
                            '    vz += up * jetSki->upDir.z;\n',
                            '    cx = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z;\n'
                            '    if (cx < 0.0f) {\n'
                            '        cx = 0.0f;\n'
                            '    }\n'
                            '    vx += cx * jetSki->upDir.x;\n'
                            '    vy += cx * jetSki->upDir.y;\n'
                            '    vz += cx * jetSki->upDir.z;\n')],
 'pelvis dir in s': [('    vx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                      'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                      '    vy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                      'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                      '    vz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                      'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                      '    t = DIMS.pelvisToHipLine / sqrtf(vx * vx + vy * vy + vz * vz);\n'
                      '    slot->bones[BONE_PELVIS].dir.x = t * vx;\n'
                      '    slot->bones[BONE_PELVIS].dir.y = t * vy;\n'
                      '    slot->bones[BONE_PELVIS].dir.z = t * vz;\n',
                      '    sx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                      'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                      '    sy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                      'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                      '    sz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                      'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                      '    t = DIMS.pelvisToHipLine / sqrtf(sx * sx + sy * sy + sz * sz);\n'
                      '    slot->bones[BONE_PELVIS].dir.x = t * sx;\n'
                      '    slot->bones[BONE_PELVIS].dir.y = t * sy;\n'
                      '    slot->bones[BONE_PELVIS].dir.z = t * sz;\n')],
 'pelvis dir in d': [('    vx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                      'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                      '    vy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                      'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                      '    vz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                      'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                      '    t = DIMS.pelvisToHipLine / sqrtf(vx * vx + vy * vy + vz * vz);\n'
                      '    slot->bones[BONE_PELVIS].dir.x = t * vx;\n'
                      '    slot->bones[BONE_PELVIS].dir.y = t * vy;\n'
                      '    slot->bones[BONE_PELVIS].dir.z = t * vz;\n',
                      '    dx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                      'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                      '    dy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                      'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                      '    dz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                      'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                      '    t = DIMS.pelvisToHipLine / sqrtf(dx * dx + dy * dy + dz * dz);\n'
                      '    slot->bones[BONE_PELVIS].dir.x = t * dx;\n'
                      '    slot->bones[BONE_PELVIS].dir.y = t * dy;\n'
                      '    slot->bones[BONE_PELVIS].dir.z = t * dz;\n')],
 'upZ decl last': [('    f32 upZ;\n', ''), ('    f32 sz;\n', '    f32 sz;\n    f32 upZ;\n')],
 'fwd test plain': [('    if ((fwd = dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * '
                     'jetSki->forwardDir.z) > -0.1f) {\n',
                     '    fwd = dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * jetSki->forwardDir.z;\n'
                     '    if (fwd > -0.1f) {\n')],
 'up test plain': [('    if ((up = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * upZ) < 0.0f) {\n',
                    '    up = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * upZ;\n    if (up < 0.0f) {\n')],
 'right leg sum before if': [('    if ((t = vx * vx + vy * vy + vz * vz) > (DIMS.thighLength + DIMS.shinLength - 2.0f) '
                              '* (DIMS.thighLength + DIMS.shinLength - 2.0f)) {\n'
                              '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(t);\n'
                              '        vx *= t;\n'
                              '        vy *= t;\n'
                              '        vz *= t;\n'
                              '    }\n'
                              '    slot->bones[BONE_RIGHT_FOOT]',
                              '    t = vx * vx + vy * vy + vz * vz;\n'
                              '    if (t > (DIMS.thighLength + DIMS.shinLength - 2.0f) * (DIMS.thighLength + '
                              'DIMS.shinLength - 2.0f)) {\n'
                              '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(t);\n'
                              '        vx *= t;\n'
                              '        vy *= t;\n'
                              '        vz *= t;\n'
                              '    }\n'
                              '    slot->bones[BONE_RIGHT_FOOT]')],
 'jet ski bones loop down': [('    anim = RiderAnimSets[skeleton][1];\n'
                              '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_JETSKI]->frames, '
                              '&slot->bones[BONE_JETSKI]);\n'
                              '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_STEERING_COLUMN]->frames, '
                              '&slot->bones[BONE_STEERING_COLUMN]);\n'
                              '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_HANDLEBAR]->frames, '
                              '&slot->bones[BONE_HANDLEBAR]);\n',
                              '    anim = RiderAnimSets[skeleton][1];\n'
                              '    for (i = BONE_JETSKI; i >= BONE_HANDLEBAR; i--) {\n'
                              '        JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[i]->frames, '
                              '&slot->bones[i]);\n'
                              '    }\n')],
 'pelvis mid in m': [('    vx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                      'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                      '    vy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                      'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                      '    vz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                      'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n',
                      '    mx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                      'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x);\n'
                      '    my = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                      'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y);\n'
                      '    mz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                      'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z);\n'
                      '    vx = mx - slot->bones[BONE_PELVIS].pos.x;\n'
                      '    vy = my - slot->bones[BONE_PELVIS].pos.y;\n'
                      '    vz = mz - slot->bones[BONE_PELVIS].pos.z;\n')],
 'pelvis mid in m interleaved': [('    vx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                                  'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - '
                                  'slot->bones[BONE_PELVIS].pos.x;\n'
                                  '    vy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                                  'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - '
                                  'slot->bones[BONE_PELVIS].pos.y;\n'
                                  '    vz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                                  'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - '
                                  'slot->bones[BONE_PELVIS].pos.z;\n',
                                  '    mx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                                  'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x);\n'
                                  '    vx = mx - slot->bones[BONE_PELVIS].pos.x;\n'
                                  '    my = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                                  'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y);\n'
                                  '    vy = my - slot->bones[BONE_PELVIS].pos.y;\n'
                                  '    mz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                                  'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z);\n'
                                  '    vz = mz - slot->bones[BONE_PELVIS].pos.z;\n')],
 'pelvis dir scaled in v': [('    slot->bones[BONE_PELVIS].dir.x = t * vx;\n'
                             '    slot->bones[BONE_PELVIS].dir.y = t * vy;\n'
                             '    slot->bones[BONE_PELVIS].dir.z = t * vz;\n',
                             '    vx *= t;\n'
                             '    vy *= t;\n'
                             '    vz *= t;\n'
                             '    slot->bones[BONE_PELVIS].dir.x = vx;\n'
                             '    slot->bones[BONE_PELVIS].dir.y = vy;\n'
                             '    slot->bones[BONE_PELVIS].dir.z = vz;\n')],
 'pelvis dir v*t': [('    slot->bones[BONE_PELVIS].dir.x = t * vx;\n'
                     '    slot->bones[BONE_PELVIS].dir.y = t * vy;\n'
                     '    slot->bones[BONE_PELVIS].dir.z = t * vz;\n',
                     '    slot->bones[BONE_PELVIS].dir.x = vx * t;\n'
                     '    slot->bones[BONE_PELVIS].dir.y = vy * t;\n'
                     '    slot->bones[BONE_PELVIS].dir.z = vz * t;\n')],
 'pelvis dir in place': [('    vx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                          'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                          '    vy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                          'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                          '    vz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                          'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                          '    t = DIMS.pelvisToHipLine / sqrtf(vx * vx + vy * vy + vz * vz);\n'
                          '    slot->bones[BONE_PELVIS].dir.x = t * vx;\n'
                          '    slot->bones[BONE_PELVIS].dir.y = t * vy;\n'
                          '    slot->bones[BONE_PELVIS].dir.z = t * vz;\n',
                          '    slot->bones[BONE_PELVIS].dir.x = 0.5f * '
                          '(jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                          'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                          '    slot->bones[BONE_PELVIS].dir.y = 0.5f * '
                          '(jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                          'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                          '    slot->bones[BONE_PELVIS].dir.z = 0.5f * '
                          '(jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                          'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                          '    t = DIMS.pelvisToHipLine / sqrtf(slot->bones[BONE_PELVIS].dir.x * '
                          'slot->bones[BONE_PELVIS].dir.x + slot->bones[BONE_PELVIS].dir.y * '
                          'slot->bones[BONE_PELVIS].dir.y + slot->bones[BONE_PELVIS].dir.z * '
                          'slot->bones[BONE_PELVIS].dir.z);\n'
                          '    slot->bones[BONE_PELVIS].dir.x *= t;\n'
                          '    slot->bones[BONE_PELVIS].dir.y *= t;\n'
                          '    slot->bones[BONE_PELVIS].dir.z *= t;\n')],
 'hips sprung right first': [('    SPRING_JOINT(JOINT_LEFT_HIP, -4.0f);\n    SPRING_JOINT(JOINT_RIGHT_HIP, -4.0f);\n',
                              '    SPRING_JOINT(JOINT_RIGHT_HIP, -4.0f);\n    SPRING_JOINT(JOINT_LEFT_HIP, -4.0f);\n')],
 'pelvis sum in t': [('    t = DIMS.pelvisToHipLine / sqrtf(vx * vx + vy * vy + vz * vz);\n',
                      '    t = vx * vx + vy * vy + vz * vz;\n    t = DIMS.pelvisToHipLine / sqrtf(t);\n')],
 'pelvis dir in c': [('    vx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                      'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                      '    vy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                      'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                      '    vz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                      'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                      '    t = DIMS.pelvisToHipLine / sqrtf(vx * vx + vy * vy + vz * vz);\n'
                      '    slot->bones[BONE_PELVIS].dir.x = t * vx;\n'
                      '    slot->bones[BONE_PELVIS].dir.y = t * vy;\n'
                      '    slot->bones[BONE_PELVIS].dir.z = t * vz;\n',
                      '    cx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                      'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                      '    cy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                      'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                      '    cz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                      'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                      '    t = DIMS.pelvisToHipLine / sqrtf(cx * cx + cy * cy + cz * cz);\n'
                      '    slot->bones[BONE_PELVIS].dir.x = t * cx;\n'
                      '    slot->bones[BONE_PELVIS].dir.y = t * cy;\n'
                      '    slot->bones[BONE_PELVIS].dir.z = t * cz;\n')],
 'pelvis dir in m': [('    vx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                      'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                      '    vy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                      'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                      '    vz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                      'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                      '    t = DIMS.pelvisToHipLine / sqrtf(vx * vx + vy * vy + vz * vz);\n'
                      '    slot->bones[BONE_PELVIS].dir.x = t * vx;\n'
                      '    slot->bones[BONE_PELVIS].dir.y = t * vy;\n'
                      '    slot->bones[BONE_PELVIS].dir.z = t * vz;\n',
                      '    mx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                      'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                      '    my = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                      'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                      '    mz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                      'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                      '    t = DIMS.pelvisToHipLine / sqrtf(mx * mx + my * my + mz * mz);\n'
                      '    slot->bones[BONE_PELVIS].dir.x = t * mx;\n'
                      '    slot->bones[BONE_PELVIS].dir.y = t * my;\n'
                      '    slot->bones[BONE_PELVIS].dir.z = t * mz;\n')],
 'spine in c': [('    vx = mx - jetSki->riderJoints[JOINT_PELVIS].targetPos.x;\n'
                 '    vy = my - jetSki->riderJoints[JOINT_PELVIS].targetPos.y;\n'
                 '    vz = mz - jetSki->riderJoints[JOINT_PELVIS].targetPos.z;\n'
                 '    slot->bones[BONE_CHEST].up.x = vy * dz - vz * dy;\n'
                 '    slot->bones[BONE_CHEST].up.y = vz * dx - vx * dz;\n'
                 '    slot->bones[BONE_CHEST].up.z = vx * dy - vy * dx;\n',
                 '    cx = mx - jetSki->riderJoints[JOINT_PELVIS].targetPos.x;\n'
                 '    cy = my - jetSki->riderJoints[JOINT_PELVIS].targetPos.y;\n'
                 '    cz = mz - jetSki->riderJoints[JOINT_PELVIS].targetPos.z;\n'
                 '    slot->bones[BONE_CHEST].up.x = cy * dz - cz * dy;\n'
                 '    slot->bones[BONE_CHEST].up.y = cz * dx - cx * dz;\n'
                 '    slot->bones[BONE_CHEST].up.z = cx * dy - cy * dx;\n')],
 'spine in s': [('    vx = mx - jetSki->riderJoints[JOINT_PELVIS].targetPos.x;\n'
                 '    vy = my - jetSki->riderJoints[JOINT_PELVIS].targetPos.y;\n'
                 '    vz = mz - jetSki->riderJoints[JOINT_PELVIS].targetPos.z;\n'
                 '    slot->bones[BONE_CHEST].up.x = vy * dz - vz * dy;\n'
                 '    slot->bones[BONE_CHEST].up.y = vz * dx - vx * dz;\n'
                 '    slot->bones[BONE_CHEST].up.z = vx * dy - vy * dx;\n',
                 '    sx = mx - jetSki->riderJoints[JOINT_PELVIS].targetPos.x;\n'
                 '    sy = my - jetSki->riderJoints[JOINT_PELVIS].targetPos.y;\n'
                 '    sz = mz - jetSki->riderJoints[JOINT_PELVIS].targetPos.z;\n'
                 '    slot->bones[BONE_CHEST].up.x = sy * dz - sz * dy;\n'
                 '    slot->bones[BONE_CHEST].up.y = sz * dx - sx * dz;\n'
                 '    slot->bones[BONE_CHEST].up.z = sx * dy - sy * dx;\n')],
 'lhand in c': [('    vx = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.x - '
                 'slot->bones[BONE_LEFT_UPPER_ARM].pos.x;\n'
                 '    vy = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.y - '
                 'slot->bones[BONE_LEFT_UPPER_ARM].pos.y;\n'
                 '    vz = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.z - '
                 'slot->bones[BONE_LEFT_UPPER_ARM].pos.z;\n'
                 '    t = DIMS.handLength / sqrtf(vx * vx + vy * vy + vz * vz);\n'
                 '    // TODO assignment inside expression, feels wrong\n'
                 '    slot->bones[BONE_LEFT_HAND].pos.x = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.x - '
                 '(slot->bones[BONE_LEFT_HAND].dir.x = t * vx);\n'
                 '    slot->bones[BONE_LEFT_HAND].pos.y = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.y - '
                 '(slot->bones[BONE_LEFT_HAND].dir.y = t * vy);\n'
                 '    slot->bones[BONE_LEFT_HAND].pos.z = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.z - '
                 '(slot->bones[BONE_LEFT_HAND].dir.z = t * vz);\n',
                 '    cx = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.x - '
                 'slot->bones[BONE_LEFT_UPPER_ARM].pos.x;\n'
                 '    cy = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.y - '
                 'slot->bones[BONE_LEFT_UPPER_ARM].pos.y;\n'
                 '    cz = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.z - '
                 'slot->bones[BONE_LEFT_UPPER_ARM].pos.z;\n'
                 '    t = DIMS.handLength / sqrtf(cx * cx + cy * cy + cz * cz);\n'
                 '    // TODO assignment inside expression, feels wrong\n'
                 '    slot->bones[BONE_LEFT_HAND].pos.x = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.x - '
                 '(slot->bones[BONE_LEFT_HAND].dir.x = t * cx);\n'
                 '    slot->bones[BONE_LEFT_HAND].pos.y = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.y - '
                 '(slot->bones[BONE_LEFT_HAND].dir.y = t * cy);\n'
                 '    slot->bones[BONE_LEFT_HAND].pos.z = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.z - '
                 '(slot->bones[BONE_LEFT_HAND].dir.z = t * cz);\n')],
 'lhand in m': [('    vx = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.x - '
                 'slot->bones[BONE_LEFT_UPPER_ARM].pos.x;\n'
                 '    vy = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.y - '
                 'slot->bones[BONE_LEFT_UPPER_ARM].pos.y;\n'
                 '    vz = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.z - '
                 'slot->bones[BONE_LEFT_UPPER_ARM].pos.z;\n'
                 '    t = DIMS.handLength / sqrtf(vx * vx + vy * vy + vz * vz);\n'
                 '    // TODO assignment inside expression, feels wrong\n'
                 '    slot->bones[BONE_LEFT_HAND].pos.x = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.x - '
                 '(slot->bones[BONE_LEFT_HAND].dir.x = t * vx);\n'
                 '    slot->bones[BONE_LEFT_HAND].pos.y = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.y - '
                 '(slot->bones[BONE_LEFT_HAND].dir.y = t * vy);\n'
                 '    slot->bones[BONE_LEFT_HAND].pos.z = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.z - '
                 '(slot->bones[BONE_LEFT_HAND].dir.z = t * vz);\n',
                 '    mx = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.x - '
                 'slot->bones[BONE_LEFT_UPPER_ARM].pos.x;\n'
                 '    my = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.y - '
                 'slot->bones[BONE_LEFT_UPPER_ARM].pos.y;\n'
                 '    mz = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.z - '
                 'slot->bones[BONE_LEFT_UPPER_ARM].pos.z;\n'
                 '    t = DIMS.handLength / sqrtf(mx * mx + my * my + mz * mz);\n'
                 '    // TODO assignment inside expression, feels wrong\n'
                 '    slot->bones[BONE_LEFT_HAND].pos.x = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.x - '
                 '(slot->bones[BONE_LEFT_HAND].dir.x = t * mx);\n'
                 '    slot->bones[BONE_LEFT_HAND].pos.y = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.y - '
                 '(slot->bones[BONE_LEFT_HAND].dir.y = t * my);\n'
                 '    slot->bones[BONE_LEFT_HAND].pos.z = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.z - '
                 '(slot->bones[BONE_LEFT_HAND].dir.z = t * mz);\n')],
 'lhand in s': [('    vx = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.x - '
                 'slot->bones[BONE_LEFT_UPPER_ARM].pos.x;\n'
                 '    vy = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.y - '
                 'slot->bones[BONE_LEFT_UPPER_ARM].pos.y;\n'
                 '    vz = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.z - '
                 'slot->bones[BONE_LEFT_UPPER_ARM].pos.z;\n'
                 '    t = DIMS.handLength / sqrtf(vx * vx + vy * vy + vz * vz);\n'
                 '    // TODO assignment inside expression, feels wrong\n'
                 '    slot->bones[BONE_LEFT_HAND].pos.x = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.x - '
                 '(slot->bones[BONE_LEFT_HAND].dir.x = t * vx);\n'
                 '    slot->bones[BONE_LEFT_HAND].pos.y = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.y - '
                 '(slot->bones[BONE_LEFT_HAND].dir.y = t * vy);\n'
                 '    slot->bones[BONE_LEFT_HAND].pos.z = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.z - '
                 '(slot->bones[BONE_LEFT_HAND].dir.z = t * vz);\n',
                 '    sx = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.x - '
                 'slot->bones[BONE_LEFT_UPPER_ARM].pos.x;\n'
                 '    sy = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.y - '
                 'slot->bones[BONE_LEFT_UPPER_ARM].pos.y;\n'
                 '    sz = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.z - '
                 'slot->bones[BONE_LEFT_UPPER_ARM].pos.z;\n'
                 '    t = DIMS.handLength / sqrtf(sx * sx + sy * sy + sz * sz);\n'
                 '    // TODO assignment inside expression, feels wrong\n'
                 '    slot->bones[BONE_LEFT_HAND].pos.x = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.x - '
                 '(slot->bones[BONE_LEFT_HAND].dir.x = t * sx);\n'
                 '    slot->bones[BONE_LEFT_HAND].pos.y = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.y - '
                 '(slot->bones[BONE_LEFT_HAND].dir.y = t * sy);\n'
                 '    slot->bones[BONE_LEFT_HAND].pos.z = jetSki->riderJoints[JOINT_LEFT_FINGERS].targetPos.z - '
                 '(slot->bones[BONE_LEFT_HAND].dir.z = t * sz);\n')],
 'rhand in c': [('    vx = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.x - '
                 'slot->bones[BONE_RIGHT_UPPER_ARM].pos.x;\n'
                 '    vy = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.y - '
                 'slot->bones[BONE_RIGHT_UPPER_ARM].pos.y;\n'
                 '    vz = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.z - '
                 'slot->bones[BONE_RIGHT_UPPER_ARM].pos.z;\n'
                 '    t = DIMS.handLength / sqrtf(vx * vx + vy * vy + vz * vz);\n'
                 '    // TODO assignment inside expression, feels wrong\n'
                 '    slot->bones[BONE_RIGHT_HAND].pos.x = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.x - '
                 '(slot->bones[BONE_RIGHT_HAND].dir.x = t * vx);\n'
                 '    slot->bones[BONE_RIGHT_HAND].pos.y = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.y - '
                 '(slot->bones[BONE_RIGHT_HAND].dir.y = t * vy);\n'
                 '    slot->bones[BONE_RIGHT_HAND].pos.z = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.z - '
                 '(slot->bones[BONE_RIGHT_HAND].dir.z = t * vz);\n',
                 '    cx = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.x - '
                 'slot->bones[BONE_RIGHT_UPPER_ARM].pos.x;\n'
                 '    cy = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.y - '
                 'slot->bones[BONE_RIGHT_UPPER_ARM].pos.y;\n'
                 '    cz = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.z - '
                 'slot->bones[BONE_RIGHT_UPPER_ARM].pos.z;\n'
                 '    t = DIMS.handLength / sqrtf(cx * cx + cy * cy + cz * cz);\n'
                 '    // TODO assignment inside expression, feels wrong\n'
                 '    slot->bones[BONE_RIGHT_HAND].pos.x = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.x - '
                 '(slot->bones[BONE_RIGHT_HAND].dir.x = t * cx);\n'
                 '    slot->bones[BONE_RIGHT_HAND].pos.y = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.y - '
                 '(slot->bones[BONE_RIGHT_HAND].dir.y = t * cy);\n'
                 '    slot->bones[BONE_RIGHT_HAND].pos.z = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.z - '
                 '(slot->bones[BONE_RIGHT_HAND].dir.z = t * cz);\n')],
 'rhand in m': [('    vx = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.x - '
                 'slot->bones[BONE_RIGHT_UPPER_ARM].pos.x;\n'
                 '    vy = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.y - '
                 'slot->bones[BONE_RIGHT_UPPER_ARM].pos.y;\n'
                 '    vz = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.z - '
                 'slot->bones[BONE_RIGHT_UPPER_ARM].pos.z;\n'
                 '    t = DIMS.handLength / sqrtf(vx * vx + vy * vy + vz * vz);\n'
                 '    // TODO assignment inside expression, feels wrong\n'
                 '    slot->bones[BONE_RIGHT_HAND].pos.x = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.x - '
                 '(slot->bones[BONE_RIGHT_HAND].dir.x = t * vx);\n'
                 '    slot->bones[BONE_RIGHT_HAND].pos.y = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.y - '
                 '(slot->bones[BONE_RIGHT_HAND].dir.y = t * vy);\n'
                 '    slot->bones[BONE_RIGHT_HAND].pos.z = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.z - '
                 '(slot->bones[BONE_RIGHT_HAND].dir.z = t * vz);\n',
                 '    mx = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.x - '
                 'slot->bones[BONE_RIGHT_UPPER_ARM].pos.x;\n'
                 '    my = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.y - '
                 'slot->bones[BONE_RIGHT_UPPER_ARM].pos.y;\n'
                 '    mz = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.z - '
                 'slot->bones[BONE_RIGHT_UPPER_ARM].pos.z;\n'
                 '    t = DIMS.handLength / sqrtf(mx * mx + my * my + mz * mz);\n'
                 '    // TODO assignment inside expression, feels wrong\n'
                 '    slot->bones[BONE_RIGHT_HAND].pos.x = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.x - '
                 '(slot->bones[BONE_RIGHT_HAND].dir.x = t * mx);\n'
                 '    slot->bones[BONE_RIGHT_HAND].pos.y = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.y - '
                 '(slot->bones[BONE_RIGHT_HAND].dir.y = t * my);\n'
                 '    slot->bones[BONE_RIGHT_HAND].pos.z = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.z - '
                 '(slot->bones[BONE_RIGHT_HAND].dir.z = t * mz);\n')],
 'rhand in s': [('    vx = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.x - '
                 'slot->bones[BONE_RIGHT_UPPER_ARM].pos.x;\n'
                 '    vy = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.y - '
                 'slot->bones[BONE_RIGHT_UPPER_ARM].pos.y;\n'
                 '    vz = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.z - '
                 'slot->bones[BONE_RIGHT_UPPER_ARM].pos.z;\n'
                 '    t = DIMS.handLength / sqrtf(vx * vx + vy * vy + vz * vz);\n'
                 '    // TODO assignment inside expression, feels wrong\n'
                 '    slot->bones[BONE_RIGHT_HAND].pos.x = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.x - '
                 '(slot->bones[BONE_RIGHT_HAND].dir.x = t * vx);\n'
                 '    slot->bones[BONE_RIGHT_HAND].pos.y = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.y - '
                 '(slot->bones[BONE_RIGHT_HAND].dir.y = t * vy);\n'
                 '    slot->bones[BONE_RIGHT_HAND].pos.z = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.z - '
                 '(slot->bones[BONE_RIGHT_HAND].dir.z = t * vz);\n',
                 '    sx = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.x - '
                 'slot->bones[BONE_RIGHT_UPPER_ARM].pos.x;\n'
                 '    sy = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.y - '
                 'slot->bones[BONE_RIGHT_UPPER_ARM].pos.y;\n'
                 '    sz = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.z - '
                 'slot->bones[BONE_RIGHT_UPPER_ARM].pos.z;\n'
                 '    t = DIMS.handLength / sqrtf(sx * sx + sy * sy + sz * sz);\n'
                 '    // TODO assignment inside expression, feels wrong\n'
                 '    slot->bones[BONE_RIGHT_HAND].pos.x = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.x - '
                 '(slot->bones[BONE_RIGHT_HAND].dir.x = t * sx);\n'
                 '    slot->bones[BONE_RIGHT_HAND].pos.y = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.y - '
                 '(slot->bones[BONE_RIGHT_HAND].dir.y = t * sy);\n'
                 '    slot->bones[BONE_RIGHT_HAND].pos.z = jetSki->riderJoints[JOINT_RIGHT_FINGERS].targetPos.z - '
                 '(slot->bones[BONE_RIGHT_HAND].dir.z = t * sz);\n')],
 'spread in c': [('    vx = slot->bones[BONE_LEFT_THIGH].pos.x - slot->bones[BONE_RIGHT_THIGH].pos.x;\n'
                  '    vy = slot->bones[BONE_LEFT_THIGH].pos.y - slot->bones[BONE_RIGHT_THIGH].pos.y;\n'
                  '    vz = slot->bones[BONE_LEFT_THIGH].pos.z - slot->bones[BONE_RIGHT_THIGH].pos.z;\n'
                  '    t = 0.5f / sqrtf(vx * vx + vy * vy + vz * vz);\n'
                  '    vx *= t;\n'
                  '    vy *= t;\n'
                  '    vz *= t;\n'
                  '    jetSki->riderJoints[JOINT_LEFT_ANKLE].targetPos.x += vx;\n'
                  '    jetSki->riderJoints[JOINT_LEFT_ANKLE].targetPos.y += vy;\n'
                  '    jetSki->riderJoints[JOINT_LEFT_ANKLE].targetPos.z += vz;\n'
                  '    jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.x -= vx;\n'
                  '    jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.y -= vy;\n'
                  '    jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.z -= vz;\n',
                  '    cx = slot->bones[BONE_LEFT_THIGH].pos.x - slot->bones[BONE_RIGHT_THIGH].pos.x;\n'
                  '    cy = slot->bones[BONE_LEFT_THIGH].pos.y - slot->bones[BONE_RIGHT_THIGH].pos.y;\n'
                  '    cz = slot->bones[BONE_LEFT_THIGH].pos.z - slot->bones[BONE_RIGHT_THIGH].pos.z;\n'
                  '    t = 0.5f / sqrtf(cx * cx + cy * cy + cz * cz);\n'
                  '    cx *= t;\n'
                  '    cy *= t;\n'
                  '    cz *= t;\n'
                  '    jetSki->riderJoints[JOINT_LEFT_ANKLE].targetPos.x += cx;\n'
                  '    jetSki->riderJoints[JOINT_LEFT_ANKLE].targetPos.y += cy;\n'
                  '    jetSki->riderJoints[JOINT_LEFT_ANKLE].targetPos.z += cz;\n'
                  '    jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.x -= cx;\n'
                  '    jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.y -= cy;\n'
                  '    jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.z -= cz;\n')],
 'spread in d': [('    vx = slot->bones[BONE_LEFT_THIGH].pos.x - slot->bones[BONE_RIGHT_THIGH].pos.x;\n'
                  '    vy = slot->bones[BONE_LEFT_THIGH].pos.y - slot->bones[BONE_RIGHT_THIGH].pos.y;\n'
                  '    vz = slot->bones[BONE_LEFT_THIGH].pos.z - slot->bones[BONE_RIGHT_THIGH].pos.z;\n'
                  '    t = 0.5f / sqrtf(vx * vx + vy * vy + vz * vz);\n'
                  '    vx *= t;\n'
                  '    vy *= t;\n'
                  '    vz *= t;\n'
                  '    jetSki->riderJoints[JOINT_LEFT_ANKLE].targetPos.x += vx;\n'
                  '    jetSki->riderJoints[JOINT_LEFT_ANKLE].targetPos.y += vy;\n'
                  '    jetSki->riderJoints[JOINT_LEFT_ANKLE].targetPos.z += vz;\n'
                  '    jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.x -= vx;\n'
                  '    jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.y -= vy;\n'
                  '    jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.z -= vz;\n',
                  '    dx = slot->bones[BONE_LEFT_THIGH].pos.x - slot->bones[BONE_RIGHT_THIGH].pos.x;\n'
                  '    dy = slot->bones[BONE_LEFT_THIGH].pos.y - slot->bones[BONE_RIGHT_THIGH].pos.y;\n'
                  '    dz = slot->bones[BONE_LEFT_THIGH].pos.z - slot->bones[BONE_RIGHT_THIGH].pos.z;\n'
                  '    t = 0.5f / sqrtf(dx * dx + dy * dy + dz * dz);\n'
                  '    dx *= t;\n'
                  '    dy *= t;\n'
                  '    dz *= t;\n'
                  '    jetSki->riderJoints[JOINT_LEFT_ANKLE].targetPos.x += dx;\n'
                  '    jetSki->riderJoints[JOINT_LEFT_ANKLE].targetPos.y += dy;\n'
                  '    jetSki->riderJoints[JOINT_LEFT_ANKLE].targetPos.z += dz;\n'
                  '    jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.x -= dx;\n'
                  '    jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.y -= dy;\n'
                  '    jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.z -= dz;\n')],
 'spread in m': [('    vx = slot->bones[BONE_LEFT_THIGH].pos.x - slot->bones[BONE_RIGHT_THIGH].pos.x;\n'
                  '    vy = slot->bones[BONE_LEFT_THIGH].pos.y - slot->bones[BONE_RIGHT_THIGH].pos.y;\n'
                  '    vz = slot->bones[BONE_LEFT_THIGH].pos.z - slot->bones[BONE_RIGHT_THIGH].pos.z;\n'
                  '    t = 0.5f / sqrtf(vx * vx + vy * vy + vz * vz);\n'
                  '    vx *= t;\n'
                  '    vy *= t;\n'
                  '    vz *= t;\n'
                  '    jetSki->riderJoints[JOINT_LEFT_ANKLE].targetPos.x += vx;\n'
                  '    jetSki->riderJoints[JOINT_LEFT_ANKLE].targetPos.y += vy;\n'
                  '    jetSki->riderJoints[JOINT_LEFT_ANKLE].targetPos.z += vz;\n'
                  '    jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.x -= vx;\n'
                  '    jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.y -= vy;\n'
                  '    jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.z -= vz;\n',
                  '    mx = slot->bones[BONE_LEFT_THIGH].pos.x - slot->bones[BONE_RIGHT_THIGH].pos.x;\n'
                  '    my = slot->bones[BONE_LEFT_THIGH].pos.y - slot->bones[BONE_RIGHT_THIGH].pos.y;\n'
                  '    mz = slot->bones[BONE_LEFT_THIGH].pos.z - slot->bones[BONE_RIGHT_THIGH].pos.z;\n'
                  '    t = 0.5f / sqrtf(mx * mx + my * my + mz * mz);\n'
                  '    mx *= t;\n'
                  '    my *= t;\n'
                  '    mz *= t;\n'
                  '    jetSki->riderJoints[JOINT_LEFT_ANKLE].targetPos.x += mx;\n'
                  '    jetSki->riderJoints[JOINT_LEFT_ANKLE].targetPos.y += my;\n'
                  '    jetSki->riderJoints[JOINT_LEFT_ANKLE].targetPos.z += mz;\n'
                  '    jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.x -= mx;\n'
                  '    jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.y -= my;\n'
                  '    jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.z -= mz;\n')],
 'lleg in c': [('    vx = jetSki->riderJoints[JOINT_LEFT_ANKLE].targetPos.x - slot->bones[BONE_LEFT_THIGH].pos.x;\n'
                '    vy = jetSki->riderJoints[JOINT_LEFT_ANKLE].targetPos.y - slot->bones[BONE_LEFT_THIGH].pos.y;\n'
                '    vz = jetSki->riderJoints[JOINT_LEFT_ANKLE].targetPos.z - slot->bones[BONE_LEFT_THIGH].pos.z;\n'
                '    if ((t = vx * vx + vy * vy + vz * vz) > (DIMS.thighLength + DIMS.shinLength - 2.0f) * '
                '(DIMS.thighLength + DIMS.shinLength - 2.0f)) {\n'
                '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(t);\n'
                '        vx *= t;\n'
                '        vy *= t;\n'
                '        vz *= t;\n'
                '    }\n'
                '    slot->bones[BONE_LEFT_FOOT].pos.x = slot->bones[BONE_LEFT_THIGH].pos.x + vx;\n'
                '    slot->bones[BONE_LEFT_FOOT].pos.y = slot->bones[BONE_LEFT_THIGH].pos.y + vy;\n'
                '    slot->bones[BONE_LEFT_FOOT].pos.z = slot->bones[BONE_LEFT_THIGH].pos.z + vz;\n',
                '    cx = jetSki->riderJoints[JOINT_LEFT_ANKLE].targetPos.x - slot->bones[BONE_LEFT_THIGH].pos.x;\n'
                '    cy = jetSki->riderJoints[JOINT_LEFT_ANKLE].targetPos.y - slot->bones[BONE_LEFT_THIGH].pos.y;\n'
                '    cz = jetSki->riderJoints[JOINT_LEFT_ANKLE].targetPos.z - slot->bones[BONE_LEFT_THIGH].pos.z;\n'
                '    if ((t = cx * cx + cy * cy + cz * cz) > (DIMS.thighLength + DIMS.shinLength - 2.0f) * '
                '(DIMS.thighLength + DIMS.shinLength - 2.0f)) {\n'
                '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(t);\n'
                '        cx *= t;\n'
                '        cy *= t;\n'
                '        cz *= t;\n'
                '    }\n'
                '    slot->bones[BONE_LEFT_FOOT].pos.x = slot->bones[BONE_LEFT_THIGH].pos.x + cx;\n'
                '    slot->bones[BONE_LEFT_FOOT].pos.y = slot->bones[BONE_LEFT_THIGH].pos.y + cy;\n'
                '    slot->bones[BONE_LEFT_FOOT].pos.z = slot->bones[BONE_LEFT_THIGH].pos.z + cz;\n')],
 'lleg in d': [('    vx = jetSki->riderJoints[JOINT_LEFT_ANKLE].targetPos.x - slot->bones[BONE_LEFT_THIGH].pos.x;\n'
                '    vy = jetSki->riderJoints[JOINT_LEFT_ANKLE].targetPos.y - slot->bones[BONE_LEFT_THIGH].pos.y;\n'
                '    vz = jetSki->riderJoints[JOINT_LEFT_ANKLE].targetPos.z - slot->bones[BONE_LEFT_THIGH].pos.z;\n'
                '    if ((t = vx * vx + vy * vy + vz * vz) > (DIMS.thighLength + DIMS.shinLength - 2.0f) * '
                '(DIMS.thighLength + DIMS.shinLength - 2.0f)) {\n'
                '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(t);\n'
                '        vx *= t;\n'
                '        vy *= t;\n'
                '        vz *= t;\n'
                '    }\n'
                '    slot->bones[BONE_LEFT_FOOT].pos.x = slot->bones[BONE_LEFT_THIGH].pos.x + vx;\n'
                '    slot->bones[BONE_LEFT_FOOT].pos.y = slot->bones[BONE_LEFT_THIGH].pos.y + vy;\n'
                '    slot->bones[BONE_LEFT_FOOT].pos.z = slot->bones[BONE_LEFT_THIGH].pos.z + vz;\n',
                '    dx = jetSki->riderJoints[JOINT_LEFT_ANKLE].targetPos.x - slot->bones[BONE_LEFT_THIGH].pos.x;\n'
                '    dy = jetSki->riderJoints[JOINT_LEFT_ANKLE].targetPos.y - slot->bones[BONE_LEFT_THIGH].pos.y;\n'
                '    dz = jetSki->riderJoints[JOINT_LEFT_ANKLE].targetPos.z - slot->bones[BONE_LEFT_THIGH].pos.z;\n'
                '    if ((t = dx * dx + dy * dy + dz * dz) > (DIMS.thighLength + DIMS.shinLength - 2.0f) * '
                '(DIMS.thighLength + DIMS.shinLength - 2.0f)) {\n'
                '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(t);\n'
                '        dx *= t;\n'
                '        dy *= t;\n'
                '        dz *= t;\n'
                '    }\n'
                '    slot->bones[BONE_LEFT_FOOT].pos.x = slot->bones[BONE_LEFT_THIGH].pos.x + dx;\n'
                '    slot->bones[BONE_LEFT_FOOT].pos.y = slot->bones[BONE_LEFT_THIGH].pos.y + dy;\n'
                '    slot->bones[BONE_LEFT_FOOT].pos.z = slot->bones[BONE_LEFT_THIGH].pos.z + dz;\n')],
 'lleg in m': [('    vx = jetSki->riderJoints[JOINT_LEFT_ANKLE].targetPos.x - slot->bones[BONE_LEFT_THIGH].pos.x;\n'
                '    vy = jetSki->riderJoints[JOINT_LEFT_ANKLE].targetPos.y - slot->bones[BONE_LEFT_THIGH].pos.y;\n'
                '    vz = jetSki->riderJoints[JOINT_LEFT_ANKLE].targetPos.z - slot->bones[BONE_LEFT_THIGH].pos.z;\n'
                '    if ((t = vx * vx + vy * vy + vz * vz) > (DIMS.thighLength + DIMS.shinLength - 2.0f) * '
                '(DIMS.thighLength + DIMS.shinLength - 2.0f)) {\n'
                '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(t);\n'
                '        vx *= t;\n'
                '        vy *= t;\n'
                '        vz *= t;\n'
                '    }\n'
                '    slot->bones[BONE_LEFT_FOOT].pos.x = slot->bones[BONE_LEFT_THIGH].pos.x + vx;\n'
                '    slot->bones[BONE_LEFT_FOOT].pos.y = slot->bones[BONE_LEFT_THIGH].pos.y + vy;\n'
                '    slot->bones[BONE_LEFT_FOOT].pos.z = slot->bones[BONE_LEFT_THIGH].pos.z + vz;\n',
                '    mx = jetSki->riderJoints[JOINT_LEFT_ANKLE].targetPos.x - slot->bones[BONE_LEFT_THIGH].pos.x;\n'
                '    my = jetSki->riderJoints[JOINT_LEFT_ANKLE].targetPos.y - slot->bones[BONE_LEFT_THIGH].pos.y;\n'
                '    mz = jetSki->riderJoints[JOINT_LEFT_ANKLE].targetPos.z - slot->bones[BONE_LEFT_THIGH].pos.z;\n'
                '    if ((t = mx * mx + my * my + mz * mz) > (DIMS.thighLength + DIMS.shinLength - 2.0f) * '
                '(DIMS.thighLength + DIMS.shinLength - 2.0f)) {\n'
                '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(t);\n'
                '        mx *= t;\n'
                '        my *= t;\n'
                '        mz *= t;\n'
                '    }\n'
                '    slot->bones[BONE_LEFT_FOOT].pos.x = slot->bones[BONE_LEFT_THIGH].pos.x + mx;\n'
                '    slot->bones[BONE_LEFT_FOOT].pos.y = slot->bones[BONE_LEFT_THIGH].pos.y + my;\n'
                '    slot->bones[BONE_LEFT_FOOT].pos.z = slot->bones[BONE_LEFT_THIGH].pos.z + mz;\n')],
 'rleg in c': [('    vx = jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.x - slot->bones[BONE_RIGHT_THIGH].pos.x;\n'
                '    vy = jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.y - slot->bones[BONE_RIGHT_THIGH].pos.y;\n'
                '    vz = jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.z - slot->bones[BONE_RIGHT_THIGH].pos.z;\n'
                '    if ((t = vx * vx + vy * vy + vz * vz) > (DIMS.thighLength + DIMS.shinLength - 2.0f) * '
                '(DIMS.thighLength + DIMS.shinLength - 2.0f)) {\n'
                '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(t);\n'
                '        vx *= t;\n'
                '        vy *= t;\n'
                '        vz *= t;\n'
                '    }\n'
                '    slot->bones[BONE_RIGHT_FOOT].pos.x = slot->bones[BONE_RIGHT_THIGH].pos.x + vx;\n'
                '    slot->bones[BONE_RIGHT_FOOT].pos.y = slot->bones[BONE_RIGHT_THIGH].pos.y + vy;\n'
                '    slot->bones[BONE_RIGHT_FOOT].pos.z = slot->bones[BONE_RIGHT_THIGH].pos.z + vz;\n',
                '    cx = jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.x - slot->bones[BONE_RIGHT_THIGH].pos.x;\n'
                '    cy = jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.y - slot->bones[BONE_RIGHT_THIGH].pos.y;\n'
                '    cz = jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.z - slot->bones[BONE_RIGHT_THIGH].pos.z;\n'
                '    if ((t = cx * cx + cy * cy + cz * cz) > (DIMS.thighLength + DIMS.shinLength - 2.0f) * '
                '(DIMS.thighLength + DIMS.shinLength - 2.0f)) {\n'
                '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(t);\n'
                '        cx *= t;\n'
                '        cy *= t;\n'
                '        cz *= t;\n'
                '    }\n'
                '    slot->bones[BONE_RIGHT_FOOT].pos.x = slot->bones[BONE_RIGHT_THIGH].pos.x + cx;\n'
                '    slot->bones[BONE_RIGHT_FOOT].pos.y = slot->bones[BONE_RIGHT_THIGH].pos.y + cy;\n'
                '    slot->bones[BONE_RIGHT_FOOT].pos.z = slot->bones[BONE_RIGHT_THIGH].pos.z + cz;\n')],
 'rleg in d': [('    vx = jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.x - slot->bones[BONE_RIGHT_THIGH].pos.x;\n'
                '    vy = jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.y - slot->bones[BONE_RIGHT_THIGH].pos.y;\n'
                '    vz = jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.z - slot->bones[BONE_RIGHT_THIGH].pos.z;\n'
                '    if ((t = vx * vx + vy * vy + vz * vz) > (DIMS.thighLength + DIMS.shinLength - 2.0f) * '
                '(DIMS.thighLength + DIMS.shinLength - 2.0f)) {\n'
                '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(t);\n'
                '        vx *= t;\n'
                '        vy *= t;\n'
                '        vz *= t;\n'
                '    }\n'
                '    slot->bones[BONE_RIGHT_FOOT].pos.x = slot->bones[BONE_RIGHT_THIGH].pos.x + vx;\n'
                '    slot->bones[BONE_RIGHT_FOOT].pos.y = slot->bones[BONE_RIGHT_THIGH].pos.y + vy;\n'
                '    slot->bones[BONE_RIGHT_FOOT].pos.z = slot->bones[BONE_RIGHT_THIGH].pos.z + vz;\n',
                '    dx = jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.x - slot->bones[BONE_RIGHT_THIGH].pos.x;\n'
                '    dy = jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.y - slot->bones[BONE_RIGHT_THIGH].pos.y;\n'
                '    dz = jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.z - slot->bones[BONE_RIGHT_THIGH].pos.z;\n'
                '    if ((t = dx * dx + dy * dy + dz * dz) > (DIMS.thighLength + DIMS.shinLength - 2.0f) * '
                '(DIMS.thighLength + DIMS.shinLength - 2.0f)) {\n'
                '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(t);\n'
                '        dx *= t;\n'
                '        dy *= t;\n'
                '        dz *= t;\n'
                '    }\n'
                '    slot->bones[BONE_RIGHT_FOOT].pos.x = slot->bones[BONE_RIGHT_THIGH].pos.x + dx;\n'
                '    slot->bones[BONE_RIGHT_FOOT].pos.y = slot->bones[BONE_RIGHT_THIGH].pos.y + dy;\n'
                '    slot->bones[BONE_RIGHT_FOOT].pos.z = slot->bones[BONE_RIGHT_THIGH].pos.z + dz;\n')],
 'rleg in m': [('    vx = jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.x - slot->bones[BONE_RIGHT_THIGH].pos.x;\n'
                '    vy = jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.y - slot->bones[BONE_RIGHT_THIGH].pos.y;\n'
                '    vz = jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.z - slot->bones[BONE_RIGHT_THIGH].pos.z;\n'
                '    if ((t = vx * vx + vy * vy + vz * vz) > (DIMS.thighLength + DIMS.shinLength - 2.0f) * '
                '(DIMS.thighLength + DIMS.shinLength - 2.0f)) {\n'
                '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(t);\n'
                '        vx *= t;\n'
                '        vy *= t;\n'
                '        vz *= t;\n'
                '    }\n'
                '    slot->bones[BONE_RIGHT_FOOT].pos.x = slot->bones[BONE_RIGHT_THIGH].pos.x + vx;\n'
                '    slot->bones[BONE_RIGHT_FOOT].pos.y = slot->bones[BONE_RIGHT_THIGH].pos.y + vy;\n'
                '    slot->bones[BONE_RIGHT_FOOT].pos.z = slot->bones[BONE_RIGHT_THIGH].pos.z + vz;\n',
                '    mx = jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.x - slot->bones[BONE_RIGHT_THIGH].pos.x;\n'
                '    my = jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.y - slot->bones[BONE_RIGHT_THIGH].pos.y;\n'
                '    mz = jetSki->riderJoints[JOINT_RIGHT_ANKLE].targetPos.z - slot->bones[BONE_RIGHT_THIGH].pos.z;\n'
                '    if ((t = mx * mx + my * my + mz * mz) > (DIMS.thighLength + DIMS.shinLength - 2.0f) * '
                '(DIMS.thighLength + DIMS.shinLength - 2.0f)) {\n'
                '        t = (DIMS.thighLength + DIMS.shinLength - 2.0f) / sqrtf(t);\n'
                '        mx *= t;\n'
                '        my *= t;\n'
                '        mz *= t;\n'
                '    }\n'
                '    slot->bones[BONE_RIGHT_FOOT].pos.x = slot->bones[BONE_RIGHT_THIGH].pos.x + mx;\n'
                '    slot->bones[BONE_RIGHT_FOOT].pos.y = slot->bones[BONE_RIGHT_THIGH].pos.y + my;\n'
                '    slot->bones[BONE_RIGHT_FOOT].pos.z = slot->bones[BONE_RIGHT_THIGH].pos.z + mz;\n')],
 'pelvis in new h after dx': [('    vx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                               '    vy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                               '    vz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                               '    t = DIMS.pelvisToHipLine / sqrtf(vx * vx + vy * vy + vz * vz);\n'
                               '    slot->bones[BONE_PELVIS].dir.x = t * vx;\n'
                               '    slot->bones[BONE_PELVIS].dir.y = t * vy;\n'
                               '    slot->bones[BONE_PELVIS].dir.z = t * vz;\n',
                               '    hx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                               '    hy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                               '    hz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                               '    t = DIMS.pelvisToHipLine / sqrtf(hx * hx + hy * hy + hz * hz);\n'
                               '    slot->bones[BONE_PELVIS].dir.x = t * hx;\n'
                               '    slot->bones[BONE_PELVIS].dir.y = t * hy;\n'
                               '    slot->bones[BONE_PELVIS].dir.z = t * hz;\n'),
                              ('    f32 dx;\n', '    f32 dx;\n    f32 hx;\n    f32 hy;\n    f32 hz;\n')],
 'pelvis in new h after dy': [('    vx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                               '    vy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                               '    vz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                               '    t = DIMS.pelvisToHipLine / sqrtf(vx * vx + vy * vy + vz * vz);\n'
                               '    slot->bones[BONE_PELVIS].dir.x = t * vx;\n'
                               '    slot->bones[BONE_PELVIS].dir.y = t * vy;\n'
                               '    slot->bones[BONE_PELVIS].dir.z = t * vz;\n',
                               '    hx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                               '    hy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                               '    hz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                               '    t = DIMS.pelvisToHipLine / sqrtf(hx * hx + hy * hy + hz * hz);\n'
                               '    slot->bones[BONE_PELVIS].dir.x = t * hx;\n'
                               '    slot->bones[BONE_PELVIS].dir.y = t * hy;\n'
                               '    slot->bones[BONE_PELVIS].dir.z = t * hz;\n'),
                              ('    f32 dy;\n', '    f32 dy;\n    f32 hx;\n    f32 hy;\n    f32 hz;\n')],
 'pelvis in new h after dz': [('    vx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                               '    vy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                               '    vz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                               '    t = DIMS.pelvisToHipLine / sqrtf(vx * vx + vy * vy + vz * vz);\n'
                               '    slot->bones[BONE_PELVIS].dir.x = t * vx;\n'
                               '    slot->bones[BONE_PELVIS].dir.y = t * vy;\n'
                               '    slot->bones[BONE_PELVIS].dir.z = t * vz;\n',
                               '    hx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                               '    hy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                               '    hz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                               '    t = DIMS.pelvisToHipLine / sqrtf(hx * hx + hy * hy + hz * hz);\n'
                               '    slot->bones[BONE_PELVIS].dir.x = t * hx;\n'
                               '    slot->bones[BONE_PELVIS].dir.y = t * hy;\n'
                               '    slot->bones[BONE_PELVIS].dir.z = t * hz;\n'),
                              ('    f32 dz;\n', '    f32 dz;\n    f32 hx;\n    f32 hy;\n    f32 hz;\n')],
 'pelvis in new h after mx': [('    vx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                               '    vy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                               '    vz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                               '    t = DIMS.pelvisToHipLine / sqrtf(vx * vx + vy * vy + vz * vz);\n'
                               '    slot->bones[BONE_PELVIS].dir.x = t * vx;\n'
                               '    slot->bones[BONE_PELVIS].dir.y = t * vy;\n'
                               '    slot->bones[BONE_PELVIS].dir.z = t * vz;\n',
                               '    hx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                               '    hy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                               '    hz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                               '    t = DIMS.pelvisToHipLine / sqrtf(hx * hx + hy * hy + hz * hz);\n'
                               '    slot->bones[BONE_PELVIS].dir.x = t * hx;\n'
                               '    slot->bones[BONE_PELVIS].dir.y = t * hy;\n'
                               '    slot->bones[BONE_PELVIS].dir.z = t * hz;\n'),
                              ('    f32 mx;\n', '    f32 mx;\n    f32 hx;\n    f32 hy;\n    f32 hz;\n')],
 'pelvis in new h after my': [('    vx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                               '    vy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                               '    vz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                               '    t = DIMS.pelvisToHipLine / sqrtf(vx * vx + vy * vy + vz * vz);\n'
                               '    slot->bones[BONE_PELVIS].dir.x = t * vx;\n'
                               '    slot->bones[BONE_PELVIS].dir.y = t * vy;\n'
                               '    slot->bones[BONE_PELVIS].dir.z = t * vz;\n',
                               '    hx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                               '    hy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                               '    hz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                               '    t = DIMS.pelvisToHipLine / sqrtf(hx * hx + hy * hy + hz * hz);\n'
                               '    slot->bones[BONE_PELVIS].dir.x = t * hx;\n'
                               '    slot->bones[BONE_PELVIS].dir.y = t * hy;\n'
                               '    slot->bones[BONE_PELVIS].dir.z = t * hz;\n'),
                              ('    f32 my;\n', '    f32 my;\n    f32 hx;\n    f32 hy;\n    f32 hz;\n')],
 'pelvis in new h after mz': [('    vx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                               '    vy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                               '    vz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                               '    t = DIMS.pelvisToHipLine / sqrtf(vx * vx + vy * vy + vz * vz);\n'
                               '    slot->bones[BONE_PELVIS].dir.x = t * vx;\n'
                               '    slot->bones[BONE_PELVIS].dir.y = t * vy;\n'
                               '    slot->bones[BONE_PELVIS].dir.z = t * vz;\n',
                               '    hx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                               '    hy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                               '    hz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                               '    t = DIMS.pelvisToHipLine / sqrtf(hx * hx + hy * hy + hz * hz);\n'
                               '    slot->bones[BONE_PELVIS].dir.x = t * hx;\n'
                               '    slot->bones[BONE_PELVIS].dir.y = t * hy;\n'
                               '    slot->bones[BONE_PELVIS].dir.z = t * hz;\n'),
                              ('    f32 mz;\n', '    f32 mz;\n    f32 hx;\n    f32 hy;\n    f32 hz;\n')],
 'pelvis in new h after fwd': [('    vx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                                'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                                '    vy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                                'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                                '    vz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                                'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                                '    t = DIMS.pelvisToHipLine / sqrtf(vx * vx + vy * vy + vz * vz);\n'
                                '    slot->bones[BONE_PELVIS].dir.x = t * vx;\n'
                                '    slot->bones[BONE_PELVIS].dir.y = t * vy;\n'
                                '    slot->bones[BONE_PELVIS].dir.z = t * vz;\n',
                                '    hx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                                'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                                '    hy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                                'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                                '    hz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                                'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                                '    t = DIMS.pelvisToHipLine / sqrtf(hx * hx + hy * hy + hz * hz);\n'
                                '    slot->bones[BONE_PELVIS].dir.x = t * hx;\n'
                                '    slot->bones[BONE_PELVIS].dir.y = t * hy;\n'
                                '    slot->bones[BONE_PELVIS].dir.z = t * hz;\n'),
                               ('    f32 fwd;\n', '    f32 fwd;\n    f32 hx;\n    f32 hy;\n    f32 hz;\n')],
 'pelvis in new h after up': [('    vx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                               '    vy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                               '    vz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                               '    t = DIMS.pelvisToHipLine / sqrtf(vx * vx + vy * vy + vz * vz);\n'
                               '    slot->bones[BONE_PELVIS].dir.x = t * vx;\n'
                               '    slot->bones[BONE_PELVIS].dir.y = t * vy;\n'
                               '    slot->bones[BONE_PELVIS].dir.z = t * vz;\n',
                               '    hx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                               '    hy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                               '    hz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                               '    t = DIMS.pelvisToHipLine / sqrtf(hx * hx + hy * hy + hz * hz);\n'
                               '    slot->bones[BONE_PELVIS].dir.x = t * hx;\n'
                               '    slot->bones[BONE_PELVIS].dir.y = t * hy;\n'
                               '    slot->bones[BONE_PELVIS].dir.z = t * hz;\n'),
                              ('    f32 up;\n', '    f32 up;\n    f32 hx;\n    f32 hy;\n    f32 hz;\n')],
 'pelvis in new h after vx': [('    vx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                               '    vy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                               '    vz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                               '    t = DIMS.pelvisToHipLine / sqrtf(vx * vx + vy * vy + vz * vz);\n'
                               '    slot->bones[BONE_PELVIS].dir.x = t * vx;\n'
                               '    slot->bones[BONE_PELVIS].dir.y = t * vy;\n'
                               '    slot->bones[BONE_PELVIS].dir.z = t * vz;\n',
                               '    hx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                               '    hy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                               '    hz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                               '    t = DIMS.pelvisToHipLine / sqrtf(hx * hx + hy * hy + hz * hz);\n'
                               '    slot->bones[BONE_PELVIS].dir.x = t * hx;\n'
                               '    slot->bones[BONE_PELVIS].dir.y = t * hy;\n'
                               '    slot->bones[BONE_PELVIS].dir.z = t * hz;\n'),
                              ('    f32 vx;\n', '    f32 vx;\n    f32 hx;\n    f32 hy;\n    f32 hz;\n')],
 'pelvis in new h after upZ': [('    vx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                                'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                                '    vy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                                'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                                '    vz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                                'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                                '    t = DIMS.pelvisToHipLine / sqrtf(vx * vx + vy * vy + vz * vz);\n'
                                '    slot->bones[BONE_PELVIS].dir.x = t * vx;\n'
                                '    slot->bones[BONE_PELVIS].dir.y = t * vy;\n'
                                '    slot->bones[BONE_PELVIS].dir.z = t * vz;\n',
                                '    hx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                                'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                                '    hy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                                'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                                '    hz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                                'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                                '    t = DIMS.pelvisToHipLine / sqrtf(hx * hx + hy * hy + hz * hz);\n'
                                '    slot->bones[BONE_PELVIS].dir.x = t * hx;\n'
                                '    slot->bones[BONE_PELVIS].dir.y = t * hy;\n'
                                '    slot->bones[BONE_PELVIS].dir.z = t * hz;\n'),
                               ('    f32 upZ;\n', '    f32 upZ;\n    f32 hx;\n    f32 hy;\n    f32 hz;\n')],
 'pelvis in new h after vy': [('    vx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                               '    vy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                               '    vz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                               '    t = DIMS.pelvisToHipLine / sqrtf(vx * vx + vy * vy + vz * vz);\n'
                               '    slot->bones[BONE_PELVIS].dir.x = t * vx;\n'
                               '    slot->bones[BONE_PELVIS].dir.y = t * vy;\n'
                               '    slot->bones[BONE_PELVIS].dir.z = t * vz;\n',
                               '    hx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                               '    hy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                               '    hz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                               '    t = DIMS.pelvisToHipLine / sqrtf(hx * hx + hy * hy + hz * hz);\n'
                               '    slot->bones[BONE_PELVIS].dir.x = t * hx;\n'
                               '    slot->bones[BONE_PELVIS].dir.y = t * hy;\n'
                               '    slot->bones[BONE_PELVIS].dir.z = t * hz;\n'),
                              ('    f32 vy;\n', '    f32 vy;\n    f32 hx;\n    f32 hy;\n    f32 hz;\n')],
 'pelvis in new h after vz': [('    vx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                               '    vy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                               '    vz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                               '    t = DIMS.pelvisToHipLine / sqrtf(vx * vx + vy * vy + vz * vz);\n'
                               '    slot->bones[BONE_PELVIS].dir.x = t * vx;\n'
                               '    slot->bones[BONE_PELVIS].dir.y = t * vy;\n'
                               '    slot->bones[BONE_PELVIS].dir.z = t * vz;\n',
                               '    hx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                               '    hy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                               '    hz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                               '    t = DIMS.pelvisToHipLine / sqrtf(hx * hx + hy * hy + hz * hz);\n'
                               '    slot->bones[BONE_PELVIS].dir.x = t * hx;\n'
                               '    slot->bones[BONE_PELVIS].dir.y = t * hy;\n'
                               '    slot->bones[BONE_PELVIS].dir.z = t * hz;\n'),
                              ('    f32 vz;\n', '    f32 vz;\n    f32 hx;\n    f32 hy;\n    f32 hz;\n')],
 'pelvis in new h after t': [('    vx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                              'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                              '    vy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                              'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                              '    vz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                              'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                              '    t = DIMS.pelvisToHipLine / sqrtf(vx * vx + vy * vy + vz * vz);\n'
                              '    slot->bones[BONE_PELVIS].dir.x = t * vx;\n'
                              '    slot->bones[BONE_PELVIS].dir.y = t * vy;\n'
                              '    slot->bones[BONE_PELVIS].dir.z = t * vz;\n',
                              '    hx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                              'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                              '    hy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                              'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                              '    hz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                              'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                              '    t = DIMS.pelvisToHipLine / sqrtf(hx * hx + hy * hy + hz * hz);\n'
                              '    slot->bones[BONE_PELVIS].dir.x = t * hx;\n'
                              '    slot->bones[BONE_PELVIS].dir.y = t * hy;\n'
                              '    slot->bones[BONE_PELVIS].dir.z = t * hz;\n'),
                             ('    f32 t;\n', '    f32 t;\n    f32 hx;\n    f32 hy;\n    f32 hz;\n')],
 'pelvis in new h after cx': [('    vx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                               '    vy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                               '    vz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                               '    t = DIMS.pelvisToHipLine / sqrtf(vx * vx + vy * vy + vz * vz);\n'
                               '    slot->bones[BONE_PELVIS].dir.x = t * vx;\n'
                               '    slot->bones[BONE_PELVIS].dir.y = t * vy;\n'
                               '    slot->bones[BONE_PELVIS].dir.z = t * vz;\n',
                               '    hx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                               '    hy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                               '    hz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                               '    t = DIMS.pelvisToHipLine / sqrtf(hx * hx + hy * hy + hz * hz);\n'
                               '    slot->bones[BONE_PELVIS].dir.x = t * hx;\n'
                               '    slot->bones[BONE_PELVIS].dir.y = t * hy;\n'
                               '    slot->bones[BONE_PELVIS].dir.z = t * hz;\n'),
                              ('    f32 cx;\n', '    f32 cx;\n    f32 hx;\n    f32 hy;\n    f32 hz;\n')],
 'pelvis in new h after cy': [('    vx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                               '    vy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                               '    vz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                               '    t = DIMS.pelvisToHipLine / sqrtf(vx * vx + vy * vy + vz * vz);\n'
                               '    slot->bones[BONE_PELVIS].dir.x = t * vx;\n'
                               '    slot->bones[BONE_PELVIS].dir.y = t * vy;\n'
                               '    slot->bones[BONE_PELVIS].dir.z = t * vz;\n',
                               '    hx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                               '    hy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                               '    hz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                               '    t = DIMS.pelvisToHipLine / sqrtf(hx * hx + hy * hy + hz * hz);\n'
                               '    slot->bones[BONE_PELVIS].dir.x = t * hx;\n'
                               '    slot->bones[BONE_PELVIS].dir.y = t * hy;\n'
                               '    slot->bones[BONE_PELVIS].dir.z = t * hz;\n'),
                              ('    f32 cy;\n', '    f32 cy;\n    f32 hx;\n    f32 hy;\n    f32 hz;\n')],
 'pelvis in new h after cz': [('    vx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                               '    vy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                               '    vz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                               '    t = DIMS.pelvisToHipLine / sqrtf(vx * vx + vy * vy + vz * vz);\n'
                               '    slot->bones[BONE_PELVIS].dir.x = t * vx;\n'
                               '    slot->bones[BONE_PELVIS].dir.y = t * vy;\n'
                               '    slot->bones[BONE_PELVIS].dir.z = t * vz;\n',
                               '    hx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                               '    hy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                               '    hz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                               '    t = DIMS.pelvisToHipLine / sqrtf(hx * hx + hy * hy + hz * hz);\n'
                               '    slot->bones[BONE_PELVIS].dir.x = t * hx;\n'
                               '    slot->bones[BONE_PELVIS].dir.y = t * hy;\n'
                               '    slot->bones[BONE_PELVIS].dir.z = t * hz;\n'),
                              ('    f32 cz;\n', '    f32 cz;\n    f32 hx;\n    f32 hy;\n    f32 hz;\n')],
 'pelvis in new h after sx': [('    vx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                               '    vy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                               '    vz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                               '    t = DIMS.pelvisToHipLine / sqrtf(vx * vx + vy * vy + vz * vz);\n'
                               '    slot->bones[BONE_PELVIS].dir.x = t * vx;\n'
                               '    slot->bones[BONE_PELVIS].dir.y = t * vy;\n'
                               '    slot->bones[BONE_PELVIS].dir.z = t * vz;\n',
                               '    hx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                               '    hy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                               '    hz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                               '    t = DIMS.pelvisToHipLine / sqrtf(hx * hx + hy * hy + hz * hz);\n'
                               '    slot->bones[BONE_PELVIS].dir.x = t * hx;\n'
                               '    slot->bones[BONE_PELVIS].dir.y = t * hy;\n'
                               '    slot->bones[BONE_PELVIS].dir.z = t * hz;\n'),
                              ('    f32 sx;\n', '    f32 sx;\n    f32 hx;\n    f32 hy;\n    f32 hz;\n')],
 'pelvis in new h after sy': [('    vx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                               '    vy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                               '    vz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                               '    t = DIMS.pelvisToHipLine / sqrtf(vx * vx + vy * vy + vz * vz);\n'
                               '    slot->bones[BONE_PELVIS].dir.x = t * vx;\n'
                               '    slot->bones[BONE_PELVIS].dir.y = t * vy;\n'
                               '    slot->bones[BONE_PELVIS].dir.z = t * vz;\n',
                               '    hx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                               '    hy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                               '    hz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                               '    t = DIMS.pelvisToHipLine / sqrtf(hx * hx + hy * hy + hz * hz);\n'
                               '    slot->bones[BONE_PELVIS].dir.x = t * hx;\n'
                               '    slot->bones[BONE_PELVIS].dir.y = t * hy;\n'
                               '    slot->bones[BONE_PELVIS].dir.z = t * hz;\n'),
                              ('    f32 sy;\n', '    f32 sy;\n    f32 hx;\n    f32 hy;\n    f32 hz;\n')],
 'pelvis in new h after sz': [('    vx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                               '    vy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                               '    vz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                               '    t = DIMS.pelvisToHipLine / sqrtf(vx * vx + vy * vy + vz * vz);\n'
                               '    slot->bones[BONE_PELVIS].dir.x = t * vx;\n'
                               '    slot->bones[BONE_PELVIS].dir.y = t * vy;\n'
                               '    slot->bones[BONE_PELVIS].dir.z = t * vz;\n',
                               '    hx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                               '    hy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                               '    hz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                               'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                               '    t = DIMS.pelvisToHipLine / sqrtf(hx * hx + hy * hy + hz * hz);\n'
                               '    slot->bones[BONE_PELVIS].dir.x = t * hx;\n'
                               '    slot->bones[BONE_PELVIS].dir.y = t * hy;\n'
                               '    slot->bones[BONE_PELVIS].dir.z = t * hz;\n'),
                              ('    f32 sz;\n', '    f32 sz;\n    f32 hx;\n    f32 hy;\n    f32 hz;\n')],
 'pelvis in new h first': [('    vx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                            'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                            '    vy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                            'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                            '    vz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                            'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                            '    t = DIMS.pelvisToHipLine / sqrtf(vx * vx + vy * vy + vz * vz);\n'
                            '    slot->bones[BONE_PELVIS].dir.x = t * vx;\n'
                            '    slot->bones[BONE_PELVIS].dir.y = t * vy;\n'
                            '    slot->bones[BONE_PELVIS].dir.z = t * vz;\n',
                            '    hx = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.x + '
                            'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.x) - slot->bones[BONE_PELVIS].pos.x;\n'
                            '    hy = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.y + '
                            'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.y) - slot->bones[BONE_PELVIS].pos.y;\n'
                            '    hz = 0.5f * (jetSki->riderJoints[JOINT_LEFT_HIP].targetPos.z + '
                            'jetSki->riderJoints[JOINT_RIGHT_HIP].targetPos.z) - slot->bones[BONE_PELVIS].pos.z;\n'
                            '    t = DIMS.pelvisToHipLine / sqrtf(hx * hx + hy * hy + hz * hz);\n'
                            '    slot->bones[BONE_PELVIS].dir.x = t * hx;\n'
                            '    slot->bones[BONE_PELVIS].dir.y = t * hy;\n'
                            '    slot->bones[BONE_PELVIS].dir.z = t * hz;\n'),
                           ('    f32 dx;\n', '    f32 hx;\n    f32 hy;\n    f32 hz;\n    f32 dx;\n')],
 'jet ski bones inline [1]': [('    anim = RiderAnimSets[skeleton][1];\n'
                               '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_JETSKI]->frames, '
                               '&slot->bones[BONE_JETSKI]);\n'
                               '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_STEERING_COLUMN]->frames, '
                               '&slot->bones[BONE_STEERING_COLUMN]);\n'
                               '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_HANDLEBAR]->frames, '
                               '&slot->bones[BONE_HANDLEBAR]);\n'
                               '    anim = RiderAnimSets[skeleton][0];\n',
                               '    JetSkiLocalToWorldForAnimation(jetSki, '
                               'RiderAnimSets[skeleton][1]->tracks[BONE_JETSKI]->frames, &slot->bones[BONE_JETSKI]);\n'
                               '    JetSkiLocalToWorldForAnimation(jetSki, '
                               'RiderAnimSets[skeleton][1]->tracks[BONE_STEERING_COLUMN]->frames, '
                               '&slot->bones[BONE_STEERING_COLUMN]);\n'
                               '    JetSkiLocalToWorldForAnimation(jetSki, '
                               'RiderAnimSets[skeleton][1]->tracks[BONE_HANDLEBAR]->frames, '
                               '&slot->bones[BONE_HANDLEBAR]);\n'
                               '    anim = RiderAnimSets[skeleton][0];\n')],
 'steering up in t': [('    if ((up = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * upZ) < 0.0f) {\n'
                       '        up = 0.0f;\n'
                       '    }\n'
                       '    vx += up * jetSki->upDir.x;\n'
                       '    vy += up * jetSki->upDir.y;\n'
                       '    vz += up * upZ;\n',
                       '    if ((t = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * upZ) < 0.0f) {\n'
                       '        t = 0.0f;\n'
                       '    }\n'
                       '    vx += t * jetSki->upDir.x;\n'
                       '    vy += t * jetSki->upDir.y;\n'
                       '    vz += t * upZ;\n')],
 'steering up in cx': [('    if ((up = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * upZ) < 0.0f) {\n'
                        '        up = 0.0f;\n'
                        '    }\n'
                        '    vx += up * jetSki->upDir.x;\n'
                        '    vy += up * jetSki->upDir.y;\n'
                        '    vz += up * upZ;\n',
                        '    if ((cx = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * upZ) < 0.0f) {\n'
                        '        cx = 0.0f;\n'
                        '    }\n'
                        '    vx += cx * jetSki->upDir.x;\n'
                        '    vy += cx * jetSki->upDir.y;\n'
                        '    vz += cx * upZ;\n')],
 'steering up in sx': [('    if ((up = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * upZ) < 0.0f) {\n'
                        '        up = 0.0f;\n'
                        '    }\n'
                        '    vx += up * jetSki->upDir.x;\n'
                        '    vy += up * jetSki->upDir.y;\n'
                        '    vz += up * upZ;\n',
                        '    if ((sx = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * upZ) < 0.0f) {\n'
                        '        sx = 0.0f;\n'
                        '    }\n'
                        '    vx += sx * jetSki->upDir.x;\n'
                        '    vy += sx * jetSki->upDir.y;\n'
                        '    vz += sx * upZ;\n')],
 'steering up in mx': [('    if ((up = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * upZ) < 0.0f) {\n'
                        '        up = 0.0f;\n'
                        '    }\n'
                        '    vx += up * jetSki->upDir.x;\n'
                        '    vy += up * jetSki->upDir.y;\n'
                        '    vz += up * upZ;\n',
                        '    if ((mx = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * upZ) < 0.0f) {\n'
                        '        mx = 0.0f;\n'
                        '    }\n'
                        '    vx += mx * jetSki->upDir.x;\n'
                        '    vy += mx * jetSki->upDir.y;\n'
                        '    vz += mx * upZ;\n')],
 'upper arm offset assigned inside': [('    sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                                       '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = '
                                       'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x + sx;\n'
                                       '    sy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                                       '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = '
                                       'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y + sy;\n'
                                       '    sz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                                       '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = '
                                       'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z + sz;\n',
                                       '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = '
                                       'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x + (sx = 5.0f * '
                                       'slot->bones[BONE_HANDLEBAR].dir.x);\n'
                                       '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = '
                                       'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y + (sy = 5.0f * '
                                       'slot->bones[BONE_HANDLEBAR].dir.y);\n'
                                       '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = '
                                       'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z + (sz = 5.0f * '
                                       'slot->bones[BONE_HANDLEBAR].dir.z);\n')],
 'steering plain c locals': [('    dx = -4.0f * jetSki->upDir.x + (jetSki->riderJoints[JOINT_HANDLEBAR].pos.x + 0.94f '
                              '* jetSki->riderJoints[JOINT_HANDLEBAR].delta.x) - '
                              '(slot->bones[BONE_STEERING_COLUMN].pos.x = jetSki->position.x + jetSki->upDir.x * '
                              'RiderRestOffsets[jetSki->character][3].z + jetSki->forwardDir.x * '
                              'RiderRestOffsets[jetSki->character][3].x);\n',
                              '    cx = jetSki->position.x + jetSki->upDir.x * '
                              'RiderRestOffsets[jetSki->character][3].z + jetSki->forwardDir.x * '
                              'RiderRestOffsets[jetSki->character][3].x;\n'
                              '    dx = -4.0f * jetSki->upDir.x + (jetSki->riderJoints[JOINT_HANDLEBAR].pos.x + 0.94f '
                              '* jetSki->riderJoints[JOINT_HANDLEBAR].delta.x) - cx;\n'
                              '    slot->bones[BONE_STEERING_COLUMN].pos.x = cx;\n'),
                             ('    dy = -4.0f * jetSki->upDir.y + (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y + 0.94f '
                              '* jetSki->riderJoints[JOINT_HANDLEBAR].delta.y) - '
                              '(slot->bones[BONE_STEERING_COLUMN].pos.y = jetSki->position.y + jetSki->upDir.y * '
                              'RiderRestOffsets[jetSki->character][3].z + jetSki->forwardDir.y * '
                              'RiderRestOffsets[jetSki->character][3].x);\n',
                              '    cy = jetSki->position.y + jetSki->upDir.y * '
                              'RiderRestOffsets[jetSki->character][3].z + jetSki->forwardDir.y * '
                              'RiderRestOffsets[jetSki->character][3].x;\n'
                              '    dy = -4.0f * jetSki->upDir.y + (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y + 0.94f '
                              '* jetSki->riderJoints[JOINT_HANDLEBAR].delta.y) - cy;\n'
                              '    slot->bones[BONE_STEERING_COLUMN].pos.y = cy;\n'),
                             ('    dz = -4.0f * upZ + (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z + 0.94f * '
                              'jetSki->riderJoints[JOINT_HANDLEBAR].delta.z) - '
                              '(slot->bones[BONE_STEERING_COLUMN].pos.z = jetSki->position.z + upZ * '
                              'RiderRestOffsets[jetSki->character][3].z + jetSki->forwardDir.z * '
                              'RiderRestOffsets[jetSki->character][3].x);\n',
                              '    cz = jetSki->position.z + upZ * RiderRestOffsets[jetSki->character][3].z + '
                              'jetSki->forwardDir.z * RiderRestOffsets[jetSki->character][3].x;\n'
                              '    dz = -4.0f * upZ + (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z + 0.94f * '
                              'jetSki->riderJoints[JOINT_HANDLEBAR].delta.z) - cz;\n'
                              '    slot->bones[BONE_STEERING_COLUMN].pos.z = cz;\n')],
 'steering base written twice': [('    dx = -4.0f * jetSki->upDir.x + (jetSki->riderJoints[JOINT_HANDLEBAR].pos.x + '
                                  '0.94f * jetSki->riderJoints[JOINT_HANDLEBAR].delta.x) - '
                                  '(slot->bones[BONE_STEERING_COLUMN].pos.x = jetSki->position.x + jetSki->upDir.x * '
                                  'RiderRestOffsets[jetSki->character][3].z + jetSki->forwardDir.x * '
                                  'RiderRestOffsets[jetSki->character][3].x);\n',
                                  '    dx = -4.0f * jetSki->upDir.x + (jetSki->riderJoints[JOINT_HANDLEBAR].pos.x + '
                                  '0.94f * jetSki->riderJoints[JOINT_HANDLEBAR].delta.x) - (jetSki->position.x + '
                                  'jetSki->upDir.x * RiderRestOffsets[jetSki->character][3].z + jetSki->forwardDir.x * '
                                  'RiderRestOffsets[jetSki->character][3].x);\n'
                                  '    slot->bones[BONE_STEERING_COLUMN].pos.x = jetSki->position.x + jetSki->upDir.x '
                                  '* RiderRestOffsets[jetSki->character][3].z + jetSki->forwardDir.x * '
                                  'RiderRestOffsets[jetSki->character][3].x;\n'),
                                 ('    dy = -4.0f * jetSki->upDir.y + (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y + '
                                  '0.94f * jetSki->riderJoints[JOINT_HANDLEBAR].delta.y) - '
                                  '(slot->bones[BONE_STEERING_COLUMN].pos.y = jetSki->position.y + jetSki->upDir.y * '
                                  'RiderRestOffsets[jetSki->character][3].z + jetSki->forwardDir.y * '
                                  'RiderRestOffsets[jetSki->character][3].x);\n',
                                  '    dy = -4.0f * jetSki->upDir.y + (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y + '
                                  '0.94f * jetSki->riderJoints[JOINT_HANDLEBAR].delta.y) - (jetSki->position.y + '
                                  'jetSki->upDir.y * RiderRestOffsets[jetSki->character][3].z + jetSki->forwardDir.y * '
                                  'RiderRestOffsets[jetSki->character][3].x);\n'
                                  '    slot->bones[BONE_STEERING_COLUMN].pos.y = jetSki->position.y + jetSki->upDir.y '
                                  '* RiderRestOffsets[jetSki->character][3].z + jetSki->forwardDir.y * '
                                  'RiderRestOffsets[jetSki->character][3].x;\n'),
                                 ('    dz = -4.0f * upZ + (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z + 0.94f * '
                                  'jetSki->riderJoints[JOINT_HANDLEBAR].delta.z) - '
                                  '(slot->bones[BONE_STEERING_COLUMN].pos.z = jetSki->position.z + upZ * '
                                  'RiderRestOffsets[jetSki->character][3].z + jetSki->forwardDir.z * '
                                  'RiderRestOffsets[jetSki->character][3].x);\n',
                                  '    dz = -4.0f * upZ + (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z + 0.94f * '
                                  'jetSki->riderJoints[JOINT_HANDLEBAR].delta.z) - (jetSki->position.z + upZ * '
                                  'RiderRestOffsets[jetSki->character][3].z + jetSki->forwardDir.z * '
                                  'RiderRestOffsets[jetSki->character][3].x);\n'
                                  '    slot->bones[BONE_STEERING_COLUMN].pos.z = jetSki->position.z + upZ * '
                                  'RiderRestOffsets[jetSki->character][3].z + jetSki->forwardDir.z * '
                                  'RiderRestOffsets[jetSki->character][3].x;\n')],
 'steering base nested in c': [('    dx = -4.0f * jetSki->upDir.x + (jetSki->riderJoints[JOINT_HANDLEBAR].pos.x + '
                                '0.94f * jetSki->riderJoints[JOINT_HANDLEBAR].delta.x) - '
                                '(slot->bones[BONE_STEERING_COLUMN].pos.x = jetSki->position.x + jetSki->upDir.x * '
                                'RiderRestOffsets[jetSki->character][3].z + jetSki->forwardDir.x * '
                                'RiderRestOffsets[jetSki->character][3].x);\n',
                                '    dx = -4.0f * jetSki->upDir.x + (jetSki->riderJoints[JOINT_HANDLEBAR].pos.x + '
                                '0.94f * jetSki->riderJoints[JOINT_HANDLEBAR].delta.x) - (cx = jetSki->position.x + '
                                'jetSki->upDir.x * RiderRestOffsets[jetSki->character][3].z + jetSki->forwardDir.x * '
                                'RiderRestOffsets[jetSki->character][3].x);\n'
                                '    slot->bones[BONE_STEERING_COLUMN].pos.x = cx;\n'),
                               ('    dy = -4.0f * jetSki->upDir.y + (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y + '
                                '0.94f * jetSki->riderJoints[JOINT_HANDLEBAR].delta.y) - '
                                '(slot->bones[BONE_STEERING_COLUMN].pos.y = jetSki->position.y + jetSki->upDir.y * '
                                'RiderRestOffsets[jetSki->character][3].z + jetSki->forwardDir.y * '
                                'RiderRestOffsets[jetSki->character][3].x);\n',
                                '    dy = -4.0f * jetSki->upDir.y + (jetSki->riderJoints[JOINT_HANDLEBAR].pos.y + '
                                '0.94f * jetSki->riderJoints[JOINT_HANDLEBAR].delta.y) - (cy = jetSki->position.y + '
                                'jetSki->upDir.y * RiderRestOffsets[jetSki->character][3].z + jetSki->forwardDir.y * '
                                'RiderRestOffsets[jetSki->character][3].x);\n'
                                '    slot->bones[BONE_STEERING_COLUMN].pos.y = cy;\n'),
                               ('    dz = -4.0f * upZ + (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z + 0.94f * '
                                'jetSki->riderJoints[JOINT_HANDLEBAR].delta.z) - '
                                '(slot->bones[BONE_STEERING_COLUMN].pos.z = jetSki->position.z + upZ * '
                                'RiderRestOffsets[jetSki->character][3].z + jetSki->forwardDir.z * '
                                'RiderRestOffsets[jetSki->character][3].x);\n',
                                '    dz = -4.0f * upZ + (jetSki->riderJoints[JOINT_HANDLEBAR].pos.z + 0.94f * '
                                'jetSki->riderJoints[JOINT_HANDLEBAR].delta.z) - (cz = jetSki->position.z + upZ * '
                                'RiderRestOffsets[jetSki->character][3].z + jetSki->forwardDir.z * '
                                'RiderRestOffsets[jetSki->character][3].x);\n'
                                '    slot->bones[BONE_STEERING_COLUMN].pos.z = cz;\n')],
 'shoulder dot y x z': [('    if (sx * jetSki->leftDir.x + sy * jetSki->leftDir.y + sz * jetSki->leftDir.z < 0.0f) {\n',
                         '    if (sy * jetSki->leftDir.y + sx * jetSki->leftDir.x + sz * jetSki->leftDir.z < 0.0f) '
                         '{\n')],
 'print s xyz': [('    sz = cz - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n',
                  '    sz = cz - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n'
                  '    DEBUG_PRINT("shoulders %f %f %f\\n", (f64)sx, (f64)sy, (f64)sz);\n')],
 'print s x': [('    sz = cz - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n',
                '    sz = cz - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n'
                '    DEBUG_PRINT("shoulders x %f\\n", (f64)sx);\n')],
 'print s x after sx': [('    sx = cx - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x;\n',
                         '    sx = cx - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x;\n'
                         '    DEBUG_PRINT("shoulders x %f\\n", (f64)sx);\n')],
 'print s xy': [('    sz = cz - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n',
                 '    sz = cz - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n'
                 '    DEBUG_PRINT("shoulders %f %f\\n", (f64)sx, (f64)sy);\n')],
 'print s xz': [('    sz = cz - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n',
                 '    sz = cz - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n'
                 '    DEBUG_PRINT("shoulders %f %f\\n", (f64)sx, (f64)sz);\n')],
 'stripped print s xyz f32': [('#include <wr/rideranim.h>\n',
                               '#include <wr/debugprint.h>\n#include <wr/rideranim.h>\n'),
                              ('    sz = cz - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n',
                               '    sz = cz - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n'
                               '    DEBUG_PRINT("shoulders %f %f %f\\n", sx, sy, sz);\n')],
 'stripped print s x f32': [('#include <wr/rideranim.h>\n', '#include <wr/debugprint.h>\n#include <wr/rideranim.h>\n'),
                            ('    sx = cx - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x;\n',
                             '    sx = cx - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x;\n'
                             '    DEBUG_PRINT("shoulders x %f\\n", sx);\n')],
 'stripped print s x f32 after sz': [('#include <wr/rideranim.h>\n',
                                      '#include <wr/debugprint.h>\n#include <wr/rideranim.h>\n'),
                                     ('    sz = cz - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n',
                                      '    sz = cz - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n'
                                      '    DEBUG_PRINT("shoulders x %f\\n", sx);\n')],
 'upper arm s first operand': [('    sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                                '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = '
                                'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x + sx;\n'
                                '    sy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                                '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = '
                                'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y + sy;\n'
                                '    sz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                                '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = '
                                'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z + sz;\n',
                                '    sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                                '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = sx + '
                                'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x;\n'
                                '    sy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                                '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = sy + '
                                'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y;\n'
                                '    sz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                                '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = sz + '
                                'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z;\n')],
 'upper arm dir first': [('    sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                          '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = '
                          'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x + sx;\n'
                          '    sy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                          '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = '
                          'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y + sy;\n'
                          '    sz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                          '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = '
                          'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z + sz;\n',
                          '    sx = slot->bones[BONE_HANDLEBAR].dir.x * 5.0f;\n'
                          '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = '
                          'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x + sx;\n'
                          '    sy = slot->bones[BONE_HANDLEBAR].dir.y * 5.0f;\n'
                          '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = '
                          'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y + sy;\n'
                          '    sz = slot->bones[BONE_HANDLEBAR].dir.z * 5.0f;\n'
                          '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = '
                          'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z + sz;\n')],
 'upper arm offsets first': [('    sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                              '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = '
                              'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x + sx;\n'
                              '    sy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                              '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = '
                              'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y + sy;\n'
                              '    sz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                              '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = '
                              'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z + sz;\n',
                              '    sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                              '    sy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                              '    sz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                              '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = '
                              'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x + sx;\n'
                              '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = '
                              'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y + sy;\n'
                              '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = '
                              'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z + sz;\n')],
 'c inside swap': [('    cx = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x;\n'
                    '    cy = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y;\n'
                    '    cz = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z;\n'
                    '    sx = cx - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x;\n'
                    '    sy = cy - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y;\n'
                    '    sz = cz - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n'
                    '    if (sx * jetSki->leftDir.x + sy * jetSki->leftDir.y + sz * jetSki->leftDir.z < 0.0f) {\n'
                    '        VEC3_SET(jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos, '
                    'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos);\n',
                    '    sx = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x - '
                    'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x;\n'
                    '    sy = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y - '
                    'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y;\n'
                    '    sz = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z - '
                    'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n'
                    '    if (sx * jetSki->leftDir.x + sy * jetSki->leftDir.y + sz * jetSki->leftDir.z < 0.0f) {\n'
                    '        cx = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x;\n'
                    '        cy = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y;\n'
                    '        cz = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z;\n'
                    '        VEC3_SET(jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos, '
                    'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos);\n')],
 's before c': [('    cx = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x;\n'
                 '    cy = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y;\n'
                 '    cz = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z;\n'
                 '    sx = cx - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x;\n'
                 '    sy = cy - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y;\n'
                 '    sz = cz - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n'
                 '    if (sx * jetSki->leftDir.x + sy * jetSki->leftDir.y + sz * jetSki->leftDir.z < 0.0f) {\n'
                 '        VEC3_SET(jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos, '
                 'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos);\n',
                 '    sx = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x - '
                 'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x;\n'
                 '    sy = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y - '
                 'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y;\n'
                 '    sz = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z - '
                 'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n'
                 '    cx = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x;\n'
                 '    cy = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y;\n'
                 '    cz = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z;\n'
                 '    if (sx * jetSki->leftDir.x + sy * jetSki->leftDir.y + sz * jetSki->leftDir.z < 0.0f) {\n'
                 '        VEC3_SET(jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos, '
                 'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos);\n')],
 'c interleaved': [('    cx = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x;\n'
                    '    cy = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y;\n'
                    '    cz = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z;\n'
                    '    sx = cx - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x;\n'
                    '    sy = cy - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y;\n'
                    '    sz = cz - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n'
                    '    if (sx * jetSki->leftDir.x + sy * jetSki->leftDir.y + sz * jetSki->leftDir.z < 0.0f) {\n'
                    '        VEC3_SET(jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos, '
                    'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos);\n',
                    '    cx = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x;\n'
                    '    sx = cx - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x;\n'
                    '    cy = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y;\n'
                    '    sy = cy - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y;\n'
                    '    cz = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z;\n'
                    '    sz = cz - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n'
                    '    if (sx * jetSki->leftDir.x + sy * jetSki->leftDir.y + sz * jetSki->leftDir.z < 0.0f) {\n'
                    '        VEC3_SET(jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos, '
                    'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos);\n')],
 'shoulder dot inline vec': [('void BuildHoldOnPose(s32 playerId, PoseSlot* slot) {\n',
                              '// fabricated\n'
                              'static inline f32 DotV(f32 x, f32 y, f32 z, Vec* v) {\n'
                              '    return x * v->x + y * v->y + z * v->z;\n'
                              '}\n'
                              '\n'
                              'void BuildHoldOnPose(s32 playerId, PoseSlot* slot) {\n'),
                             ('    if (sx * jetSki->leftDir.x + sy * jetSki->leftDir.y + sz * jetSki->leftDir.z < '
                              '0.0f) {\n',
                              '    if (DotV(sx, sy, sz, &jetSki->leftDir) < 0.0f) {\n')],
 'shoulder dot inline 6': [('void BuildHoldOnPose(s32 playerId, PoseSlot* slot) {\n',
                            '// fabricated\n'
                            'static inline f32 Dot3(f32 x, f32 y, f32 z, f32 a, f32 b, f32 c) {\n'
                            '    return x * a + y * b + z * c;\n'
                            '}\n'
                            '\n'
                            'void BuildHoldOnPose(s32 playerId, PoseSlot* slot) {\n'),
                           ('    if (sx * jetSki->leftDir.x + sy * jetSki->leftDir.y + sz * jetSki->leftDir.z < 0.0f) '
                            '{\n',
                            '    if (Dot3(sx, sy, sz, jetSki->leftDir.x, jetSki->leftDir.y, jetSki->leftDir.z) < 0.0f) '
                            '{\n')],
 'stripped print s xyz f64': [('#include <wr/rideranim.h>\n',
                               '#include <wr/debugprint.h>\n#include <wr/rideranim.h>\n'),
                              ('    sz = cz - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n',
                               '    sz = cz - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n'
                               '    DEBUG_PRINT("shoulders %f %f %f\\n", (f64)sx, (f64)sy, (f64)sz);\n')],
 'stripped print s xy f64': [('#include <wr/rideranim.h>\n', '#include <wr/debugprint.h>\n#include <wr/rideranim.h>\n'),
                             ('    sz = cz - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n',
                              '    sz = cz - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n'
                              '    DEBUG_PRINT("shoulders %f %f\\n", (f64)sx, (f64)sy);\n')],
 'stripped print s xz f64': [('#include <wr/rideranim.h>\n', '#include <wr/debugprint.h>\n#include <wr/rideranim.h>\n'),
                             ('    sz = cz - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n',
                              '    sz = cz - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n'
                              '    DEBUG_PRINT("shoulders %f %f\\n", (f64)sx, (f64)sz);\n')],
 'stripped print s x f64': [('#include <wr/rideranim.h>\n', '#include <wr/debugprint.h>\n#include <wr/rideranim.h>\n'),
                            ('    sz = cz - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n',
                             '    sz = cz - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n'
                             '    DEBUG_PRINT("shoulders x %f\\n", (f64)sx);\n')],
 'stripped print s x f64 after sx': [('#include <wr/rideranim.h>\n',
                                      '#include <wr/debugprint.h>\n#include <wr/rideranim.h>\n'),
                                     ('    sx = cx - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x;\n',
                                      '    sx = cx - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x;\n'
                                      '    DEBUG_PRINT("shoulders x %f\\n", (f64)sx);\n')],
 'print s xyz f64 + upper arm nested': [('#include <wr/rideranim.h>\n',
                                         '#include <wr/debugprint.h>\n#include <wr/rideranim.h>\n'),
                                        ('    sz = cz - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n',
                                         '    sz = cz - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n'
                                         '    DEBUG_PRINT("shoulders %f %f %f\\n", (f64)sx, (f64)sy, (f64)sz);\n'),
                                        ('    sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                                         '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = '
                                         'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x + sx;\n'
                                         '    sy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                                         '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = '
                                         'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y + sy;\n'
                                         '    sz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                                         '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = '
                                         'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z + sz;\n',
                                         '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = '
                                         'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x + (sx = 5.0f * '
                                         'slot->bones[BONE_HANDLEBAR].dir.x);\n'
                                         '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = '
                                         'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y + (sy = 5.0f * '
                                         'slot->bones[BONE_HANDLEBAR].dir.y);\n'
                                         '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = '
                                         'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z + (sz = 5.0f * '
                                         'slot->bones[BONE_HANDLEBAR].dir.z);\n')],
 'print s x f64 + upper arm nested': [('#include <wr/rideranim.h>\n',
                                       '#include <wr/debugprint.h>\n#include <wr/rideranim.h>\n'),
                                      ('    sz = cz - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n',
                                       '    sz = cz - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n'
                                       '    DEBUG_PRINT("shoulders x %f\\n", (f64)sx);\n'),
                                      ('    sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                                       '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = '
                                       'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x + sx;\n'
                                       '    sy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                                       '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = '
                                       'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y + sy;\n'
                                       '    sz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                                       '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = '
                                       'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z + sz;\n',
                                       '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = '
                                       'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x + (sx = 5.0f * '
                                       'slot->bones[BONE_HANDLEBAR].dir.x);\n'
                                       '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = '
                                       'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y + (sy = 5.0f * '
                                       'slot->bones[BONE_HANDLEBAR].dir.y);\n'
                                       '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = '
                                       'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z + (sz = 5.0f * '
                                       'slot->bones[BONE_HANDLEBAR].dir.z);\n')],
 'print s x f64 after sx + upper arm nested': [('#include <wr/rideranim.h>\n',
                                                '#include <wr/debugprint.h>\n#include <wr/rideranim.h>\n'),
                                               ('    sx = cx - '
                                                'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x;\n',
                                                '    sx = cx - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x;\n'
                                                '    DEBUG_PRINT("shoulders x %f\\n", (f64)sx);\n'),
                                               ('    sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                                                '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = '
                                                'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x + sx;\n'
                                                '    sy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                                                '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = '
                                                'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y + sy;\n'
                                                '    sz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                                                '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = '
                                                'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z + sz;\n',
                                                '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = '
                                                'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x + (sx = 5.0f * '
                                                'slot->bones[BONE_HANDLEBAR].dir.x);\n'
                                                '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = '
                                                'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y + (sy = 5.0f * '
                                                'slot->bones[BONE_HANDLEBAR].dir.y);\n'
                                                '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = '
                                                'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z + (sz = 5.0f * '
                                                'slot->bones[BONE_HANDLEBAR].dir.z);\n')],
 'print s xy f64 + upper arm nested': [('#include <wr/rideranim.h>\n',
                                        '#include <wr/debugprint.h>\n#include <wr/rideranim.h>\n'),
                                       ('    sz = cz - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n',
                                        '    sz = cz - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n'
                                        '    DEBUG_PRINT("shoulders %f %f\\n", (f64)sx, (f64)sy);\n'),
                                       ('    sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                                        '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = '
                                        'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x + sx;\n'
                                        '    sy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                                        '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = '
                                        'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y + sy;\n'
                                        '    sz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                                        '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = '
                                        'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z + sz;\n',
                                        '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = '
                                        'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x + (sx = 5.0f * '
                                        'slot->bones[BONE_HANDLEBAR].dir.x);\n'
                                        '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = '
                                        'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y + (sy = 5.0f * '
                                        'slot->bones[BONE_HANDLEBAR].dir.y);\n'
                                        '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = '
                                        'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z + (sz = 5.0f * '
                                        'slot->bones[BONE_HANDLEBAR].dir.z);\n')],
 'print s xz f64 + upper arm nested': [('#include <wr/rideranim.h>\n',
                                        '#include <wr/debugprint.h>\n#include <wr/rideranim.h>\n'),
                                       ('    sz = cz - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n',
                                        '    sz = cz - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n'
                                        '    DEBUG_PRINT("shoulders %f %f\\n", (f64)sx, (f64)sz);\n'),
                                       ('    sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                                        '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = '
                                        'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x + sx;\n'
                                        '    sy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                                        '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = '
                                        'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y + sy;\n'
                                        '    sz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                                        '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = '
                                        'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z + sz;\n',
                                        '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = '
                                        'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x + (sx = 5.0f * '
                                        'slot->bones[BONE_HANDLEBAR].dir.x);\n'
                                        '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = '
                                        'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y + (sy = 5.0f * '
                                        'slot->bones[BONE_HANDLEBAR].dir.y);\n'
                                        '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = '
                                        'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z + (sz = 5.0f * '
                                        'slot->bones[BONE_HANDLEBAR].dir.z);\n')],
 'hold_track': [('    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_JETSKI]->frames, '
                 '&slot->bones[BONE_JETSKI]);\n'
                 '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_STEERING_COLUMN]->frames, '
                 '&slot->bones[BONE_STEERING_COLUMN]);\n'
                 '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_HANDLEBAR]->frames, '
                 '&slot->bones[BONE_HANDLEBAR]);\n',
                 '    track = anim->tracks[BONE_JETSKI];\n'
                 '    JetSkiLocalToWorldForAnimation(jetSki, track->frames, &slot->bones[BONE_JETSKI]);\n'
                 '    track = anim->tracks[BONE_STEERING_COLUMN];\n'
                 '    JetSkiLocalToWorldForAnimation(jetSki, track->frames, &slot->bones[BONE_STEERING_COLUMN]);\n'
                 '    track = anim->tracks[BONE_HANDLEBAR];\n'
                 '    JetSkiLocalToWorldForAnimation(jetSki, track->frames, &slot->bones[BONE_HANDLEBAR]);\n')],
 'hold_track_skfirst': [('    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_JETSKI]->frames, '
                         '&slot->bones[BONE_JETSKI]);\n'
                         '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_STEERING_COLUMN]->frames, '
                         '&slot->bones[BONE_STEERING_COLUMN]);\n'
                         '    JetSkiLocalToWorldForAnimation(jetSki, anim->tracks[BONE_HANDLEBAR]->frames, '
                         '&slot->bones[BONE_HANDLEBAR]);\n',
                         '    track = anim->tracks[BONE_JETSKI];\n'
                         '    JetSkiLocalToWorldForAnimation(jetSki, track->frames, &slot->bones[BONE_JETSKI]);\n'
                         '    track = anim->tracks[BONE_STEERING_COLUMN];\n'
                         '    JetSkiLocalToWorldForAnimation(jetSki, track->frames, '
                         '&slot->bones[BONE_STEERING_COLUMN]);\n'
                         '    track = anim->tracks[BONE_HANDLEBAR];\n'
                         '    JetSkiLocalToWorldForAnimation(jetSki, track->frames, &slot->bones[BONE_HANDLEBAR]);\n'),
                        ('    RiderJoint* joint;\n    s32 skeleton;\n', '    RiderJoint* joint;\n'),
                        ('    Vec toHip;\n    AnimData* anim;\n',
                         '    s32 skeleton;\n    Vec toHip;\n    AnimData* anim;\n')],
 'hold_skfirst': [('    RiderJoint* joint;\n    s32 skeleton;\n', '    RiderJoint* joint;\n'),
                  ('    Vec toHip;\n    AnimData* anim;\n',
                   '    s32 skeleton;\n    Vec toHip;\n    AnimData* anim;\n')],
 'swap copies in cx cy cz': [('    f32 t;\n    f32 sx;\n',
                              '    f32 t;\n    f32 cx;\n    f32 cy;\n    f32 cz;\n    f32 sx;\n'),
                             ('    sx = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x - '
                              'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x;\n'
                              '    sy = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y - '
                              'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y;\n'
                              '    sz = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z - '
                              'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n'
                              '    if (sx * jetSki->leftDir.x + sy * jetSki->leftDir.y + sz * jetSki->leftDir.z < '
                              '0.0f) {\n'
                              '        vx = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x;\n'
                              '        vy = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y;\n'
                              '        vz = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z;\n'
                              '        VEC3_SET(jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos, '
                              'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos);\n'
                              '        jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x = vx;\n'
                              '        jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y = vy;\n'
                              '        jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z = vz;\n'
                              '    }\n',
                              '    sx = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x - '
                              'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x;\n'
                              '    sy = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y - '
                              'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y;\n'
                              '    sz = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z - '
                              'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n'
                              '    if (sx * jetSki->leftDir.x + sy * jetSki->leftDir.y + sz * jetSki->leftDir.z < '
                              '0.0f) {\n'
                              '        cx = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x;\n'
                              '        cy = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y;\n'
                              '        cz = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z;\n'
                              '        VEC3_SET(jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos, '
                              'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos);\n'
                              '        jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x = cx;\n'
                              '        jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y = cy;\n'
                              '        jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z = cz;\n'
                              '    }\n')],
 'swap copies in s': [('    sx = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x - '
                       'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x;\n'
                       '    sy = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y - '
                       'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y;\n'
                       '    sz = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z - '
                       'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n'
                       '    if (sx * jetSki->leftDir.x + sy * jetSki->leftDir.y + sz * jetSki->leftDir.z < 0.0f) {\n'
                       '        vx = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x;\n'
                       '        vy = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y;\n'
                       '        vz = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z;\n'
                       '        VEC3_SET(jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos, '
                       'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos);\n'
                       '        jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x = vx;\n'
                       '        jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y = vy;\n'
                       '        jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z = vz;\n'
                       '    }\n',
                       '    sx = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x - '
                       'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x;\n'
                       '    sy = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y - '
                       'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y;\n'
                       '    sz = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z - '
                       'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n'
                       '    if (sx * jetSki->leftDir.x + sy * jetSki->leftDir.y + sz * jetSki->leftDir.z < 0.0f) {\n'
                       '        sx = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x;\n'
                       '        sy = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y;\n'
                       '        sz = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z;\n'
                       '        VEC3_SET(jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos, '
                       'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos);\n'
                       '        jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x = sx;\n'
                       '        jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y = sy;\n'
                       '        jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z = sz;\n'
                       '    }\n')],
 'swap copies in m': [('    sx = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x - '
                       'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x;\n'
                       '    sy = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y - '
                       'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y;\n'
                       '    sz = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z - '
                       'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n'
                       '    if (sx * jetSki->leftDir.x + sy * jetSki->leftDir.y + sz * jetSki->leftDir.z < 0.0f) {\n'
                       '        vx = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x;\n'
                       '        vy = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y;\n'
                       '        vz = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z;\n'
                       '        VEC3_SET(jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos, '
                       'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos);\n'
                       '        jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x = vx;\n'
                       '        jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y = vy;\n'
                       '        jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z = vz;\n'
                       '    }\n',
                       '    sx = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x - '
                       'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x;\n'
                       '    sy = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y - '
                       'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y;\n'
                       '    sz = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z - '
                       'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n'
                       '    if (sx * jetSki->leftDir.x + sy * jetSki->leftDir.y + sz * jetSki->leftDir.z < 0.0f) {\n'
                       '        mx = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x;\n'
                       '        my = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y;\n'
                       '        mz = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z;\n'
                       '        VEC3_SET(jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos, '
                       'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos);\n'
                       '        jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x = mx;\n'
                       '        jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y = my;\n'
                       '        jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z = mz;\n'
                       '    }\n')],
 'swap copies in d': [('    sx = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x - '
                       'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x;\n'
                       '    sy = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y - '
                       'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y;\n'
                       '    sz = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z - '
                       'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n'
                       '    if (sx * jetSki->leftDir.x + sy * jetSki->leftDir.y + sz * jetSki->leftDir.z < 0.0f) {\n'
                       '        vx = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x;\n'
                       '        vy = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y;\n'
                       '        vz = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z;\n'
                       '        VEC3_SET(jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos, '
                       'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos);\n'
                       '        jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x = vx;\n'
                       '        jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y = vy;\n'
                       '        jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z = vz;\n'
                       '    }\n',
                       '    sx = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x - '
                       'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x;\n'
                       '    sy = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y - '
                       'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y;\n'
                       '    sz = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z - '
                       'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n'
                       '    if (sx * jetSki->leftDir.x + sy * jetSki->leftDir.y + sz * jetSki->leftDir.z < 0.0f) {\n'
                       '        dx = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x;\n'
                       '        dy = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y;\n'
                       '        dz = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z;\n'
                       '        VEC3_SET(jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos, '
                       'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos);\n'
                       '        jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x = dx;\n'
                       '        jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y = dy;\n'
                       '        jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z = dz;\n'
                       '    }\n')],
 'swap copies before the test in c': [('    f32 t;\n    f32 sx;\n',
                                       '    f32 t;\n    f32 cx;\n    f32 cy;\n    f32 cz;\n    f32 sx;\n'),
                                      ('    sx = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x - '
                                       'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x;\n'
                                       '    sy = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y - '
                                       'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y;\n'
                                       '    sz = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z - '
                                       'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n'
                                       '    if (sx * jetSki->leftDir.x + sy * jetSki->leftDir.y + sz * '
                                       'jetSki->leftDir.z < 0.0f) {\n'
                                       '        vx = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x;\n'
                                       '        vy = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y;\n'
                                       '        vz = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z;\n'
                                       '        VEC3_SET(jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos, '
                                       'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos);\n'
                                       '        jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x = vx;\n'
                                       '        jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y = vy;\n'
                                       '        jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z = vz;\n'
                                       '    }\n',
                                       '    cx = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x;\n'
                                       '    cy = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y;\n'
                                       '    cz = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z;\n'
                                       '    sx = cx - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x;\n'
                                       '    sy = cy - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y;\n'
                                       '    sz = cz - jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n'
                                       '    if (sx * jetSki->leftDir.x + sy * jetSki->leftDir.y + sz * '
                                       'jetSki->leftDir.z < 0.0f) {\n'
                                       '        VEC3_SET(jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos, '
                                       'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos);\n'
                                       '        jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x = cx;\n'
                                       '        jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y = cy;\n'
                                       '        jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z = cz;\n'
                                       '    }\n')],
 'swap Vec tmp VEC3_SET': [('    Vec toHip;\n', '    Vec toHip;\n    Vec tmp;\n'),
                           ('    sx = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x - '
                            'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x;\n'
                            '    sy = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y - '
                            'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y;\n'
                            '    sz = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z - '
                            'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n'
                            '    if (sx * jetSki->leftDir.x + sy * jetSki->leftDir.y + sz * jetSki->leftDir.z < 0.0f) '
                            '{\n'
                            '        vx = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x;\n'
                            '        vy = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y;\n'
                            '        vz = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z;\n'
                            '        VEC3_SET(jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos, '
                            'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos);\n'
                            '        jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x = vx;\n'
                            '        jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y = vy;\n'
                            '        jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z = vz;\n'
                            '    }\n',
                            '    sx = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x - '
                            'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x;\n'
                            '    sy = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y - '
                            'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y;\n'
                            '    sz = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z - '
                            'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n'
                            '    if (sx * jetSki->leftDir.x + sy * jetSki->leftDir.y + sz * jetSki->leftDir.z < 0.0f) '
                            '{\n'
                            '        VEC3_SET(tmp, jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos);\n'
                            '        VEC3_SET(jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos, '
                            'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos);\n'
                            '        VEC3_SET(jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos, tmp);\n'
                            '    }\n')],
 'swap Vec tmp struct copy': [('    Vec toHip;\n', '    Vec toHip;\n    Vec tmp;\n'),
                              ('    sx = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x - '
                               'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x;\n'
                               '    sy = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y - '
                               'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y;\n'
                               '    sz = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z - '
                               'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n'
                               '    if (sx * jetSki->leftDir.x + sy * jetSki->leftDir.y + sz * jetSki->leftDir.z < '
                               '0.0f) {\n'
                               '        vx = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x;\n'
                               '        vy = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y;\n'
                               '        vz = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z;\n'
                               '        VEC3_SET(jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos, '
                               'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos);\n'
                               '        jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x = vx;\n'
                               '        jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y = vy;\n'
                               '        jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z = vz;\n'
                               '    }\n',
                               '    sx = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x - '
                               'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x;\n'
                               '    sy = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y - '
                               'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y;\n'
                               '    sz = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z - '
                               'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z;\n'
                               '    if (sx * jetSki->leftDir.x + sy * jetSki->leftDir.y + sz * jetSki->leftDir.z < '
                               '0.0f) {\n'
                               '        tmp = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos;\n'
                               '        jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos = '
                               'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos;\n'
                               '        jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos = tmp;\n'
                               '    }\n')],
 'ua product twice': [('    sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                       '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = '
                       'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x + sx;\n'
                       '    sy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                       '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = '
                       'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y + sy;\n'
                       '    sz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                       '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = '
                       'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z + sz;\n'
                       '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = '
                       'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x - sx;\n'
                       '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = '
                       'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y - sy;\n'
                       '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = '
                       'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z - sz;\n',
                       '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = '
                       'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x + 5.0f * '
                       'slot->bones[BONE_HANDLEBAR].dir.x;\n'
                       '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = '
                       'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y + 5.0f * '
                       'slot->bones[BONE_HANDLEBAR].dir.y;\n'
                       '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = '
                       'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z + 5.0f * '
                       'slot->bones[BONE_HANDLEBAR].dir.z;\n'
                       '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = '
                       'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x - 5.0f * '
                       'slot->bones[BONE_HANDLEBAR].dir.x;\n'
                       '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = '
                       'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y - 5.0f * '
                       'slot->bones[BONE_HANDLEBAR].dir.y;\n'
                       '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = '
                       'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z - 5.0f * '
                       'slot->bones[BONE_HANDLEBAR].dir.z;\n')],
 'ua product twice d*5': [('    sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                           '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = '
                           'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x + sx;\n'
                           '    sy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                           '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = '
                           'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y + sy;\n'
                           '    sz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                           '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = '
                           'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z + sz;\n'
                           '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = '
                           'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x - sx;\n'
                           '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = '
                           'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y - sy;\n'
                           '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = '
                           'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z - sz;\n',
                           '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = '
                           'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x + slot->bones[BONE_HANDLEBAR].dir.x * '
                           '5.0f;\n'
                           '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = '
                           'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y + slot->bones[BONE_HANDLEBAR].dir.y * '
                           '5.0f;\n'
                           '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = '
                           'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z + slot->bones[BONE_HANDLEBAR].dir.z * '
                           '5.0f;\n'
                           '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = '
                           'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x - slot->bones[BONE_HANDLEBAR].dir.x '
                           '* 5.0f;\n'
                           '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = '
                           'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y - slot->bones[BONE_HANDLEBAR].dir.y '
                           '* 5.0f;\n'
                           '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = '
                           'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z - slot->bones[BONE_HANDLEBAR].dir.z '
                           '* 5.0f;\n')],
 'ua right from left': [('    sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                         '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = '
                         'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x + sx;\n'
                         '    sy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                         '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = '
                         'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y + sy;\n'
                         '    sz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                         '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = '
                         'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z + sz;\n'
                         '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = '
                         'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x - sx;\n'
                         '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = '
                         'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y - sy;\n'
                         '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = '
                         'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z - sz;\n',
                         '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = '
                         'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x + 5.0f * '
                         'slot->bones[BONE_HANDLEBAR].dir.x;\n'
                         '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = '
                         'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y + 5.0f * '
                         'slot->bones[BONE_HANDLEBAR].dir.y;\n'
                         '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = '
                         'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z + 5.0f * '
                         'slot->bones[BONE_HANDLEBAR].dir.z;\n'
                         '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = '
                         'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x - '
                         '(slot->bones[BONE_LEFT_UPPER_ARM].pos.x - '
                         'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x);\n'
                         '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = '
                         'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y - '
                         '(slot->bones[BONE_LEFT_UPPER_ARM].pos.y - '
                         'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y);\n'
                         '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = '
                         'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z - '
                         '(slot->bones[BONE_LEFT_UPPER_ARM].pos.z - '
                         'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z);\n')],
 'ua offsets in v': [('    sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                      '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = '
                      'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x + sx;\n'
                      '    sy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                      '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = '
                      'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y + sy;\n'
                      '    sz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                      '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = '
                      'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z + sz;\n'
                      '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = '
                      'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x - sx;\n'
                      '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = '
                      'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y - sy;\n'
                      '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = '
                      'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z - sz;\n',
                      '    vx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                      '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = '
                      'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x + vx;\n'
                      '    vy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                      '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = '
                      'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y + vy;\n'
                      '    vz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                      '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = '
                      'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z + vz;\n'
                      '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = '
                      'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x - vx;\n'
                      '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = '
                      'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y - vy;\n'
                      '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = '
                      'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z - vz;\n')],
 'ua offsets in d': [('    sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                      '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = '
                      'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x + sx;\n'
                      '    sy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                      '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = '
                      'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y + sy;\n'
                      '    sz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                      '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = '
                      'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z + sz;\n'
                      '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = '
                      'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x - sx;\n'
                      '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = '
                      'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y - sy;\n'
                      '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = '
                      'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z - sz;\n',
                      '    dx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                      '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = '
                      'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x + dx;\n'
                      '    dy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                      '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = '
                      'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y + dy;\n'
                      '    dz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                      '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = '
                      'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z + dz;\n'
                      '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = '
                      'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x - dx;\n'
                      '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = '
                      'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y - dy;\n'
                      '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = '
                      'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z - dz;\n')],
 'ua offsets in m': [('    sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                      '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = '
                      'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x + sx;\n'
                      '    sy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                      '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = '
                      'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y + sy;\n'
                      '    sz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                      '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = '
                      'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z + sz;\n'
                      '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = '
                      'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x - sx;\n'
                      '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = '
                      'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y - sy;\n'
                      '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = '
                      'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z - sz;\n',
                      '    mx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                      '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = '
                      'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x + mx;\n'
                      '    my = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                      '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = '
                      'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y + my;\n'
                      '    mz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                      '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = '
                      'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z + mz;\n'
                      '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = '
                      'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x - mx;\n'
                      '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = '
                      'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y - my;\n'
                      '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = '
                      'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z - mz;\n')],
 'ua set then add': [('    sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                      '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = '
                      'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x + sx;\n'
                      '    sy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                      '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = '
                      'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y + sy;\n'
                      '    sz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                      '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = '
                      'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z + sz;\n'
                      '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = '
                      'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x - sx;\n'
                      '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = '
                      'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y - sy;\n'
                      '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = '
                      'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z - sz;\n',
                      '    VEC3_SET(slot->bones[BONE_LEFT_UPPER_ARM].pos, '
                      'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos);\n'
                      '    VEC3_SET(slot->bones[BONE_RIGHT_UPPER_ARM].pos, '
                      'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos);\n'
                      '    sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                      '    sy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                      '    sz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                      '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x += sx;\n'
                      '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y += sy;\n'
                      '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z += sz;\n'
                      '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x -= sx;\n'
                      '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y -= sy;\n'
                      '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z -= sz;\n')],
 'ua left set then +=': [('    sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                          '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = '
                          'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x + sx;\n'
                          '    sy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                          '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = '
                          'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y + sy;\n'
                          '    sz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                          '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = '
                          'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z + sz;\n'
                          '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = '
                          'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x - sx;\n'
                          '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = '
                          'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y - sy;\n'
                          '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = '
                          'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z - sz;\n',
                          '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = '
                          'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x;\n'
                          '    sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                          '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x += sx;\n'
                          '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = '
                          'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y;\n'
                          '    sy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                          '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y += sy;\n'
                          '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = '
                          'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z;\n'
                          '    sz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                          '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z += sz;\n'
                          '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = '
                          'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x - sx;\n'
                          '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = '
                          'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y - sy;\n'
                          '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = '
                          'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z - sz;\n')],
 'ua targets in v first': [('    sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                            '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = '
                            'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x + sx;\n'
                            '    sy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                            '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = '
                            'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y + sy;\n'
                            '    sz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                            '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = '
                            'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z + sz;\n'
                            '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = '
                            'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x - sx;\n'
                            '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = '
                            'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y - sy;\n'
                            '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = '
                            'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z - sz;\n',
                            '    vx = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x;\n'
                            '    vy = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y;\n'
                            '    vz = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z;\n'
                            '    sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                            '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = vx + sx;\n'
                            '    sy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                            '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = vy + sy;\n'
                            '    sz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                            '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = vz + sz;\n'
                            '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = '
                            'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x - sx;\n'
                            '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = '
                            'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y - sy;\n'
                            '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = '
                            'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z - sz;\n')],
 'ua targets in v each': [('    sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                           '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = '
                           'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x + sx;\n'
                           '    sy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                           '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = '
                           'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y + sy;\n'
                           '    sz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                           '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = '
                           'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z + sz;\n'
                           '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = '
                           'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x - sx;\n'
                           '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = '
                           'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y - sy;\n'
                           '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = '
                           'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z - sz;\n',
                           '    vx = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x;\n'
                           '    sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                           '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = vx + sx;\n'
                           '    vy = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y;\n'
                           '    sy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                           '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = vy + sy;\n'
                           '    vz = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z;\n'
                           '    sz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                           '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = vz + sz;\n'
                           '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = '
                           'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x - sx;\n'
                           '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = '
                           'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y - sy;\n'
                           '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = '
                           'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z - sz;\n')],
 'ua targets in m first': [('    sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                            '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = '
                            'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x + sx;\n'
                            '    sy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                            '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = '
                            'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y + sy;\n'
                            '    sz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                            '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = '
                            'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z + sz;\n'
                            '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = '
                            'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x - sx;\n'
                            '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = '
                            'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y - sy;\n'
                            '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = '
                            'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z - sz;\n',
                            '    mx = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x;\n'
                            '    my = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y;\n'
                            '    mz = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z;\n'
                            '    sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                            '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = mx + sx;\n'
                            '    sy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                            '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = my + sy;\n'
                            '    sz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                            '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = mz + sz;\n'
                            '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = '
                            'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x - sx;\n'
                            '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = '
                            'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y - sy;\n'
                            '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = '
                            'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z - sz;\n')],
 'ua targets in m each': [('    sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                           '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = '
                           'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x + sx;\n'
                           '    sy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                           '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = '
                           'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y + sy;\n'
                           '    sz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                           '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = '
                           'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z + sz;\n'
                           '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = '
                           'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x - sx;\n'
                           '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = '
                           'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y - sy;\n'
                           '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = '
                           'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z - sz;\n',
                           '    mx = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x;\n'
                           '    sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                           '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = mx + sx;\n'
                           '    my = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y;\n'
                           '    sy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                           '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = my + sy;\n'
                           '    mz = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z;\n'
                           '    sz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                           '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = mz + sz;\n'
                           '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = '
                           'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x - sx;\n'
                           '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = '
                           'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y - sy;\n'
                           '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = '
                           'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z - sz;\n')],
 'ua targets in d first': [('    sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                            '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = '
                            'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x + sx;\n'
                            '    sy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                            '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = '
                            'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y + sy;\n'
                            '    sz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                            '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = '
                            'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z + sz;\n'
                            '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = '
                            'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x - sx;\n'
                            '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = '
                            'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y - sy;\n'
                            '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = '
                            'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z - sz;\n',
                            '    dx = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x;\n'
                            '    dy = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y;\n'
                            '    dz = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z;\n'
                            '    sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                            '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = dx + sx;\n'
                            '    sy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                            '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = dy + sy;\n'
                            '    sz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                            '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = dz + sz;\n'
                            '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = '
                            'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x - sx;\n'
                            '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = '
                            'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y - sy;\n'
                            '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = '
                            'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z - sz;\n')],
 'ua targets in d each': [('    sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                           '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = '
                           'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x + sx;\n'
                           '    sy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                           '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = '
                           'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y + sy;\n'
                           '    sz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                           '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = '
                           'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z + sz;\n'
                           '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = '
                           'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x - sx;\n'
                           '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = '
                           'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y - sy;\n'
                           '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = '
                           'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z - sz;\n',
                           '    dx = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x;\n'
                           '    sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                           '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = dx + sx;\n'
                           '    dy = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y;\n'
                           '    sy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                           '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = dy + sy;\n'
                           '    dz = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z;\n'
                           '    sz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                           '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = dz + sz;\n'
                           '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = '
                           'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x - sx;\n'
                           '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = '
                           'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y - sy;\n'
                           '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = '
                           'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z - sz;\n')],
 'joint left before': [('    sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                        '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = '
                        'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x + sx;\n'
                        '    sy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                        '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = '
                        'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y + sy;\n'
                        '    sz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                        '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = '
                        'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z + sz;\n',
                        '    joint = &jetSki->riderJoints[JOINT_LEFT_SHOULDER];\n'
                        '    sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                        '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = joint->targetPos.x + sx;\n'
                        '    sy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                        '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = joint->targetPos.y + sy;\n'
                        '    sz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                        '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = joint->targetPos.z + sz;\n')],
 'joint left and right': [('    sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                           '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = '
                           'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x + sx;\n'
                           '    sy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                           '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = '
                           'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y + sy;\n'
                           '    sz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                           '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = '
                           'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z + sz;\n'
                           '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = '
                           'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x - sx;\n'
                           '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = '
                           'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y - sy;\n'
                           '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = '
                           'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z - sz;\n',
                           '    joint = &jetSki->riderJoints[JOINT_LEFT_SHOULDER];\n'
                           '    sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                           '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = joint->targetPos.x + sx;\n'
                           '    sy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                           '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = joint->targetPos.y + sy;\n'
                           '    sz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                           '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = joint->targetPos.z + sz;\n'
                           '    joint = &jetSki->riderJoints[JOINT_RIGHT_SHOULDER];\n'
                           '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = joint->targetPos.x - sx;\n'
                           '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = joint->targetPos.y - sy;\n'
                           '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = joint->targetPos.z - sz;\n')],
 'joint right before': [('    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = '
                         'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x - sx;\n'
                         '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = '
                         'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y - sy;\n'
                         '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = '
                         'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z - sz;\n',
                         '    joint = &jetSki->riderJoints[JOINT_RIGHT_SHOULDER];\n'
                         '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = joint->targetPos.x - sx;\n'
                         '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = joint->targetPos.y - sy;\n'
                         '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = joint->targetPos.z - sz;\n')],
 'target left': [('    f32 sz;\n', '    f32 sz;\n    Vec* target;\n'),
                 ('    sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                  '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x + '
                  'sx;\n'
                  '    sy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                  '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y + '
                  'sy;\n'
                  '    sz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                  '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z + '
                  'sz;\n',
                  '    target = &jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos;\n'
                  '    sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                  '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = target->x + sx;\n'
                  '    sy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                  '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = target->y + sy;\n'
                  '    sz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                  '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = target->z + sz;\n')],
 'target left and right': [('    f32 sz;\n', '    f32 sz;\n    Vec* target;\n'),
                           ('    sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                            '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = '
                            'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x + sx;\n'
                            '    sy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                            '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = '
                            'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y + sy;\n'
                            '    sz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                            '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = '
                            'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z + sz;\n'
                            '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = '
                            'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.x - sx;\n'
                            '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = '
                            'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.y - sy;\n'
                            '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = '
                            'jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos.z - sz;\n',
                            '    target = &jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos;\n'
                            '    sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                            '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = target->x + sx;\n'
                            '    sy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                            '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = target->y + sy;\n'
                            '    sz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                            '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = target->z + sz;\n'
                            '    target = &jetSki->riderJoints[JOINT_RIGHT_SHOULDER].targetPos;\n'
                            '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.x = target->x - sx;\n'
                            '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.y = target->y - sy;\n'
                            '    slot->bones[BONE_RIGHT_UPPER_ARM].pos.z = target->z - sz;\n')],
 'dir ptr': [('    f32 sz;\n', '    f32 sz;\n    Vec* dir;\n'),
             ('    sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
              '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x + '
              'sx;\n'
              '    sy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
              '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y + '
              'sy;\n'
              '    sz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
              '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z + '
              'sz;\n',
              '    dir = &slot->bones[BONE_HANDLEBAR].dir;\n'
              '    sx = 5.0f * dir->x;\n'
              '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x + '
              'sx;\n'
              '    sy = 5.0f * dir->y;\n'
              '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y + '
              'sy;\n'
              '    sz = 5.0f * dir->z;\n'
              '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z + '
              'sz;\n')],
 'target left after sx': [('    f32 sz;\n', '    f32 sz;\n    Vec* target;\n'),
                          ('    sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                           '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = '
                           'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x + sx;\n'
                           '    sy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                           '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = '
                           'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y + sy;\n'
                           '    sz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                           '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = '
                           'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z + sz;\n',
                           '    sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                           '    target = &jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos;\n'
                           '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = target->x + sx;\n'
                           '    sy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                           '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = target->y + sy;\n'
                           '    sz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                           '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = target->z + sz;\n')],
 'joint left after sx': [('    sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                          '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = '
                          'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.x + sx;\n'
                          '    sy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                          '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = '
                          'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.y + sy;\n'
                          '    sz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                          '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = '
                          'jetSki->riderJoints[JOINT_LEFT_SHOULDER].targetPos.z + sz;\n',
                          '    sx = 5.0f * slot->bones[BONE_HANDLEBAR].dir.x;\n'
                          '    joint = &jetSki->riderJoints[JOINT_LEFT_SHOULDER];\n'
                          '    slot->bones[BONE_LEFT_UPPER_ARM].pos.x = joint->targetPos.x + sx;\n'
                          '    sy = 5.0f * slot->bones[BONE_HANDLEBAR].dir.y;\n'
                          '    slot->bones[BONE_LEFT_UPPER_ARM].pos.y = joint->targetPos.y + sy;\n'
                          '    sz = 5.0f * slot->bones[BONE_HANDLEBAR].dir.z;\n'
                          '    slot->bones[BONE_LEFT_UPPER_ARM].pos.z = joint->targetPos.z + sz;\n')],
 't clamp ternary': [('    if ((t = dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * jetSki->forwardDir.z) '
                      '> -0.1f) {\n'
                      '        t = -0.1f;\n'
                      '    }\n',
                      '    t = dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * jetSki->forwardDir.z;\n'
                      '    t = t > -0.1f ? -0.1f : t;\n')],
 't clamp ternary, no pad': [('    if ((t = dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * '
                              'jetSki->forwardDir.z) > -0.1f) {\n'
                              '        t = -0.1f;\n'
                              '    }\n',
                              '    t = dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * '
                              'jetSki->forwardDir.z;\n'
                              '    t = t > -0.1f ? -0.1f : t;\n'),
                             ('    PAD_STACK(4);\n', '')],
 'up clamp ternary': [('    if ((up = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * upZ) < 0.0f) {\n'
                       '        up = 0.0f;\n'
                       '    }\n',
                       '    up = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * upZ;\n'
                       '    up = up < 0.0f ? 0.0f : up;\n')],
 'up clamp ternary, no pad': [('    if ((up = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * upZ) < 0.0f) {\n'
                               '        up = 0.0f;\n'
                               '    }\n',
                               '    up = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * upZ;\n'
                               '    up = up < 0.0f ? 0.0f : up;\n'),
                              ('    PAD_STACK(4);\n', '')],
 'both clamps ternary': [('    if ((t = dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * '
                          'jetSki->forwardDir.z) > -0.1f) {\n'
                          '        t = -0.1f;\n'
                          '    }\n',
                          '    t = dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * jetSki->forwardDir.z;\n'
                          '    t = t > -0.1f ? -0.1f : t;\n'),
                         ('    if ((up = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * upZ) < 0.0f) {\n'
                          '        up = 0.0f;\n'
                          '    }\n',
                          '    up = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * upZ;\n'
                          '    up = up < 0.0f ? 0.0f : up;\n')],
 'both clamps ternary, no pad': [('    if ((t = dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * '
                                  'jetSki->forwardDir.z) > -0.1f) {\n'
                                  '        t = -0.1f;\n'
                                  '    }\n',
                                  '    t = dx * jetSki->forwardDir.x + dy * jetSki->forwardDir.y + dz * '
                                  'jetSki->forwardDir.z;\n'
                                  '    t = t > -0.1f ? -0.1f : t;\n'),
                                 ('    if ((up = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * upZ) < 0.0f) {\n'
                                  '        up = 0.0f;\n'
                                  '    }\n',
                                  '    up = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * upZ;\n'
                                  '    up = up < 0.0f ? 0.0f : up;\n'),
                                 ('    PAD_STACK(4);\n', '')]}

TRIED = {'right leg t': "2026-12-04: 296/23 against the source's 246/12; seeded from an earlier agent's scratch file",
 'fwd ternary': "2026-12-04: 320/203 against the source's 246/12; seeded from an earlier agent's scratch file",
 'lenSq16': "2026-12-04: did not compile against the source's 246/12; seeded from an earlier agent's scratch file",
 'up': "2026-12-04: 296/23 against the source's 246/12; seeded from an earlier agent's scratch file",
 'fwd': "2026-12-04: 296/23 against the source's 246/12; seeded from an earlier agent's scratch file",
 'cx': "2026-12-04: 296/23 against the source's 246/12; seeded from an earlier agent's scratch file",
 'reach div': "2026-12-04: 257/15 against the source's 246/12; seeded from an earlier agent's scratch file",
 'lenSq->cx': "2026-12-04: 289/16 against the source's 246/12; seeded from an earlier agent's scratch file",
 'lenSq->cy': "2026-12-04: 289/16 against the source's 246/12; seeded from an earlier agent's scratch file",
 'lenSq->cz': "2026-12-04: 289/16 against the source's 246/12; seeded from an earlier agent's scratch file",
 'lenSq->up': "2026-12-04: 289/16 against the source's 246/12; seeded from an earlier agent's scratch file",
 'lenSq->fwd': "2026-12-04: 289/16 against the source's 246/12; seeded from an earlier agent's scratch file",
 'lenSq->dx': "2026-12-04: 289/16 against the source's 246/12; seeded from an earlier agent's scratch file",
 'lenSq->dz': "2026-12-04: 289/16 against the source's 246/12; seeded from an earlier agent's scratch file",
 'lenSq->mx': "2026-12-04: 289/16 against the source's 246/12; seeded from an earlier agent's scratch file",
 'lenSq->reach': "2026-12-04: 290/25 against the source's 246/12; seeded from an earlier agent's scratch file",
 'block anim': "2026-12-04: 246/12 against the source's 246/12; seeded from an earlier agent's scratch file",
 'block jsAnim': "2026-12-04: 246/12 against the source's 246/12; seeded from an earlier agent's scratch file",
 'track decl first': "2026-12-04: 246/12 against the source's 246/12; seeded from an earlier agent's scratch file",
 'fwd->cx': "2026-12-04: 254/38 against the source's 246/12; seeded from an earlier agent's scratch file",
 'fwd->cy': "2026-12-05: 252/36 against the source's 244/10",
 'fwd->cz': "2026-12-05: 252/36 against the source's 244/10",
 'fwd->t': "2026-12-04: 202/12 against the source's 246/12; seeded from an earlier agent's scratch file",
 'fwd->lenSq': "2026-12-04: 289/16 against the source's 246/12; seeded from an earlier agent's scratch file",
 'fwd->reach': "2026-12-04: 246/12 against the source's 246/12; seeded from an earlier agent's scratch file",
 'fwd->sx': "2026-12-04: 246/12 against the source's 246/12; seeded from an earlier agent's scratch file",
 'fwd->mx': "2026-12-04: 248/12 against the source's 246/12; seeded from an earlier agent's scratch file",
 'steering store before d: z': "2026-12-05: 234/33 against the source's 244/10",
 'steering store before d: xyz': "2026-12-05: 244/82 against the source's 244/10",
 'steering store before d: yz': "2026-12-05: 232/44 against the source's 244/10",
 'leg cx reach_first': "2026-12-05: 293/11 against the source's 244/10",
 'leg t reach_first': "2026-12-05: 293/11 against the source's 244/10",
 'leg lenSq reach_first': "2026-12-05: 259/17 against the source's 244/10",
 'leg expr twice': "2026-12-05: 247/11 against the source's 244/10",
 'leg expr twice, lenSq kept for sqrt': "2026-12-05: 254/16 against the source's 244/10",
 'leg LenSq inline': "2026-12-05: 298/61 against the source's 244/10",
 'both legs lenSq': "2026-12-05: 257/125 against the source's 244/10",
 'jet ski bones helper anim param': "2026-12-05: 244/10 against the source's 244/10",
 'jet ski bones helper skeleton param': "2026-12-05: 244/10 against the source's 244/10",
 'anim [0] first, inline [1]': "2026-12-05: 252/25 against the source's 244/10",
 'fwd MinF of dot': "2026-12-05: 368/248 against the source's 244/10",
 'fwd MinF of fwd': "2026-12-05: 351/334 against the source's 244/10",
 'fwd and up MinF MaxF of dot': "2026-12-05: 370/256 against the source's 244/10",
 'fwd and up MinF MaxF of var': "2026-12-05: 366/248 against the source's 244/10",
 'fwd clamp ge': "2026-12-05: 245/12 against the source's 244/10",
 'fwd clamp lt rev': "2026-12-05: 245/11 against the source's 244/10",
 'leg cx, reach first': "2026-12-05: 300/18 against the source's 244/10",
 'leg cy, reach first': "2026-12-05: 300/18 against the source's 244/10",
 'leg cz, reach first': "2026-12-05: 300/18 against the source's 244/10",
 'leg dx, reach first': "2026-12-05: 300/18 against the source's 244/10",
 'leg up, reach first': "2026-12-05: 300/18 against the source's 244/10",
 'leg fwd, reach first': "2026-12-05: 300/18 against the source's 244/10",
 'leg dx': "2026-12-05: 296/21 against the source's 244/10",
 'leg cy': "2026-12-05: 296/21 against the source's 244/10",
 'fwd fwd up up leg cz': "2026-12-05: 296/21 against the source's 244/10",
 'fwd fwd up cx leg lenSq': "2026-12-05: 251/17 against the source's 244/10",
 'fwd fwd up cz leg lenSq': "2026-12-05: 251/17 against the source's 244/10",
 'fwd cx up cz leg cy': "2026-12-05: 321/60 against the source's 244/10",
 'fwd t up up leg cx': "2026-12-05: 252/21 against the source's 244/10",
 'fwd t up cx leg lenSq': "2026-12-05: 207/17 against the source's 244/10",
 'pelvis dir in s': "2026-12-07: 106/0 against the source's 150/0; s is the side vector; role reuse (scratch variable "
                    'ruling); fakematch',
 'pelvis dir in d': "2026-12-07: 143/0 against the source's 99/0",
 'upZ decl last': "2026-12-07: 194/0 against the source's 150/0",
 'fwd test plain': "2026-12-07: 153/1 against the source's 150/0",
 'up test plain': "2026-12-07: 153/1 against the source's 150/0",
 'right leg sum before if': "2026-12-07: 159/10 against the source's 150/0",
 'jet ski bones loop down': "2026-12-07: 244/198 against the source's 150/0",
 'pelvis mid in m': "2026-12-07: 99/0 against the source's 99/0",
 'pelvis mid in m interleaved': "2026-12-07: 99/0 against the source's 99/0",
 'pelvis dir scaled in v': "2026-12-07: 147/0 against the source's 99/0",
 'pelvis dir v*t': "2026-12-07: 102/0 against the source's 99/0",
 'pelvis dir in place': "2026-12-07: 163/32 against the source's 99/0",
 'hips sprung right first': "2026-12-07: 133/34 against the source's 99/0",
 'pelvis sum in t': "2026-12-07: 109/9 against the source's 99/0",
 'pelvis dir in c': "2026-12-07: 143/0 against the source's 99/0",
 'pelvis dir in m': "2026-12-07: 152/0 against the source's 99/0",
 'spine in c': "2026-12-07: 99/0 against the source's 99/0",
 'spine in s': "2026-12-07: 99/0 against the source's 99/0",
 'lhand in c': "2026-12-07: 99/0 against the source's 99/0",
 'lhand in m': "2026-12-07: 157/0 against the source's 99/0",
 'lhand in s': "2026-12-07: 99/0 against the source's 99/0",
 'rhand in c': "2026-12-07: 99/0 against the source's 99/0",
 'rhand in m': "2026-12-07: 201/4 against the source's 99/0",
 'rhand in s': "2026-12-07: 99/0 against the source's 99/0",
 'spread in c': "2026-12-07: 99/0 against the source's 99/0",
 'spread in d': "2026-12-07: 99/0 against the source's 99/0",
 'spread in m': "2026-12-07: 99/0 against the source's 99/0",
 'lleg in c': "2026-12-07: 99/0 against the source's 99/0",
 'lleg in d': "2026-12-07: 99/0 against the source's 99/0",
 'lleg in m': "2026-12-07: 99/0 against the source's 99/0",
 'rleg in c': "2026-12-07: 99/0 against the source's 99/0",
 'rleg in d': "2026-12-07: 99/0 against the source's 99/0",
 'rleg in m': "2026-12-07: 99/0 against the source's 99/0",
 'pelvis in new h after dx': "2026-12-07: 142/0 against the source's 99/0",
 'pelvis in new h after dy': "2026-12-07: 142/0 against the source's 99/0",
 'pelvis in new h after dz': "2026-12-07: 142/0 against the source's 99/0",
 'pelvis in new h after mx': "2026-12-07: 142/0 against the source's 99/0",
 'pelvis in new h after my': "2026-12-07: 142/0 against the source's 99/0",
 'pelvis in new h after mz': "2026-12-07: 142/0 against the source's 99/0",
 'pelvis in new h after fwd': "2026-12-07: 142/0 against the source's 99/0",
 'pelvis in new h after up': "2026-12-07: 142/0 against the source's 99/0",
 'pelvis in new h after vx': "2026-12-07: 142/0 against the source's 99/0",
 'pelvis in new h after upZ': "2026-12-07: 142/0 against the source's 99/0",
 'pelvis in new h after vy': "2026-12-07: 142/0 against the source's 99/0",
 'pelvis in new h after vz': "2026-12-07: 142/0 against the source's 99/0",
 'pelvis in new h after t': "2026-12-07: 142/0 against the source's 99/0",
 'pelvis in new h after cx': "2026-12-07: 142/0 against the source's 99/0",
 'pelvis in new h after cy': "2026-12-07: 142/0 against the source's 99/0",
 'pelvis in new h after cz': "2026-12-07: 142/0 against the source's 99/0",
 'pelvis in new h after sx': "2026-12-07: 142/0 against the source's 99/0",
 'pelvis in new h after sy': "2026-12-07: 142/0 against the source's 99/0",
 'pelvis in new h after sz': "2026-12-07: 142/0 against the source's 99/0",
 'pelvis in new h first': "2026-12-07: 142/0 against the source's 99/0",
 'jet ski bones inline [1]': "2026-12-07: 351/26 against the source's 99/0",
 'steering up in t': "2026-12-07: 106/7 against the source's 99/0",
 'steering up in cx': "2026-12-07: 106/7 against the source's 99/0",
 'steering up in sx': "2026-12-07: 106/7 against the source's 99/0",
 'steering up in mx': "2026-12-07: 115/7 against the source's 99/0",
 'upper arm offset assigned inside': "2026-12-10: 6/0 against the source's 19/0; 2026-12-10: nests an assignment to a "
                                     'local in arithmetic; fakematch',
 'steering plain c locals': "2026-12-10: 95/0 against the source's 19/0; 2026-12-10",
 'steering base written twice': "2026-12-10: 35/0 against the source's 19/0; 2026-12-10",
 'steering base nested in c': "2026-12-10: 35/0 against the source's 19/0; 2026-12-10",
 'shoulder dot y x z': "2026-12-10: 20/0 against the source's 19/0; 2026-12-10",
 'print s xyz': "2026-12-16: 42/18 against the source's 19/0; 2026-12-16: f64 prints of the shoulder difference, after "
                "mwcc_whatif's exprprop of sx (19 to 13 reversed alone)",
 'print s x': "2026-12-16: 40/17 against the source's 19/0; 2026-12-16: f64 prints of the shoulder difference, after "
              "mwcc_whatif's exprprop of sx (19 to 13 reversed alone)",
 'print s x after sx': "2026-12-16: 40/16 against the source's 19/0; 2026-12-16: f64 prints of the shoulder "
                       "difference, after mwcc_whatif's exprprop of sx (19 to 13 reversed alone)",
 'print s xy': "2026-12-16: 40/17 against the source's 19/0; 2026-12-16: f64 prints of the shoulder difference, after "
               "mwcc_whatif's exprprop of sx (19 to 13 reversed alone)",
 'print s xz': "2026-12-16: 40/22 against the source's 19/0; 2026-12-16: f64 prints of the shoulder difference, after "
               "mwcc_whatif's exprprop of sx (19 to 13 reversed alone)",
 'stripped print s xyz f32': "2026-12-16: 76/4 against the source's 19/0",
 'stripped print s x f32': "2026-12-16: 76/4 against the source's 19/0",
 'stripped print s x f32 after sz': "2026-12-16: 76/4 against the source's 19/0",
 'upper arm s first operand': "2026-12-16: 19/0 against the source's 19/0",
 'upper arm dir first': "2026-12-16: 19/0 against the source's 19/0",
 'upper arm offsets first': "2026-12-16: 27/13 against the source's 19/0",
 'c inside swap': "2026-12-16: 37/20 against the source's 19/0",
 's before c': "2026-12-16: 19/0 against the source's 19/0",
 'c interleaved': "2026-12-16: 19/0 against the source's 19/0",
 'shoulder dot inline vec': "2026-12-16: 56/37 against the source's 19/0",
 'shoulder dot inline 6': "2026-12-16: 73/54 against the source's 19/0",
 'stripped print s xyz f64': "2026-12-16: 18/0 against the source's 19/0",
 'stripped print s xy f64': "2026-12-16: 18/0 against the source's 19/0",
 'stripped print s xz f64': "2026-12-16: 19/0 against the source's 19/0",
 'stripped print s x f64': "2026-12-16: 13/0 against the source's 19/0; fakematch",
 'stripped print s x f64 after sx': "2026-12-16: 13/0 against the source's 19/0; fakematch",
 'print s xyz f64 + upper arm nested': "2026-12-16: 5/0 against the source's 19/0; fakematch",
 'print s x f64 + upper arm nested': "2026-12-16: 0/0 against the source's 19/0; fakematch",
 'print s x f64 after sx + upper arm nested': "2026-12-16: 0/0 against the source's 19/0; fakematch",
 'print s xy f64 + upper arm nested': "2026-12-16: 5/0 against the source's 19/0; fakematch",
 'print s xz f64 + upper arm nested': "2026-12-16: 6/0 against the source's 19/0; fakematch",
 'hold_track': "2026-12-17: 19/0 against the source's 19/0",
 'hold_track_skfirst': "2026-12-17: 19/0 against the source's 19/0",
 'hold_skfirst': "2026-12-17: 19/0 against the source's 19/0",
 'swap copies in cx cy cz': "2026-12-17: 37/20 against the source's 13/0",
 'swap copies in s': "2026-12-17: 13/0 against the source's 13/0",
 'swap copies in m': "2026-12-17: 13/0 against the source's 13/0",
 'swap copies in d': "2026-12-17: 13/0 against the source's 13/0",
 'swap copies before the test in c': "2026-12-17: 19/0 against the source's 13/0",
 'swap Vec tmp VEC3_SET': "2026-12-17: 67/59 against the source's 13/0",
 'swap Vec tmp struct copy': "2026-12-17: 62/38 against the source's 13/0",
 'ua product twice': "2026-12-17: 21/9 against the source's 13/0",
 'ua product twice d*5': "2026-12-17: 21/9 against the source's 13/0",
 'ua right from left': "2026-12-17: 24/12 against the source's 13/0",
 'ua offsets in v': "2026-12-17: 13/0 against the source's 13/0",
 'ua offsets in d': "2026-12-17: 75/0 against the source's 13/0",
 'ua offsets in m': "2026-12-17: 35/0 against the source's 13/0",
 'ua set then add': "2026-12-17: 130/40 against the source's 13/0",
 'ua left set then +=': "2026-12-17: 30/20 against the source's 13/0",
 'ua targets in v first': "2026-12-17: 15/4 against the source's 13/0",
 'ua targets in v each': "2026-12-17: 13/0 against the source's 13/0",
 'ua targets in m first': "2026-12-17: 34/4 against the source's 13/0",
 'ua targets in m each': "2026-12-17: 31/0 against the source's 13/0",
 'ua targets in d first': "2026-12-17: 74/4 against the source's 13/0",
 'ua targets in d each': "2026-12-17: 71/0 against the source's 13/0",
 'joint left before': "2026-12-17: 19/4 against the source's 13/0",
 'joint left and right': "2026-12-17: 19/4 against the source's 13/0",
 'joint right before': "2026-12-17: 19/4 against the source's 13/0",
 'target left': "2026-12-17: 19/4 against the source's 13/0",
 'target left and right': "2026-12-17: 19/4 against the source's 13/0",
 'dir ptr': "2026-12-17: 25/16 against the source's 13/0",
 'target left after sx': "2026-12-17: 19/4 against the source's 13/0",
 'joint left after sx': "2026-12-17: 19/4 against the source's 13/0",
 't clamp ternary': "2026-12-17: 116/186 against the source's 13/0",
 't clamp ternary, no pad': "2026-12-17: 140/207 against the source's 13/0",
 'up clamp ternary': "2026-12-17: 90/170 against the source's 13/0",
 'up clamp ternary, no pad': "2026-12-17: 114/191 against the source's 13/0",
 'both clamps ternary': "2026-12-17: 135/87 against the source's 13/0",
 'both clamps ternary, no pad': "2026-12-17: 159/108 against the source's 13/0"}
