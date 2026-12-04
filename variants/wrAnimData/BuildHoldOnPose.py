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
              '    vz = mx * jetSki->forwardDir.z;\n')]}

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
 'fwd->cy': "2026-12-04: 254/38 against the source's 246/12; seeded from an earlier agent's scratch file",
 'fwd->cz': "2026-12-04: 254/38 against the source's 246/12; seeded from an earlier agent's scratch file",
 'fwd->t': "2026-12-04: 202/12 against the source's 246/12; seeded from an earlier agent's scratch file",
 'fwd->lenSq': "2026-12-04: 289/16 against the source's 246/12; seeded from an earlier agent's scratch file",
 'fwd->reach': "2026-12-04: 246/12 against the source's 246/12; seeded from an earlier agent's scratch file",
 'fwd->sx': "2026-12-04: 246/12 against the source's 246/12; seeded from an earlier agent's scratch file",
 'fwd->mx': "2026-12-04: 248/12 against the source's 246/12; seeded from an earlier agent's scratch file"}
