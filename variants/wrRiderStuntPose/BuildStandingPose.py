# Spellings tried on wrRiderStuntPose:BuildStandingPose, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'track_inner': [('    s32 track;\n    s32 skeleton', '    s32 skeleton'),
                 ('        track = trackIds[i];\n', '        s32 track = trackIds[i];\n')],
 'i_first': [('    s32 track;\n    s32 skeleton', '    s32 i;\n    s32 track;\n    s32 skeleton'),
             ('    s32 nextFrame;\n    s32 i;\n', '    s32 nextFrame;\n')],
 'lean_mid': [('    lean = jetSki->sideSlipMaybe * lbl_802BCC08[jetSki->character];\n', ''),
              ('    dx = oldX', '    lean = jetSki->sideSlipMaybe * lbl_802BCC08[jetSki->character];\n    dx = oldX')],
 'track_after_i': [('    s32 track;\n', ''), ('    s32 i;\n', '    s32 i;\n    s32 track;\n')],
 'track_last': [('    s32 track;\n', ''), ('    f32 t;\n', '    f32 t;\n    s32 track;\n')],
 'eventFrame s32': [('    u16 eventFrame;\n    f32 oldX;', '    s32 eventFrame;\n    f32 oldX;')],
 's16': [('    AnimFrame* animFrame;\n    s32 nextFrame;\n    s32 i;\n    u16 eventFrame;\n',
          '    AnimFrame* animFrame;\n    s16 nextFrame;\n    s32 i;\n    u16 eventFrame;\n')],
 'web all': [('    if (t <= 1.0f && animData->tracks[BONE_ABDOMEN] != NULL) {\n'
              '        animFrame = &animData->tracks[BONE_ABDOMEN]->frames[frame];\n'
              '        JetSkiLocalToWorldForAnimation(jetSki, animFrame, &full);\n'
              '        AnimFrameLocalToWorldYawOnly(jetSki, animFrame, &yawOnly);\n'
              '        LerpBoneFrame(&slot->bones[BONE_ABDOMEN], &full, &yawOnly, weight);\n'
              '    }\n',
              '    track = BONE_ABDOMEN;\n'
              '    if (t <= 1.0f && animData->tracks[track] != NULL) {\n'
              '        animFrame = &animData->tracks[track]->frames[frame];\n'
              '        JetSkiLocalToWorldForAnimation(jetSki, animFrame, &full);\n'
              '        AnimFrameLocalToWorldYawOnly(jetSki, animFrame, &yawOnly);\n'
              '        LerpBoneFrame(&slot->bones[track], &full, &yawOnly, weight);\n'
              '    }\n')],
 'web cond': [('    if (t <= 1.0f && animData->tracks[BONE_ABDOMEN] != NULL) {\n'
               '        animFrame = &animData->tracks[BONE_ABDOMEN]->frames[frame];\n'
               '        JetSkiLocalToWorldForAnimation(jetSki, animFrame, &full);\n'
               '        AnimFrameLocalToWorldYawOnly(jetSki, animFrame, &yawOnly);\n'
               '        LerpBoneFrame(&slot->bones[BONE_ABDOMEN], &full, &yawOnly, weight);\n'
               '    }\n',
               '    track = BONE_ABDOMEN;\n'
               '    if (t <= 1.0f && animData->tracks[track] != NULL) {\n'
               '        animFrame = &animData->tracks[BONE_ABDOMEN]->frames[frame];\n'
               '        JetSkiLocalToWorldForAnimation(jetSki, animFrame, &full);\n'
               '        AnimFrameLocalToWorldYawOnly(jetSki, animFrame, &yawOnly);\n'
               '        LerpBoneFrame(&slot->bones[BONE_ABDOMEN], &full, &yawOnly, weight);\n'
               '    }\n')],
 'web two': [('    if (t <= 1.0f && animData->tracks[BONE_ABDOMEN] != NULL) {\n'
              '        animFrame = &animData->tracks[BONE_ABDOMEN]->frames[frame];\n'
              '        JetSkiLocalToWorldForAnimation(jetSki, animFrame, &full);\n'
              '        AnimFrameLocalToWorldYawOnly(jetSki, animFrame, &yawOnly);\n'
              '        LerpBoneFrame(&slot->bones[BONE_ABDOMEN], &full, &yawOnly, weight);\n'
              '    }\n',
              '    track = BONE_ABDOMEN;\n'
              '    if (t <= 1.0f && animData->tracks[track] != NULL) {\n'
              '        animFrame = &animData->tracks[track]->frames[frame];\n'
              '        JetSkiLocalToWorldForAnimation(jetSki, animFrame, &full);\n'
              '        AnimFrameLocalToWorldYawOnly(jetSki, animFrame, &yawOnly);\n'
              '        LerpBoneFrame(&slot->bones[BONE_ABDOMEN], &full, &yawOnly, weight);\n'
              '    }\n')],
 'b3 track': [('    if (t <= 1.0f && animData->tracks[BONE_ABDOMEN] != NULL) {\n'
               '        animFrame = &animData->tracks[BONE_ABDOMEN]->frames[frame];\n'
               '        JetSkiLocalToWorldForAnimation(jetSki, animFrame, &full2);\n'
               '        AnimFrameLocalToWorldYawOnly(jetSki, animFrame, &yawOnly2);\n'
               '        LerpBoneFrame(&slot->bones[BONE_ABDOMEN], &full2, &yawOnly2, 0.5f * weight);',
               '    track = BONE_ABDOMEN;\n'
               '    if (t <= 1.0f && animData->tracks[track] != NULL) {\n'
               '        animFrame = &animData->tracks[track]->frames[frame];\n'
               '        JetSkiLocalToWorldForAnimation(jetSki, animFrame, &full2);\n'
               '        AnimFrameLocalToWorldYawOnly(jetSki, animFrame, &yawOnly2);\n'
               '        LerpBoneFrame(&slot->bones[track], &full2, &yawOnly2, 0.5f * weight);')],
 'pelvis_steps_plus': [('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                        '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                        '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                        'jetSki->upDir.z));\n',
                        '    pelvis.x = jetSki->position.x + k * jetSki->upDir.x;\n'
                        '    pelvis.y = jetSki->position.y + k * jetSki->upDir.y;\n'
                        '    pelvis.z = jetSki->position.z + k * jetSki->upDir.z;\n'
                        '    pelvis.x = lean * jetSki->leftDir.x + pelvis.x;\n'
                        '    pelvis.y = lean * jetSki->leftDir.y + pelvis.y;\n'
                        '    pelvis.z = lean * jetSki->leftDir.z + pelvis.z;\n'
                        '    pelvis.x = dx + pelvis.x;\n'
                        '    pelvis.y = dy + pelvis.y;\n'
                        '    pelvis.z = dz + pelvis.z;\n')],
 'pelvis_steps_inc': [('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                       '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                       '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n',
                       '    pelvis.x = jetSki->position.x + k * jetSki->upDir.x;\n'
                       '    pelvis.y = jetSki->position.y + k * jetSki->upDir.y;\n'
                       '    pelvis.z = jetSki->position.z + k * jetSki->upDir.z;\n'
                       '    pelvis.x += lean * jetSki->leftDir.x;\n'
                       '    pelvis.y += lean * jetSki->leftDir.y;\n'
                       '    pelvis.z += lean * jetSki->leftDir.z;\n'
                       '    pelvis.x += dx;\n'
                       '    pelvis.y += dy;\n'
                       '    pelvis.z += dz;\n')],
 'pelvis_interleave': [('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                        '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                        '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                        'jetSki->upDir.z));\n',
                        '    pelvis.x = jetSki->position.x + k * jetSki->upDir.x;\n'
                        '    pelvis.x = lean * jetSki->leftDir.x + pelvis.x;\n'
                        '    pelvis.x = dx + pelvis.x;\n'
                        '    pelvis.y = jetSki->position.y + k * jetSki->upDir.y;\n'
                        '    pelvis.y = lean * jetSki->leftDir.y + pelvis.y;\n'
                        '    pelvis.y = dy + pelvis.y;\n'
                        '    pelvis.z = jetSki->position.z + k * jetSki->upDir.z;\n'
                        '    pelvis.z = lean * jetSki->leftDir.z + pelvis.z;\n'
                        '    pelvis.z = dz + pelvis.z;\n')],
 'lean_after_k': [('    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                   '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                   '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                   '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                   '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                   '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n')],
 'after_legs_oldX': [('    OrthonormalizeBoneFrame(&slot->bones[BONE_RIGHT_SHIN]);\n\n    // Around the event',
                      '    OrthonormalizeBoneFrame(&slot->bones[BONE_RIGHT_SHIN]);\n'
                      '    DEBUG_PRINT("%d\\n", (int)oldX);\n'
                      '\n'
                      '    // Around the event')],
 'between_ik_oldX': [('    SolveTwoBoneIkMaybe(&slot->bones[BONE_RIGHT_SHIN].pos.x',
                      '    DEBUG_PRINT("%d\\n", (int)oldX);\n'
                      '    SolveTwoBoneIkMaybe(&slot->bones[BONE_RIGHT_SHIN].pos.x')],
 'after_legs_oldY': [('    OrthonormalizeBoneFrame(&slot->bones[BONE_RIGHT_SHIN]);\n\n    // Around the event',
                      '    OrthonormalizeBoneFrame(&slot->bones[BONE_RIGHT_SHIN]);\n'
                      '    DEBUG_PRINT("%d\\n", (int)oldY);\n'
                      '\n'
                      '    // Around the event')],
 'between_ik_oldY': [('    SolveTwoBoneIkMaybe(&slot->bones[BONE_RIGHT_SHIN].pos.x',
                      '    DEBUG_PRINT("%d\\n", (int)oldY);\n'
                      '    SolveTwoBoneIkMaybe(&slot->bones[BONE_RIGHT_SHIN].pos.x')],
 'after_legs_oldZ': [('    OrthonormalizeBoneFrame(&slot->bones[BONE_RIGHT_SHIN]);\n\n    // Around the event',
                      '    OrthonormalizeBoneFrame(&slot->bones[BONE_RIGHT_SHIN]);\n'
                      '    DEBUG_PRINT("%d\\n", (int)oldZ);\n'
                      '\n'
                      '    // Around the event')],
 'between_ik_oldZ': [('    SolveTwoBoneIkMaybe(&slot->bones[BONE_RIGHT_SHIN].pos.x',
                      '    DEBUG_PRINT("%d\\n", (int)oldZ);\n'
                      '    SolveTwoBoneIkMaybe(&slot->bones[BONE_RIGHT_SHIN].pos.x')],
 'after_legs_dx': [('    OrthonormalizeBoneFrame(&slot->bones[BONE_RIGHT_SHIN]);\n\n    // Around the event',
                    '    OrthonormalizeBoneFrame(&slot->bones[BONE_RIGHT_SHIN]);\n'
                    '    DEBUG_PRINT("%d\\n", (int)dx);\n'
                    '\n'
                    '    // Around the event')],
 'between_ik_dx': [('    SolveTwoBoneIkMaybe(&slot->bones[BONE_RIGHT_SHIN].pos.x',
                    '    DEBUG_PRINT("%d\\n", (int)dx);\n    SolveTwoBoneIkMaybe(&slot->bones[BONE_RIGHT_SHIN].pos.x')],
 'after_legs_lean': [('    OrthonormalizeBoneFrame(&slot->bones[BONE_RIGHT_SHIN]);\n\n    // Around the event',
                      '    OrthonormalizeBoneFrame(&slot->bones[BONE_RIGHT_SHIN]);\n'
                      '    DEBUG_PRINT("%d\\n", (int)lean);\n'
                      '\n'
                      '    // Around the event')],
 'between_ik_lean': [('    SolveTwoBoneIkMaybe(&slot->bones[BONE_RIGHT_SHIN].pos.x',
                      '    DEBUG_PRINT("%d\\n", (int)lean);\n'
                      '    SolveTwoBoneIkMaybe(&slot->bones[BONE_RIGHT_SHIN].pos.x')],
 'after_legs_k': [('    OrthonormalizeBoneFrame(&slot->bones[BONE_RIGHT_SHIN]);\n\n    // Around the event',
                   '    OrthonormalizeBoneFrame(&slot->bones[BONE_RIGHT_SHIN]);\n'
                   '    DEBUG_PRINT("%d\\n", (int)k);\n'
                   '\n'
                   '    // Around the event')],
 'between_ik_k': [('    SolveTwoBoneIkMaybe(&slot->bones[BONE_RIGHT_SHIN].pos.x',
                   '    DEBUG_PRINT("%d\\n", (int)k);\n    SolveTwoBoneIkMaybe(&slot->bones[BONE_RIGHT_SHIN].pos.x')],
 'none': [('        DEBUG_PRINT("track %d\\n", (int)track);\n', '')],
 'tracks_ptr': [('        DEBUG_PRINT("track %d\\n", (int)track);\n',
                 '        DEBUG_PRINT("track %d %p\\n", (int)track, animData->tracks[track]);\n')],
 'tracks_only': [('        DEBUG_PRINT("track %d\\n", (int)track);\n',
                  '        DEBUG_PRINT("track %p\\n", animData->tracks[track]);\n')],
 'frames': [('        DEBUG_PRINT("track %d\\n", (int)track);\n',
             '        DEBUG_PRINT("frames %p\\n", animData->tracks[track]->frames);\n')],
 'trackIds': [('        DEBUG_PRINT("track %d\\n", (int)track);\n',
               '        DEBUG_PRINT("track %d\\n", trackIds[i]);\n')],
 'numFrames': [('        DEBUG_PRINT("track %d\\n", (int)track);\n',
                '        DEBUG_PRINT("track %d\\n", animData->tracks[track]->numFrames);\n')],
 'void': [('        DEBUG_PRINT("track %d\\n", (int)track);\n', '        DEBUG_PRINT("track %d\\n", (void)track);\n')],
 'lean_after_k+steps': [('    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                         '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                         '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                         '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                         '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                         '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'),
                        ('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                         'jetSki->upDir.x));\n'
                         '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                         'jetSki->upDir.y));\n'
                         '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                         'jetSki->upDir.z));\n',
                         '    pelvis.x = jetSki->position.x + k * jetSki->upDir.x;\n'
                         '    pelvis.y = jetSki->position.y + k * jetSki->upDir.y;\n'
                         '    pelvis.z = jetSki->position.z + k * jetSki->upDir.z;\n'
                         '    pelvis.x = lean * jetSki->leftDir.x + pelvis.x;\n'
                         '    pelvis.y = lean * jetSki->leftDir.y + pelvis.y;\n'
                         '    pelvis.z = lean * jetSki->leftDir.z + pelvis.z;\n'
                         '    pelvis.x = dx + pelvis.x;\n'
                         '    pelvis.y = dy + pelvis.y;\n'
                         '    pelvis.z = dz + pelvis.z;\n')],
 'lean_first': [('    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n', ''),
                ('    oldX = slot->bones[BONE_PELVIS].pos.x;\n',
                 '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                 '    oldX = slot->bones[BONE_PELVIS].pos.x;\n')],
 'lean_decl_first': [('    f32 lean;\n', ''), ('    f32 oldX;\n', '    f32 lean;\n    f32 oldX;\n')],
 'k_lean_decl_first': [('    f32 lean;\n', ''),
                       ('    f32 k;\n', ''),
                       ('    f32 oldX;\n', '    f32 k;\n    f32 lean;\n    f32 oldX;\n')],
 'vecold_after_pelvis': [('    f32 oldX;\n', ''),
                         ('    f32 oldZ;\n', ''),
                         ('    f32 oldY;\n', ''),
                         ("    Vec pelvis; // the pelvis's new position\n",
                          "    Vec pelvis; // the pelvis's new position\n    Vec old;\n"),
                         ('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                          '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                          '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n',
                          '    old.x = slot->bones[BONE_PELVIS].pos.x;\n'
                          '    old.y = slot->bones[BONE_PELVIS].pos.y;\n'
                          '    old.z = slot->bones[BONE_PELVIS].pos.z;\n'),
                         ('    dx = oldX - jetSki->position.x;\n'
                          '    dy = oldY - jetSki->position.y;\n'
                          '    dz = oldZ - jetSki->position.z;\n',
                          '    dx = old.x - jetSki->position.x;\n'
                          '    dy = old.y - jetSki->position.y;\n'
                          '    dz = old.z - jetSki->position.z;\n'),
                         ('    moveX = pelvis.x - oldX;\n    moveY = pelvis.y - oldY;\n    moveZ = pelvis.z - oldZ;\n',
                          '    moveX = pelvis.x - old.x;\n'
                          '    moveY = pelvis.y - old.y;\n'
                          '    moveZ = pelvis.z - old.z;\n')],
 'vecold_after_pelvis+lk': [('    f32 oldX;\n', ''),
                            ('    f32 oldZ;\n', ''),
                            ('    f32 oldY;\n', ''),
                            ("    Vec pelvis; // the pelvis's new position\n",
                             "    Vec pelvis; // the pelvis's new position\n    Vec old;\n"),
                            ('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                             '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                             '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n',
                             '    old.x = slot->bones[BONE_PELVIS].pos.x;\n'
                             '    old.y = slot->bones[BONE_PELVIS].pos.y;\n'
                             '    old.z = slot->bones[BONE_PELVIS].pos.z;\n'),
                            ('    dx = oldX - jetSki->position.x;\n'
                             '    dy = oldY - jetSki->position.y;\n'
                             '    dz = oldZ - jetSki->position.z;\n',
                             '    dx = old.x - jetSki->position.x;\n'
                             '    dy = old.y - jetSki->position.y;\n'
                             '    dz = old.z - jetSki->position.z;\n'),
                            ('    moveX = pelvis.x - oldX;\n'
                             '    moveY = pelvis.y - oldY;\n'
                             '    moveZ = pelvis.z - oldZ;\n',
                             '    moveX = pelvis.x - old.x;\n'
                             '    moveY = pelvis.y - old.y;\n'
                             '    moveZ = pelvis.z - old.z;\n'),
                            ('    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                             '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                             '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                             '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                             '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                             '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n')],
 'vecold_after_pelvis_end': [('    f32 oldX;\n', ''),
                             ('    f32 oldZ;\n', ''),
                             ('    f32 oldY;\n', ''),
                             ('    f32 t;\n', '    f32 t;\n    Vec old;\n'),
                             ('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                              '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                              '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n',
                              '    old.x = slot->bones[BONE_PELVIS].pos.x;\n'
                              '    old.y = slot->bones[BONE_PELVIS].pos.y;\n'
                              '    old.z = slot->bones[BONE_PELVIS].pos.z;\n'),
                             ('    dx = oldX - jetSki->position.x;\n'
                              '    dy = oldY - jetSki->position.y;\n'
                              '    dz = oldZ - jetSki->position.z;\n',
                              '    dx = old.x - jetSki->position.x;\n'
                              '    dy = old.y - jetSki->position.y;\n'
                              '    dz = old.z - jetSki->position.z;\n'),
                             ('    moveX = pelvis.x - oldX;\n'
                              '    moveY = pelvis.y - oldY;\n'
                              '    moveZ = pelvis.z - oldZ;\n',
                              '    moveX = pelvis.x - old.x;\n'
                              '    moveY = pelvis.y - old.y;\n'
                              '    moveZ = pelvis.z - old.z;\n')],
 'vecold_before_pelvis': [('    f32 oldX;\n', ''),
                          ('    f32 oldZ;\n', ''),
                          ('    f32 oldY;\n', ''),
                          ("    Vec pelvis; // the pelvis's new position\n",
                           "    Vec old;\n    Vec pelvis; // the pelvis's new position\n"),
                          ('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                           '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                           '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n',
                           '    old.x = slot->bones[BONE_PELVIS].pos.x;\n'
                           '    old.y = slot->bones[BONE_PELVIS].pos.y;\n'
                           '    old.z = slot->bones[BONE_PELVIS].pos.z;\n'),
                          ('    dx = oldX - jetSki->position.x;\n'
                           '    dy = oldY - jetSki->position.y;\n'
                           '    dz = oldZ - jetSki->position.z;\n',
                           '    dx = old.x - jetSki->position.x;\n'
                           '    dy = old.y - jetSki->position.y;\n'
                           '    dz = old.z - jetSki->position.z;\n'),
                          ('    moveX = pelvis.x - oldX;\n    moveY = pelvis.y - oldY;\n    moveZ = pelvis.z - oldZ;\n',
                           '    moveX = pelvis.x - old.x;\n'
                           '    moveY = pelvis.y - old.y;\n'
                           '    moveZ = pelvis.z - old.z;\n')],
 'vecold_before_pelvis+lk': [('    f32 oldX;\n', ''),
                             ('    f32 oldZ;\n', ''),
                             ('    f32 oldY;\n', ''),
                             ("    Vec pelvis; // the pelvis's new position\n",
                              "    Vec old;\n    Vec pelvis; // the pelvis's new position\n"),
                             ('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                              '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                              '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n',
                              '    old.x = slot->bones[BONE_PELVIS].pos.x;\n'
                              '    old.y = slot->bones[BONE_PELVIS].pos.y;\n'
                              '    old.z = slot->bones[BONE_PELVIS].pos.z;\n'),
                             ('    dx = oldX - jetSki->position.x;\n'
                              '    dy = oldY - jetSki->position.y;\n'
                              '    dz = oldZ - jetSki->position.z;\n',
                              '    dx = old.x - jetSki->position.x;\n'
                              '    dy = old.y - jetSki->position.y;\n'
                              '    dz = old.z - jetSki->position.z;\n'),
                             ('    moveX = pelvis.x - oldX;\n'
                              '    moveY = pelvis.y - oldY;\n'
                              '    moveZ = pelvis.z - oldZ;\n',
                              '    moveX = pelvis.x - old.x;\n'
                              '    moveY = pelvis.y - old.y;\n'
                              '    moveZ = pelvis.z - old.z;\n'),
                             ('    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                              '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                              '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                              '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                              '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                              '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n')],
 'k_from_dot_mul': [('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                     '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                     '    k = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z;\n'
                     '    k *= 0.9f * jetSki->riderVertSwayRatio - 0.9f;\n')],
 'k_from_dot': [('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                 '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                 '    k = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z;\n'
                 '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) * k;\n')],
 'moveX_before_stores': [('    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                          '    moveX = pelvis.x - oldX;\n'
                          '    moveY = pelvis.y - oldY;\n'
                          '    moveZ = pelvis.z - oldZ;\n'
                          '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n',
                          '    moveX = pelvis.x - oldX;\n'
                          '    moveY = pelvis.y - oldY;\n'
                          '    moveZ = pelvis.z - oldZ;\n'
                          '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                          '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n')],
 'cse_oldY+early': [('    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                     '    moveX = pelvis.x - oldX;\n'
                     '    moveY = pelvis.y - oldY;\n'
                     '    moveZ = pelvis.z - oldZ;\n'
                     '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n',
                     '    moveX = pelvis.x - oldX;\n'
                     '    moveY = pelvis.y - oldY;\n'
                     '    moveZ = pelvis.z - oldZ;\n'
                     '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                     '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'),
                    ('    oldY = slot->bones[BONE_PELVIS].pos.y;\n', ''),
                    ('    dy = oldY - jetSki->position.y;',
                     '    dy = slot->bones[BONE_PELVIS].pos.y - jetSki->position.y;'),
                    ('    moveY = pelvis.y - oldY;', '    moveY = pelvis.y - slot->bones[BONE_PELVIS].pos.y;')],
 'cse_oldZ+early': [('    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                     '    moveX = pelvis.x - oldX;\n'
                     '    moveY = pelvis.y - oldY;\n'
                     '    moveZ = pelvis.z - oldZ;\n'
                     '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n',
                     '    moveX = pelvis.x - oldX;\n'
                     '    moveY = pelvis.y - oldY;\n'
                     '    moveZ = pelvis.z - oldZ;\n'
                     '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                     '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'),
                    ('    oldZ = slot->bones[BONE_PELVIS].pos.z;\n', ''),
                    ('    dz = oldZ - jetSki->position.z;',
                     '    dz = slot->bones[BONE_PELVIS].pos.z - jetSki->position.z;'),
                    ('    moveZ = pelvis.z - oldZ;', '    moveZ = pelvis.z - slot->bones[BONE_PELVIS].pos.z;')],
 'cse_oldYZ+early': [('    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                      '    moveX = pelvis.x - oldX;\n'
                      '    moveY = pelvis.y - oldY;\n'
                      '    moveZ = pelvis.z - oldZ;\n'
                      '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n',
                      '    moveX = pelvis.x - oldX;\n'
                      '    moveY = pelvis.y - oldY;\n'
                      '    moveZ = pelvis.z - oldZ;\n'
                      '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                      '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'),
                     ('    oldY = slot->bones[BONE_PELVIS].pos.y;\n', ''),
                     ('    dy = oldY - jetSki->position.y;',
                      '    dy = slot->bones[BONE_PELVIS].pos.y - jetSki->position.y;'),
                     ('    moveY = pelvis.y - oldY;', '    moveY = pelvis.y - slot->bones[BONE_PELVIS].pos.y;'),
                     ('    oldZ = slot->bones[BONE_PELVIS].pos.z;\n', ''),
                     ('    dz = oldZ - jetSki->position.z;',
                      '    dz = slot->bones[BONE_PELVIS].pos.z - jetSki->position.z;'),
                     ('    moveZ = pelvis.z - oldZ;', '    moveZ = pelvis.z - slot->bones[BONE_PELVIS].pos.z;')],
 'cse_oldX+early': [('    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                     '    moveX = pelvis.x - oldX;\n'
                     '    moveY = pelvis.y - oldY;\n'
                     '    moveZ = pelvis.z - oldZ;\n'
                     '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n',
                     '    moveX = pelvis.x - oldX;\n'
                     '    moveY = pelvis.y - oldY;\n'
                     '    moveZ = pelvis.z - oldZ;\n'
                     '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                     '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'),
                    ('    oldX = slot->bones[BONE_PELVIS].pos.x;\n', ''),
                    ('    dx = oldX - jetSki->position.x;',
                     '    dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;'),
                    ('    moveX = pelvis.x - oldX;', '    moveX = pelvis.x - slot->bones[BONE_PELVIS].pos.x;')],
 'cse_oldXY+early': [('    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                      '    moveX = pelvis.x - oldX;\n'
                      '    moveY = pelvis.y - oldY;\n'
                      '    moveZ = pelvis.z - oldZ;\n'
                      '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n',
                      '    moveX = pelvis.x - oldX;\n'
                      '    moveY = pelvis.y - oldY;\n'
                      '    moveZ = pelvis.z - oldZ;\n'
                      '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                      '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'),
                     ('    oldX = slot->bones[BONE_PELVIS].pos.x;\n', ''),
                     ('    dx = oldX - jetSki->position.x;',
                      '    dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;'),
                     ('    moveX = pelvis.x - oldX;', '    moveX = pelvis.x - slot->bones[BONE_PELVIS].pos.x;'),
                     ('    oldY = slot->bones[BONE_PELVIS].pos.y;\n', ''),
                     ('    dy = oldY - jetSki->position.y;',
                      '    dy = slot->bones[BONE_PELVIS].pos.y - jetSki->position.y;'),
                     ('    moveY = pelvis.y - oldY;', '    moveY = pelvis.y - slot->bones[BONE_PELVIS].pos.y;')],
 'cse_oldXZ+early': [('    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                      '    moveX = pelvis.x - oldX;\n'
                      '    moveY = pelvis.y - oldY;\n'
                      '    moveZ = pelvis.z - oldZ;\n'
                      '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n',
                      '    moveX = pelvis.x - oldX;\n'
                      '    moveY = pelvis.y - oldY;\n'
                      '    moveZ = pelvis.z - oldZ;\n'
                      '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                      '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'),
                     ('    oldX = slot->bones[BONE_PELVIS].pos.x;\n', ''),
                     ('    dx = oldX - jetSki->position.x;',
                      '    dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;'),
                     ('    moveX = pelvis.x - oldX;', '    moveX = pelvis.x - slot->bones[BONE_PELVIS].pos.x;'),
                     ('    oldZ = slot->bones[BONE_PELVIS].pos.z;\n', ''),
                     ('    dz = oldZ - jetSki->position.z;',
                      '    dz = slot->bones[BONE_PELVIS].pos.z - jetSki->position.z;'),
                     ('    moveZ = pelvis.z - oldZ;', '    moveZ = pelvis.z - slot->bones[BONE_PELVIS].pos.z;')],
 'lean_before_k': [('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                    '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                    '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n',
                    '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                    '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                    '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n')],
 'oldX_cse_only': [('    f32 oldX;\n', ''),
                   ('    oldX = slot->bones[BONE_PELVIS].pos.x;\n', ''),
                   ('    dx = oldX - jetSki->position.x;',
                    '    dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;'),
                   ('    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n    moveX = pelvis.x - oldX;\n',
                    '    moveX = pelvis.x - slot->bones[BONE_PELVIS].pos.x;\n'
                    '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n')],
 'bones_plus_165': [('AnimFrameLocalToWorldYawOnly(jetSki, animFrame, &slot->bones[track]);',
                     'AnimFrameLocalToWorldYawOnly(jetSki, animFrame, slot->bones + track);')],
 'bones_plus_166': [('LerpBoneFrame(&slot->bones[track], &trackFull', 'LerpBoneFrame(slot->bones + track, &trackFull')],
 'move_after_stores': [('    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                        '    moveX = pelvis.x - oldX;\n'
                        '    moveY = pelvis.y - oldY;\n'
                        '    moveZ = pelvis.z - oldZ;\n'
                        '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                        '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n',
                        '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                        '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                        '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n'
                        '    moveX = pelvis.x - oldX;\n'
                        '    moveY = pelvis.y - oldY;\n'
                        '    moveZ = pelvis.z - oldZ;\n')],
 'oldX_decl_late': [('    f32 oldX;\n', ''), ('    f32 t;\n', '    f32 t;\n    f32 oldX;\n')],
 'weight_late_inline_first': [('    weight = 0.75f * (1.0f - t);\n', ''),
                              ('        LerpBoneFrame(&slot->bones[BONE_ABDOMEN], &full, &yawOnly, weight);\n',
                               '        LerpBoneFrame(&slot->bones[BONE_ABDOMEN], &full, &yawOnly, 0.75f * (1.0f - '
                               't));\n'),
                              ('    numTracks = 5;\n', '    numTracks = 5;\n    weight = 0.75f * (1.0f - t);\n')],
 'weight_late_inline_first_b': [('    weight = 0.75f * (1.0f - t);\n', ''),
                                ('        LerpBoneFrame(&slot->bones[BONE_ABDOMEN], &full, &yawOnly, weight);\n',
                                 '        LerpBoneFrame(&slot->bones[BONE_ABDOMEN], &full, &yawOnly, 0.75f * (1.0f - '
                                 't));\n'),
                                ('    numTracks = 5;\n', '    weight = 0.75f * (1.0f - t);\n    numTracks = 5;\n')],
 'both_inline': [('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                  '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                  ''),
                 ('    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n', ''),
                 ('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n',
                  '    pelvis.x = dx + ((jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character]) * '
                  'jetSki->leftDir.x + (jetSki->position.x + ((0.9f * jetSki->riderVertSwayRatio - 0.9f) * (dx * '
                  'jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z)) * jetSki->upDir.x));\n'),
                 ('    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n',
                  '    pelvis.y = dy + ((jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character]) * '
                  'jetSki->leftDir.y + (jetSki->position.y + ((0.9f * jetSki->riderVertSwayRatio - 0.9f) * (dx * '
                  'jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z)) * jetSki->upDir.y));\n'),
                 ('    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n',
                  '    pelvis.z = dz + ((jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character]) * '
                  'jetSki->leftDir.z + (jetSki->position.z + ((0.9f * jetSki->riderVertSwayRatio - 0.9f) * (dx * '
                  'jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z)) * jetSki->upDir.z));\n')],
 'both_inline_rev': [('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                      '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                      ''),
                     ('    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n', ''),
                     ('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n',
                      '    pelvis.x = dx + (jetSki->leftDir.x * (jetSki->sideSlipMaybe * '
                      'StandingSlipLean[jetSki->character]) + (jetSki->position.x + jetSki->upDir.x * ((0.9f * '
                      'jetSki->riderVertSwayRatio - 0.9f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                      'jetSki->upDir.z))));\n'),
                     ('    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n',
                      '    pelvis.y = dy + (jetSki->leftDir.y * (jetSki->sideSlipMaybe * '
                      'StandingSlipLean[jetSki->character]) + (jetSki->position.y + jetSki->upDir.y * ((0.9f * '
                      'jetSki->riderVertSwayRatio - 0.9f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                      'jetSki->upDir.z))));\n'),
                     ('    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n',
                      '    pelvis.z = dz + (jetSki->leftDir.z * (jetSki->sideSlipMaybe * '
                      'StandingSlipLean[jetSki->character]) + (jetSki->position.z + jetSki->upDir.z * ((0.9f * '
                      'jetSki->riderVertSwayRatio - 0.9f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                      'jetSki->upDir.z))));\n')],
 'coord_helper': [('s32 BuildStandingPose(',
                   'static inline f32 PelvisCoord(f32 d, f32 lean, f32 left, f32 pos, f32 k, f32 up) {\n'
                   '    return d + (lean * left + (pos + k * up));\n'
                   '}\n'
                   '\n'
                   's32 BuildStandingPose('),
                  ('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                   '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                   '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n',
                   '    pelvis.x = PelvisCoord(dx, lean, jetSki->leftDir.x, jetSki->position.x, k, jetSki->upDir.x);\n'
                   '    pelvis.y = PelvisCoord(dy, lean, jetSki->leftDir.y, jetSki->position.y, k, jetSki->upDir.y);\n'
                   '    pelvis.z = PelvisCoord(dz, lean, jetSki->leftDir.z, jetSki->position.z, k, '
                   'jetSki->upDir.z);\n')],
 'dot+lean': [('s32 BuildStandingPose(',
               'static inline f32 Dot3(f32 x, f32 y, f32 z, Vec* v) {\n'
               '    return x * v->x + y * v->y + z * v->z;\n'
               '}\n'
               '\n'
               'static inline f32 SlipLean(JetSki* jetSki) {\n'
               '    return jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
               '}\n'
               '\n'
               's32 BuildStandingPose('),
              ('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
               '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
               '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) * Dot3(dx, dy, dz, &jetSki->upDir);\n'),
              ('    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n',
               '    lean = SlipLean(jetSki);\n')],
 'dot_helper': [('s32 BuildStandingPose(',
                 'static inline f32 Dot3(f32 x, f32 y, f32 z, Vec* v) {\n'
                 '    return x * v->x + y * v->y + z * v->z;\n'
                 '}\n'
                 '\n'
                 's32 BuildStandingPose('),
                ('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                 '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                 '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) * Dot3(dx, dy, dz, &jetSki->upDir);\n')],
 'dot_helper2': [('s32 BuildStandingPose(',
                  'static inline f32 Dot3(f32 x, f32 y, f32 z, f32 vx, f32 vy, f32 vz) {\n'
                  '    return x * vx + y * vy + z * vz;\n'
                  '}\n'
                  '\n'
                  's32 BuildStandingPose('),
                 ('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                  '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                  '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) * Dot3(dx, dy, dz, jetSki->upDir.x, '
                  'jetSki->upDir.y, jetSki->upDir.z);\n')],
 'height+lean': [('s32 BuildStandingPose(',
                  'static inline f32 Height(JetSki* jetSki, f32 dx, f32 dy, f32 dz) {\n'
                  '    return (0.9f * jetSki->riderVertSwayRatio - 0.9f) * (dx * jetSki->upDir.x + dy * '
                  'jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                  '}\n'
                  '\n'
                  'static inline f32 SlipLean(JetSki* jetSki) {\n'
                  '    return jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                  '}\n'
                  '\n'
                  's32 BuildStandingPose('),
                 ('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                  '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                  '    k = Height(jetSki, dx, dy, dz);\n'),
                 ('    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n',
                  '    lean = SlipLean(jetSki);\n')],
 'height_helper': [('s32 BuildStandingPose(',
                    'static inline f32 Height(JetSki* jetSki, f32 dx, f32 dy, f32 dz) {\n'
                    '    return (0.9f * jetSki->riderVertSwayRatio - 0.9f) * (dx * jetSki->upDir.x + dy * '
                    'jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                    '}\n'
                    '\n'
                    's32 BuildStandingPose('),
                   ('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                    '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                    '    k = Height(jetSki, dx, dy, dz);\n')],
 'height_inline_use': [('s32 BuildStandingPose(',
                        'static inline f32 Height(JetSki* jetSki, f32 dx, f32 dy, f32 dz) {\n'
                        '    return (0.9f * jetSki->riderVertSwayRatio - 0.9f) * (dx * jetSki->upDir.x + dy * '
                        'jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                        '}\n'
                        '\n'
                        's32 BuildStandingPose('),
                       ('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                        '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                        ''),
                       ('    f32 k;\n', ''),
                       ('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                        'jetSki->upDir.x));\n',
                        '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + Height(jetSki, dx, dy, '
                        'dz) * jetSki->upDir.x));\n'),
                       ('    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                        'jetSki->upDir.y));\n',
                        '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + Height(jetSki, dx, dy, '
                        'dz) * jetSki->upDir.y));\n'),
                       ('    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                        'jetSki->upDir.z));\n',
                        '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + Height(jetSki, dx, dy, '
                        'dz) * jetSki->upDir.z));\n')],
 'k_inline': [('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
               '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
               ''),
              ('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n',
               '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + ((0.9f * '
               'jetSki->riderVertSwayRatio - 0.9f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
               'jetSki->upDir.z)) * jetSki->upDir.x));\n'),
              ('    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n',
               '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + ((0.9f * '
               'jetSki->riderVertSwayRatio - 0.9f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
               'jetSki->upDir.z)) * jetSki->upDir.y));\n'),
              ('    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n',
               '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + ((0.9f * '
               'jetSki->riderVertSwayRatio - 0.9f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
               'jetSki->upDir.z)) * jetSki->upDir.z));\n')],
 'k_inline_rev': [('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                   '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                   ''),
                  ('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n',
                   '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + jetSki->upDir.x * ((0.9f * '
                   'jetSki->riderVertSwayRatio - 0.9f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                   'jetSki->upDir.z))));\n'),
                  ('    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n',
                   '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + jetSki->upDir.y * ((0.9f * '
                   'jetSki->riderVertSwayRatio - 0.9f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                   'jetSki->upDir.z))));\n'),
                  ('    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n',
                   '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + jetSki->upDir.z * ((0.9f * '
                   'jetSki->riderVertSwayRatio - 0.9f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                   'jetSki->upDir.z))));\n')],
 'k_rev_lean_inl': [('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                     '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                     ''),
                    ('    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n', ''),
                    ('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n',
                     '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + jetSki->upDir.x * ((0.9f * '
                     'jetSki->riderVertSwayRatio - 0.9f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                     'jetSki->upDir.z))));\n'),
                    ('    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n',
                     '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + jetSki->upDir.y * ((0.9f * '
                     'jetSki->riderVertSwayRatio - 0.9f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                     'jetSki->upDir.z))));\n'),
                    ('    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n',
                     '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + jetSki->upDir.z * ((0.9f * '
                     'jetSki->riderVertSwayRatio - 0.9f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                     'jetSki->upDir.z))));\n')],
 'lean_helper': [('s32 BuildStandingPose(',
                  'static inline f32 SlipLean(JetSki* jetSki) {\n'
                  '    return jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                  '}\n'
                  '\n'
                  's32 BuildStandingPose('),
                 ('    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n',
                  '    lean = SlipLean(jetSki);\n')],
 'lean_inline': [('    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n', ''),
                 ('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n',
                  '    pelvis.x = dx + ((jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character]) * '
                  'jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'),
                 ('    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n',
                  '    pelvis.y = dy + ((jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character]) * '
                  'jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'),
                 ('    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n',
                  '    pelvis.z = dz + ((jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character]) * '
                  'jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n')],
 'lean_inline_rev': [('    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n', ''),
                     ('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n',
                      '    pelvis.x = dx + (jetSki->leftDir.x * (jetSki->sideSlipMaybe * '
                      'StandingSlipLean[jetSki->character]) + (jetSki->position.x + k * jetSki->upDir.x));\n'),
                     ('    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n',
                      '    pelvis.y = dy + (jetSki->leftDir.y * (jetSki->sideSlipMaybe * '
                      'StandingSlipLean[jetSki->character]) + (jetSki->position.y + k * jetSki->upDir.y));\n'),
                     ('    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n',
                      '    pelvis.z = dz + (jetSki->leftDir.z * (jetSki->sideSlipMaybe * '
                      'StandingSlipLean[jetSki->character]) + (jetSki->position.z + k * jetSki->upDir.z));\n')],
 'lean_reg': [('    f32 lean;\n', '    register f32 lean;\n'), ('    f32 k;\n', '    register f32 k;\n')],
 'loop_inline': [('            LerpBoneFrame(&slot->bones[track], &trackFull, &trackYawOnly, weight);\n',
                  '            LerpBoneFrame(&slot->bones[track], &trackFull, &trackYawOnly, 0.75f * (1.0f - t));\n')],
 'all_inline': [('            LerpBoneFrame(&slot->bones[track], &trackFull, &trackYawOnly, weight);\n',
                 '            LerpBoneFrame(&slot->bones[track], &trackFull, &trackYawOnly, 0.75f * (1.0f - t));\n'),
                ('        LerpBoneFrame(&slot->bones[BONE_ABDOMEN], &full, &yawOnly, weight);\n',
                 '        LerpBoneFrame(&slot->bones[BONE_ABDOMEN], &full, &yawOnly, 0.75f * (1.0f - t));\n'),
                ('    weight = 0.75f * (1.0f - t);\n    if (t <= 1.0f && animData', '    if (t <= 1.0f && animData'),
                ('&full2, &yawOnly2, 0.5f * weight);', '&full2, &yawOnly2, 0.375f * (1.0f - t));')],
 'X_xm': [('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
           '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
           '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
           '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
           '    moveX = pelvis.x - oldX;\n'
           '    moveY = pelvis.y - oldY;\n'
           '    moveZ = pelvis.z - oldZ;\n'
           '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
           '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n',
           '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
           '    moveX = pelvis.x - slot->bones[BONE_PELVIS].pos.x;\n'
           '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
           '    moveY = pelvis.y - oldY;\n'
           '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
           '    moveZ = pelvis.z - oldZ;\n'
           '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
           '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
           '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n'),
          ('    oldX = slot->bones[BONE_PELVIS].pos.x;\n', ''),
          ('    dx = oldX - jetSki->position.x;', '    dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;'),
          ('    f32 oldX;\n', '')],
 'X_xm_s': [('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
             '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
             '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
             '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
             '    moveX = pelvis.x - oldX;\n'
             '    moveY = pelvis.y - oldY;\n'
             '    moveZ = pelvis.z - oldZ;\n'
             '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
             '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n',
             '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
             '    moveX = pelvis.x - slot->bones[BONE_PELVIS].pos.x;\n'
             '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
             '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
             '    moveY = pelvis.y - oldY;\n'
             '    moveZ = pelvis.z - oldZ;\n'
             '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
             '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
             '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n'),
            ('    oldX = slot->bones[BONE_PELVIS].pos.x;\n', ''),
            ('    dx = oldX - jetSki->position.x;', '    dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;'),
            ('    f32 oldX;\n', '')],
 'X_allm_s': [('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
               '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
               '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
               '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
               '    moveX = pelvis.x - oldX;\n'
               '    moveY = pelvis.y - oldY;\n'
               '    moveZ = pelvis.z - oldZ;\n'
               '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
               '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n',
               '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
               '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
               '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
               '    moveX = pelvis.x - slot->bones[BONE_PELVIS].pos.x;\n'
               '    moveY = pelvis.y - oldY;\n'
               '    moveZ = pelvis.z - oldZ;\n'
               '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
               '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
               '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n'),
              ('    oldX = slot->bones[BONE_PELVIS].pos.x;\n', ''),
              ('    dx = oldX - jetSki->position.x;', '    dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;'),
              ('    f32 oldX;\n', '')],
 'XYZ_xm': [('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
             '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
             '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
             '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
             '    moveX = pelvis.x - oldX;\n'
             '    moveY = pelvis.y - oldY;\n'
             '    moveZ = pelvis.z - oldZ;\n'
             '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
             '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n',
             '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
             '    moveX = pelvis.x - slot->bones[BONE_PELVIS].pos.x;\n'
             '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
             '    moveY = pelvis.y - slot->bones[BONE_PELVIS].pos.y;\n'
             '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
             '    moveZ = pelvis.z - slot->bones[BONE_PELVIS].pos.z;\n'
             '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
             '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
             '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n'),
            ('    oldX = slot->bones[BONE_PELVIS].pos.x;\n', ''),
            ('    dx = oldX - jetSki->position.x;', '    dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;'),
            ('    f32 oldX;\n', ''),
            ('    oldY = slot->bones[BONE_PELVIS].pos.y;\n', ''),
            ('    dy = oldY - jetSki->position.y;', '    dy = slot->bones[BONE_PELVIS].pos.y - jetSki->position.y;'),
            ('    f32 oldY;\n', ''),
            ('    oldZ = slot->bones[BONE_PELVIS].pos.z;\n', ''),
            ('    dz = oldZ - jetSki->position.z;', '    dz = slot->bones[BONE_PELVIS].pos.z - jetSki->position.z;'),
            ('    f32 oldZ;\n', '')],
 'XYZ_xm_s': [('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
               '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
               '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
               '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
               '    moveX = pelvis.x - oldX;\n'
               '    moveY = pelvis.y - oldY;\n'
               '    moveZ = pelvis.z - oldZ;\n'
               '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
               '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n',
               '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
               '    moveX = pelvis.x - slot->bones[BONE_PELVIS].pos.x;\n'
               '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
               '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
               '    moveY = pelvis.y - slot->bones[BONE_PELVIS].pos.y;\n'
               '    moveZ = pelvis.z - slot->bones[BONE_PELVIS].pos.z;\n'
               '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
               '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
               '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n'),
              ('    oldX = slot->bones[BONE_PELVIS].pos.x;\n', ''),
              ('    dx = oldX - jetSki->position.x;', '    dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;'),
              ('    f32 oldX;\n', ''),
              ('    oldY = slot->bones[BONE_PELVIS].pos.y;\n', ''),
              ('    dy = oldY - jetSki->position.y;', '    dy = slot->bones[BONE_PELVIS].pos.y - jetSki->position.y;'),
              ('    f32 oldY;\n', ''),
              ('    oldZ = slot->bones[BONE_PELVIS].pos.z;\n', ''),
              ('    dz = oldZ - jetSki->position.z;', '    dz = slot->bones[BONE_PELVIS].pos.z - jetSki->position.z;'),
              ('    f32 oldZ;\n', '')],
 'XYZ_allm_s': [('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                 '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                 '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
                 '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                 '    moveX = pelvis.x - oldX;\n'
                 '    moveY = pelvis.y - oldY;\n'
                 '    moveZ = pelvis.z - oldZ;\n'
                 '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                 '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n',
                 '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                 '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                 '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
                 '    moveX = pelvis.x - slot->bones[BONE_PELVIS].pos.x;\n'
                 '    moveY = pelvis.y - slot->bones[BONE_PELVIS].pos.y;\n'
                 '    moveZ = pelvis.z - slot->bones[BONE_PELVIS].pos.z;\n'
                 '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                 '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                 '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n'),
                ('    oldX = slot->bones[BONE_PELVIS].pos.x;\n', ''),
                ('    dx = oldX - jetSki->position.x;',
                 '    dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;'),
                ('    f32 oldX;\n', ''),
                ('    oldY = slot->bones[BONE_PELVIS].pos.y;\n', ''),
                ('    dy = oldY - jetSki->position.y;',
                 '    dy = slot->bones[BONE_PELVIS].pos.y - jetSki->position.y;'),
                ('    f32 oldY;\n', ''),
                ('    oldZ = slot->bones[BONE_PELVIS].pos.z;\n', ''),
                ('    dz = oldZ - jetSki->position.z;',
                 '    dz = slot->bones[BONE_PELVIS].pos.z - jetSki->position.z;'),
                ('    f32 oldZ;\n', '')],
 'XY_xm': [('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
            '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
            '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
            '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
            '    moveX = pelvis.x - oldX;\n'
            '    moveY = pelvis.y - oldY;\n'
            '    moveZ = pelvis.z - oldZ;\n'
            '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
            '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n',
            '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
            '    moveX = pelvis.x - slot->bones[BONE_PELVIS].pos.x;\n'
            '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
            '    moveY = pelvis.y - slot->bones[BONE_PELVIS].pos.y;\n'
            '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
            '    moveZ = pelvis.z - oldZ;\n'
            '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
            '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
            '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n'),
           ('    oldX = slot->bones[BONE_PELVIS].pos.x;\n', ''),
           ('    dx = oldX - jetSki->position.x;', '    dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;'),
           ('    f32 oldX;\n', ''),
           ('    oldY = slot->bones[BONE_PELVIS].pos.y;\n', ''),
           ('    dy = oldY - jetSki->position.y;', '    dy = slot->bones[BONE_PELVIS].pos.y - jetSki->position.y;'),
           ('    f32 oldY;\n', '')],
 'XY_xm_s': [('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
              '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
              '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
              '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
              '    moveX = pelvis.x - oldX;\n'
              '    moveY = pelvis.y - oldY;\n'
              '    moveZ = pelvis.z - oldZ;\n'
              '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
              '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n',
              '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
              '    moveX = pelvis.x - slot->bones[BONE_PELVIS].pos.x;\n'
              '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
              '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
              '    moveY = pelvis.y - slot->bones[BONE_PELVIS].pos.y;\n'
              '    moveZ = pelvis.z - oldZ;\n'
              '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
              '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
              '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n'),
             ('    oldX = slot->bones[BONE_PELVIS].pos.x;\n', ''),
             ('    dx = oldX - jetSki->position.x;', '    dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;'),
             ('    f32 oldX;\n', ''),
             ('    oldY = slot->bones[BONE_PELVIS].pos.y;\n', ''),
             ('    dy = oldY - jetSki->position.y;', '    dy = slot->bones[BONE_PELVIS].pos.y - jetSki->position.y;'),
             ('    f32 oldY;\n', '')],
 'XY_allm_s': [('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
                '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                '    moveX = pelvis.x - oldX;\n'
                '    moveY = pelvis.y - oldY;\n'
                '    moveZ = pelvis.z - oldZ;\n'
                '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n',
                '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
                '    moveX = pelvis.x - slot->bones[BONE_PELVIS].pos.x;\n'
                '    moveY = pelvis.y - slot->bones[BONE_PELVIS].pos.y;\n'
                '    moveZ = pelvis.z - oldZ;\n'
                '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n'),
               ('    oldX = slot->bones[BONE_PELVIS].pos.x;\n', ''),
               ('    dx = oldX - jetSki->position.x;', '    dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;'),
               ('    f32 oldX;\n', ''),
               ('    oldY = slot->bones[BONE_PELVIS].pos.y;\n', ''),
               ('    dy = oldY - jetSki->position.y;', '    dy = slot->bones[BONE_PELVIS].pos.y - jetSki->position.y;'),
               ('    f32 oldY;\n', '')],
 'XZ_xm': [('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
            '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
            '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
            '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
            '    moveX = pelvis.x - oldX;\n'
            '    moveY = pelvis.y - oldY;\n'
            '    moveZ = pelvis.z - oldZ;\n'
            '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
            '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n',
            '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
            '    moveX = pelvis.x - slot->bones[BONE_PELVIS].pos.x;\n'
            '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
            '    moveY = pelvis.y - oldY;\n'
            '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
            '    moveZ = pelvis.z - slot->bones[BONE_PELVIS].pos.z;\n'
            '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
            '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
            '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n'),
           ('    oldX = slot->bones[BONE_PELVIS].pos.x;\n', ''),
           ('    dx = oldX - jetSki->position.x;', '    dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;'),
           ('    f32 oldX;\n', ''),
           ('    oldZ = slot->bones[BONE_PELVIS].pos.z;\n', ''),
           ('    dz = oldZ - jetSki->position.z;', '    dz = slot->bones[BONE_PELVIS].pos.z - jetSki->position.z;'),
           ('    f32 oldZ;\n', '')],
 'XZ_xm_s': [('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
              '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
              '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
              '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
              '    moveX = pelvis.x - oldX;\n'
              '    moveY = pelvis.y - oldY;\n'
              '    moveZ = pelvis.z - oldZ;\n'
              '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
              '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n',
              '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
              '    moveX = pelvis.x - slot->bones[BONE_PELVIS].pos.x;\n'
              '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
              '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
              '    moveY = pelvis.y - oldY;\n'
              '    moveZ = pelvis.z - slot->bones[BONE_PELVIS].pos.z;\n'
              '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
              '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
              '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n'),
             ('    oldX = slot->bones[BONE_PELVIS].pos.x;\n', ''),
             ('    dx = oldX - jetSki->position.x;', '    dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;'),
             ('    f32 oldX;\n', ''),
             ('    oldZ = slot->bones[BONE_PELVIS].pos.z;\n', ''),
             ('    dz = oldZ - jetSki->position.z;', '    dz = slot->bones[BONE_PELVIS].pos.z - jetSki->position.z;'),
             ('    f32 oldZ;\n', '')],
 'XZ_allm_s': [('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
                '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                '    moveX = pelvis.x - oldX;\n'
                '    moveY = pelvis.y - oldY;\n'
                '    moveZ = pelvis.z - oldZ;\n'
                '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n',
                '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
                '    moveX = pelvis.x - slot->bones[BONE_PELVIS].pos.x;\n'
                '    moveY = pelvis.y - oldY;\n'
                '    moveZ = pelvis.z - slot->bones[BONE_PELVIS].pos.z;\n'
                '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n'),
               ('    oldX = slot->bones[BONE_PELVIS].pos.x;\n', ''),
               ('    dx = oldX - jetSki->position.x;', '    dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;'),
               ('    f32 oldX;\n', ''),
               ('    oldZ = slot->bones[BONE_PELVIS].pos.z;\n', ''),
               ('    dz = oldZ - jetSki->position.z;', '    dz = slot->bones[BONE_PELVIS].pos.z - jetSki->position.z;'),
               ('    f32 oldZ;\n', '')],
 'none_xm': [('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
              '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
              '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
              '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
              '    moveX = pelvis.x - oldX;\n'
              '    moveY = pelvis.y - oldY;\n'
              '    moveZ = pelvis.z - oldZ;\n'
              '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
              '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n',
              '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
              '    moveX = pelvis.x - oldX;\n'
              '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
              '    moveY = pelvis.y - oldY;\n'
              '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
              '    moveZ = pelvis.z - oldZ;\n'
              '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
              '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
              '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n')],
 'none_xm_s': [('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
                '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                '    moveX = pelvis.x - oldX;\n'
                '    moveY = pelvis.y - oldY;\n'
                '    moveZ = pelvis.z - oldZ;\n'
                '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n',
                '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                '    moveX = pelvis.x - oldX;\n'
                '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
                '    moveY = pelvis.y - oldY;\n'
                '    moveZ = pelvis.z - oldZ;\n'
                '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n')],
 'none_xms': [('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
               '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
               '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
               '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
               '    moveX = pelvis.x - oldX;\n'
               '    moveY = pelvis.y - oldY;\n'
               '    moveZ = pelvis.z - oldZ;\n'
               '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
               '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n',
               '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
               '    moveX = pelvis.x - oldX;\n'
               '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
               '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
               '    moveY = pelvis.y - oldY;\n'
               '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
               '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
               '    moveZ = pelvis.z - oldZ;\n'
               '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n')],
 'XYZ_xm arr kl': [('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                    '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                    '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
                    '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                    '    moveX = pelvis.x - oldX;\n'
                    '    moveY = pelvis.y - oldY;\n'
                    '    moveZ = pelvis.z - oldZ;\n'
                    '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                    '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n',
                    '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                    '    moveX = pelvis.x - slot->bones[BONE_PELVIS].pos.x;\n'
                    '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                    '    moveY = pelvis.y - slot->bones[BONE_PELVIS].pos.y;\n'
                    '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
                    '    moveZ = pelvis.z - slot->bones[BONE_PELVIS].pos.z;\n'
                    '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                    '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                    '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n'),
                   ('    oldX = slot->bones[BONE_PELVIS].pos.x;\n', ''),
                   ('    dx = oldX - jetSki->position.x;',
                    '    dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;'),
                   ('    f32 oldX;\n', ''),
                   ('    oldY = slot->bones[BONE_PELVIS].pos.y;\n', ''),
                   ('    dy = oldY - jetSki->position.y;',
                    '    dy = slot->bones[BONE_PELVIS].pos.y - jetSki->position.y;'),
                   ('    f32 oldY;\n', ''),
                   ('    oldZ = slot->bones[BONE_PELVIS].pos.z;\n', ''),
                   ('    dz = oldZ - jetSki->position.z;',
                    '    dz = slot->bones[BONE_PELVIS].pos.z - jetSki->position.z;'),
                   ('    f32 oldZ;\n', ''),
                   ('    f32 k;\n    f32 lean;\n', '    f32 kl[2];\n'),
                   ('    k = (0.9f', '    kl[0] = (0.9f'),
                   ('    lean = jetSki', '    kl[1] = jetSki'),
                   (' k * jetSki->upDir', ' kl[0] * jetSki->upDir'),
                   (' k * jetSki->upDir', ' kl[0] * jetSki->upDir'),
                   (' k * jetSki->upDir', ' kl[0] * jetSki->upDir'),
                   ('lean * jetSki->leftDir', 'kl[1] * jetSki->leftDir'),
                   ('lean * jetSki->leftDir', 'kl[1] * jetSki->leftDir'),
                   ('lean * jetSki->leftDir', 'kl[1] * jetSki->leftDir')],
 'XYZ_xm arr lk': [('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                    '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                    '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
                    '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                    '    moveX = pelvis.x - oldX;\n'
                    '    moveY = pelvis.y - oldY;\n'
                    '    moveZ = pelvis.z - oldZ;\n'
                    '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                    '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n',
                    '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                    '    moveX = pelvis.x - slot->bones[BONE_PELVIS].pos.x;\n'
                    '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                    '    moveY = pelvis.y - slot->bones[BONE_PELVIS].pos.y;\n'
                    '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
                    '    moveZ = pelvis.z - slot->bones[BONE_PELVIS].pos.z;\n'
                    '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                    '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                    '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n'),
                   ('    oldX = slot->bones[BONE_PELVIS].pos.x;\n', ''),
                   ('    dx = oldX - jetSki->position.x;',
                    '    dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;'),
                   ('    f32 oldX;\n', ''),
                   ('    oldY = slot->bones[BONE_PELVIS].pos.y;\n', ''),
                   ('    dy = oldY - jetSki->position.y;',
                    '    dy = slot->bones[BONE_PELVIS].pos.y - jetSki->position.y;'),
                   ('    f32 oldY;\n', ''),
                   ('    oldZ = slot->bones[BONE_PELVIS].pos.z;\n', ''),
                   ('    dz = oldZ - jetSki->position.z;',
                    '    dz = slot->bones[BONE_PELVIS].pos.z - jetSki->position.z;'),
                   ('    f32 oldZ;\n', ''),
                   ('    f32 k;\n    f32 lean;\n', '    f32 kl[2];\n'),
                   ('    k = (0.9f', '    kl[1] = (0.9f'),
                   ('    lean = jetSki', '    kl[0] = jetSki'),
                   (' k * jetSki->upDir', ' kl[1] * jetSki->upDir'),
                   (' k * jetSki->upDir', ' kl[1] * jetSki->upDir'),
                   (' k * jetSki->upDir', ' kl[1] * jetSki->upDir'),
                   ('lean * jetSki->leftDir', 'kl[0] * jetSki->leftDir'),
                   ('lean * jetSki->leftDir', 'kl[0] * jetSki->leftDir'),
                   ('lean * jetSki->leftDir', 'kl[0] * jetSki->leftDir')],
 'XYZ_xm vec': [('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                 '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                 '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
                 '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                 '    moveX = pelvis.x - oldX;\n'
                 '    moveY = pelvis.y - oldY;\n'
                 '    moveZ = pelvis.z - oldZ;\n'
                 '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                 '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n',
                 '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                 '    moveX = pelvis.x - slot->bones[BONE_PELVIS].pos.x;\n'
                 '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                 '    moveY = pelvis.y - slot->bones[BONE_PELVIS].pos.y;\n'
                 '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
                 '    moveZ = pelvis.z - slot->bones[BONE_PELVIS].pos.z;\n'
                 '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                 '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                 '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n'),
                ('    oldX = slot->bones[BONE_PELVIS].pos.x;\n', ''),
                ('    dx = oldX - jetSki->position.x;',
                 '    dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;'),
                ('    f32 oldX;\n', ''),
                ('    oldY = slot->bones[BONE_PELVIS].pos.y;\n', ''),
                ('    dy = oldY - jetSki->position.y;',
                 '    dy = slot->bones[BONE_PELVIS].pos.y - jetSki->position.y;'),
                ('    f32 oldY;\n', ''),
                ('    oldZ = slot->bones[BONE_PELVIS].pos.z;\n', ''),
                ('    dz = oldZ - jetSki->position.z;',
                 '    dz = slot->bones[BONE_PELVIS].pos.z - jetSki->position.z;'),
                ('    f32 oldZ;\n', ''),
                ('    f32 k;\n    f32 lean;\n', '    Vec s;\n'),
                ('    k = (0.9f', '    s.x = (0.9f'),
                ('    lean = jetSki', '    s.y = jetSki'),
                (' k * jetSki->upDir', ' s.x * jetSki->upDir'),
                (' k * jetSki->upDir', ' s.x * jetSki->upDir'),
                (' k * jetSki->upDir', ' s.x * jetSki->upDir'),
                ('lean * jetSki->leftDir', 's.y * jetSki->leftDir'),
                ('lean * jetSki->leftDir', 's.y * jetSki->leftDir'),
                ('lean * jetSki->leftDir', 's.y * jetSki->leftDir')],
 'XYZ_xm vec2': [('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                  '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                  '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
                  '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                  '    moveX = pelvis.x - oldX;\n'
                  '    moveY = pelvis.y - oldY;\n'
                  '    moveZ = pelvis.z - oldZ;\n'
                  '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                  '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n',
                  '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                  '    moveX = pelvis.x - slot->bones[BONE_PELVIS].pos.x;\n'
                  '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                  '    moveY = pelvis.y - slot->bones[BONE_PELVIS].pos.y;\n'
                  '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
                  '    moveZ = pelvis.z - slot->bones[BONE_PELVIS].pos.z;\n'
                  '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                  '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                  '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n'),
                 ('    oldX = slot->bones[BONE_PELVIS].pos.x;\n', ''),
                 ('    dx = oldX - jetSki->position.x;',
                  '    dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;'),
                 ('    f32 oldX;\n', ''),
                 ('    oldY = slot->bones[BONE_PELVIS].pos.y;\n', ''),
                 ('    dy = oldY - jetSki->position.y;',
                  '    dy = slot->bones[BONE_PELVIS].pos.y - jetSki->position.y;'),
                 ('    f32 oldY;\n', ''),
                 ('    oldZ = slot->bones[BONE_PELVIS].pos.z;\n', ''),
                 ('    dz = oldZ - jetSki->position.z;',
                  '    dz = slot->bones[BONE_PELVIS].pos.z - jetSki->position.z;'),
                 ('    f32 oldZ;\n', ''),
                 ('    f32 k;\n    f32 lean;\n', '    Vec s;\n'),
                 ('    k = (0.9f', '    s.y = (0.9f'),
                 ('    lean = jetSki', '    s.x = jetSki'),
                 (' k * jetSki->upDir', ' s.y * jetSki->upDir'),
                 (' k * jetSki->upDir', ' s.y * jetSki->upDir'),
                 (' k * jetSki->upDir', ' s.y * jetSki->upDir'),
                 ('lean * jetSki->leftDir', 's.x * jetSki->leftDir'),
                 ('lean * jetSki->leftDir', 's.x * jetSki->leftDir'),
                 ('lean * jetSki->leftDir', 's.x * jetSki->leftDir')],
 'none_xm arr kl': [('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                     '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                     '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
                     '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                     '    moveX = pelvis.x - oldX;\n'
                     '    moveY = pelvis.y - oldY;\n'
                     '    moveZ = pelvis.z - oldZ;\n'
                     '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                     '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n',
                     '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                     '    moveX = pelvis.x - oldX;\n'
                     '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                     '    moveY = pelvis.y - oldY;\n'
                     '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
                     '    moveZ = pelvis.z - oldZ;\n'
                     '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                     '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                     '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n'),
                    ('    f32 k;\n    f32 lean;\n', '    f32 kl[2];\n'),
                    ('    k = (0.9f', '    kl[0] = (0.9f'),
                    ('    lean = jetSki', '    kl[1] = jetSki'),
                    (' k * jetSki->upDir', ' kl[0] * jetSki->upDir'),
                    (' k * jetSki->upDir', ' kl[0] * jetSki->upDir'),
                    (' k * jetSki->upDir', ' kl[0] * jetSki->upDir'),
                    ('lean * jetSki->leftDir', 'kl[1] * jetSki->leftDir'),
                    ('lean * jetSki->leftDir', 'kl[1] * jetSki->leftDir'),
                    ('lean * jetSki->leftDir', 'kl[1] * jetSki->leftDir')],
 'chain': [('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
            '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
            '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
            '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
            '    moveX = pelvis.x - oldX;\n'
            '    moveY = pelvis.y - oldY;\n'
            '    moveZ = pelvis.z - oldZ;\n'
            '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
            '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n',
            '    pelvis.x = slot->bones[BONE_PELVIS].pos.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k '
            '* jetSki->upDir.x));\n'
            '    moveX = pelvis.x - oldX;\n'
            '    pelvis.y = slot->bones[BONE_PELVIS].pos.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k '
            '* jetSki->upDir.y));\n'
            '    moveY = pelvis.y - oldY;\n'
            '    pelvis.z = slot->bones[BONE_PELVIS].pos.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k '
            '* jetSki->upDir.z));\n'
            '    moveZ = pelvis.z - oldZ;\n')],
 'chain_movesafter': [('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                       '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                       '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
                       '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                       '    moveX = pelvis.x - oldX;\n'
                       '    moveY = pelvis.y - oldY;\n'
                       '    moveZ = pelvis.z - oldZ;\n'
                       '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                       '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n',
                       '    pelvis.x = slot->bones[BONE_PELVIS].pos.x = dx + (lean * jetSki->leftDir.x + '
                       '(jetSki->position.x + k * jetSki->upDir.x));\n'
                       '    pelvis.y = slot->bones[BONE_PELVIS].pos.y = dy + (lean * jetSki->leftDir.y + '
                       '(jetSki->position.y + k * jetSki->upDir.y));\n'
                       '    pelvis.z = slot->bones[BONE_PELVIS].pos.z = dz + (lean * jetSki->leftDir.z + '
                       '(jetSki->position.z + k * jetSki->upDir.z));\n'
                       '    moveX = pelvis.x - oldX;\n'
                       '    moveY = pelvis.y - oldY;\n'
                       '    moveZ = pelvis.z - oldZ;\n')],
 'lean_a': [('s32 BuildStandingPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {',
             'static inline f32 SlipLean(JetSki* jetSki, f32* table) {\n'
             '    return jetSki->sideSlipMaybe * table[jetSki->character];\n'
             '}\n'
             '\n'
             's32 BuildStandingPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {'),
            ('    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n',
             '    lean = SlipLean(jetSki, StandingSlipLean);\n')],
 'lean_b': [('s32 BuildStandingPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {',
             'static inline f32 SlipLean(JetSki* jetSki, f32 scale) {\n'
             '    return jetSki->sideSlipMaybe * scale;\n'
             '}\n'
             '\n'
             's32 BuildStandingPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {'),
            ('    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n',
             '    lean = SlipLean(jetSki, StandingSlipLean[jetSki->character]);\n')],
 'dot': [('s32 BuildStandingPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {',
          'static inline f32 DotUp(JetSki* jetSki, f32 x, f32 y, f32 z) {\n'
          '    return x * jetSki->upDir.x + y * jetSki->upDir.y + z * jetSki->upDir.z;\n'
          '}\n'
          '\n'
          's32 BuildStandingPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {'),
         ('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
          '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
          '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) * DotUp(jetSki, dx, dy, dz);\n')],
 'kh': [('s32 BuildStandingPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {',
         'static inline f32 SwayDrop(JetSki* jetSki, f32 x, f32 y, f32 z) {\n'
         '    return (0.9f * jetSki->riderVertSwayRatio - 0.9f) * (x * jetSki->upDir.x + y * jetSki->upDir.y + z * '
         'jetSki->upDir.z);\n'
         '}\n'
         '\n'
         's32 BuildStandingPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {'),
        ('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
         '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
         '    k = SwayDrop(jetSki, dx, dy, dz);\n')],
 'kh2': [('s32 BuildStandingPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {',
          'static inline f32 SwayDrop(JetSki* jetSki, f32 x, f32 y, f32 z) {\n'
          '    f32 k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) * (x * jetSki->upDir.x + y * jetSki->upDir.y + z * '
          'jetSki->upDir.z);\n'
          '    return k;\n'
          '}\n'
          '\n'
          's32 BuildStandingPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {'),
         ('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
          '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
          '    k = SwayDrop(jetSki, dx, dy, dz);\n')],
 'lean_a+dot': [('s32 BuildStandingPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {',
                 'static inline f32 SlipLean(JetSki* jetSki, f32* table) {\n'
                 '    return jetSki->sideSlipMaybe * table[jetSki->character];\n'
                 '}\n'
                 '\n'
                 'static inline f32 DotUp(JetSki* jetSki, f32 x, f32 y, f32 z) {\n'
                 '    return x * jetSki->upDir.x + y * jetSki->upDir.y + z * jetSki->upDir.z;\n'
                 '}\n'
                 '\n'
                 's32 BuildStandingPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {'),
                ('    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n',
                 '    lean = SlipLean(jetSki, StandingSlipLean);\n'),
                ('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                 '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                 '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) * DotUp(jetSki, dx, dy, dz);\n')],
 'lean_a+kh': [('s32 BuildStandingPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {',
                'static inline f32 SlipLean(JetSki* jetSki, f32* table) {\n'
                '    return jetSki->sideSlipMaybe * table[jetSki->character];\n'
                '}\n'
                '\n'
                'static inline f32 SwayDrop(JetSki* jetSki, f32 x, f32 y, f32 z) {\n'
                '    return (0.9f * jetSki->riderVertSwayRatio - 0.9f) * (x * jetSki->upDir.x + y * jetSki->upDir.y + '
                'z * jetSki->upDir.z);\n'
                '}\n'
                '\n'
                's32 BuildStandingPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {'),
               ('    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n',
                '    lean = SlipLean(jetSki, StandingSlipLean);\n'),
               ('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                '    k = SwayDrop(jetSki, dx, dy, dz);\n')],
 'lean_a+kh2': [('s32 BuildStandingPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {',
                 'static inline f32 SlipLean(JetSki* jetSki, f32* table) {\n'
                 '    return jetSki->sideSlipMaybe * table[jetSki->character];\n'
                 '}\n'
                 '\n'
                 'static inline f32 SwayDrop(JetSki* jetSki, f32 x, f32 y, f32 z) {\n'
                 '    f32 k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) * (x * jetSki->upDir.x + y * jetSki->upDir.y '
                 '+ z * jetSki->upDir.z);\n'
                 '    return k;\n'
                 '}\n'
                 '\n'
                 's32 BuildStandingPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {'),
                ('    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n',
                 '    lean = SlipLean(jetSki, StandingSlipLean);\n'),
                ('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                 '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                 '    k = SwayDrop(jetSki, dx, dy, dz);\n')],
 'lean_b+dot': [('s32 BuildStandingPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {',
                 'static inline f32 SlipLean(JetSki* jetSki, f32 scale) {\n'
                 '    return jetSki->sideSlipMaybe * scale;\n'
                 '}\n'
                 '\n'
                 'static inline f32 DotUp(JetSki* jetSki, f32 x, f32 y, f32 z) {\n'
                 '    return x * jetSki->upDir.x + y * jetSki->upDir.y + z * jetSki->upDir.z;\n'
                 '}\n'
                 '\n'
                 's32 BuildStandingPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {'),
                ('    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n',
                 '    lean = SlipLean(jetSki, StandingSlipLean[jetSki->character]);\n'),
                ('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                 '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                 '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) * DotUp(jetSki, dx, dy, dz);\n')],
 'lean_b+kh': [('s32 BuildStandingPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {',
                'static inline f32 SlipLean(JetSki* jetSki, f32 scale) {\n'
                '    return jetSki->sideSlipMaybe * scale;\n'
                '}\n'
                '\n'
                'static inline f32 SwayDrop(JetSki* jetSki, f32 x, f32 y, f32 z) {\n'
                '    return (0.9f * jetSki->riderVertSwayRatio - 0.9f) * (x * jetSki->upDir.x + y * jetSki->upDir.y + '
                'z * jetSki->upDir.z);\n'
                '}\n'
                '\n'
                's32 BuildStandingPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {'),
               ('    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n',
                '    lean = SlipLean(jetSki, StandingSlipLean[jetSki->character]);\n'),
               ('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                '    k = SwayDrop(jetSki, dx, dy, dz);\n')],
 'lean_b+kh2': [('s32 BuildStandingPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {',
                 'static inline f32 SlipLean(JetSki* jetSki, f32 scale) {\n'
                 '    return jetSki->sideSlipMaybe * scale;\n'
                 '}\n'
                 '\n'
                 'static inline f32 SwayDrop(JetSki* jetSki, f32 x, f32 y, f32 z) {\n'
                 '    f32 k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) * (x * jetSki->upDir.x + y * jetSki->upDir.y '
                 '+ z * jetSki->upDir.z);\n'
                 '    return k;\n'
                 '}\n'
                 '\n'
                 's32 BuildStandingPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {'),
                ('    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n',
                 '    lean = SlipLean(jetSki, StandingSlipLean[jetSki->character]);\n'),
                ('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                 '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                 '    k = SwayDrop(jetSki, dx, dy, dz);\n')],
 'lean_a nonum': [('s32 BuildStandingPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {',
                   'static inline f32 SlipLean(JetSki* jetSki, f32* table) {\n'
                   '    return jetSki->sideSlipMaybe * table[jetSki->character];\n'
                   '}\n'
                   '\n'
                   's32 BuildStandingPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {'),
                  ('    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n',
                   '    lean = SlipLean(jetSki, StandingSlipLean);\n'),
                  ('    s32 numTracks;\n', ''),
                  ('    numTracks = 5;\n', ''),
                  ('i < numTracks;', 'i < 5;')],
 'lean_b nonum': [('s32 BuildStandingPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {',
                   'static inline f32 SlipLean(JetSki* jetSki, f32 scale) {\n'
                   '    return jetSki->sideSlipMaybe * scale;\n'
                   '}\n'
                   '\n'
                   's32 BuildStandingPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {'),
                  ('    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n',
                   '    lean = SlipLean(jetSki, StandingSlipLean[jetSki->character]);\n'),
                  ('    s32 numTracks;\n', ''),
                  ('    numTracks = 5;\n', ''),
                  ('i < numTracks;', 'i < 5;')],
 'dot nonum': [('s32 BuildStandingPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {',
                'static inline f32 DotUp(JetSki* jetSki, f32 x, f32 y, f32 z) {\n'
                '    return x * jetSki->upDir.x + y * jetSki->upDir.y + z * jetSki->upDir.z;\n'
                '}\n'
                '\n'
                's32 BuildStandingPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {'),
               ('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) * DotUp(jetSki, dx, dy, dz);\n'),
               ('    s32 numTracks;\n', ''),
               ('    numTracks = 5;\n', ''),
               ('i < numTracks;', 'i < 5;')],
 'kh nonum': [('s32 BuildStandingPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {',
               'static inline f32 SwayDrop(JetSki* jetSki, f32 x, f32 y, f32 z) {\n'
               '    return (0.9f * jetSki->riderVertSwayRatio - 0.9f) * (x * jetSki->upDir.x + y * jetSki->upDir.y + z '
               '* jetSki->upDir.z);\n'
               '}\n'
               '\n'
               's32 BuildStandingPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {'),
              ('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
               '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
               '    k = SwayDrop(jetSki, dx, dy, dz);\n'),
              ('    s32 numTracks;\n', ''),
              ('    numTracks = 5;\n', ''),
              ('i < numTracks;', 'i < 5;')],
 'kh2 nonum': [('s32 BuildStandingPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {',
                'static inline f32 SwayDrop(JetSki* jetSki, f32 x, f32 y, f32 z) {\n'
                '    f32 k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) * (x * jetSki->upDir.x + y * jetSki->upDir.y + '
                'z * jetSki->upDir.z);\n'
                '    return k;\n'
                '}\n'
                '\n'
                's32 BuildStandingPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {'),
               ('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                '    k = SwayDrop(jetSki, dx, dy, dz);\n'),
               ('    s32 numTracks;\n', ''),
               ('    numTracks = 5;\n', ''),
               ('i < numTracks;', 'i < 5;')],
 'moves_inline': [('    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                   '    moveX = pelvis.x - oldX;\n'
                   '    moveY = pelvis.y - oldY;\n'
                   '    moveZ = pelvis.z - oldZ;\n'
                   '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                   '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n'
                   '    slot->bones[BONE_ABDOMEN].pos.x = pelvis.x;\n'
                   '    slot->bones[BONE_ABDOMEN].pos.y = pelvis.y;\n'
                   '    slot->bones[BONE_ABDOMEN].pos.z = pelvis.z;\n'
                   '    slot->bones[BONE_LEFT_THIGH].pos.x += moveX;\n'
                   '    slot->bones[BONE_LEFT_THIGH].pos.y += moveY;\n'
                   '    slot->bones[BONE_LEFT_THIGH].pos.z += moveZ;\n'
                   '    slot->bones[BONE_RIGHT_THIGH].pos.x += moveX;\n'
                   '    slot->bones[BONE_RIGHT_THIGH].pos.y += moveY;\n'
                   '    slot->bones[BONE_RIGHT_THIGH].pos.z += moveZ;\n',
                   '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                   '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                   '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n'
                   '    slot->bones[BONE_ABDOMEN].pos.x = pelvis.x;\n'
                   '    slot->bones[BONE_ABDOMEN].pos.y = pelvis.y;\n'
                   '    slot->bones[BONE_ABDOMEN].pos.z = pelvis.z;\n'
                   '    slot->bones[BONE_LEFT_THIGH].pos.x += pelvis.x - oldX;\n'
                   '    slot->bones[BONE_LEFT_THIGH].pos.y += pelvis.y - oldY;\n'
                   '    slot->bones[BONE_LEFT_THIGH].pos.z += pelvis.z - oldZ;\n'
                   '    slot->bones[BONE_RIGHT_THIGH].pos.x += pelvis.x - oldX;\n'
                   '    slot->bones[BONE_RIGHT_THIGH].pos.y += pelvis.y - oldY;\n'
                   '    slot->bones[BONE_RIGHT_THIGH].pos.z += pelvis.z - oldZ;\n')],
 'no_d': [('    dx = oldX - jetSki->position.x;\n'
           '    dy = oldY - jetSki->position.y;\n'
           '    dz = oldZ - jetSki->position.z;\n',
           ''),
          ('(dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z)',
           '((oldX - jetSki->position.x) * jetSki->upDir.x + (oldY - jetSki->position.y) * jetSki->upDir.y + (oldZ - '
           'jetSki->position.z) * jetSki->upDir.z)'),
          ('    pelvis.x = dx + (', '    pelvis.x = (oldX - jetSki->position.x) + ('),
          ('    pelvis.y = dy + (', '    pelvis.y = (oldY - jetSki->position.y) + ('),
          ('    pelvis.z = dz + (', '    pelvis.z = (oldZ - jetSki->position.z) + (')],
 'plain': [("    Vec pelvis; // the pelvis's new position\n", '    f32 pelvisX;\n    f32 pelvisY;\n    f32 pelvisZ;\n'),
           ('pelvis.x', 'pelvisX'),
           ('pelvis.x', 'pelvisX'),
           ('pelvis.x', 'pelvisX'),
           ('pelvis.x', 'pelvisX'),
           ('pelvis.y', 'pelvisY'),
           ('pelvis.y', 'pelvisY'),
           ('pelvis.y', 'pelvisY'),
           ('pelvis.y', 'pelvisY'),
           ('pelvis.z', 'pelvisZ'),
           ('pelvis.z', 'pelvisZ'),
           ('pelvis.z', 'pelvisZ'),
           ('pelvis.z', 'pelvisZ')],
 'plain+moves_inline': [("    Vec pelvis; // the pelvis's new position\n",
                         '    f32 pelvisX;\n    f32 pelvisY;\n    f32 pelvisZ;\n'),
                        ('    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                         '    moveX = pelvis.x - oldX;\n'
                         '    moveY = pelvis.y - oldY;\n'
                         '    moveZ = pelvis.z - oldZ;\n'
                         '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                         '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n'
                         '    slot->bones[BONE_ABDOMEN].pos.x = pelvis.x;\n'
                         '    slot->bones[BONE_ABDOMEN].pos.y = pelvis.y;\n'
                         '    slot->bones[BONE_ABDOMEN].pos.z = pelvis.z;\n'
                         '    slot->bones[BONE_LEFT_THIGH].pos.x += moveX;\n'
                         '    slot->bones[BONE_LEFT_THIGH].pos.y += moveY;\n'
                         '    slot->bones[BONE_LEFT_THIGH].pos.z += moveZ;\n'
                         '    slot->bones[BONE_RIGHT_THIGH].pos.x += moveX;\n'
                         '    slot->bones[BONE_RIGHT_THIGH].pos.y += moveY;\n'
                         '    slot->bones[BONE_RIGHT_THIGH].pos.z += moveZ;\n',
                         '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                         '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                         '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n'
                         '    slot->bones[BONE_ABDOMEN].pos.x = pelvis.x;\n'
                         '    slot->bones[BONE_ABDOMEN].pos.y = pelvis.y;\n'
                         '    slot->bones[BONE_ABDOMEN].pos.z = pelvis.z;\n'
                         '    slot->bones[BONE_LEFT_THIGH].pos.x += pelvis.x - oldX;\n'
                         '    slot->bones[BONE_LEFT_THIGH].pos.y += pelvis.y - oldY;\n'
                         '    slot->bones[BONE_LEFT_THIGH].pos.z += pelvis.z - oldZ;\n'
                         '    slot->bones[BONE_RIGHT_THIGH].pos.x += pelvis.x - oldX;\n'
                         '    slot->bones[BONE_RIGHT_THIGH].pos.y += pelvis.y - oldY;\n'
                         '    slot->bones[BONE_RIGHT_THIGH].pos.z += pelvis.z - oldZ;\n'),
                        ('pelvis.x', 'pelvisX'),
                        ('pelvis.x', 'pelvisX'),
                        ('pelvis.x', 'pelvisX'),
                        ('pelvis.x', 'pelvisX'),
                        ('pelvis.x', 'pelvisX'),
                        ('pelvis.y', 'pelvisY'),
                        ('pelvis.y', 'pelvisY'),
                        ('pelvis.y', 'pelvisY'),
                        ('pelvis.y', 'pelvisY'),
                        ('pelvis.y', 'pelvisY'),
                        ('pelvis.z', 'pelvisZ'),
                        ('pelvis.z', 'pelvisZ'),
                        ('pelvis.z', 'pelvisZ'),
                        ('pelvis.z', 'pelvisZ'),
                        ('pelvis.z', 'pelvisZ')],
 'X_afterd': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n', ''),
              ('    dx = oldX - jetSki->position.x;', '    dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;'),
              ('    k = (0.9f', '    oldX = slot->bones[BONE_PELVIS].pos.x;\n    k = (0.9f')],
 'X_afterk': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n', ''),
              ('    dx = oldX - jetSki->position.x;', '    dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;'),
              ('    lean = jetSki->sideSlipMaybe',
               '    oldX = slot->bones[BONE_PELVIS].pos.x;\n    lean = jetSki->sideSlipMaybe')],
 'X_afterlean': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n', ''),
                 ('    dx = oldX - jetSki->position.x;',
                  '    dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;'),
                 ('    pelvis.x = dx +', '    oldX = slot->bones[BONE_PELVIS].pos.x;\n    pelvis.x = dx +')],
 'X_beforestore': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n', ''),
                   ('    dx = oldX - jetSki->position.x;',
                    '    dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;'),
                   ('    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n',
                    '    oldX = slot->bones[BONE_PELVIS].pos.x;\n    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n')],
 'XYZ_afterd': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n', ''),
                ('    dx = oldX - jetSki->position.x;',
                 '    dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;'),
                ('    oldY = slot->bones[BONE_PELVIS].pos.y;\n', ''),
                ('    dy = oldY - jetSki->position.y;',
                 '    dy = slot->bones[BONE_PELVIS].pos.y - jetSki->position.y;'),
                ('    oldZ = slot->bones[BONE_PELVIS].pos.z;\n', ''),
                ('    dz = oldZ - jetSki->position.z;',
                 '    dz = slot->bones[BONE_PELVIS].pos.z - jetSki->position.z;'),
                ('    k = (0.9f',
                 '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                 '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                 '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                 '    k = (0.9f')],
 'XYZ_afterk': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n', ''),
                ('    dx = oldX - jetSki->position.x;',
                 '    dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;'),
                ('    oldY = slot->bones[BONE_PELVIS].pos.y;\n', ''),
                ('    dy = oldY - jetSki->position.y;',
                 '    dy = slot->bones[BONE_PELVIS].pos.y - jetSki->position.y;'),
                ('    oldZ = slot->bones[BONE_PELVIS].pos.z;\n', ''),
                ('    dz = oldZ - jetSki->position.z;',
                 '    dz = slot->bones[BONE_PELVIS].pos.z - jetSki->position.z;'),
                ('    lean = jetSki->sideSlipMaybe',
                 '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                 '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                 '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                 '    lean = jetSki->sideSlipMaybe')],
 'XYZ_afterlean': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n', ''),
                   ('    dx = oldX - jetSki->position.x;',
                    '    dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;'),
                   ('    oldY = slot->bones[BONE_PELVIS].pos.y;\n', ''),
                   ('    dy = oldY - jetSki->position.y;',
                    '    dy = slot->bones[BONE_PELVIS].pos.y - jetSki->position.y;'),
                   ('    oldZ = slot->bones[BONE_PELVIS].pos.z;\n', ''),
                   ('    dz = oldZ - jetSki->position.z;',
                    '    dz = slot->bones[BONE_PELVIS].pos.z - jetSki->position.z;'),
                   ('    pelvis.x = dx +',
                    '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                    '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                    '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                    '    pelvis.x = dx +')],
 'XYZ_beforestore': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n', ''),
                     ('    dx = oldX - jetSki->position.x;',
                      '    dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;'),
                     ('    oldY = slot->bones[BONE_PELVIS].pos.y;\n', ''),
                     ('    dy = oldY - jetSki->position.y;',
                      '    dy = slot->bones[BONE_PELVIS].pos.y - jetSki->position.y;'),
                     ('    oldZ = slot->bones[BONE_PELVIS].pos.z;\n', ''),
                     ('    dz = oldZ - jetSki->position.z;',
                      '    dz = slot->bones[BONE_PELVIS].pos.z - jetSki->position.z;'),
                     ('    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n',
                      '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                      '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                      '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                      '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n')],
 'XY_afterd': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n', ''),
               ('    dx = oldX - jetSki->position.x;', '    dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;'),
               ('    oldY = slot->bones[BONE_PELVIS].pos.y;\n', ''),
               ('    dy = oldY - jetSki->position.y;', '    dy = slot->bones[BONE_PELVIS].pos.y - jetSki->position.y;'),
               ('    k = (0.9f',
                '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                '    k = (0.9f')],
 'XY_afterk': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n', ''),
               ('    dx = oldX - jetSki->position.x;', '    dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;'),
               ('    oldY = slot->bones[BONE_PELVIS].pos.y;\n', ''),
               ('    dy = oldY - jetSki->position.y;', '    dy = slot->bones[BONE_PELVIS].pos.y - jetSki->position.y;'),
               ('    lean = jetSki->sideSlipMaybe',
                '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                '    lean = jetSki->sideSlipMaybe')],
 'XY_afterlean': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n', ''),
                  ('    dx = oldX - jetSki->position.x;',
                   '    dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;'),
                  ('    oldY = slot->bones[BONE_PELVIS].pos.y;\n', ''),
                  ('    dy = oldY - jetSki->position.y;',
                   '    dy = slot->bones[BONE_PELVIS].pos.y - jetSki->position.y;'),
                  ('    pelvis.x = dx +',
                   '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                   '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                   '    pelvis.x = dx +')],
 'XY_beforestore': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n', ''),
                    ('    dx = oldX - jetSki->position.x;',
                     '    dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;'),
                    ('    oldY = slot->bones[BONE_PELVIS].pos.y;\n', ''),
                    ('    dy = oldY - jetSki->position.y;',
                     '    dy = slot->bones[BONE_PELVIS].pos.y - jetSki->position.y;'),
                    ('    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n',
                     '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                     '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                     '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n')],
 'all_reread': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                 '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                 '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n',
                 ''),
                ('    dx = oldX - jetSki->position.x;',
                 '    dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;'),
                ('    dy = oldY - jetSki->position.y;',
                 '    dy = slot->bones[BONE_PELVIS].pos.y - jetSki->position.y;'),
                ('    dz = oldZ - jetSki->position.z;',
                 '    dz = slot->bones[BONE_PELVIS].pos.z - jetSki->position.z;'),
                ('    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                 '    moveX = pelvis.x - oldX;\n'
                 '    moveY = pelvis.y - oldY;\n'
                 '    moveZ = pelvis.z - oldZ;\n',
                 '    moveX = pelvis.x - slot->bones[BONE_PELVIS].pos.x;\n'
                 '    moveY = pelvis.y - slot->bones[BONE_PELVIS].pos.y;\n'
                 '    moveZ = pelvis.z - slot->bones[BONE_PELVIS].pos.z;\n'
                 '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'),
                ('    f32 oldX;\n', '')],
 'pelvis sum P+K+L+d': [('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                         'jetSki->upDir.x));\n',
                         '    pelvis.x = jetSki->position.x + k * jetSki->upDir.x + lean * jetSki->leftDir.x + dx;\n'),
                        ('    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                         'jetSki->upDir.y));\n',
                         '    pelvis.y = jetSki->position.y + k * jetSki->upDir.y + lean * jetSki->leftDir.y + dy;\n'),
                        ('    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                         'jetSki->upDir.z));\n',
                         '    pelvis.z = jetSki->position.z + k * jetSki->upDir.z + lean * jetSki->leftDir.z + dz;\n')],
 'pelvis sum d+(P+K+L)': [('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                           'jetSki->upDir.x));\n',
                           '    pelvis.x = dx + (jetSki->position.x + k * jetSki->upDir.x + lean * '
                           'jetSki->leftDir.x);\n'),
                          ('    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                           'jetSki->upDir.y));\n',
                           '    pelvis.y = dy + (jetSki->position.y + k * jetSki->upDir.y + lean * '
                           'jetSki->leftDir.y);\n'),
                          ('    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                           'jetSki->upDir.z));\n',
                           '    pelvis.z = dz + (jetSki->position.z + k * jetSki->upDir.z + lean * '
                           'jetSki->leftDir.z);\n')],
 'pelvis f32[3]': [('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                    '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                    '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
                    '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                    '    moveX = pelvis.x - oldX;\n'
                    '    moveY = pelvis.y - oldY;\n'
                    '    moveZ = pelvis.z - oldZ;\n'
                    '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                    '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n'
                    '    slot->bones[BONE_ABDOMEN].pos.x = pelvis.x;\n'
                    '    slot->bones[BONE_ABDOMEN].pos.y = pelvis.y;\n'
                    '    slot->bones[BONE_ABDOMEN].pos.z = pelvis.z;\n',
                    '    pelvis[0] = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                    '    pelvis[1] = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                    '    pelvis[2] = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
                    '    slot->bones[BONE_PELVIS].pos.x = pelvis[0];\n'
                    '    moveX = pelvis[0] - oldX;\n'
                    '    moveY = pelvis[1] - oldY;\n'
                    '    moveZ = pelvis[2] - oldZ;\n'
                    '    slot->bones[BONE_PELVIS].pos.y = pelvis[1];\n'
                    '    slot->bones[BONE_PELVIS].pos.z = pelvis[2];\n'
                    '    slot->bones[BONE_ABDOMEN].pos.x = pelvis[0];\n'
                    '    slot->bones[BONE_ABDOMEN].pos.y = pelvis[1];\n'
                    '    slot->bones[BONE_ABDOMEN].pos.z = pelvis[2];\n'),
                   ("    Vec pelvis; // the pelvis's new position\n", '    f32 pelvis[3];\n')],
 'lean inline': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                  '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                  '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                  '    dx = oldX - jetSki->position.x;\n'
                  '    dy = oldY - jetSki->position.y;\n'
                  '    dz = oldZ - jetSki->position.z;\n'
                  '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                  '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                  '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                  '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                  '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                  '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
                  '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                  '    moveX = pelvis.x - oldX;\n'
                  '    moveY = pelvis.y - oldY;\n'
                  '    moveZ = pelvis.z - oldZ;\n',
                  '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                  '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                  '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                  '    dx = oldX - jetSki->position.x;\n'
                  '    dy = oldY - jetSki->position.y;\n'
                  '    dz = oldZ - jetSki->position.z;\n'
                  '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + '
                  'dz * jetSki->upDir.z);\n'
                  '    pelvis.x = dx + ((jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character]) * '
                  'jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                  '    pelvis.y = dy + ((jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character]) * '
                  'jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                  '    pelvis.z = dz + ((jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character]) * '
                  'jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
                  '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                  '    moveX = pelvis.x - oldX;\n'
                  '    moveY = pelvis.y - oldY;\n'
                  '    moveZ = pelvis.z - oldZ;\n')],
 'XYZ_xm k inline': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                      '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                      '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                      '    dx = oldX - jetSki->position.x;\n'
                      '    dy = oldY - jetSki->position.y;\n'
                      '    dz = oldZ - jetSki->position.z;\n'
                      '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                      '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                      '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                      '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                      '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                      '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
                      '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                      '    moveX = pelvis.x - oldX;\n'
                      '    moveY = pelvis.y - oldY;\n'
                      '    moveZ = pelvis.z - oldZ;\n',
                      '    dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;\n'
                      '    dy = slot->bones[BONE_PELVIS].pos.y - jetSki->position.y;\n'
                      '    dz = slot->bones[BONE_PELVIS].pos.z - jetSki->position.z;\n'
                      '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                      '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + ((0.9f * '
                      'jetSki->riderVertSwayRatio - 0.9f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                      'jetSki->upDir.z)) * jetSki->upDir.x));\n'
                      '    moveX = pelvis.x - slot->bones[BONE_PELVIS].pos.x;\n'
                      '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + ((0.9f * '
                      'jetSki->riderVertSwayRatio - 0.9f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                      'jetSki->upDir.z)) * jetSki->upDir.y));\n'
                      '    moveY = pelvis.y - slot->bones[BONE_PELVIS].pos.y;\n'
                      '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + ((0.9f * '
                      'jetSki->riderVertSwayRatio - 0.9f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                      'jetSki->upDir.z)) * jetSki->upDir.z));\n'
                      '    moveZ = pelvis.z - slot->bones[BONE_PELVIS].pos.z;\n'
                      '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'),
                     ('    f32 oldX;\n    f32 oldZ;\n', ''),
                     ('    f32 oldY;\n', '')],
 'second moves in dx': [('    moveX = pelvis.x - oldX;\n'
                         '    moveY = pelvis.y - oldY;\n'
                         '    moveZ = pelvis.z - oldZ;\n'
                         '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                         '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n'
                         '    slot->bones[BONE_ABDOMEN].pos.x = pelvis.x;\n'
                         '    slot->bones[BONE_ABDOMEN].pos.y = pelvis.y;\n'
                         '    slot->bones[BONE_ABDOMEN].pos.z = pelvis.z;\n'
                         '    slot->bones[BONE_LEFT_THIGH].pos.x += moveX;\n'
                         '    slot->bones[BONE_LEFT_THIGH].pos.y += moveY;\n'
                         '    slot->bones[BONE_LEFT_THIGH].pos.z += moveZ;\n'
                         '    slot->bones[BONE_RIGHT_THIGH].pos.x += moveX;\n'
                         '    slot->bones[BONE_RIGHT_THIGH].pos.y += moveY;\n'
                         '    slot->bones[BONE_RIGHT_THIGH].pos.z += moveZ;\n',
                         '    moveX = pelvis.x - oldX;\n'
                         '    moveY = pelvis.y - oldY;\n'
                         '    moveZ = pelvis.z - oldZ;\n'
                         '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                         '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n'
                         '    slot->bones[BONE_ABDOMEN].pos.x = pelvis.x;\n'
                         '    slot->bones[BONE_ABDOMEN].pos.y = pelvis.y;\n'
                         '    slot->bones[BONE_ABDOMEN].pos.z = pelvis.z;\n'
                         '    slot->bones[BONE_LEFT_THIGH].pos.x += moveX;\n'
                         '    slot->bones[BONE_LEFT_THIGH].pos.y += moveY;\n'
                         '    slot->bones[BONE_LEFT_THIGH].pos.z += moveZ;\n'
                         '    slot->bones[BONE_RIGHT_THIGH].pos.x += moveX;\n'
                         '    slot->bones[BONE_RIGHT_THIGH].pos.y += moveY;\n'
                         '    slot->bones[BONE_RIGHT_THIGH].pos.z += moveZ;\n'),
                        ('    moveX = slot->bones[BONE_PELVIS].pos.x - slot->bones[BONE_ABDOMEN].pos.x;\n'
                         '    moveY = slot->bones[BONE_PELVIS].pos.y - slot->bones[BONE_ABDOMEN].pos.y;\n'
                         '    moveZ = slot->bones[BONE_PELVIS].pos.z - slot->bones[BONE_ABDOMEN].pos.z;\n'
                         '    slot->bones[BONE_ABDOMEN].pos.x += moveX;\n'
                         '    slot->bones[BONE_ABDOMEN].pos.y += moveY;\n'
                         '    slot->bones[BONE_ABDOMEN].pos.z += moveZ;\n',
                         '    dx = slot->bones[BONE_PELVIS].pos.x - slot->bones[BONE_ABDOMEN].pos.x;\n'
                         '    dy = slot->bones[BONE_PELVIS].pos.y - slot->bones[BONE_ABDOMEN].pos.y;\n'
                         '    dz = slot->bones[BONE_PELVIS].pos.z - slot->bones[BONE_ABDOMEN].pos.z;\n'
                         '    slot->bones[BONE_ABDOMEN].pos.x += dx;\n'
                         '    slot->bones[BONE_ABDOMEN].pos.y += dy;\n'
                         '    slot->bones[BONE_ABDOMEN].pos.z += dz;\n'),
                        ('        slot->bones[track].pos.x += moveX;\n'
                         '        slot->bones[track].pos.y += moveY;\n'
                         '        slot->bones[track].pos.z += moveZ;\n',
                         '        slot->bones[track].pos.x += dx;\n'
                         '        slot->bones[track].pos.y += dy;\n'
                         '        slot->bones[track].pos.z += dz;\n')],
 'second moves own locals': [('    moveX = pelvis.x - oldX;\n'
                              '    moveY = pelvis.y - oldY;\n'
                              '    moveZ = pelvis.z - oldZ;\n'
                              '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                              '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n'
                              '    slot->bones[BONE_ABDOMEN].pos.x = pelvis.x;\n'
                              '    slot->bones[BONE_ABDOMEN].pos.y = pelvis.y;\n'
                              '    slot->bones[BONE_ABDOMEN].pos.z = pelvis.z;\n'
                              '    slot->bones[BONE_LEFT_THIGH].pos.x += moveX;\n'
                              '    slot->bones[BONE_LEFT_THIGH].pos.y += moveY;\n'
                              '    slot->bones[BONE_LEFT_THIGH].pos.z += moveZ;\n'
                              '    slot->bones[BONE_RIGHT_THIGH].pos.x += moveX;\n'
                              '    slot->bones[BONE_RIGHT_THIGH].pos.y += moveY;\n'
                              '    slot->bones[BONE_RIGHT_THIGH].pos.z += moveZ;\n',
                              '    moveX = pelvis.x - oldX;\n'
                              '    moveY = pelvis.y - oldY;\n'
                              '    moveZ = pelvis.z - oldZ;\n'
                              '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                              '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n'
                              '    slot->bones[BONE_ABDOMEN].pos.x = pelvis.x;\n'
                              '    slot->bones[BONE_ABDOMEN].pos.y = pelvis.y;\n'
                              '    slot->bones[BONE_ABDOMEN].pos.z = pelvis.z;\n'
                              '    slot->bones[BONE_LEFT_THIGH].pos.x += moveX;\n'
                              '    slot->bones[BONE_LEFT_THIGH].pos.y += moveY;\n'
                              '    slot->bones[BONE_LEFT_THIGH].pos.z += moveZ;\n'
                              '    slot->bones[BONE_RIGHT_THIGH].pos.x += moveX;\n'
                              '    slot->bones[BONE_RIGHT_THIGH].pos.y += moveY;\n'
                              '    slot->bones[BONE_RIGHT_THIGH].pos.z += moveZ;\n'),
                             ('    moveX = slot->bones[BONE_PELVIS].pos.x - slot->bones[BONE_ABDOMEN].pos.x;\n'
                              '    moveY = slot->bones[BONE_PELVIS].pos.y - slot->bones[BONE_ABDOMEN].pos.y;\n'
                              '    moveZ = slot->bones[BONE_PELVIS].pos.z - slot->bones[BONE_ABDOMEN].pos.z;\n'
                              '    slot->bones[BONE_ABDOMEN].pos.x += moveX;\n'
                              '    slot->bones[BONE_ABDOMEN].pos.y += moveY;\n'
                              '    slot->bones[BONE_ABDOMEN].pos.z += moveZ;\n',
                              '    offX = slot->bones[BONE_PELVIS].pos.x - slot->bones[BONE_ABDOMEN].pos.x;\n'
                              '    offY = slot->bones[BONE_PELVIS].pos.y - slot->bones[BONE_ABDOMEN].pos.y;\n'
                              '    offZ = slot->bones[BONE_PELVIS].pos.z - slot->bones[BONE_ABDOMEN].pos.z;\n'
                              '    slot->bones[BONE_ABDOMEN].pos.x += offX;\n'
                              '    slot->bones[BONE_ABDOMEN].pos.y += offY;\n'
                              '    slot->bones[BONE_ABDOMEN].pos.z += offZ;\n'),
                             ('        slot->bones[track].pos.x += moveX;\n'
                              '        slot->bones[track].pos.y += moveY;\n'
                              '        slot->bones[track].pos.z += moveZ;\n',
                              '        slot->bones[track].pos.x += offX;\n'
                              '        slot->bones[track].pos.y += offY;\n'
                              '        slot->bones[track].pos.z += offZ;\n'),
                             ('    f32 weight;\n', '    f32 offX;\n    f32 offY;\n    f32 offZ;\n    f32 weight;\n')],
 'first moves in dx': [('    moveX = pelvis.x - oldX;\n'
                        '    moveY = pelvis.y - oldY;\n'
                        '    moveZ = pelvis.z - oldZ;\n'
                        '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                        '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n'
                        '    slot->bones[BONE_ABDOMEN].pos.x = pelvis.x;\n'
                        '    slot->bones[BONE_ABDOMEN].pos.y = pelvis.y;\n'
                        '    slot->bones[BONE_ABDOMEN].pos.z = pelvis.z;\n'
                        '    slot->bones[BONE_LEFT_THIGH].pos.x += moveX;\n'
                        '    slot->bones[BONE_LEFT_THIGH].pos.y += moveY;\n'
                        '    slot->bones[BONE_LEFT_THIGH].pos.z += moveZ;\n'
                        '    slot->bones[BONE_RIGHT_THIGH].pos.x += moveX;\n'
                        '    slot->bones[BONE_RIGHT_THIGH].pos.y += moveY;\n'
                        '    slot->bones[BONE_RIGHT_THIGH].pos.z += moveZ;\n',
                        '    dx = pelvis.x - oldX;\n'
                        '    dy = pelvis.y - oldY;\n'
                        '    dz = pelvis.z - oldZ;\n'
                        '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                        '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n'
                        '    slot->bones[BONE_ABDOMEN].pos.x = pelvis.x;\n'
                        '    slot->bones[BONE_ABDOMEN].pos.y = pelvis.y;\n'
                        '    slot->bones[BONE_ABDOMEN].pos.z = pelvis.z;\n'
                        '    slot->bones[BONE_LEFT_THIGH].pos.x += dx;\n'
                        '    slot->bones[BONE_LEFT_THIGH].pos.y += dy;\n'
                        '    slot->bones[BONE_LEFT_THIGH].pos.z += dz;\n'
                        '    slot->bones[BONE_RIGHT_THIGH].pos.x += dx;\n'
                        '    slot->bones[BONE_RIGHT_THIGH].pos.y += dy;\n'
                        '    slot->bones[BONE_RIGHT_THIGH].pos.z += dz;\n'),
                       ('    moveX = slot->bones[BONE_PELVIS].pos.x - slot->bones[BONE_ABDOMEN].pos.x;\n'
                        '    moveY = slot->bones[BONE_PELVIS].pos.y - slot->bones[BONE_ABDOMEN].pos.y;\n'
                        '    moveZ = slot->bones[BONE_PELVIS].pos.z - slot->bones[BONE_ABDOMEN].pos.z;\n'
                        '    slot->bones[BONE_ABDOMEN].pos.x += moveX;\n'
                        '    slot->bones[BONE_ABDOMEN].pos.y += moveY;\n'
                        '    slot->bones[BONE_ABDOMEN].pos.z += moveZ;\n',
                        '    moveX = slot->bones[BONE_PELVIS].pos.x - slot->bones[BONE_ABDOMEN].pos.x;\n'
                        '    moveY = slot->bones[BONE_PELVIS].pos.y - slot->bones[BONE_ABDOMEN].pos.y;\n'
                        '    moveZ = slot->bones[BONE_PELVIS].pos.z - slot->bones[BONE_ABDOMEN].pos.z;\n'
                        '    slot->bones[BONE_ABDOMEN].pos.x += moveX;\n'
                        '    slot->bones[BONE_ABDOMEN].pos.y += moveY;\n'
                        '    slot->bones[BONE_ABDOMEN].pos.z += moveZ;\n'),
                       ('        slot->bones[track].pos.x += moveX;\n'
                        '        slot->bones[track].pos.y += moveY;\n'
                        '        slot->bones[track].pos.z += moveZ;\n',
                        '        slot->bones[track].pos.x += moveX;\n'
                        '        slot->bones[track].pos.y += moveY;\n'
                        '        slot->bones[track].pos.z += moveZ;\n')],
 'dx += pelvis, Vec kept': [('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                             'jetSki->upDir.x));\n'
                             '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                             'jetSki->upDir.y));\n'
                             '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                             'jetSki->upDir.z));\n'
                             '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                             '    moveX = pelvis.x - oldX;\n'
                             '    moveY = pelvis.y - oldY;\n'
                             '    moveZ = pelvis.z - oldZ;\n'
                             '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                             '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n'
                             '    slot->bones[BONE_ABDOMEN].pos.x = pelvis.x;\n'
                             '    slot->bones[BONE_ABDOMEN].pos.y = pelvis.y;\n'
                             '    slot->bones[BONE_ABDOMEN].pos.z = pelvis.z;\n',
                             '    dx += lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x);\n'
                             '    dy += lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y);\n'
                             '    dz += lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z);\n'
                             '    slot->bones[BONE_PELVIS].pos.x = dx;\n'
                             '    moveX = dx - oldX;\n'
                             '    moveY = dy - oldY;\n'
                             '    moveZ = dz - oldZ;\n'
                             '    slot->bones[BONE_PELVIS].pos.y = dy;\n'
                             '    slot->bones[BONE_PELVIS].pos.z = dz;\n'
                             '    slot->bones[BONE_ABDOMEN].pos.x = dx;\n'
                             '    slot->bones[BONE_ABDOMEN].pos.y = dy;\n'
                             '    slot->bones[BONE_ABDOMEN].pos.z = dz;\n')],
 'dx += pelvis': [('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                   '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                   '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
                   '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                   '    moveX = pelvis.x - oldX;\n'
                   '    moveY = pelvis.y - oldY;\n'
                   '    moveZ = pelvis.z - oldZ;\n'
                   '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                   '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n'
                   '    slot->bones[BONE_ABDOMEN].pos.x = pelvis.x;\n'
                   '    slot->bones[BONE_ABDOMEN].pos.y = pelvis.y;\n'
                   '    slot->bones[BONE_ABDOMEN].pos.z = pelvis.z;\n',
                   '    dx += lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x);\n'
                   '    dy += lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y);\n'
                   '    dz += lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z);\n'
                   '    slot->bones[BONE_PELVIS].pos.x = dx;\n'
                   '    moveX = dx - oldX;\n'
                   '    moveY = dy - oldY;\n'
                   '    moveZ = dz - oldZ;\n'
                   '    slot->bones[BONE_PELVIS].pos.y = dy;\n'
                   '    slot->bones[BONE_PELVIS].pos.z = dz;\n'
                   '    slot->bones[BONE_ABDOMEN].pos.x = dx;\n'
                   '    slot->bones[BONE_ABDOMEN].pos.y = dy;\n'
                   '    slot->bones[BONE_ABDOMEN].pos.z = dz;\n'),
                  ("    Vec pelvis; // the pelvis's new position\n", '')],
 'pos pointer local': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                        '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                        '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                        '    dx = oldX - jetSki->position.x;\n'
                        '    dy = oldY - jetSki->position.y;\n'
                        '    dz = oldZ - jetSki->position.z;\n'
                        '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                        '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                        '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                        '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                        '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                        '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
                        '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                        '    moveX = pelvis.x - oldX;\n'
                        '    moveY = pelvis.y - oldY;\n'
                        '    moveZ = pelvis.z - oldZ;\n',
                        '    pos = &jetSki->position;\n'
                        '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                        '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                        '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                        '    dx = oldX - pos->x;\n'
                        '    dy = oldY - pos->y;\n'
                        '    dz = oldZ - pos->z;\n'
                        '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                        '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                        '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                        '    pelvis.x = dx + (lean * jetSki->leftDir.x + (pos->x + k * jetSki->upDir.x));\n'
                        '    pelvis.y = dy + (lean * jetSki->leftDir.y + (pos->y + k * jetSki->upDir.y));\n'
                        '    pelvis.z = dz + (lean * jetSki->leftDir.z + (pos->z + k * jetSki->upDir.z));\n'
                        '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                        '    moveX = pelvis.x - oldX;\n'
                        '    moveY = pelvis.y - oldY;\n'
                        '    moveZ = pelvis.z - oldZ;\n'),
                       ('    f32 oldX;\n', '    Vec* pos;\n    f32 oldX;\n')],
 'up pointer local': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                       '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                       '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                       '    dx = oldX - jetSki->position.x;\n'
                       '    dy = oldY - jetSki->position.y;\n'
                       '    dz = oldZ - jetSki->position.z;\n'
                       '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                       '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                       '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                       '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                       '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                       '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
                       '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                       '    moveX = pelvis.x - oldX;\n'
                       '    moveY = pelvis.y - oldY;\n'
                       '    moveZ = pelvis.z - oldZ;\n',
                       '    up = &jetSki->upDir;\n'
                       '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                       '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                       '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                       '    dx = oldX - jetSki->position.x;\n'
                       '    dy = oldY - jetSki->position.y;\n'
                       '    dz = oldZ - jetSki->position.z;\n'
                       '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                       '        (dx * up->x + dy * up->y + dz * up->z);\n'
                       '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                       '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * up->x));\n'
                       '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * up->y));\n'
                       '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * up->z));\n'
                       '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                       '    moveX = pelvis.x - oldX;\n'
                       '    moveY = pelvis.y - oldY;\n'
                       '    moveZ = pelvis.z - oldZ;\n'),
                      ('    f32 oldX;\n', '    Vec* up;\n    f32 oldX;\n')],
 'left pointer local': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                         '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                         '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                         '    dx = oldX - jetSki->position.x;\n'
                         '    dy = oldY - jetSki->position.y;\n'
                         '    dz = oldZ - jetSki->position.z;\n'
                         '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                         '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                         '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                         '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                         'jetSki->upDir.x));\n'
                         '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                         'jetSki->upDir.y));\n'
                         '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                         'jetSki->upDir.z));\n'
                         '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                         '    moveX = pelvis.x - oldX;\n'
                         '    moveY = pelvis.y - oldY;\n'
                         '    moveZ = pelvis.z - oldZ;\n',
                         '    left = &jetSki->leftDir;\n'
                         '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                         '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                         '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                         '    dx = oldX - jetSki->position.x;\n'
                         '    dy = oldY - jetSki->position.y;\n'
                         '    dz = oldZ - jetSki->position.z;\n'
                         '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                         '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                         '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                         '    pelvis.x = dx + (lean * left->x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                         '    pelvis.y = dy + (lean * left->y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                         '    pelvis.z = dz + (lean * left->z + (jetSki->position.z + k * jetSki->upDir.z));\n'
                         '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                         '    moveX = pelvis.x - oldX;\n'
                         '    moveY = pelvis.y - oldY;\n'
                         '    moveZ = pelvis.z - oldZ;\n'),
                        ('    f32 oldX;\n', '    Vec* left;\n    f32 oldX;\n')],
 'pos up left pointer locals': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                                 '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                                 '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                                 '    dx = oldX - jetSki->position.x;\n'
                                 '    dy = oldY - jetSki->position.y;\n'
                                 '    dz = oldZ - jetSki->position.z;\n'
                                 '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                                 '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                                 '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                                 '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                                 'jetSki->upDir.x));\n'
                                 '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                                 'jetSki->upDir.y));\n'
                                 '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                                 'jetSki->upDir.z));\n'
                                 '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                                 '    moveX = pelvis.x - oldX;\n'
                                 '    moveY = pelvis.y - oldY;\n'
                                 '    moveZ = pelvis.z - oldZ;\n',
                                 '    pos = &jetSki->position;\n'
                                 '    up = &jetSki->upDir;\n'
                                 '    left = &jetSki->leftDir;\n'
                                 '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                                 '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                                 '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                                 '    dx = oldX - pos->x;\n'
                                 '    dy = oldY - pos->y;\n'
                                 '    dz = oldZ - pos->z;\n'
                                 '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                                 '        (dx * up->x + dy * up->y + dz * up->z);\n'
                                 '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                                 '    pelvis.x = dx + (lean * left->x + (pos->x + k * up->x));\n'
                                 '    pelvis.y = dy + (lean * left->y + (pos->y + k * up->y));\n'
                                 '    pelvis.z = dz + (lean * left->z + (pos->z + k * up->z));\n'
                                 '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                                 '    moveX = pelvis.x - oldX;\n'
                                 '    moveY = pelvis.y - oldY;\n'
                                 '    moveZ = pelvis.z - oldZ;\n'),
                                ('    f32 oldX;\n', '    Vec* pos;\n    Vec* up;\n    Vec* left;\n    f32 oldX;\n')],
 'track RiderBone': [('    s32 track;\n', '    RiderBone track;\n')],
 'track long': [('    s32 track;\n', '    long track;\n')],
 'trackIds RiderBone': [('    s32 trackIds[7] = {', '    RiderBone trackIds[7] = {')],
 'track s16': [('    s32 track;\n', '    s16 track;\n')],
 'old Vec': [('    f32 oldX;\n'
              '    f32 oldZ;\n'
              '    f32 dx;\n'
              '    f32 dy;\n'
              '    f32 dz;\n'
              '    f32 oldY;\n'
              '    f32 k;\n'
              '    f32 lean;\n'
              '    f32 moveX;\n'
              '    f32 moveY;\n'
              '    f32 moveZ;\n',
              '    f32 dx;\n'
              '    f32 dy;\n'
              '    f32 dz;\n'
              '    f32 k;\n'
              '    f32 lean;\n'
              '    f32 moveX;\n'
              '    f32 moveY;\n'
              '    f32 moveZ;\n'),
             ("    Vec pelvis; // the pelvis's new position\n",
              '    Vec old;\n    f32 pelvisX;\n    f32 pelvisY;\n    f32 pelvisZ;\n'),
             ('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
              '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
              '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
              '    dx = oldX - jetSki->position.x;\n'
              '    dy = oldY - jetSki->position.y;\n'
              '    dz = oldZ - jetSki->position.z;\n'
              '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
              '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
              '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
              '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
              '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
              '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
              '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
              '    moveX = pelvis.x - oldX;\n'
              '    moveY = pelvis.y - oldY;\n'
              '    moveZ = pelvis.z - oldZ;\n'
              '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
              '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n'
              '    slot->bones[BONE_ABDOMEN].pos.x = pelvis.x;\n'
              '    slot->bones[BONE_ABDOMEN].pos.y = pelvis.y;\n'
              '    slot->bones[BONE_ABDOMEN].pos.z = pelvis.z;\n',
              '    old.x = slot->bones[BONE_PELVIS].pos.x;\n'
              '    old.y = slot->bones[BONE_PELVIS].pos.y;\n'
              '    old.z = slot->bones[BONE_PELVIS].pos.z;\n'
              '    dx = old.x - jetSki->position.x;\n'
              '    dy = old.y - jetSki->position.y;\n'
              '    dz = old.z - jetSki->position.z;\n'
              '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
              '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
              '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
              '    pelvisX = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
              '    pelvisY = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
              '    pelvisZ = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
              '    slot->bones[BONE_PELVIS].pos.x = pelvisX;\n'
              '    moveX = pelvisX - old.x;\n'
              '    moveY = pelvisY - old.y;\n'
              '    moveZ = pelvisZ - old.z;\n'
              '    slot->bones[BONE_PELVIS].pos.y = pelvisY;\n'
              '    slot->bones[BONE_PELVIS].pos.z = pelvisZ;\n'
              '    slot->bones[BONE_ABDOMEN].pos.x = pelvisX;\n'
              '    slot->bones[BONE_ABDOMEN].pos.y = pelvisY;\n'
              '    slot->bones[BONE_ABDOMEN].pos.z = pelvisZ;\n')],
 'moves Vec': [('    f32 oldX;\n'
                '    f32 oldZ;\n'
                '    f32 dx;\n'
                '    f32 dy;\n'
                '    f32 dz;\n'
                '    f32 oldY;\n'
                '    f32 k;\n'
                '    f32 lean;\n'
                '    f32 moveX;\n'
                '    f32 moveY;\n'
                '    f32 moveZ;\n',
                '    f32 oldX;\n'
                '    f32 oldZ;\n'
                '    f32 dx;\n'
                '    f32 dy;\n'
                '    f32 dz;\n'
                '    f32 oldY;\n'
                '    f32 k;\n'
                '    f32 lean;\n'),
               ("    Vec pelvis; // the pelvis's new position\n",
                '    f32 pelvisX;\n    f32 pelvisY;\n    f32 pelvisZ;\n    Vec move;\n'),
               ('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                '    dx = oldX - jetSki->position.x;\n'
                '    dy = oldY - jetSki->position.y;\n'
                '    dz = oldZ - jetSki->position.z;\n'
                '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
                '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                '    moveX = pelvis.x - oldX;\n'
                '    moveY = pelvis.y - oldY;\n'
                '    moveZ = pelvis.z - oldZ;\n'
                '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n'
                '    slot->bones[BONE_ABDOMEN].pos.x = pelvis.x;\n'
                '    slot->bones[BONE_ABDOMEN].pos.y = pelvis.y;\n'
                '    slot->bones[BONE_ABDOMEN].pos.z = pelvis.z;\n',
                '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                '    dx = oldX - jetSki->position.x;\n'
                '    dy = oldY - jetSki->position.y;\n'
                '    dz = oldZ - jetSki->position.z;\n'
                '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                '    pelvisX = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                '    pelvisY = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                '    pelvisZ = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
                '    slot->bones[BONE_PELVIS].pos.x = pelvisX;\n'
                '    move.x = pelvisX - oldX;\n'
                '    move.y = pelvisY - oldY;\n'
                '    move.z = pelvisZ - oldZ;\n'
                '    slot->bones[BONE_PELVIS].pos.y = pelvisY;\n'
                '    slot->bones[BONE_PELVIS].pos.z = pelvisZ;\n'
                '    slot->bones[BONE_ABDOMEN].pos.x = pelvisX;\n'
                '    slot->bones[BONE_ABDOMEN].pos.y = pelvisY;\n'
                '    slot->bones[BONE_ABDOMEN].pos.z = pelvisZ;\n'),
               ('    slot->bones[BONE_LEFT_THIGH].pos.x += moveX;\n'
                '    slot->bones[BONE_LEFT_THIGH].pos.y += moveY;\n'
                '    slot->bones[BONE_LEFT_THIGH].pos.z += moveZ;\n'
                '    slot->bones[BONE_RIGHT_THIGH].pos.x += moveX;\n'
                '    slot->bones[BONE_RIGHT_THIGH].pos.y += moveY;\n'
                '    slot->bones[BONE_RIGHT_THIGH].pos.z += moveZ;\n',
                '    slot->bones[BONE_LEFT_THIGH].pos.x += move.x;\n'
                '    slot->bones[BONE_LEFT_THIGH].pos.y += move.y;\n'
                '    slot->bones[BONE_LEFT_THIGH].pos.z += move.z;\n'
                '    slot->bones[BONE_RIGHT_THIGH].pos.x += move.x;\n'
                '    slot->bones[BONE_RIGHT_THIGH].pos.y += move.y;\n'
                '    slot->bones[BONE_RIGHT_THIGH].pos.z += move.z;\n'),
               ('    moveX = slot->bones[BONE_PELVIS].pos.x - slot->bones[BONE_ABDOMEN].pos.x;\n'
                '    moveY = slot->bones[BONE_PELVIS].pos.y - slot->bones[BONE_ABDOMEN].pos.y;\n'
                '    moveZ = slot->bones[BONE_PELVIS].pos.z - slot->bones[BONE_ABDOMEN].pos.z;\n'
                '    slot->bones[BONE_ABDOMEN].pos.x += moveX;\n'
                '    slot->bones[BONE_ABDOMEN].pos.y += moveY;\n'
                '    slot->bones[BONE_ABDOMEN].pos.z += moveZ;\n',
                '    move.x = slot->bones[BONE_PELVIS].pos.x - slot->bones[BONE_ABDOMEN].pos.x;\n'
                '    move.y = slot->bones[BONE_PELVIS].pos.y - slot->bones[BONE_ABDOMEN].pos.y;\n'
                '    move.z = slot->bones[BONE_PELVIS].pos.z - slot->bones[BONE_ABDOMEN].pos.z;\n'
                '    slot->bones[BONE_ABDOMEN].pos.x += move.x;\n'
                '    slot->bones[BONE_ABDOMEN].pos.y += move.y;\n'
                '    slot->bones[BONE_ABDOMEN].pos.z += move.z;\n'),
               ('        slot->bones[track].pos.x += moveX;\n'
                '        slot->bones[track].pos.y += moveY;\n'
                '        slot->bones[track].pos.z += moveZ;\n',
                '        slot->bones[track].pos.x += move.x;\n'
                '        slot->bones[track].pos.y += move.y;\n'
                '        slot->bones[track].pos.z += move.z;\n')],
 'd Vec pelvis named': [('    f32 oldX;\n'
                         '    f32 oldZ;\n'
                         '    f32 dx;\n'
                         '    f32 dy;\n'
                         '    f32 dz;\n'
                         '    f32 oldY;\n'
                         '    f32 k;\n'
                         '    f32 lean;\n'
                         '    f32 moveX;\n'
                         '    f32 moveY;\n'
                         '    f32 moveZ;\n',
                         '    f32 oldX;\n'
                         '    f32 oldZ;\n'
                         '    f32 oldY;\n'
                         '    f32 k;\n'
                         '    f32 lean;\n'
                         '    f32 moveX;\n'
                         '    f32 moveY;\n'
                         '    f32 moveZ;\n'),
                        ("    Vec pelvis; // the pelvis's new position\n",
                         '    Vec d;\n    f32 pelvisX;\n    f32 pelvisY;\n    f32 pelvisZ;\n'),
                        ('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                         '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                         '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                         '    dx = oldX - jetSki->position.x;\n'
                         '    dy = oldY - jetSki->position.y;\n'
                         '    dz = oldZ - jetSki->position.z;\n'
                         '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                         '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                         '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                         '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                         'jetSki->upDir.x));\n'
                         '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                         'jetSki->upDir.y));\n'
                         '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                         'jetSki->upDir.z));\n'
                         '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                         '    moveX = pelvis.x - oldX;\n'
                         '    moveY = pelvis.y - oldY;\n'
                         '    moveZ = pelvis.z - oldZ;\n'
                         '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                         '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n'
                         '    slot->bones[BONE_ABDOMEN].pos.x = pelvis.x;\n'
                         '    slot->bones[BONE_ABDOMEN].pos.y = pelvis.y;\n'
                         '    slot->bones[BONE_ABDOMEN].pos.z = pelvis.z;\n',
                         '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                         '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                         '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                         '    d.x = oldX - jetSki->position.x;\n'
                         '    d.y = oldY - jetSki->position.y;\n'
                         '    d.z = oldZ - jetSki->position.z;\n'
                         '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                         '        (d.x * jetSki->upDir.x + d.y * jetSki->upDir.y + d.z * jetSki->upDir.z);\n'
                         '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                         '    pelvisX = d.x + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                         'jetSki->upDir.x));\n'
                         '    pelvisY = d.y + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                         'jetSki->upDir.y));\n'
                         '    pelvisZ = d.z + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                         'jetSki->upDir.z));\n'
                         '    slot->bones[BONE_PELVIS].pos.x = pelvisX;\n'
                         '    moveX = pelvisX - oldX;\n'
                         '    moveY = pelvisY - oldY;\n'
                         '    moveZ = pelvisZ - oldZ;\n'
                         '    slot->bones[BONE_PELVIS].pos.y = pelvisY;\n'
                         '    slot->bones[BONE_PELVIS].pos.z = pelvisZ;\n'
                         '    slot->bones[BONE_ABDOMEN].pos.x = pelvisX;\n'
                         '    slot->bones[BONE_ABDOMEN].pos.y = pelvisY;\n'
                         '    slot->bones[BONE_ABDOMEN].pos.z = pelvisZ;\n')],
 'XYZ_xm moves Vec': [('    f32 oldX;\n'
                       '    f32 oldZ;\n'
                       '    f32 dx;\n'
                       '    f32 dy;\n'
                       '    f32 dz;\n'
                       '    f32 oldY;\n'
                       '    f32 k;\n'
                       '    f32 lean;\n'
                       '    f32 moveX;\n'
                       '    f32 moveY;\n'
                       '    f32 moveZ;\n',
                       '    f32 dx;\n    f32 dy;\n    f32 dz;\n    f32 k;\n    f32 lean;\n'),
                      ("    Vec pelvis; // the pelvis's new position\n",
                       '    f32 pelvisX;\n    f32 pelvisY;\n    f32 pelvisZ;\n    Vec move;\n'),
                      ('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                       '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                       '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                       '    dx = oldX - jetSki->position.x;\n'
                       '    dy = oldY - jetSki->position.y;\n'
                       '    dz = oldZ - jetSki->position.z;\n'
                       '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                       '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                       '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                       '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                       '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                       '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
                       '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                       '    moveX = pelvis.x - oldX;\n'
                       '    moveY = pelvis.y - oldY;\n'
                       '    moveZ = pelvis.z - oldZ;\n'
                       '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                       '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n'
                       '    slot->bones[BONE_ABDOMEN].pos.x = pelvis.x;\n'
                       '    slot->bones[BONE_ABDOMEN].pos.y = pelvis.y;\n'
                       '    slot->bones[BONE_ABDOMEN].pos.z = pelvis.z;\n',
                       '    dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;\n'
                       '    dy = slot->bones[BONE_PELVIS].pos.y - jetSki->position.y;\n'
                       '    dz = slot->bones[BONE_PELVIS].pos.z - jetSki->position.z;\n'
                       '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                       '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                       '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                       '    pelvisX = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                       '    move.x = pelvisX - slot->bones[BONE_PELVIS].pos.x;\n'
                       '    pelvisY = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                       '    move.y = pelvisY - slot->bones[BONE_PELVIS].pos.y;\n'
                       '    pelvisZ = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
                       '    move.z = pelvisZ - slot->bones[BONE_PELVIS].pos.z;\n'
                       '    slot->bones[BONE_PELVIS].pos.x = pelvisX;\n'
                       '    slot->bones[BONE_PELVIS].pos.y = pelvisY;\n'
                       '    slot->bones[BONE_PELVIS].pos.z = pelvisZ;\n'
                       '    slot->bones[BONE_ABDOMEN].pos.x = pelvisX;\n'
                       '    slot->bones[BONE_ABDOMEN].pos.y = pelvisY;\n'
                       '    slot->bones[BONE_ABDOMEN].pos.z = pelvisZ;\n'),
                      ('    slot->bones[BONE_LEFT_THIGH].pos.x += moveX;\n'
                       '    slot->bones[BONE_LEFT_THIGH].pos.y += moveY;\n'
                       '    slot->bones[BONE_LEFT_THIGH].pos.z += moveZ;\n'
                       '    slot->bones[BONE_RIGHT_THIGH].pos.x += moveX;\n'
                       '    slot->bones[BONE_RIGHT_THIGH].pos.y += moveY;\n'
                       '    slot->bones[BONE_RIGHT_THIGH].pos.z += moveZ;\n',
                       '    slot->bones[BONE_LEFT_THIGH].pos.x += move.x;\n'
                       '    slot->bones[BONE_LEFT_THIGH].pos.y += move.y;\n'
                       '    slot->bones[BONE_LEFT_THIGH].pos.z += move.z;\n'
                       '    slot->bones[BONE_RIGHT_THIGH].pos.x += move.x;\n'
                       '    slot->bones[BONE_RIGHT_THIGH].pos.y += move.y;\n'
                       '    slot->bones[BONE_RIGHT_THIGH].pos.z += move.z;\n'),
                      ('    moveX = slot->bones[BONE_PELVIS].pos.x - slot->bones[BONE_ABDOMEN].pos.x;\n'
                       '    moveY = slot->bones[BONE_PELVIS].pos.y - slot->bones[BONE_ABDOMEN].pos.y;\n'
                       '    moveZ = slot->bones[BONE_PELVIS].pos.z - slot->bones[BONE_ABDOMEN].pos.z;\n'
                       '    slot->bones[BONE_ABDOMEN].pos.x += moveX;\n'
                       '    slot->bones[BONE_ABDOMEN].pos.y += moveY;\n'
                       '    slot->bones[BONE_ABDOMEN].pos.z += moveZ;\n',
                       '    move.x = slot->bones[BONE_PELVIS].pos.x - slot->bones[BONE_ABDOMEN].pos.x;\n'
                       '    move.y = slot->bones[BONE_PELVIS].pos.y - slot->bones[BONE_ABDOMEN].pos.y;\n'
                       '    move.z = slot->bones[BONE_PELVIS].pos.z - slot->bones[BONE_ABDOMEN].pos.z;\n'
                       '    slot->bones[BONE_ABDOMEN].pos.x += move.x;\n'
                       '    slot->bones[BONE_ABDOMEN].pos.y += move.y;\n'
                       '    slot->bones[BONE_ABDOMEN].pos.z += move.z;\n'),
                      ('        slot->bones[track].pos.x += moveX;\n'
                       '        slot->bones[track].pos.y += moveY;\n'
                       '        slot->bones[track].pos.z += moveZ;\n',
                       '        slot->bones[track].pos.x += move.x;\n'
                       '        slot->bones[track].pos.y += move.y;\n'
                       '        slot->bones[track].pos.z += move.z;\n')],
 'k factor then k *= dot': [('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                             '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                             '    k = 0.9f * jetSki->riderVertSwayRatio - 0.9f;\n'
                             '    k *= dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z;\n')],
 'lean = slip; lean *= table': [('    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n',
                                 '    lean = jetSki->sideSlipMaybe;\n'
                                 '    lean *= StandingSlipLean[jetSki->character];\n')],
 '(s32)track in the yaw-only call': [('            AnimFrameLocalToWorldYawOnly(jetSki, animFrame, '
                                      '&slot->bones[track]);\n',
                                      '            AnimFrameLocalToWorldYawOnly(jetSki, animFrame, '
                                      '&slot->bones[(s32)track]);\n')],
 '(s32)track in the lerp call': [('            LerpBoneFrame(&slot->bones[track], &trackFull, &trackYawOnly, '
                                  'weight);\n',
                                  '            LerpBoneFrame(&slot->bones[(s32)track], &trackFull, &trackYawOnly, '
                                  'weight);\n')],
 'lean offsets off_first': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                             '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                             '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                             '    dx = oldX - jetSki->position.x;\n'
                             '    dy = oldY - jetSki->position.y;\n'
                             '    dz = oldZ - jetSki->position.z;\n'
                             '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                             '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                             '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                             '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                             'jetSki->upDir.x));\n'
                             '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                             'jetSki->upDir.y));\n'
                             '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                             'jetSki->upDir.z));\n',
                             '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                             '    offX = lean * jetSki->leftDir.x;\n'
                             '    offY = lean * jetSki->leftDir.y;\n'
                             '    offZ = lean * jetSki->leftDir.z;\n'
                             '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                             '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                             '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                             '    dx = oldX - jetSki->position.x;\n'
                             '    dy = oldY - jetSki->position.y;\n'
                             '    dz = oldZ - jetSki->position.z;\n'
                             '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                             '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                             '    pelvis.x = dx + (offX + (jetSki->position.x + k * jetSki->upDir.x));\n'
                             '    pelvis.y = dy + (offY + (jetSki->position.y + k * jetSki->upDir.y));\n'
                             '    pelvis.z = dz + (offZ + (jetSki->position.z + k * jetSki->upDir.z));\n'),
                            ('    f32 weight;\n', '    f32 offX;\n    f32 offY;\n    f32 offZ;\n    f32 weight;\n')],
 'lean offsets off_after_old': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                                 '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                                 '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                                 '    dx = oldX - jetSki->position.x;\n'
                                 '    dy = oldY - jetSki->position.y;\n'
                                 '    dz = oldZ - jetSki->position.z;\n'
                                 '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                                 '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                                 '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                                 '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                                 'jetSki->upDir.x));\n'
                                 '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                                 'jetSki->upDir.y));\n'
                                 '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                                 'jetSki->upDir.z));\n',
                                 '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                                 '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                                 '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                                 '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                                 '    offX = lean * jetSki->leftDir.x;\n'
                                 '    offY = lean * jetSki->leftDir.y;\n'
                                 '    offZ = lean * jetSki->leftDir.z;\n'
                                 '    dx = oldX - jetSki->position.x;\n'
                                 '    dy = oldY - jetSki->position.y;\n'
                                 '    dz = oldZ - jetSki->position.z;\n'
                                 '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                                 '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                                 '    pelvis.x = dx + (offX + (jetSki->position.x + k * jetSki->upDir.x));\n'
                                 '    pelvis.y = dy + (offY + (jetSki->position.y + k * jetSki->upDir.y));\n'
                                 '    pelvis.z = dz + (offZ + (jetSki->position.z + k * jetSki->upDir.z));\n'),
                                ('    f32 weight;\n',
                                 '    f32 offX;\n    f32 offY;\n    f32 offZ;\n    f32 weight;\n')],
 'lean offsets off_after_d': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                               '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                               '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                               '    dx = oldX - jetSki->position.x;\n'
                               '    dy = oldY - jetSki->position.y;\n'
                               '    dz = oldZ - jetSki->position.z;\n'
                               '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                               '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                               '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                               '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                               'jetSki->upDir.x));\n'
                               '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                               'jetSki->upDir.y));\n'
                               '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                               'jetSki->upDir.z));\n',
                               '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                               '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                               '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                               '    dx = oldX - jetSki->position.x;\n'
                               '    dy = oldY - jetSki->position.y;\n'
                               '    dz = oldZ - jetSki->position.z;\n'
                               '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                               '    offX = lean * jetSki->leftDir.x;\n'
                               '    offY = lean * jetSki->leftDir.y;\n'
                               '    offZ = lean * jetSki->leftDir.z;\n'
                               '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                               '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                               '    pelvis.x = dx + (offX + (jetSki->position.x + k * jetSki->upDir.x));\n'
                               '    pelvis.y = dy + (offY + (jetSki->position.y + k * jetSki->upDir.y));\n'
                               '    pelvis.z = dz + (offZ + (jetSki->position.z + k * jetSki->upDir.z));\n'),
                              ('    f32 weight;\n', '    f32 offX;\n    f32 offY;\n    f32 offZ;\n    f32 weight;\n')],
 'lean offsets off_after_k': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                               '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                               '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                               '    dx = oldX - jetSki->position.x;\n'
                               '    dy = oldY - jetSki->position.y;\n'
                               '    dz = oldZ - jetSki->position.z;\n'
                               '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                               '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                               '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                               '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                               'jetSki->upDir.x));\n'
                               '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                               'jetSki->upDir.y));\n'
                               '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                               'jetSki->upDir.z));\n',
                               '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                               '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                               '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                               '    dx = oldX - jetSki->position.x;\n'
                               '    dy = oldY - jetSki->position.y;\n'
                               '    dz = oldZ - jetSki->position.z;\n'
                               '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                               '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                               '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                               '    offX = lean * jetSki->leftDir.x;\n'
                               '    offY = lean * jetSki->leftDir.y;\n'
                               '    offZ = lean * jetSki->leftDir.z;\n'
                               '    pelvis.x = dx + (offX + (jetSki->position.x + k * jetSki->upDir.x));\n'
                               '    pelvis.y = dy + (offY + (jetSki->position.y + k * jetSki->upDir.y));\n'
                               '    pelvis.z = dz + (offZ + (jetSki->position.z + k * jetSki->upDir.z));\n'),
                              ('    f32 weight;\n', '    f32 offX;\n    f32 offY;\n    f32 offZ;\n    f32 weight;\n')],
 'lean offsets off_first2': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                              '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                              '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                              '    dx = oldX - jetSki->position.x;\n'
                              '    dy = oldY - jetSki->position.y;\n'
                              '    dz = oldZ - jetSki->position.z;\n'
                              '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                              '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                              '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                              '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                              'jetSki->upDir.x));\n'
                              '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                              'jetSki->upDir.y));\n'
                              '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                              'jetSki->upDir.z));\n',
                              '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                              '    offX = lean * jetSki->leftDir.x;\n'
                              '    offY = lean * jetSki->leftDir.y;\n'
                              '    offZ = lean * jetSki->leftDir.z;\n'
                              '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                              '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                              '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                              '    dx = oldX - jetSki->position.x;\n'
                              '    dy = oldY - jetSki->position.y;\n'
                              '    dz = oldZ - jetSki->position.z;\n'
                              '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                              '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                              '    pelvis.x = offX + (jetSki->position.x + k * jetSki->upDir.x) + dx;\n'
                              '    pelvis.y = offY + (jetSki->position.y + k * jetSki->upDir.y) + dy;\n'
                              '    pelvis.z = offZ + (jetSki->position.z + k * jetSki->upDir.z) + dz;\n'),
                             ('    f32 weight;\n', '    f32 offX;\n    f32 offY;\n    f32 offZ;\n    f32 weight;\n')],
 'old struct copy': [('    f32 oldX;\n    f32 oldZ;\n    f32 dx;\n    f32 dy;\n    f32 dz;\n    f32 oldY;\n',
                      '    Vec old;\n    f32 dx;\n    f32 dy;\n    f32 dz;\n'),
                     ('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                      '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                      '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n',
                      '    old = slot->bones[BONE_PELVIS].pos;\n'),
                     ('    dx = oldX - jetSki->position.x;\n'
                      '    dy = oldY - jetSki->position.y;\n'
                      '    dz = oldZ - jetSki->position.z;\n',
                      '    dx = old.x - jetSki->position.x;\n'
                      '    dy = old.y - jetSki->position.y;\n'
                      '    dz = old.z - jetSki->position.z;\n'),
                     ('    moveX = pelvis.x - oldX;\n    moveY = pelvis.y - oldY;\n    moveZ = pelvis.z - oldZ;\n',
                      '    moveX = pelvis.x - old.x;\n    moveY = pelvis.y - old.y;\n    moveZ = pelvis.z - old.z;\n')],
 'pelvis struct stores': [('    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                           '    moveX = pelvis.x - oldX;\n'
                           '    moveY = pelvis.y - oldY;\n'
                           '    moveZ = pelvis.z - oldZ;\n'
                           '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                           '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n'
                           '    slot->bones[BONE_ABDOMEN].pos.x = pelvis.x;\n'
                           '    slot->bones[BONE_ABDOMEN].pos.y = pelvis.y;\n'
                           '    slot->bones[BONE_ABDOMEN].pos.z = pelvis.z;\n',
                           '    moveX = pelvis.x - oldX;\n'
                           '    moveY = pelvis.y - oldY;\n'
                           '    moveZ = pelvis.z - oldZ;\n'
                           '    slot->bones[BONE_PELVIS].pos = pelvis;\n'
                           '    slot->bones[BONE_ABDOMEN].pos = pelvis;\n')],
 'pelvis struct stores, moves after': [('    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                                        '    moveX = pelvis.x - oldX;\n'
                                        '    moveY = pelvis.y - oldY;\n'
                                        '    moveZ = pelvis.z - oldZ;\n'
                                        '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                                        '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n'
                                        '    slot->bones[BONE_ABDOMEN].pos.x = pelvis.x;\n'
                                        '    slot->bones[BONE_ABDOMEN].pos.y = pelvis.y;\n'
                                        '    slot->bones[BONE_ABDOMEN].pos.z = pelvis.z;\n',
                                        '    slot->bones[BONE_PELVIS].pos = pelvis;\n'
                                        '    moveX = pelvis.x - oldX;\n'
                                        '    moveY = pelvis.y - oldY;\n'
                                        '    moveZ = pelvis.z - oldZ;\n'
                                        '    slot->bones[BONE_ABDOMEN].pos = pelvis;\n')],
 'abdomen struct store': [('    slot->bones[BONE_ABDOMEN].pos.x = pelvis.x;\n'
                           '    slot->bones[BONE_ABDOMEN].pos.y = pelvis.y;\n'
                           '    slot->bones[BONE_ABDOMEN].pos.z = pelvis.z;\n',
                           '    slot->bones[BONE_ABDOMEN].pos = pelvis;\n')],
 'old copy + pelvis stores': [('    f32 oldX;\n    f32 oldZ;\n    f32 dx;\n    f32 dy;\n    f32 dz;\n    f32 oldY;\n',
                               '    Vec old;\n    f32 dx;\n    f32 dy;\n    f32 dz;\n'),
                              ('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                               '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                               '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n',
                               '    old = slot->bones[BONE_PELVIS].pos;\n'),
                              ('    dx = oldX - jetSki->position.x;\n'
                               '    dy = oldY - jetSki->position.y;\n'
                               '    dz = oldZ - jetSki->position.z;\n',
                               '    dx = old.x - jetSki->position.x;\n'
                               '    dy = old.y - jetSki->position.y;\n'
                               '    dz = old.z - jetSki->position.z;\n'),
                              ('    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                               '    moveX = pelvis.x - oldX;\n'
                               '    moveY = pelvis.y - oldY;\n'
                               '    moveZ = pelvis.z - oldZ;\n'
                               '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                               '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n'
                               '    slot->bones[BONE_ABDOMEN].pos.x = pelvis.x;\n'
                               '    slot->bones[BONE_ABDOMEN].pos.y = pelvis.y;\n'
                               '    slot->bones[BONE_ABDOMEN].pos.z = pelvis.z;\n',
                               '    moveX = pelvis.x - old.x;\n'
                               '    moveY = pelvis.y - old.y;\n'
                               '    moveZ = pelvis.z - old.z;\n'
                               '    slot->bones[BONE_PELVIS].pos = pelvis;\n'
                               '    slot->bones[BONE_ABDOMEN].pos = pelvis;\n')],
 'moves reread after stores': [('    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                                '    moveX = pelvis.x - oldX;\n'
                                '    moveY = pelvis.y - oldY;\n'
                                '    moveZ = pelvis.z - oldZ;\n'
                                '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                                '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n'
                                '    slot->bones[BONE_ABDOMEN].pos.x = pelvis.x;\n'
                                '    slot->bones[BONE_ABDOMEN].pos.y = pelvis.y;\n'
                                '    slot->bones[BONE_ABDOMEN].pos.z = pelvis.z;\n',
                                '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                                '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                                '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n'
                                '    moveX = slot->bones[BONE_PELVIS].pos.x - oldX;\n'
                                '    moveY = slot->bones[BONE_PELVIS].pos.y - oldY;\n'
                                '    moveZ = slot->bones[BONE_PELVIS].pos.z - oldZ;\n'
                                '    slot->bones[BONE_ABDOMEN].pos.x = pelvis.x;\n'
                                '    slot->bones[BONE_ABDOMEN].pos.y = pelvis.y;\n'
                                '    slot->bones[BONE_ABDOMEN].pos.z = pelvis.z;\n')],
 'abdomen reread': [('    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                     '    moveX = pelvis.x - oldX;\n'
                     '    moveY = pelvis.y - oldY;\n'
                     '    moveZ = pelvis.z - oldZ;\n'
                     '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                     '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n'
                     '    slot->bones[BONE_ABDOMEN].pos.x = pelvis.x;\n'
                     '    slot->bones[BONE_ABDOMEN].pos.y = pelvis.y;\n'
                     '    slot->bones[BONE_ABDOMEN].pos.z = pelvis.z;\n',
                     '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                     '    moveX = pelvis.x - oldX;\n'
                     '    moveY = pelvis.y - oldY;\n'
                     '    moveZ = pelvis.z - oldZ;\n'
                     '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                     '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n'
                     '    slot->bones[BONE_ABDOMEN].pos.x = slot->bones[BONE_PELVIS].pos.x;\n'
                     '    slot->bones[BONE_ABDOMEN].pos.y = slot->bones[BONE_PELVIS].pos.y;\n'
                     '    slot->bones[BONE_ABDOMEN].pos.z = slot->bones[BONE_PELVIS].pos.z;\n')],
 'moves at end': [('    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                   '    moveX = pelvis.x - oldX;\n'
                   '    moveY = pelvis.y - oldY;\n'
                   '    moveZ = pelvis.z - oldZ;\n'
                   '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                   '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n'
                   '    slot->bones[BONE_ABDOMEN].pos.x = pelvis.x;\n'
                   '    slot->bones[BONE_ABDOMEN].pos.y = pelvis.y;\n'
                   '    slot->bones[BONE_ABDOMEN].pos.z = pelvis.z;\n',
                   '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                   '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                   '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n'
                   '    slot->bones[BONE_ABDOMEN].pos.x = pelvis.x;\n'
                   '    slot->bones[BONE_ABDOMEN].pos.y = pelvis.y;\n'
                   '    slot->bones[BONE_ABDOMEN].pos.z = pelvis.z;\n'
                   '    moveX = pelvis.x - oldX;\n'
                   '    moveY = pelvis.y - oldY;\n'
                   '    moveZ = pelvis.z - oldZ;\n')],
 'pelvis block locals in an inner inner block 0 oldX,oldY,oldZ,dx,dy,dz,k,lean': [('    f32 oldX;\n'
                                                                                   '    f32 oldZ;\n'
                                                                                   '    f32 dx;\n'
                                                                                   '    f32 dy;\n'
                                                                                   '    f32 dz;\n'
                                                                                   '    f32 oldY;\n'
                                                                                   '    f32 k;\n'
                                                                                   '    f32 lean;\n',
                                                                                   ''),
                                                                                  ('    oldX = '
                                                                                   'slot->bones[BONE_PELVIS].pos.x;\n',
                                                                                   '    {\n'
                                                                                   '        f32 oldX;\n'
                                                                                   '        f32 oldY;\n'
                                                                                   '        f32 oldZ;\n'
                                                                                   '        f32 dx;\n'
                                                                                   '        f32 dy;\n'
                                                                                   '        f32 dz;\n'
                                                                                   '        f32 k;\n'
                                                                                   '        f32 lean;\n'
                                                                                   '\n'
                                                                                   '    oldX = '
                                                                                   'slot->bones[BONE_PELVIS].pos.x;\n'),
                                                                                  ('    '
                                                                                   'slot->bones[BONE_RIGHT_THIGH].pos.z '
                                                                                   '+= moveZ;\n',
                                                                                   '    '
                                                                                   'slot->bones[BONE_RIGHT_THIGH].pos.z '
                                                                                   '+= moveZ;\n'
                                                                                   '    }\n')],
 'pelvis block locals in an inner inner block 0 oldX,oldY,oldZ,dx,dy,dz,k,lean vec': [('    f32 oldX;\n'
                                                                                       '    f32 oldZ;\n'
                                                                                       '    f32 dx;\n'
                                                                                       '    f32 dy;\n'
                                                                                       '    f32 dz;\n'
                                                                                       '    f32 oldY;\n'
                                                                                       '    f32 k;\n'
                                                                                       '    f32 lean;\n',
                                                                                       ''),
                                                                                      ('    oldX = '
                                                                                       'slot->bones[BONE_PELVIS].pos.x;\n',
                                                                                       '    {\n'
                                                                                       '        Vec pelvis;\n'
                                                                                       '        f32 oldX;\n'
                                                                                       '        f32 oldY;\n'
                                                                                       '        f32 oldZ;\n'
                                                                                       '        f32 dx;\n'
                                                                                       '        f32 dy;\n'
                                                                                       '        f32 dz;\n'
                                                                                       '        f32 k;\n'
                                                                                       '        f32 lean;\n'
                                                                                       '\n'
                                                                                       '    oldX = '
                                                                                       'slot->bones[BONE_PELVIS].pos.x;\n'),
                                                                                      ('    '
                                                                                       'slot->bones[BONE_RIGHT_THIGH].pos.z '
                                                                                       '+= moveZ;\n',
                                                                                       '    '
                                                                                       'slot->bones[BONE_RIGHT_THIGH].pos.z '
                                                                                       '+= moveZ;\n'
                                                                                       '    }\n'),
                                                                                      ('    Vec pelvis; // the '
                                                                                       "pelvis's new position\n",
                                                                                       '')],
 'pelvis block locals in an inner inner block 1 lean,k,dz,dy,dx,oldZ,oldY,oldX': [('    f32 oldX;\n'
                                                                                   '    f32 oldZ;\n'
                                                                                   '    f32 dx;\n'
                                                                                   '    f32 dy;\n'
                                                                                   '    f32 dz;\n'
                                                                                   '    f32 oldY;\n'
                                                                                   '    f32 k;\n'
                                                                                   '    f32 lean;\n',
                                                                                   ''),
                                                                                  ('    oldX = '
                                                                                   'slot->bones[BONE_PELVIS].pos.x;\n',
                                                                                   '    {\n'
                                                                                   '        f32 lean;\n'
                                                                                   '        f32 k;\n'
                                                                                   '        f32 dz;\n'
                                                                                   '        f32 dy;\n'
                                                                                   '        f32 dx;\n'
                                                                                   '        f32 oldZ;\n'
                                                                                   '        f32 oldY;\n'
                                                                                   '        f32 oldX;\n'
                                                                                   '\n'
                                                                                   '    oldX = '
                                                                                   'slot->bones[BONE_PELVIS].pos.x;\n'),
                                                                                  ('    '
                                                                                   'slot->bones[BONE_RIGHT_THIGH].pos.z '
                                                                                   '+= moveZ;\n',
                                                                                   '    '
                                                                                   'slot->bones[BONE_RIGHT_THIGH].pos.z '
                                                                                   '+= moveZ;\n'
                                                                                   '    }\n')],
 'pelvis block locals in an inner inner block 1 lean,k,dz,dy,dx,oldZ,oldY,oldX vec': [('    f32 oldX;\n'
                                                                                       '    f32 oldZ;\n'
                                                                                       '    f32 dx;\n'
                                                                                       '    f32 dy;\n'
                                                                                       '    f32 dz;\n'
                                                                                       '    f32 oldY;\n'
                                                                                       '    f32 k;\n'
                                                                                       '    f32 lean;\n',
                                                                                       ''),
                                                                                      ('    oldX = '
                                                                                       'slot->bones[BONE_PELVIS].pos.x;\n',
                                                                                       '    {\n'
                                                                                       '        Vec pelvis;\n'
                                                                                       '        f32 lean;\n'
                                                                                       '        f32 k;\n'
                                                                                       '        f32 dz;\n'
                                                                                       '        f32 dy;\n'
                                                                                       '        f32 dx;\n'
                                                                                       '        f32 oldZ;\n'
                                                                                       '        f32 oldY;\n'
                                                                                       '        f32 oldX;\n'
                                                                                       '\n'
                                                                                       '    oldX = '
                                                                                       'slot->bones[BONE_PELVIS].pos.x;\n'),
                                                                                      ('    '
                                                                                       'slot->bones[BONE_RIGHT_THIGH].pos.z '
                                                                                       '+= moveZ;\n',
                                                                                       '    '
                                                                                       'slot->bones[BONE_RIGHT_THIGH].pos.z '
                                                                                       '+= moveZ;\n'
                                                                                       '    }\n'),
                                                                                      ('    Vec pelvis; // the '
                                                                                       "pelvis's new position\n",
                                                                                       '')],
 'old ptr before reads': [('    f32 oldX;\n', '    Vec* old;\n    f32 oldX;\n'),
                          ('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                           '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                           '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n',
                           '    old = &slot->bones[BONE_PELVIS].pos;\n'
                           '    oldX = old->x;\n'
                           '    oldY = old->y;\n'
                           '    oldZ = old->z;\n')],
 'left ptr before pelvis': [('    f32 oldX;\n', '    Vec* left;\n    f32 oldX;\n'),
                            ('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                             'jetSki->upDir.x));\n'
                             '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                             'jetSki->upDir.y));\n'
                             '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                             'jetSki->upDir.z));\n',
                             '    left = &jetSki->leftDir;\n'
                             '    pelvis.x = dx + (lean * left->x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                             '    pelvis.y = dy + (lean * left->y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                             '    pelvis.z = dz + (lean * left->z + (jetSki->position.z + k * jetSki->upDir.z));\n')],
 'up ptr before k': [('    f32 oldX;\n', '    Vec* up;\n    f32 oldX;\n'),
                     ('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                      '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                      '    up = &jetSki->upDir;\n'
                      '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                      '        (dx * up->x + dy * up->y + dz * up->z);\n'),
                     ('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                      '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                      '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n',
                      '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * up->x));\n'
                      '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * up->y));\n'
                      '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * up->z));\n')],
 'pos ptr before d': [('    f32 oldX;\n', '    Vec* pos;\n    f32 oldX;\n'),
                      ('    dx = oldX - jetSki->position.x;\n',
                       '    pos = &jetSki->position;\n    dx = oldX - pos->x;\n'),
                      ('    dy = oldY - jetSki->position.y;\n    dz = oldZ - jetSki->position.z;\n',
                       '    dy = oldY - pos->y;\n    dz = oldZ - pos->z;\n'),
                      ('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                       '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                       '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n',
                       '    pelvis.x = dx + (lean * jetSki->leftDir.x + (pos->x + k * jetSki->upDir.x));\n'
                       '    pelvis.y = dy + (lean * jetSki->leftDir.y + (pos->y + k * jetSki->upDir.y));\n'
                       '    pelvis.z = dz + (lean * jetSki->leftDir.z + (pos->z + k * jetSki->upDir.z));\n')],
 'pos ptr before pelvis': [('    f32 oldX;\n', '    Vec* pos;\n    f32 oldX;\n'),
                           ('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                            'jetSki->upDir.x));\n'
                            '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                            'jetSki->upDir.y));\n'
                            '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                            'jetSki->upDir.z));\n',
                            '    pos = &jetSki->position;\n'
                            '    pelvis.x = dx + (lean * jetSki->leftDir.x + (pos->x + k * jetSki->upDir.x));\n'
                            '    pelvis.y = dy + (lean * jetSki->leftDir.y + (pos->y + k * jetSki->upDir.y));\n'
                            '    pelvis.z = dz + (lean * jetSki->leftDir.z + (pos->z + k * jetSki->upDir.z));\n')],
 'animTrack local': [('    f32 oldX;\n', '    AnimTrack* animTrack;\n    f32 oldX;\n'),
                     ('    if (t <= 1.0f && animData->tracks[BONE_ABDOMEN] != NULL) {\n'
                      '        animFrame = &animData->tracks[BONE_ABDOMEN]->frames[frame];\n'
                      '        JetSkiLocalToWorldForAnimation(jetSki, animFrame, &full);',
                      '    animTrack = animData->tracks[BONE_ABDOMEN];\n'
                      '    if (t <= 1.0f && animTrack != NULL) {\n'
                      '        animFrame = &animTrack->frames[frame];\n'
                      '        JetSkiLocalToWorldForAnimation(jetSki, animFrame, &full);'),
                     ('        if (t <= 1.0f && animData->tracks[track] != NULL) {\n'
                      '            animFrame = &animData->tracks[track]->frames[frame];',
                      '        animTrack = animData->tracks[track];\n'
                      '        if (t <= 1.0f && animTrack != NULL) {\n'
                      '            animFrame = &animTrack->frames[frame];')],
 'skeleton first block': [('    JetSki* jetSki = &JetSkis[playerId];\n'
                           '    s32 track;\n'
                           '    s32 i;\n'
                           '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n',
                           '    s32 skeleton;\n    JetSki* jetSki = &JetSkis[playerId];\n    s32 track;\n    s32 i;\n'),
                          ('    s32 trackIds[7] = { BONE_CHEST, BONE_NECK, BONE_HEAD, BONE_LEFT_UPPER_ARM, '
                           'BONE_RIGHT_UPPER_ARM, BONE_LEFT_FOREARM, BONE_RIGHT_FOREARM };\n'
                           '    AnimData* animData = RiderAnimSets[skeleton][ANIM_STANDING];\n',
                           ''),
                          ('    nextFrame = SampleAnimFrameToPoseSlot',
                           '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                           '    {\n'
                           '    s32 trackIds[7] = { BONE_CHEST, BONE_NECK, BONE_HEAD, BONE_LEFT_UPPER_ARM, '
                           'BONE_RIGHT_UPPER_ARM, BONE_LEFT_FOREARM, BONE_RIGHT_FOREARM };\n'
                           '    AnimData* animData = RiderAnimSets[skeleton][ANIM_STANDING];\n'
                           '    nextFrame = SampleAnimFrameToPoseSlot'),
                          ('        nextFrame = -1;\n    }\n    return nextFrame;\n}\n\ns32 BuildBackwardsPose',
                           '        nextFrame = -1;\n'
                           '    }\n'
                           '    }\n'
                           '    return nextFrame;\n'
                           '}\n'
                           '\n'
                           's32 BuildBackwardsPose')],
 'skeleton first block, animData outer': [('    JetSki* jetSki = &JetSkis[playerId];\n'
                                           '    s32 track;\n'
                                           '    s32 i;\n'
                                           '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n',
                                           '    s32 skeleton;\n'
                                           '    JetSki* jetSki = &JetSkis[playerId];\n'
                                           '    s32 track;\n'
                                           '    s32 i;\n'),
                                          ('    s32 trackIds[7] = { BONE_CHEST, BONE_NECK, BONE_HEAD, '
                                           'BONE_LEFT_UPPER_ARM, BONE_RIGHT_UPPER_ARM, BONE_LEFT_FOREARM, '
                                           'BONE_RIGHT_FOREARM };\n'
                                           '    AnimData* animData = RiderAnimSets[skeleton][ANIM_STANDING];\n',
                                           '    AnimData* animData;\n'),
                                          ('    nextFrame = SampleAnimFrameToPoseSlot',
                                           '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                                           '    {\n'
                                           '    s32 trackIds[7] = { BONE_CHEST, BONE_NECK, BONE_HEAD, '
                                           'BONE_LEFT_UPPER_ARM, BONE_RIGHT_UPPER_ARM, BONE_LEFT_FOREARM, '
                                           'BONE_RIGHT_FOREARM };\n'
                                           '    animData = RiderAnimSets[skeleton][ANIM_STANDING];\n'
                                           '    nextFrame = SampleAnimFrameToPoseSlot'),
                                          ('        nextFrame = -1;\n'
                                           '    }\n'
                                           '    return nextFrame;\n'
                                           '}\n'
                                           '\n'
                                           's32 BuildBackwardsPose',
                                           '        nextFrame = -1;\n'
                                           '    }\n'
                                           '    }\n'
                                           '    return nextFrame;\n'
                                           '}\n'
                                           '\n'
                                           's32 BuildBackwardsPose')],
 'eventFrame ternary': [('    if (frame <= (eventFrame = RiderAnimEventFrames[jetSki->character][11])) {\n'
                         '        eventFrame = RiderAnimEventFrames[jetSki->character][10];\n'
                         '    }\n',
                         '    eventFrame = frame > RiderAnimEventFrames[jetSki->character][11] ? '
                         'RiderAnimEventFrames[jetSki->character][11] : '
                         'RiderAnimEventFrames[jetSki->character][10];\n')],
 'eventFrame ternary le': [('    if (frame <= (eventFrame = RiderAnimEventFrames[jetSki->character][11])) {\n'
                            '        eventFrame = RiderAnimEventFrames[jetSki->character][10];\n'
                            '    }\n',
                            '    eventFrame = frame <= RiderAnimEventFrames[jetSki->character][11] ? '
                            'RiderAnimEventFrames[jetSki->character][10] : '
                            'RiderAnimEventFrames[jetSki->character][11];\n')],
 'eventFrame ternary, local first': [('    if (frame <= (eventFrame = RiderAnimEventFrames[jetSki->character][11])) {\n'
                                      '        eventFrame = RiderAnimEventFrames[jetSki->character][10];\n'
                                      '    }\n',
                                      '    eventFrame = RiderAnimEventFrames[jetSki->character][11];\n'
                                      '    eventFrame = frame <= eventFrame ? '
                                      'RiderAnimEventFrames[jetSki->character][10] : eventFrame;\n')],
 'weight ternary': [('    weight = 0.75f * (1.0f - t);\n', '    weight = t <= 1.0f ? 0.75f * (1.0f - t) : 0.0f;\n')],
 'k_scaled': [('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
               '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
               '    k = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z;\n'
               '    k *= (0.9f * jetSki->riderVertSwayRatio - 0.9f);\n')],
 'k_lean_scaled': [('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                    '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                    '    k = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z;\n'
                    '    k *= (0.9f * jetSki->riderVertSwayRatio - 0.9f);\n'),
                   ('    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n',
                    '    lean = jetSki->sideSlipMaybe;\n    lean *= StandingSlipLean[jetSki->character];\n')],
 'k_pre_lean_scaled': [('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                        '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                        '    k = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z;\n'
                        '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) * k;\n'),
                       ('    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n',
                        '    lean = jetSki->sideSlipMaybe;\n    lean *= StandingSlipLean[jetSki->character];\n')],
 'k_scaled_leaninl': [('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                       '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                       '    k = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z;\n'
                       '    k *= (0.9f * jetSki->riderVertSwayRatio - 0.9f);\n'),
                      ('    f32 lean;\n', ''),
                      ('    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n', ''),
                      ('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                       '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                       '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n',
                       '    pelvis.x = dx + ((jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character]) * '
                       'jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                       '    pelvis.y = dy + ((jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character]) * '
                       'jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                       '    pelvis.z = dz + ((jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character]) * '
                       'jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n')],
 'kpre_leaninl': [('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                   '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                   '    k = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z;\n'
                   '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) * k;\n'),
                  ('    f32 lean;\n', ''),
                  ('    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n', ''),
                  ('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                   '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                   '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n',
                   '    pelvis.x = dx + ((jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character]) * '
                   'jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                   '    pelvis.y = dy + ((jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character]) * '
                   'jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                   '    pelvis.z = dz + ((jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character]) * '
                   'jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n')],
 'along_k': [('s32 BuildStandingPose(s32 playerId',
              'static inline f32 Along(f32 base, f32 dist, f32 dir) {\n'
              '    return base + dist * dir;\n'
              '}\n'
              '\n'
              's32 BuildStandingPose(s32 playerId'),
             ('    f32 k;\n', ''),
             ('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
              '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
              ''),
             ('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
              '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
              '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n',
              '    pelvis.x = dx + (lean * jetSki->leftDir.x + Along(jetSki->position.x, ((0.9f * '
              'jetSki->riderVertSwayRatio - 0.9f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
              'jetSki->upDir.z)), jetSki->upDir.x));\n'
              '    pelvis.y = dy + (lean * jetSki->leftDir.y + Along(jetSki->position.y, ((0.9f * '
              'jetSki->riderVertSwayRatio - 0.9f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
              'jetSki->upDir.z)), jetSki->upDir.y));\n'
              '    pelvis.z = dz + (lean * jetSki->leftDir.z + Along(jetSki->position.z, ((0.9f * '
              'jetSki->riderVertSwayRatio - 0.9f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
              'jetSki->upDir.z)), jetSki->upDir.z));\n')],
 'oldY first': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                 '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                 '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n',
                 '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                 '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                 '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n')],
 'lean between k steps': [('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                           '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                           '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n',
                           '    k = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z;\n'
                           '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                           '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) * k;\n')],
 'pelvis y z x': [('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                   '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                   '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n',
                   '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                   '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
                   '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n')],
 'JP best order (oldY first, lean between k steps, pelvis y z x)': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                                                                     '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                                                                     '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n',
                                                                     '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                                                                     '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                                                                     '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'),
                                                                    ('    k = (0.9f * jetSki->riderVertSwayRatio - '
                                                                     '0.9f) *\n'
                                                                     '        (dx * jetSki->upDir.x + dy * '
                                                                     'jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                                                                     '    lean = jetSki->sideSlipMaybe * '
                                                                     'StandingSlipLean[jetSki->character];\n',
                                                                     '    k = dx * jetSki->upDir.x + dy * '
                                                                     'jetSki->upDir.y + dz * jetSki->upDir.z;\n'
                                                                     '    lean = jetSki->sideSlipMaybe * '
                                                                     'StandingSlipLean[jetSki->character];\n'
                                                                     '    k = (0.9f * jetSki->riderVertSwayRatio - '
                                                                     '0.9f) * k;\n'),
                                                                    ('    pelvis.x = dx + (lean * jetSki->leftDir.x + '
                                                                     '(jetSki->position.x + k * jetSki->upDir.x));\n'
                                                                     '    pelvis.y = dy + (lean * jetSki->leftDir.y + '
                                                                     '(jetSki->position.y + k * jetSki->upDir.y));\n'
                                                                     '    pelvis.z = dz + (lean * jetSki->leftDir.z + '
                                                                     '(jetSki->position.z + k * jetSki->upDir.z));\n',
                                                                     '    pelvis.y = dy + (lean * jetSki->leftDir.y + '
                                                                     '(jetSki->position.y + k * jetSki->upDir.y));\n'
                                                                     '    pelvis.z = dz + (lean * jetSki->leftDir.z + '
                                                                     '(jetSki->position.z + k * jetSki->upDir.z));\n'
                                                                     '    pelvis.x = dx + (lean * jetSki->leftDir.x + '
                                                                     '(jetSki->position.x + k * jetSki->upDir.x));\n')],
 'oldY first, lean between k steps': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                                       '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                                       '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n',
                                       '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                                       '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                                       '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'),
                                      ('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                                       '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                                       '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n',
                                       '    k = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z;\n'
                                       '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                                       '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) * k;\n')],
 'lean_after_oldZ': [('    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n', ''),
                     ('    dx = oldX - jetSki->position.x;\n',
                      '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                      '    dx = oldX - jetSki->position.x;\n')],
 'lean_after_dz_pelvis_yzx': [('    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n', ''),
                              ('    k = (0.9f',
                               '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                               '    k = (0.9f'),
                              ('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                               'jetSki->upDir.x));\n',
                               ''),
                              ('    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                               'jetSki->upDir.z));\n',
                               '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                               'jetSki->upDir.z));\n'
                               '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                               'jetSki->upDir.x));\n')],
 'fresh target lean0': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                         '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                         '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                         '    dx = oldX - jetSki->position.x;\n'
                         '    dy = oldY - jetSki->position.y;\n'
                         '    dz = oldZ - jetSki->position.z;\n'
                         '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                         '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                         '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                         '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                         'jetSki->upDir.x));\n'
                         '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                         'jetSki->upDir.y));\n'
                         '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                         'jetSki->upDir.z));\n'
                         '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                         '    moveX = pelvis.x - oldX;\n'
                         '    moveY = pelvis.y - oldY;\n'
                         '    moveZ = pelvis.z - oldZ;\n'
                         '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n',
                         '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                         '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                         '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                         '    dx = oldX - jetSki->position.x;\n'
                         '    dy = oldY - jetSki->position.y;\n'
                         '    dz = oldZ - jetSki->position.z;\n'
                         '    height = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z;\n'
                         '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) * height;\n'
                         '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                         '    target.x = jetSki->position.x + k * jetSki->upDir.x;\n'
                         '    target.y = jetSki->position.y + k * jetSki->upDir.y;\n'
                         '    target.z = jetSki->position.z + k * jetSki->upDir.z;\n'
                         '    pelvis.x = dx + (lean * jetSki->leftDir.x + target.x);\n'
                         '    pelvis.y = dy + (lean * jetSki->leftDir.y + target.y);\n'
                         '    pelvis.z = dz + (lean * jetSki->leftDir.z + target.z);\n'
                         '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                         '    moveX = pelvis.x - oldX;\n'
                         '    moveY = pelvis.y - oldY;\n'
                         '    moveZ = pelvis.z - oldZ;\n'
                         '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'),
                        ('    f32 moveZ;\n', '    f32 moveZ;\n    f32 height;\n    Vec target;\n')],
 'fresh target lean1': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                         '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                         '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                         '    dx = oldX - jetSki->position.x;\n'
                         '    dy = oldY - jetSki->position.y;\n'
                         '    dz = oldZ - jetSki->position.z;\n'
                         '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                         '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                         '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                         '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                         'jetSki->upDir.x));\n'
                         '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                         'jetSki->upDir.y));\n'
                         '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                         'jetSki->upDir.z));\n'
                         '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                         '    moveX = pelvis.x - oldX;\n'
                         '    moveY = pelvis.y - oldY;\n'
                         '    moveZ = pelvis.z - oldZ;\n'
                         '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n',
                         '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                         '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                         '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                         '    dx = oldX - jetSki->position.x;\n'
                         '    dy = oldY - jetSki->position.y;\n'
                         '    dz = oldZ - jetSki->position.z;\n'
                         '    height = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z;\n'
                         '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                         '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) * height;\n'
                         '    target.x = jetSki->position.x + k * jetSki->upDir.x;\n'
                         '    target.y = jetSki->position.y + k * jetSki->upDir.y;\n'
                         '    target.z = jetSki->position.z + k * jetSki->upDir.z;\n'
                         '    pelvis.x = dx + (lean * jetSki->leftDir.x + target.x);\n'
                         '    pelvis.y = dy + (lean * jetSki->leftDir.y + target.y);\n'
                         '    pelvis.z = dz + (lean * jetSki->leftDir.z + target.z);\n'
                         '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                         '    moveX = pelvis.x - oldX;\n'
                         '    moveY = pelvis.y - oldY;\n'
                         '    moveZ = pelvis.z - oldZ;\n'
                         '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'),
                        ('    f32 moveZ;\n', '    f32 moveZ;\n    f32 height;\n    Vec target;\n')],
 'move after each store': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                            '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                            '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                            '    dx = oldX - jetSki->position.x;\n'
                            '    dy = oldY - jetSki->position.y;\n'
                            '    dz = oldZ - jetSki->position.z;\n'
                            '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                            '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                            '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                            '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                            'jetSki->upDir.x));\n'
                            '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                            'jetSki->upDir.y));\n'
                            '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                            'jetSki->upDir.z));\n'
                            '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                            '    moveX = pelvis.x - oldX;\n'
                            '    moveY = pelvis.y - oldY;\n'
                            '    moveZ = pelvis.z - oldZ;\n'
                            '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n',
                            '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                            '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                            '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                            '    dx = oldX - jetSki->position.x;\n'
                            '    dy = oldY - jetSki->position.y;\n'
                            '    dz = oldZ - jetSki->position.z;\n'
                            '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) * (dx * jetSki->upDir.x + dy * '
                            'jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                            '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                            '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                            'jetSki->upDir.x));\n'
                            '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                            'jetSki->upDir.y));\n'
                            '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                            'jetSki->upDir.z));\n'
                            '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                            '    moveX = pelvis.x - oldX;\n'
                            '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                            '    moveY = pelvis.y - oldY;\n'
                            '    moveZ = pelvis.z - oldZ;\n')],
 'no old moves first': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                         '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                         '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                         '    dx = oldX - jetSki->position.x;\n'
                         '    dy = oldY - jetSki->position.y;\n'
                         '    dz = oldZ - jetSki->position.z;\n'
                         '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                         '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                         '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                         '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                         'jetSki->upDir.x));\n'
                         '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                         'jetSki->upDir.y));\n'
                         '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                         'jetSki->upDir.z));\n'
                         '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                         '    moveX = pelvis.x - oldX;\n'
                         '    moveY = pelvis.y - oldY;\n'
                         '    moveZ = pelvis.z - oldZ;\n'
                         '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n',
                         '    dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;\n'
                         '    dy = slot->bones[BONE_PELVIS].pos.y - jetSki->position.y;\n'
                         '    dz = slot->bones[BONE_PELVIS].pos.z - jetSki->position.z;\n'
                         '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) * (dx * jetSki->upDir.x + dy * '
                         'jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                         '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                         '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                         'jetSki->upDir.x));\n'
                         '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                         'jetSki->upDir.y));\n'
                         '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                         'jetSki->upDir.z));\n'
                         '    moveX = pelvis.x - slot->bones[BONE_PELVIS].pos.x;\n'
                         '    moveY = pelvis.y - slot->bones[BONE_PELVIS].pos.y;\n'
                         '    moveZ = pelvis.z - slot->bones[BONE_PELVIS].pos.z;\n'
                         '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                         '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n')],
 'offset vec': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                 '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                 '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                 '    dx = oldX - jetSki->position.x;\n'
                 '    dy = oldY - jetSki->position.y;\n'
                 '    dz = oldZ - jetSki->position.z;\n'
                 '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                 '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                 '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                 '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                 '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                 '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
                 '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                 '    moveX = pelvis.x - oldX;\n'
                 '    moveY = pelvis.y - oldY;\n'
                 '    moveZ = pelvis.z - oldZ;\n'
                 '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n',
                 '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                 '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                 '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                 '    dx = oldX - jetSki->position.x;\n'
                 '    dy = oldY - jetSki->position.y;\n'
                 '    dz = oldZ - jetSki->position.z;\n'
                 '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + '
                 'dz * jetSki->upDir.z);\n'
                 '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                 '    offset.x = lean * jetSki->leftDir.x;\n'
                 '    offset.y = lean * jetSki->leftDir.y;\n'
                 '    offset.z = lean * jetSki->leftDir.z;\n'
                 '    pelvis.x = dx + (offset.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                 '    pelvis.y = dy + (offset.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                 '    pelvis.z = dz + (offset.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
                 '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                 '    moveX = pelvis.x - oldX;\n'
                 '    moveY = pelvis.y - oldY;\n'
                 '    moveZ = pelvis.z - oldZ;\n'
                 '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'),
                ('    f32 moveZ;\n', '    f32 moveZ;\n    Vec offset;\n')],
 'pelvis from old': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                      '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                      '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                      '    dx = oldX - jetSki->position.x;\n'
                      '    dy = oldY - jetSki->position.y;\n'
                      '    dz = oldZ - jetSki->position.z;\n'
                      '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                      '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                      '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                      '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                      '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                      '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
                      '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                      '    moveX = pelvis.x - oldX;\n'
                      '    moveY = pelvis.y - oldY;\n'
                      '    moveZ = pelvis.z - oldZ;\n'
                      '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n',
                      '    pelvis.x = slot->bones[BONE_PELVIS].pos.x;\n'
                      '    pelvis.y = slot->bones[BONE_PELVIS].pos.y;\n'
                      '    pelvis.z = slot->bones[BONE_PELVIS].pos.z;\n'
                      '    dx = pelvis.x - jetSki->position.x;\n'
                      '    dy = pelvis.y - jetSki->position.y;\n'
                      '    dz = pelvis.z - jetSki->position.z;\n'
                      '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) * (dx * jetSki->upDir.x + dy * '
                      'jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                      '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                      '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                      '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                      '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
                      '    moveX = pelvis.x - slot->bones[BONE_PELVIS].pos.x;\n'
                      '    moveY = pelvis.y - slot->bones[BONE_PELVIS].pos.y;\n'
                      '    moveZ = pelvis.z - slot->bones[BONE_PELVIS].pos.z;\n'
                      '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                      '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n')],
 'scale height height-lean-scale': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                                     '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                                     '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                                     '    dx = oldX - jetSki->position.x;\n'
                                     '    dy = oldY - jetSki->position.y;\n'
                                     '    dz = oldZ - jetSki->position.z;\n'
                                     '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                                     '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                                     '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                                     '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                                     'jetSki->upDir.x));\n'
                                     '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                                     'jetSki->upDir.y));\n'
                                     '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                                     'jetSki->upDir.z));\n'
                                     '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                                     '    moveX = pelvis.x - oldX;\n'
                                     '    moveY = pelvis.y - oldY;\n'
                                     '    moveZ = pelvis.z - oldZ;\n'
                                     '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n',
                                     '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                                     '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                                     '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                                     '    dx = oldX - jetSki->position.x;\n'
                                     '    dy = oldY - jetSki->position.y;\n'
                                     '    dz = oldZ - jetSki->position.z;\n'
                                     '    height = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                                     'jetSki->upDir.z;\n'
                                     '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                                     '    scale = 0.9f * jetSki->riderVertSwayRatio - 0.9f;\n'
                                     '    k = scale * height;\n'
                                     '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                                     'jetSki->upDir.x));\n'
                                     '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                                     'jetSki->upDir.y));\n'
                                     '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                                     'jetSki->upDir.z));\n'
                                     '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                                     '    moveX = pelvis.x - oldX;\n'
                                     '    moveY = pelvis.y - oldY;\n'
                                     '    moveZ = pelvis.z - oldZ;\n'
                                     '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'),
                                    ('    f32 moveZ;\n', '    f32 moveZ;\n    f32 scale;\n    f32 height;\n')],
 'scale height height-scale-lean': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                                     '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                                     '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                                     '    dx = oldX - jetSki->position.x;\n'
                                     '    dy = oldY - jetSki->position.y;\n'
                                     '    dz = oldZ - jetSki->position.z;\n'
                                     '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                                     '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                                     '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                                     '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                                     'jetSki->upDir.x));\n'
                                     '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                                     'jetSki->upDir.y));\n'
                                     '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                                     'jetSki->upDir.z));\n'
                                     '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                                     '    moveX = pelvis.x - oldX;\n'
                                     '    moveY = pelvis.y - oldY;\n'
                                     '    moveZ = pelvis.z - oldZ;\n'
                                     '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n',
                                     '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                                     '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                                     '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                                     '    dx = oldX - jetSki->position.x;\n'
                                     '    dy = oldY - jetSki->position.y;\n'
                                     '    dz = oldZ - jetSki->position.z;\n'
                                     '    height = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                                     'jetSki->upDir.z;\n'
                                     '    scale = 0.9f * jetSki->riderVertSwayRatio - 0.9f;\n'
                                     '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                                     '    k = scale * height;\n'
                                     '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                                     'jetSki->upDir.x));\n'
                                     '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                                     'jetSki->upDir.y));\n'
                                     '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                                     'jetSki->upDir.z));\n'
                                     '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                                     '    moveX = pelvis.x - oldX;\n'
                                     '    moveY = pelvis.y - oldY;\n'
                                     '    moveZ = pelvis.z - oldZ;\n'
                                     '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'),
                                    ('    f32 moveZ;\n', '    f32 moveZ;\n    f32 scale;\n    f32 height;\n')],
 'scale height inline k': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                            '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                            '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                            '    dx = oldX - jetSki->position.x;\n'
                            '    dy = oldY - jetSki->position.y;\n'
                            '    dz = oldZ - jetSki->position.z;\n'
                            '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                            '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                            '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                            '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                            'jetSki->upDir.x));\n'
                            '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                            'jetSki->upDir.y));\n'
                            '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                            'jetSki->upDir.z));\n'
                            '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                            '    moveX = pelvis.x - oldX;\n'
                            '    moveY = pelvis.y - oldY;\n'
                            '    moveZ = pelvis.z - oldZ;\n'
                            '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n',
                            '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                            '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                            '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                            '    dx = oldX - jetSki->position.x;\n'
                            '    dy = oldY - jetSki->position.y;\n'
                            '    dz = oldZ - jetSki->position.z;\n'
                            '    scale = 0.9f * jetSki->riderVertSwayRatio - 0.9f;\n'
                            '    height = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z;\n'
                            '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                            '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + scale * height * '
                            'jetSki->upDir.x));\n'
                            '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + scale * height * '
                            'jetSki->upDir.y));\n'
                            '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + scale * height * '
                            'jetSki->upDir.z));\n'
                            '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                            '    moveX = pelvis.x - oldX;\n'
                            '    moveY = pelvis.y - oldY;\n'
                            '    moveZ = pelvis.z - oldZ;\n'
                            '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'),
                           ('    f32 moveZ;\n', '    f32 moveZ;\n    f32 scale;\n    f32 height;\n')],
 'scale height lean-height-scale': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                                     '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                                     '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                                     '    dx = oldX - jetSki->position.x;\n'
                                     '    dy = oldY - jetSki->position.y;\n'
                                     '    dz = oldZ - jetSki->position.z;\n'
                                     '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                                     '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                                     '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                                     '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                                     'jetSki->upDir.x));\n'
                                     '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                                     'jetSki->upDir.y));\n'
                                     '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                                     'jetSki->upDir.z));\n'
                                     '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                                     '    moveX = pelvis.x - oldX;\n'
                                     '    moveY = pelvis.y - oldY;\n'
                                     '    moveZ = pelvis.z - oldZ;\n'
                                     '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n',
                                     '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                                     '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                                     '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                                     '    dx = oldX - jetSki->position.x;\n'
                                     '    dy = oldY - jetSki->position.y;\n'
                                     '    dz = oldZ - jetSki->position.z;\n'
                                     '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                                     '    height = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                                     'jetSki->upDir.z;\n'
                                     '    scale = 0.9f * jetSki->riderVertSwayRatio - 0.9f;\n'
                                     '    k = scale * height;\n'
                                     '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                                     'jetSki->upDir.x));\n'
                                     '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                                     'jetSki->upDir.y));\n'
                                     '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                                     'jetSki->upDir.z));\n'
                                     '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                                     '    moveX = pelvis.x - oldX;\n'
                                     '    moveY = pelvis.y - oldY;\n'
                                     '    moveZ = pelvis.z - oldZ;\n'
                                     '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'),
                                    ('    f32 moveZ;\n', '    f32 moveZ;\n    f32 scale;\n    f32 height;\n')],
 'scale height lean-scale-height': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                                     '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                                     '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                                     '    dx = oldX - jetSki->position.x;\n'
                                     '    dy = oldY - jetSki->position.y;\n'
                                     '    dz = oldZ - jetSki->position.z;\n'
                                     '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                                     '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                                     '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                                     '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                                     'jetSki->upDir.x));\n'
                                     '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                                     'jetSki->upDir.y));\n'
                                     '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                                     'jetSki->upDir.z));\n'
                                     '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                                     '    moveX = pelvis.x - oldX;\n'
                                     '    moveY = pelvis.y - oldY;\n'
                                     '    moveZ = pelvis.z - oldZ;\n'
                                     '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n',
                                     '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                                     '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                                     '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                                     '    dx = oldX - jetSki->position.x;\n'
                                     '    dy = oldY - jetSki->position.y;\n'
                                     '    dz = oldZ - jetSki->position.z;\n'
                                     '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                                     '    scale = 0.9f * jetSki->riderVertSwayRatio - 0.9f;\n'
                                     '    height = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                                     'jetSki->upDir.z;\n'
                                     '    k = scale * height;\n'
                                     '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                                     'jetSki->upDir.x));\n'
                                     '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                                     'jetSki->upDir.y));\n'
                                     '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                                     'jetSki->upDir.z));\n'
                                     '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                                     '    moveX = pelvis.x - oldX;\n'
                                     '    moveY = pelvis.y - oldY;\n'
                                     '    moveZ = pelvis.z - oldZ;\n'
                                     '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'),
                                    ('    f32 moveZ;\n', '    f32 moveZ;\n    f32 scale;\n    f32 height;\n')],
 'scale height scale-height-lean': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                                     '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                                     '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                                     '    dx = oldX - jetSki->position.x;\n'
                                     '    dy = oldY - jetSki->position.y;\n'
                                     '    dz = oldZ - jetSki->position.z;\n'
                                     '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                                     '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                                     '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                                     '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                                     'jetSki->upDir.x));\n'
                                     '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                                     'jetSki->upDir.y));\n'
                                     '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                                     'jetSki->upDir.z));\n'
                                     '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                                     '    moveX = pelvis.x - oldX;\n'
                                     '    moveY = pelvis.y - oldY;\n'
                                     '    moveZ = pelvis.z - oldZ;\n'
                                     '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n',
                                     '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                                     '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                                     '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                                     '    dx = oldX - jetSki->position.x;\n'
                                     '    dy = oldY - jetSki->position.y;\n'
                                     '    dz = oldZ - jetSki->position.z;\n'
                                     '    scale = 0.9f * jetSki->riderVertSwayRatio - 0.9f;\n'
                                     '    height = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                                     'jetSki->upDir.z;\n'
                                     '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                                     '    k = scale * height;\n'
                                     '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                                     'jetSki->upDir.x));\n'
                                     '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                                     'jetSki->upDir.y));\n'
                                     '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                                     'jetSki->upDir.z));\n'
                                     '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                                     '    moveX = pelvis.x - oldX;\n'
                                     '    moveY = pelvis.y - oldY;\n'
                                     '    moveZ = pelvis.z - oldZ;\n'
                                     '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'),
                                    ('    f32 moveZ;\n', '    f32 moveZ;\n    f32 scale;\n    f32 height;\n')],
 'scale height scale-lean-height': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                                     '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                                     '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                                     '    dx = oldX - jetSki->position.x;\n'
                                     '    dy = oldY - jetSki->position.y;\n'
                                     '    dz = oldZ - jetSki->position.z;\n'
                                     '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                                     '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                                     '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                                     '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                                     'jetSki->upDir.x));\n'
                                     '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                                     'jetSki->upDir.y));\n'
                                     '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                                     'jetSki->upDir.z));\n'
                                     '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                                     '    moveX = pelvis.x - oldX;\n'
                                     '    moveY = pelvis.y - oldY;\n'
                                     '    moveZ = pelvis.z - oldZ;\n'
                                     '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n',
                                     '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                                     '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                                     '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                                     '    dx = oldX - jetSki->position.x;\n'
                                     '    dy = oldY - jetSki->position.y;\n'
                                     '    dz = oldZ - jetSki->position.z;\n'
                                     '    scale = 0.9f * jetSki->riderVertSwayRatio - 0.9f;\n'
                                     '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                                     '    height = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                                     'jetSki->upDir.z;\n'
                                     '    k = scale * height;\n'
                                     '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                                     'jetSki->upDir.x));\n'
                                     '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                                     'jetSki->upDir.y));\n'
                                     '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                                     'jetSki->upDir.z));\n'
                                     '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                                     '    moveX = pelvis.x - oldX;\n'
                                     '    moveY = pelvis.y - oldY;\n'
                                     '    moveZ = pelvis.z - oldZ;\n'
                                     '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'),
                                    ('    f32 moveZ;\n', '    f32 moveZ;\n    f32 scale;\n    f32 height;\n')],
 'sink vec': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
               '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
               '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
               '    dx = oldX - jetSki->position.x;\n'
               '    dy = oldY - jetSki->position.y;\n'
               '    dz = oldZ - jetSki->position.z;\n'
               '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
               '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
               '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
               '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
               '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
               '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
               '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
               '    moveX = pelvis.x - oldX;\n'
               '    moveY = pelvis.y - oldY;\n'
               '    moveZ = pelvis.z - oldZ;\n'
               '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n',
               '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
               '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
               '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
               '    dx = oldX - jetSki->position.x;\n'
               '    dy = oldY - jetSki->position.y;\n'
               '    dz = oldZ - jetSki->position.z;\n'
               '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz '
               '* jetSki->upDir.z);\n'
               '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
               '    sink.x = k * jetSki->upDir.x;\n'
               '    sink.y = k * jetSki->upDir.y;\n'
               '    sink.z = k * jetSki->upDir.z;\n'
               '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + sink.x));\n'
               '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + sink.y));\n'
               '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + sink.z));\n'
               '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
               '    moveX = pelvis.x - oldX;\n'
               '    moveY = pelvis.y - oldY;\n'
               '    moveZ = pelvis.z - oldZ;\n'
               '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'),
              ('    f32 moveZ;\n', '    f32 moveZ;\n    Vec sink;\n')],
 'target floats': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                    '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                    '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                    '    dx = oldX - jetSki->position.x;\n'
                    '    dy = oldY - jetSki->position.y;\n'
                    '    dz = oldZ - jetSki->position.z;\n'
                    '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                    '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                    '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                    '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                    '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                    '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
                    '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                    '    moveX = pelvis.x - oldX;\n'
                    '    moveY = pelvis.y - oldY;\n'
                    '    moveZ = pelvis.z - oldZ;\n'
                    '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n',
                    '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                    '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                    '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                    '    dx = oldX - jetSki->position.x;\n'
                    '    dy = oldY - jetSki->position.y;\n'
                    '    dz = oldZ - jetSki->position.z;\n'
                    '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y '
                    '+ dz * jetSki->upDir.z);\n'
                    '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                    '    targetX = jetSki->position.x + k * jetSki->upDir.x;\n'
                    '    targetY = jetSki->position.y + k * jetSki->upDir.y;\n'
                    '    targetZ = jetSki->position.z + k * jetSki->upDir.z;\n'
                    '    pelvis.x = dx + (lean * jetSki->leftDir.x + targetX);\n'
                    '    pelvis.y = dy + (lean * jetSki->leftDir.y + targetY);\n'
                    '    pelvis.z = dz + (lean * jetSki->leftDir.z + targetZ);\n'
                    '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                    '    moveX = pelvis.x - oldX;\n'
                    '    moveY = pelvis.y - oldY;\n'
                    '    moveZ = pelvis.z - oldZ;\n'
                    '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'),
                   ('    f32 moveZ;\n', '    f32 moveZ;\n    f32 targetX;\n    f32 targetY;\n    f32 targetZ;\n')],
 'y_direct_old_after_lean': [('    oldY = slot->bones[BONE_PELVIS].pos.y;\n', ''),
                             ('    dy = oldY - jetSki->position.y;\n',
                              '    dy = slot->bones[BONE_PELVIS].pos.y - jetSki->position.y;\n'),
                             ('    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n',
                              '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                              '    oldY = slot->bones[BONE_PELVIS].pos.y;\n')],
 'y_direct_old_after_dy': [('    oldY = slot->bones[BONE_PELVIS].pos.y;\n', ''),
                           ('    dy = oldY - jetSki->position.y;\n',
                            '    dy = slot->bones[BONE_PELVIS].pos.y - jetSki->position.y;\n'
                            '    oldY = slot->bones[BONE_PELVIS].pos.y;\n')],
 'y_direct_old_before_moves': [('    oldY = slot->bones[BONE_PELVIS].pos.y;\n', ''),
                               ('    dy = oldY - jetSki->position.y;\n',
                                '    dy = slot->bones[BONE_PELVIS].pos.y - jetSki->position.y;\n'),
                               ('    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n    moveX = pelvis.x - oldX;\n',
                                '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                                '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                                '    moveX = pelvis.x - oldX;\n')],
 'xyz_direct_old_each_before_pelvis': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                                        '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                                        '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n',
                                        ''),
                                       ('    dx = oldX - jetSki->position.x;\n'
                                        '    dy = oldY - jetSki->position.y;\n'
                                        '    dz = oldZ - jetSki->position.z;\n',
                                        '    dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;\n'
                                        '    dy = slot->bones[BONE_PELVIS].pos.y - jetSki->position.y;\n'
                                        '    dz = slot->bones[BONE_PELVIS].pos.z - jetSki->position.z;\n'),
                                       ('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                                        'jetSki->upDir.x));\n',
                                        '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                                        '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                                        'jetSki->upDir.x));\n'),
                                       ('    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                                        'jetSki->upDir.y));\n',
                                        '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                                        '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                                        'jetSki->upDir.y));\n'),
                                       ('    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                                        'jetSki->upDir.z));\n',
                                        '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                                        '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                                        'jetSki->upDir.z));\n')],
 'y_assign_in_dy': [('    oldY = slot->bones[BONE_PELVIS].pos.y;\n', ''),
                    ('    dy = oldY - jetSki->position.y;\n',
                     '    dy = (oldY = slot->bones[BONE_PELVIS].pos.y) - jetSki->position.y;\n')],
 'd_in_pelvis': [('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                  '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                  '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n',
                  '    pelvis.x = dx;\n'
                  '    pelvis.y = dy;\n'
                  '    pelvis.z = dz;\n'
                  '    pelvis.x += lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x);\n'
                  '    pelvis.y += lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y);\n'
                  '    pelvis.z += lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z);\n')],
 'd_as_pelvis': [('    dx = oldX - jetSki->position.x;\n'
                  '    dy = oldY - jetSki->position.y;\n'
                  '    dz = oldZ - jetSki->position.z;\n',
                  '    pelvis.x = oldX - jetSki->position.x;\n'
                  '    pelvis.y = oldY - jetSki->position.y;\n'
                  '    pelvis.z = oldZ - jetSki->position.z;\n'),
                 ('        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                  '        (pelvis.x * jetSki->upDir.x + pelvis.y * jetSki->upDir.y + pelvis.z * jetSki->upDir.z);\n'),
                 ('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                  '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                  '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n',
                  '    pelvis.x += lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x);\n'
                  '    pelvis.y += lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y);\n'
                  '    pelvis.z += lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z);\n')],
 'lean_in_place': [('    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n',
                    '    lean = StandingSlipLean[jetSki->character];\n    lean *= jetSki->sideSlipMaybe;\n')],
 'copy_d_old_y': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                   '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                   '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                   '    dx = oldX - jetSki->position.x;\n'
                   '    dy = oldY - jetSki->position.y;\n'
                   '    dz = oldZ - jetSki->position.z;\n',
                   '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                   '    dx = oldX - jetSki->position.x;\n'
                   '    dy = slot->bones[BONE_PELVIS].pos.y;\n'
                   '    oldY = dy;\n'
                   '    dy -= jetSki->position.y;\n'
                   '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                   '    dz = oldZ - jetSki->position.z;\n')],
 'copy_d_old_xyz': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                     '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                     '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                     '    dx = oldX - jetSki->position.x;\n'
                     '    dy = oldY - jetSki->position.y;\n'
                     '    dz = oldZ - jetSki->position.z;\n',
                     '    dx = slot->bones[BONE_PELVIS].pos.x;\n'
                     '    oldX = dx;\n'
                     '    dx -= jetSki->position.x;\n'
                     '    dy = slot->bones[BONE_PELVIS].pos.y;\n'
                     '    oldY = dy;\n'
                     '    dy -= jetSki->position.y;\n'
                     '    dz = slot->bones[BONE_PELVIS].pos.z;\n'
                     '    oldZ = dz;\n'
                     '    dz -= jetSki->position.z;\n')],
 'copy_old_d_y': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                   '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                   '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                   '    dx = oldX - jetSki->position.x;\n'
                   '    dy = oldY - jetSki->position.y;\n'
                   '    dz = oldZ - jetSki->position.z;\n',
                   '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                   '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                   '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                   '    dx = oldX - jetSki->position.x;\n'
                   '    dy = oldY;\n'
                   '    dy -= jetSki->position.y;\n'
                   '    dz = oldZ - jetSki->position.z;\n')],
 'chain_old_d_y': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                    '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                    '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                    '    dx = oldX - jetSki->position.x;\n'
                    '    dy = oldY - jetSki->position.y;\n'
                    '    dz = oldZ - jetSki->position.z;\n',
                    '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                    '    dx = oldX - jetSki->position.x;\n'
                    '    oldY = dy = slot->bones[BONE_PELVIS].pos.y;\n'
                    '    dy -= jetSki->position.y;\n'
                    '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                    '    dz = oldZ - jetSki->position.z;\n')],
 'copy_d_old_z': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                   '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                   '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                   '    dx = oldX - jetSki->position.x;\n'
                   '    dy = oldY - jetSki->position.y;\n'
                   '    dz = oldZ - jetSki->position.z;\n',
                   '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                   '    dx = oldX - jetSki->position.x;\n'
                   '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                   '    dy = oldY - jetSki->position.y;\n'
                   '    dz = slot->bones[BONE_PELVIS].pos.z;\n'
                   '    oldZ = dz;\n'
                   '    dz -= jetSki->position.z;\n')],
 'move_holds_old_y': [('    oldY = slot->bones[BONE_PELVIS].pos.y;\n', '    moveY = slot->bones[BONE_PELVIS].pos.y;\n'),
                      ('    dy = oldY - jetSki->position.y;\n', '    dy = moveY - jetSki->position.y;\n'),
                      ('    moveY = pelvis.y - oldY;\n', '    moveY = pelvis.y - moveY;\n')],
 'move_holds_old_xyz': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n',
                         '    moveX = slot->bones[BONE_PELVIS].pos.x;\n'),
                        ('    dx = oldX - jetSki->position.x;\n', '    dx = moveX - jetSki->position.x;\n'),
                        ('    moveX = pelvis.x - oldX;\n', '    moveX = pelvis.x - moveX;\n'),
                        ('    oldY = slot->bones[BONE_PELVIS].pos.y;\n',
                         '    moveY = slot->bones[BONE_PELVIS].pos.y;\n'),
                        ('    dy = oldY - jetSki->position.y;\n', '    dy = moveY - jetSki->position.y;\n'),
                        ('    moveY = pelvis.y - oldY;\n', '    moveY = pelvis.y - moveY;\n'),
                        ('    oldZ = slot->bones[BONE_PELVIS].pos.z;\n',
                         '    moveZ = slot->bones[BONE_PELVIS].pos.z;\n'),
                        ('    dz = oldZ - jetSki->position.z;\n', '    dz = moveZ - jetSki->position.z;\n'),
                        ('    moveZ = pelvis.z - oldZ;\n', '    moveZ = pelvis.z - moveZ;\n')],
 'pelvis_holds_old_x_after_d': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                                 '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                                 '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                                 '    dx = oldX - jetSki->position.x;\n'
                                 '    dy = oldY - jetSki->position.y;\n'
                                 '    dz = oldZ - jetSki->position.z;\n',
                                 '    pelvis.x = slot->bones[BONE_PELVIS].pos.x;\n'
                                 '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                                 '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                                 '    dx = pelvis.x - jetSki->position.x;\n'
                                 '    dy = oldY - jetSki->position.y;\n'
                                 '    dz = oldZ - jetSki->position.z;\n'
                                 '    oldX = pelvis.x;\n')],
 'pelvis_holds_old_y_after_d': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                                 '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                                 '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                                 '    dx = oldX - jetSki->position.x;\n'
                                 '    dy = oldY - jetSki->position.y;\n'
                                 '    dz = oldZ - jetSki->position.z;\n',
                                 '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                                 '    pelvis.y = slot->bones[BONE_PELVIS].pos.y;\n'
                                 '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                                 '    dx = oldX - jetSki->position.x;\n'
                                 '    dy = pelvis.y - jetSki->position.y;\n'
                                 '    dz = oldZ - jetSki->position.z;\n'
                                 '    oldY = pelvis.y;\n')],
 'pelvis_holds_old_z_after_d': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                                 '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                                 '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                                 '    dx = oldX - jetSki->position.x;\n'
                                 '    dy = oldY - jetSki->position.y;\n'
                                 '    dz = oldZ - jetSki->position.z;\n',
                                 '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                                 '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                                 '    pelvis.z = slot->bones[BONE_PELVIS].pos.z;\n'
                                 '    dx = oldX - jetSki->position.x;\n'
                                 '    dy = oldY - jetSki->position.y;\n'
                                 '    dz = pelvis.z - jetSki->position.z;\n'
                                 '    oldZ = pelvis.z;\n')],
 'pelvis_holds_old_xy_after_d': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                                  '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                                  '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                                  '    dx = oldX - jetSki->position.x;\n'
                                  '    dy = oldY - jetSki->position.y;\n'
                                  '    dz = oldZ - jetSki->position.z;\n',
                                  '    pelvis.x = slot->bones[BONE_PELVIS].pos.x;\n'
                                  '    pelvis.y = slot->bones[BONE_PELVIS].pos.y;\n'
                                  '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                                  '    dx = pelvis.x - jetSki->position.x;\n'
                                  '    dy = pelvis.y - jetSki->position.y;\n'
                                  '    dz = oldZ - jetSki->position.z;\n'
                                  '    oldX = pelvis.x;\n'
                                  '    oldY = pelvis.y;\n')],
 'pelvis_holds_old_xz_after_d': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                                  '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                                  '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                                  '    dx = oldX - jetSki->position.x;\n'
                                  '    dy = oldY - jetSki->position.y;\n'
                                  '    dz = oldZ - jetSki->position.z;\n',
                                  '    pelvis.x = slot->bones[BONE_PELVIS].pos.x;\n'
                                  '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                                  '    pelvis.z = slot->bones[BONE_PELVIS].pos.z;\n'
                                  '    dx = pelvis.x - jetSki->position.x;\n'
                                  '    dy = oldY - jetSki->position.y;\n'
                                  '    dz = pelvis.z - jetSki->position.z;\n'
                                  '    oldX = pelvis.x;\n'
                                  '    oldZ = pelvis.z;\n')],
 'pelvis_holds_old_yz_after_d': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                                  '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                                  '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                                  '    dx = oldX - jetSki->position.x;\n'
                                  '    dy = oldY - jetSki->position.y;\n'
                                  '    dz = oldZ - jetSki->position.z;\n',
                                  '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                                  '    pelvis.y = slot->bones[BONE_PELVIS].pos.y;\n'
                                  '    pelvis.z = slot->bones[BONE_PELVIS].pos.z;\n'
                                  '    dx = oldX - jetSki->position.x;\n'
                                  '    dy = pelvis.y - jetSki->position.y;\n'
                                  '    dz = pelvis.z - jetSki->position.z;\n'
                                  '    oldY = pelvis.y;\n'
                                  '    oldZ = pelvis.z;\n')],
 'pelvis_holds_old_xyz_after_d': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                                   '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                                   '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                                   '    dx = oldX - jetSki->position.x;\n'
                                   '    dy = oldY - jetSki->position.y;\n'
                                   '    dz = oldZ - jetSki->position.z;\n',
                                   '    pelvis.x = slot->bones[BONE_PELVIS].pos.x;\n'
                                   '    pelvis.y = slot->bones[BONE_PELVIS].pos.y;\n'
                                   '    pelvis.z = slot->bones[BONE_PELVIS].pos.z;\n'
                                   '    dx = pelvis.x - jetSki->position.x;\n'
                                   '    dy = pelvis.y - jetSki->position.y;\n'
                                   '    dz = pelvis.z - jetSki->position.z;\n'
                                   '    oldX = pelvis.x;\n'
                                   '    oldY = pelvis.y;\n'
                                   '    oldZ = pelvis.z;\n')],
 'old_cse_first_plain_plain': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                                '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                                '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                                '    dx = oldX - jetSki->position.x;\n'
                                '    dy = oldY - jetSki->position.y;\n'
                                '    dz = oldZ - jetSki->position.z;\n',
                                '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                                '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                                '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                                '    dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;\n'
                                '    dy = oldY - jetSki->position.y;\n'
                                '    dz = oldZ - jetSki->position.z;\n')],
 'old_cse_first_copy_cse_first': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                                   '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                                   '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                                   '    dx = oldX - jetSki->position.x;\n'
                                   '    dy = oldY - jetSki->position.y;\n'
                                   '    dz = oldZ - jetSki->position.z;\n',
                                   '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                                   '    pelvis.y = slot->bones[BONE_PELVIS].pos.y;\n'
                                   '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                                   '    dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;\n'
                                   '    dy = pelvis.y - jetSki->position.y;\n'
                                   '    dz = slot->bones[BONE_PELVIS].pos.z - jetSki->position.z;\n'
                                   '    oldY = pelvis.y;\n')],
 'old_plain_cse_plain': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                          '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                          '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                          '    dx = oldX - jetSki->position.x;\n'
                          '    dy = oldY - jetSki->position.y;\n'
                          '    dz = oldZ - jetSki->position.z;\n',
                          '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                          '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                          '    dx = oldX - jetSki->position.x;\n'
                          '    dy = slot->bones[BONE_PELVIS].pos.y - jetSki->position.y;\n'
                          '    dz = oldZ - jetSki->position.z;\n'
                          '    oldY = slot->bones[BONE_PELVIS].pos.y;\n')],
 'old_cse_copy_plain': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                         '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                         '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                         '    dx = oldX - jetSki->position.x;\n'
                         '    dy = oldY - jetSki->position.y;\n'
                         '    dz = oldZ - jetSki->position.z;\n',
                         '    pelvis.y = slot->bones[BONE_PELVIS].pos.y;\n'
                         '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                         '    dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;\n'
                         '    dy = pelvis.y - jetSki->position.y;\n'
                         '    dz = oldZ - jetSki->position.z;\n'
                         '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                         '    oldY = pelvis.y;\n')],
 'oldy_copy copy after k': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                             '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                             '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                             '    dx = oldX - jetSki->position.x;\n'
                             '    dy = oldY - jetSki->position.y;\n'
                             '    dz = oldZ - jetSki->position.z;\n'
                             '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                             '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                             '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                             '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                             'jetSki->upDir.x));\n'
                             '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                             'jetSki->upDir.y));\n'
                             '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                             'jetSki->upDir.z));\n'
                             '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                             '    moveX = pelvis.x - oldX;\n'
                             '    moveY = pelvis.y - oldY;\n'
                             '    moveZ = pelvis.z - oldZ;\n'
                             '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                             '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n',
                             '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                             '    pelvis.y = slot->bones[BONE_PELVIS].pos.y;\n'
                             '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                             '    dx = oldX - jetSki->position.x;\n'
                             '    dy = pelvis.y - jetSki->position.y;\n'
                             '    dz = oldZ - jetSki->position.z;\n'
                             '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                             '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                             '    oldY = pelvis.y;\n'
                             '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                             '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                             'jetSki->upDir.x));\n'
                             '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                             'jetSki->upDir.y));\n'
                             '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                             'jetSki->upDir.z));\n'
                             '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                             '    moveX = pelvis.x - oldX;\n'
                             '    moveY = pelvis.y - oldY;\n'
                             '    moveZ = pelvis.z - oldZ;\n'
                             '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                             '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n')],
 'oldy_copy copy after lean': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                                '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                                '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                                '    dx = oldX - jetSki->position.x;\n'
                                '    dy = oldY - jetSki->position.y;\n'
                                '    dz = oldZ - jetSki->position.z;\n'
                                '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                                '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                                '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                                '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                                'jetSki->upDir.x));\n'
                                '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                                'jetSki->upDir.y));\n'
                                '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                                'jetSki->upDir.z));\n'
                                '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                                '    moveX = pelvis.x - oldX;\n'
                                '    moveY = pelvis.y - oldY;\n'
                                '    moveZ = pelvis.z - oldZ;\n'
                                '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                                '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n',
                                '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                                '    pelvis.y = slot->bones[BONE_PELVIS].pos.y;\n'
                                '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                                '    dx = oldX - jetSki->position.x;\n'
                                '    dy = pelvis.y - jetSki->position.y;\n'
                                '    dz = oldZ - jetSki->position.z;\n'
                                '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                                '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                                '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                                '    oldY = pelvis.y;\n'
                                '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                                'jetSki->upDir.x));\n'
                                '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                                'jetSki->upDir.y));\n'
                                '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                                'jetSki->upDir.z));\n'
                                '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                                '    moveX = pelvis.x - oldX;\n'
                                '    moveY = pelvis.y - oldY;\n'
                                '    moveZ = pelvis.z - oldZ;\n'
                                '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                                '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n')],
 'oldy_copy cse x': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                      '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                      '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                      '    dx = oldX - jetSki->position.x;\n'
                      '    dy = oldY - jetSki->position.y;\n'
                      '    dz = oldZ - jetSki->position.z;\n'
                      '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                      '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                      '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                      '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                      '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                      '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
                      '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                      '    moveX = pelvis.x - oldX;\n'
                      '    moveY = pelvis.y - oldY;\n'
                      '    moveZ = pelvis.z - oldZ;\n'
                      '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                      '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n',
                      '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                      '    pelvis.y = slot->bones[BONE_PELVIS].pos.y;\n'
                      '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                      '    dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;\n'
                      '    dy = pelvis.y - jetSki->position.y;\n'
                      '    dz = oldZ - jetSki->position.z;\n'
                      '    oldY = pelvis.y;\n'
                      '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                      '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                      '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                      '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                      '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                      '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n'
                      '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                      '    moveX = pelvis.x - oldX;\n'
                      '    moveY = pelvis.y - oldY;\n'
                      '    moveZ = pelvis.z - oldZ;\n'
                      '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                      '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n')],
 'oldy_copy cse x dx first': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                               '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                               '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                               '    dx = oldX - jetSki->position.x;\n'
                               '    dy = oldY - jetSki->position.y;\n'
                               '    dz = oldZ - jetSki->position.z;\n'
                               '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                               '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                               '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                               '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                               'jetSki->upDir.x));\n'
                               '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                               'jetSki->upDir.y));\n'
                               '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                               'jetSki->upDir.z));\n'
                               '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                               '    moveX = pelvis.x - oldX;\n'
                               '    moveY = pelvis.y - oldY;\n'
                               '    moveZ = pelvis.z - oldZ;\n'
                               '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                               '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n',
                               '    dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;\n'
                               '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                               '    pelvis.y = slot->bones[BONE_PELVIS].pos.y;\n'
                               '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                               '    dy = pelvis.y - jetSki->position.y;\n'
                               '    dz = oldZ - jetSki->position.z;\n'
                               '    oldY = pelvis.y;\n'
                               '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                               '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                               '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                               '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                               'jetSki->upDir.x));\n'
                               '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                               'jetSki->upDir.y));\n'
                               '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                               'jetSki->upDir.z));\n'
                               '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                               '    moveX = pelvis.x - oldX;\n'
                               '    moveY = pelvis.y - oldY;\n'
                               '    moveZ = pelvis.z - oldZ;\n'
                               '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                               '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n')],
 'oldy_copy cse x oldX after lean': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                                      '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                                      '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                                      '    dx = oldX - jetSki->position.x;\n'
                                      '    dy = oldY - jetSki->position.y;\n'
                                      '    dz = oldZ - jetSki->position.z;\n'
                                      '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                                      '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                                      '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                                      '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                                      'jetSki->upDir.x));\n'
                                      '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                                      'jetSki->upDir.y));\n'
                                      '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                                      'jetSki->upDir.z));\n'
                                      '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                                      '    moveX = pelvis.x - oldX;\n'
                                      '    moveY = pelvis.y - oldY;\n'
                                      '    moveZ = pelvis.z - oldZ;\n'
                                      '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                                      '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n',
                                      '    pelvis.y = slot->bones[BONE_PELVIS].pos.y;\n'
                                      '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                                      '    dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;\n'
                                      '    dy = pelvis.y - jetSki->position.y;\n'
                                      '    dz = oldZ - jetSki->position.z;\n'
                                      '    oldY = pelvis.y;\n'
                                      '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                                      '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                                      '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                                      '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                                      '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                                      'jetSki->upDir.x));\n'
                                      '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                                      'jetSki->upDir.y));\n'
                                      '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                                      'jetSki->upDir.z));\n'
                                      '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                                      '    moveX = pelvis.x - oldX;\n'
                                      '    moveY = pelvis.y - oldY;\n'
                                      '    moveZ = pelvis.z - oldZ;\n'
                                      '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                                      '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n')],
 'oldy_copy dx after dz': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                            '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                            '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                            '    dx = oldX - jetSki->position.x;\n'
                            '    dy = oldY - jetSki->position.y;\n'
                            '    dz = oldZ - jetSki->position.z;\n'
                            '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                            '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                            '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                            '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                            'jetSki->upDir.x));\n'
                            '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                            'jetSki->upDir.y));\n'
                            '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                            'jetSki->upDir.z));\n'
                            '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                            '    moveX = pelvis.x - oldX;\n'
                            '    moveY = pelvis.y - oldY;\n'
                            '    moveZ = pelvis.z - oldZ;\n'
                            '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                            '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n',
                            '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                            '    pelvis.y = slot->bones[BONE_PELVIS].pos.y;\n'
                            '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                            '    dy = pelvis.y - jetSki->position.y;\n'
                            '    dz = oldZ - jetSki->position.z;\n'
                            '    dx = oldX - jetSki->position.x;\n'
                            '    oldY = pelvis.y;\n'
                            '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                            '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                            '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                            '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                            'jetSki->upDir.x));\n'
                            '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                            'jetSki->upDir.y));\n'
                            '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                            'jetSki->upDir.z));\n'
                            '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                            '    moveX = pelvis.x - oldX;\n'
                            '    moveY = pelvis.y - oldY;\n'
                            '    moveZ = pelvis.z - oldZ;\n'
                            '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                            '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n')],
 'oldy_copy dx first': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                         '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                         '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                         '    dx = oldX - jetSki->position.x;\n'
                         '    dy = oldY - jetSki->position.y;\n'
                         '    dz = oldZ - jetSki->position.z;\n'
                         '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                         '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                         '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                         '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                         'jetSki->upDir.x));\n'
                         '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                         'jetSki->upDir.y));\n'
                         '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                         'jetSki->upDir.z));\n'
                         '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                         '    moveX = pelvis.x - oldX;\n'
                         '    moveY = pelvis.y - oldY;\n'
                         '    moveZ = pelvis.z - oldZ;\n'
                         '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                         '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n',
                         '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                         '    dx = oldX - jetSki->position.x;\n'
                         '    pelvis.y = slot->bones[BONE_PELVIS].pos.y;\n'
                         '    dy = pelvis.y - jetSki->position.y;\n'
                         '    oldY = pelvis.y;\n'
                         '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                         '    dz = oldZ - jetSki->position.z;\n'
                         '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                         '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                         '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                         '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                         'jetSki->upDir.x));\n'
                         '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                         'jetSki->upDir.y));\n'
                         '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                         'jetSki->upDir.z));\n'
                         '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                         '    moveX = pelvis.x - oldX;\n'
                         '    moveY = pelvis.y - oldY;\n'
                         '    moveZ = pelvis.z - oldZ;\n'
                         '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                         '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n')],
 'oldy_copy each move stored': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                                 '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                                 '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                                 '    dx = oldX - jetSki->position.x;\n'
                                 '    dy = oldY - jetSki->position.y;\n'
                                 '    dz = oldZ - jetSki->position.z;\n'
                                 '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                                 '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                                 '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                                 '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                                 'jetSki->upDir.x));\n'
                                 '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                                 'jetSki->upDir.y));\n'
                                 '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                                 'jetSki->upDir.z));\n'
                                 '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                                 '    moveX = pelvis.x - oldX;\n'
                                 '    moveY = pelvis.y - oldY;\n'
                                 '    moveZ = pelvis.z - oldZ;\n'
                                 '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                                 '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n',
                                 '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                                 '    pelvis.y = slot->bones[BONE_PELVIS].pos.y;\n'
                                 '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                                 '    dx = oldX - jetSki->position.x;\n'
                                 '    dy = pelvis.y - jetSki->position.y;\n'
                                 '    dz = oldZ - jetSki->position.z;\n'
                                 '    oldY = pelvis.y;\n'
                                 '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                                 '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                                 '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                                 '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                                 'jetSki->upDir.x));\n'
                                 '    moveX = pelvis.x - oldX;\n'
                                 '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                                 '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                                 'jetSki->upDir.y));\n'
                                 '    moveY = pelvis.y - oldY;\n'
                                 '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                                 '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                                 'jetSki->upDir.z));\n'
                                 '    moveZ = pelvis.z - oldZ;\n'
                                 '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n')],
 'oldy_copy moveX holds old': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                                '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                                '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                                '    dx = oldX - jetSki->position.x;\n'
                                '    dy = oldY - jetSki->position.y;\n'
                                '    dz = oldZ - jetSki->position.z;\n'
                                '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                                '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                                '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                                '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                                'jetSki->upDir.x));\n'
                                '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                                'jetSki->upDir.y));\n'
                                '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                                'jetSki->upDir.z));\n'
                                '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                                '    moveX = pelvis.x - oldX;\n'
                                '    moveY = pelvis.y - oldY;\n'
                                '    moveZ = pelvis.z - oldZ;\n'
                                '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                                '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n',
                                '    pelvis.y = slot->bones[BONE_PELVIS].pos.y;\n'
                                '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                                '    moveX = slot->bones[BONE_PELVIS].pos.x;\n'
                                '    dx = moveX - jetSki->position.x;\n'
                                '    dy = pelvis.y - jetSki->position.y;\n'
                                '    dz = oldZ - jetSki->position.z;\n'
                                '    oldY = pelvis.y;\n'
                                '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                                '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                                '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                                '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                                'jetSki->upDir.x));\n'
                                '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                                'jetSki->upDir.y));\n'
                                '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                                'jetSki->upDir.z));\n'
                                '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                                '    moveX = pelvis.x - moveX;\n'
                                '    moveY = pelvis.y - oldY;\n'
                                '    moveZ = pelvis.z - oldZ;\n'
                                '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                                '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n')],
 'oldy_copy x loaded last': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                              '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                              '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                              '    dx = oldX - jetSki->position.x;\n'
                              '    dy = oldY - jetSki->position.y;\n'
                              '    dz = oldZ - jetSki->position.z;\n'
                              '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                              '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                              '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                              '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                              'jetSki->upDir.x));\n'
                              '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                              'jetSki->upDir.y));\n'
                              '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                              'jetSki->upDir.z));\n'
                              '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                              '    moveX = pelvis.x - oldX;\n'
                              '    moveY = pelvis.y - oldY;\n'
                              '    moveZ = pelvis.z - oldZ;\n'
                              '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                              '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n',
                              '    pelvis.y = slot->bones[BONE_PELVIS].pos.y;\n'
                              '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                              '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                              '    dx = oldX - jetSki->position.x;\n'
                              '    dy = pelvis.y - jetSki->position.y;\n'
                              '    dz = oldZ - jetSki->position.z;\n'
                              '    oldY = pelvis.y;\n'
                              '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                              '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                              '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                              '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                              'jetSki->upDir.x));\n'
                              '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                              'jetSki->upDir.y));\n'
                              '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                              'jetSki->upDir.z));\n'
                              '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                              '    moveX = pelvis.x - oldX;\n'
                              '    moveY = pelvis.y - oldY;\n'
                              '    moveZ = pelvis.z - oldZ;\n'
                              '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                              '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n')],
 'oldy_copy x move before store': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                                    '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                                    '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                                    '    dx = oldX - jetSki->position.x;\n'
                                    '    dy = oldY - jetSki->position.y;\n'
                                    '    dz = oldZ - jetSki->position.z;\n'
                                    '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                                    '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                                    '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                                    '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                                    'jetSki->upDir.x));\n'
                                    '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                                    'jetSki->upDir.y));\n'
                                    '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                                    'jetSki->upDir.z));\n'
                                    '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                                    '    moveX = pelvis.x - oldX;\n'
                                    '    moveY = pelvis.y - oldY;\n'
                                    '    moveZ = pelvis.z - oldZ;\n'
                                    '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                                    '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n',
                                    '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                                    '    pelvis.y = slot->bones[BONE_PELVIS].pos.y;\n'
                                    '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                                    '    dx = oldX - jetSki->position.x;\n'
                                    '    dy = pelvis.y - jetSki->position.y;\n'
                                    '    dz = oldZ - jetSki->position.z;\n'
                                    '    oldY = pelvis.y;\n'
                                    '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                                    '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                                    '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                                    '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                                    'jetSki->upDir.x));\n'
                                    '    moveX = pelvis.x - oldX;\n'
                                    '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                                    '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                                    'jetSki->upDir.y));\n'
                                    '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                                    'jetSki->upDir.z));\n'
                                    '    moveY = pelvis.y - oldY;\n'
                                    '    moveZ = pelvis.z - oldZ;\n'
                                    '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                                    '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n')],
 'oldy_copy x moves first': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                              '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                              '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                              '    dx = oldX - jetSki->position.x;\n'
                              '    dy = oldY - jetSki->position.y;\n'
                              '    dz = oldZ - jetSki->position.z;\n'
                              '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                              '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                              '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                              '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                              'jetSki->upDir.x));\n'
                              '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                              'jetSki->upDir.y));\n'
                              '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                              'jetSki->upDir.z));\n'
                              '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                              '    moveX = pelvis.x - oldX;\n'
                              '    moveY = pelvis.y - oldY;\n'
                              '    moveZ = pelvis.z - oldZ;\n'
                              '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                              '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n',
                              '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                              '    pelvis.y = slot->bones[BONE_PELVIS].pos.y;\n'
                              '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                              '    dx = oldX - jetSki->position.x;\n'
                              '    dy = pelvis.y - jetSki->position.y;\n'
                              '    dz = oldZ - jetSki->position.z;\n'
                              '    oldY = pelvis.y;\n'
                              '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                              '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                              '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                              '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                              'jetSki->upDir.x));\n'
                              '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                              '    moveX = pelvis.x - oldX;\n'
                              '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                              'jetSki->upDir.y));\n'
                              '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                              'jetSki->upDir.z));\n'
                              '    moveY = pelvis.y - oldY;\n'
                              '    moveZ = pelvis.z - oldZ;\n'
                              '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                              '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n')],
 'oldy_copy x reread': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                         '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                         '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                         '    dx = oldX - jetSki->position.x;\n'
                         '    dy = oldY - jetSki->position.y;\n'
                         '    dz = oldZ - jetSki->position.z;\n'
                         '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                         '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                         '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                         '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                         'jetSki->upDir.x));\n'
                         '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                         'jetSki->upDir.y));\n'
                         '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                         'jetSki->upDir.z));\n'
                         '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                         '    moveX = pelvis.x - oldX;\n'
                         '    moveY = pelvis.y - oldY;\n'
                         '    moveZ = pelvis.z - oldZ;\n'
                         '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                         '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n',
                         '    pelvis.y = slot->bones[BONE_PELVIS].pos.y;\n'
                         '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                         '    dx = slot->bones[BONE_PELVIS].pos.x - jetSki->position.x;\n'
                         '    dy = pelvis.y - jetSki->position.y;\n'
                         '    dz = oldZ - jetSki->position.z;\n'
                         '    oldY = pelvis.y;\n'
                         '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                         '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                         '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n'
                         '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * '
                         'jetSki->upDir.x));\n'
                         '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * '
                         'jetSki->upDir.y));\n'
                         '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * '
                         'jetSki->upDir.z));\n'
                         '    moveX = pelvis.x - slot->bones[BONE_PELVIS].pos.x;\n'
                         '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                         '    moveY = pelvis.y - oldY;\n'
                         '    moveZ = pelvis.z - oldZ;\n'
                         '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                         '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n')],
 'dot xyz left swap': [('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                        '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                        '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                        '        (jetSki->upDir.x * dx + jetSki->upDir.y * dy + jetSki->upDir.z * dz);\n')],
 'dot xyz right': [('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                    '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                    '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                    '        (dx * jetSki->upDir.x + (dy * jetSki->upDir.y + dz * jetSki->upDir.z));\n')],
 'dot xyz right swap': [('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                         '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                         '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                         '        (jetSki->upDir.x * dx + (jetSki->upDir.y * dy + jetSki->upDir.z * dz));\n')],
 'dot xzy left': [('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                   '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                   '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                   '        (dx * jetSki->upDir.x + dz * jetSki->upDir.z + dy * jetSki->upDir.y);\n')],
 'dot xzy left swap': [('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                        '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                        '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                        '        (jetSki->upDir.x * dx + jetSki->upDir.z * dz + jetSki->upDir.y * dy);\n')],
 'dot xzy right': [('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                    '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                    '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                    '        (dx * jetSki->upDir.x + (dz * jetSki->upDir.z + dy * jetSki->upDir.y));\n')],
 'dot xzy right swap': [('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                         '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                         '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                         '        (jetSki->upDir.x * dx + (jetSki->upDir.z * dz + jetSki->upDir.y * dy));\n')],
 'dot yxz left': [('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                   '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                   '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                   '        (dy * jetSki->upDir.y + dx * jetSki->upDir.x + dz * jetSki->upDir.z);\n')],
 'dot yxz left swap': [('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                        '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                        '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                        '        (jetSki->upDir.y * dy + jetSki->upDir.x * dx + jetSki->upDir.z * dz);\n')],
 'dot yxz right': [('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                    '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                    '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                    '        (dy * jetSki->upDir.y + (dx * jetSki->upDir.x + dz * jetSki->upDir.z));\n')],
 'dot yxz right swap': [('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                         '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                         '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                         '        (jetSki->upDir.y * dy + (jetSki->upDir.x * dx + jetSki->upDir.z * dz));\n')],
 'dot yzx left': [('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                   '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                   '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                   '        (dy * jetSki->upDir.y + dz * jetSki->upDir.z + dx * jetSki->upDir.x);\n')],
 'dot yzx left swap': [('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                        '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                        '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                        '        (jetSki->upDir.y * dy + jetSki->upDir.z * dz + jetSki->upDir.x * dx);\n')],
 'dot yzx right': [('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                    '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                    '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                    '        (dy * jetSki->upDir.y + (dz * jetSki->upDir.z + dx * jetSki->upDir.x));\n')],
 'dot yzx right swap': [('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                         '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                         '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                         '        (jetSki->upDir.y * dy + (jetSki->upDir.z * dz + jetSki->upDir.x * dx));\n')],
 'dot zxy left': [('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                   '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                   '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                   '        (dz * jetSki->upDir.z + dx * jetSki->upDir.x + dy * jetSki->upDir.y);\n')],
 'dot zxy left swap': [('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                        '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                        '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                        '        (jetSki->upDir.z * dz + jetSki->upDir.x * dx + jetSki->upDir.y * dy);\n')],
 'dot zxy right': [('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                    '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                    '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                    '        (dz * jetSki->upDir.z + (dx * jetSki->upDir.x + dy * jetSki->upDir.y));\n')],
 'dot zxy right swap': [('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                         '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                         '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                         '        (jetSki->upDir.z * dz + (jetSki->upDir.x * dx + jetSki->upDir.y * dy));\n')],
 'dot zyx left': [('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                   '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                   '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                   '        (dz * jetSki->upDir.z + dy * jetSki->upDir.y + dx * jetSki->upDir.x);\n')],
 'dot zyx left swap': [('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                        '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                        '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                        '        (jetSki->upDir.z * dz + jetSki->upDir.y * dy + jetSki->upDir.x * dx);\n')],
 'dot zyx right': [('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                    '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                    '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                    '        (dz * jetSki->upDir.z + (dy * jetSki->upDir.y + dx * jetSki->upDir.x));\n')],
 'dot zyx right swap': [('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                         '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                         '    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                         '        (jetSki->upDir.z * dz + (jetSki->upDir.y * dy + jetSki->upDir.x * dx));\n')],
 'fac sway first': [('(0.9f * jetSki->riderVertSwayRatio - 0.9f)', '(jetSki->riderVertSwayRatio * 0.9f - 0.9f)')],
 'k dot first': [('    k = (0.9f * jetSki->riderVertSwayRatio - 0.9f) *\n'
                  '        (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z);\n',
                  '    k = (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z) *\n'
                  '        (0.9f * jetSki->riderVertSwayRatio - 0.9f);\n')],
 'lean table first': [('    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n',
                       '    lean = StandingSlipLean[jetSki->character] * jetSki->sideSlipMaybe;\n')],
 'pelvis u': [('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
               '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
               '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n',
               '    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + jetSki->upDir.x * k));\n'
               '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + jetSki->upDir.y * k));\n'
               '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + jetSki->upDir.z * k));\n')],
 'pelvis l': [('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
               '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
               '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n',
               '    pelvis.x = dx + (jetSki->leftDir.x * lean + (jetSki->position.x + k * jetSki->upDir.x));\n'
               '    pelvis.y = dy + (jetSki->leftDir.y * lean + (jetSki->position.y + k * jetSki->upDir.y));\n'
               '    pelvis.z = dz + (jetSki->leftDir.z * lean + (jetSki->position.z + k * jetSki->upDir.z));\n')],
 'pelvis p': [('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
               '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
               '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n',
               '    pelvis.x = dx + (lean * jetSki->leftDir.x + (k * jetSki->upDir.x + jetSki->position.x));\n'
               '    pelvis.y = dy + (lean * jetSki->leftDir.y + (k * jetSki->upDir.y + jetSki->position.y));\n'
               '    pelvis.z = dz + (lean * jetSki->leftDir.z + (k * jetSki->upDir.z + jetSki->position.z));\n')],
 'pelvis m': [('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
               '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
               '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n',
               '    pelvis.x = dx + ((jetSki->position.x + k * jetSki->upDir.x) + lean * jetSki->leftDir.x);\n'
               '    pelvis.y = dy + ((jetSki->position.y + k * jetSki->upDir.y) + lean * jetSki->leftDir.y);\n'
               '    pelvis.z = dz + ((jetSki->position.z + k * jetSki->upDir.z) + lean * jetSki->leftDir.z);\n')],
 'pelvis o': [('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
               '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
               '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n',
               '    pelvis.x = (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x)) + dx;\n'
               '    pelvis.y = (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y)) + dy;\n'
               '    pelvis.z = (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z)) + dz;\n')],
 'pelvis ul': [('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n',
                '    pelvis.x = dx + (jetSki->leftDir.x * lean + (jetSki->position.x + jetSki->upDir.x * k));\n'
                '    pelvis.y = dy + (jetSki->leftDir.y * lean + (jetSki->position.y + jetSki->upDir.y * k));\n'
                '    pelvis.z = dz + (jetSki->leftDir.z * lean + (jetSki->position.z + jetSki->upDir.z * k));\n')],
 'pelvis pm': [('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n',
                '    pelvis.x = dx + ((k * jetSki->upDir.x + jetSki->position.x) + lean * jetSki->leftDir.x);\n'
                '    pelvis.y = dy + ((k * jetSki->upDir.y + jetSki->position.y) + lean * jetSki->leftDir.y);\n'
                '    pelvis.z = dz + ((k * jetSki->upDir.z + jetSki->position.z) + lean * jetSki->leftDir.z);\n')],
 'pelvis pmo': [('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                 '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                 '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n',
                 '    pelvis.x = ((k * jetSki->upDir.x + jetSki->position.x) + lean * jetSki->leftDir.x) + dx;\n'
                 '    pelvis.y = ((k * jetSki->upDir.y + jetSki->position.y) + lean * jetSki->leftDir.y) + dy;\n'
                 '    pelvis.z = ((k * jetSki->upDir.z + jetSki->position.z) + lean * jetSki->leftDir.z) + dz;\n')],
 'pelvis ulpmo': [('    pelvis.x = dx + (lean * jetSki->leftDir.x + (jetSki->position.x + k * jetSki->upDir.x));\n'
                   '    pelvis.y = dy + (lean * jetSki->leftDir.y + (jetSki->position.y + k * jetSki->upDir.y));\n'
                   '    pelvis.z = dz + (lean * jetSki->leftDir.z + (jetSki->position.z + k * jetSki->upDir.z));\n',
                   '    pelvis.x = ((jetSki->upDir.x * k + jetSki->position.x) + jetSki->leftDir.x * lean) + dx;\n'
                   '    pelvis.y = ((jetSki->upDir.y * k + jetSki->position.y) + jetSki->leftDir.y * lean) + dy;\n'
                   '    pelvis.z = ((jetSki->upDir.z * k + jetSki->position.z) + jetSki->leftDir.z * lean) + dz;\n')],
 'moves zyx': [('    moveX = pelvis.x - oldX;\n    moveY = pelvis.y - oldY;\n    moveZ = pelvis.z - oldZ;\n',
                '    moveZ = pelvis.z - oldZ;\n    moveY = pelvis.y - oldY;\n    moveX = pelvis.x - oldX;\n')],
 'moves zyx after pelvis stores': [('    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                                    '    moveX = pelvis.x - oldX;\n'
                                    '    moveY = pelvis.y - oldY;\n'
                                    '    moveZ = pelvis.z - oldZ;\n'
                                    '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                                    '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n',
                                    '    slot->bones[BONE_PELVIS].pos.x = pelvis.x;\n'
                                    '    slot->bones[BONE_PELVIS].pos.y = pelvis.y;\n'
                                    '    slot->bones[BONE_PELVIS].pos.z = pelvis.z;\n'
                                    '    moveZ = pelvis.z - oldZ;\n'
                                    '    moveY = pelvis.y - oldY;\n'
                                    '    moveX = pelvis.x - oldX;\n')],
 'old z x y': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n',
                '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                '    oldY = slot->bones[BONE_PELVIS].pos.y;\n')],
 'old each then d': [('    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                      '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                      '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                      '    dx = oldX - jetSki->position.x;\n'
                      '    dy = oldY - jetSki->position.y;\n'
                      '    dz = oldZ - jetSki->position.z;\n',
                      '    oldX = slot->bones[BONE_PELVIS].pos.x;\n'
                      '    dx = oldX - jetSki->position.x;\n'
                      '    oldY = slot->bones[BONE_PELVIS].pos.y;\n'
                      '    dy = oldY - jetSki->position.y;\n'
                      '    oldZ = slot->bones[BONE_PELVIS].pos.z;\n'
                      '    dz = oldZ - jetSki->position.z;\n')],
 'blend weight in a local of its own, declared before t': [('    weight = 0.75f', '    blend = 0.75f'),
                                                           ('&yawOnly, weight);', '&yawOnly, blend);'),
                                                           ('&trackYawOnly, weight);', '&trackYawOnly, blend);'),
                                                           ('0.5f * weight);', '0.5f * blend);'),
                                                           ('    f32 t;\n', '    f32 blend;\n    f32 t;\n')],
 'blend weight local and abdomen moves as locals between it and t': [('    weight = 0.75f', '    blend = 0.75f'),
                                                                     ('&yawOnly, weight);', '&yawOnly, blend);'),
                                                                     ('&trackYawOnly, weight);',
                                                                      '&trackYawOnly, blend);'),
                                                                     ('0.5f * weight);', '0.5f * blend);'),
                                                                     ('    f32 t;\n',
                                                                      '    f32 blend;\n'
                                                                      '    f32 shiftX;\n'
                                                                      '    f32 shiftY;\n'
                                                                      '    f32 shiftZ;\n'
                                                                      '    f32 t;\n'),
                                                                     ('    moveX = slot->bones[BONE_PELVIS].pos.x - '
                                                                      'slot->bones[BONE_ABDOMEN].pos.x;\n'
                                                                      '    moveY = slot->bones[BONE_PELVIS].pos.y - '
                                                                      'slot->bones[BONE_ABDOMEN].pos.y;\n'
                                                                      '    moveZ = slot->bones[BONE_PELVIS].pos.z - '
                                                                      'slot->bones[BONE_ABDOMEN].pos.z;\n'
                                                                      '    slot->bones[BONE_ABDOMEN].pos.x += moveX;\n'
                                                                      '    slot->bones[BONE_ABDOMEN].pos.y += moveY;\n'
                                                                      '    slot->bones[BONE_ABDOMEN].pos.z += moveZ;\n',
                                                                      '    shiftX = slot->bones[BONE_PELVIS].pos.x - '
                                                                      'slot->bones[BONE_ABDOMEN].pos.x;\n'
                                                                      '    shiftY = slot->bones[BONE_PELVIS].pos.y - '
                                                                      'slot->bones[BONE_ABDOMEN].pos.y;\n'
                                                                      '    shiftZ = slot->bones[BONE_PELVIS].pos.z - '
                                                                      'slot->bones[BONE_ABDOMEN].pos.z;\n'
                                                                      '    slot->bones[BONE_ABDOMEN].pos.x += shiftX;\n'
                                                                      '    slot->bones[BONE_ABDOMEN].pos.y += shiftY;\n'
                                                                      '    slot->bones[BONE_ABDOMEN].pos.z += '
                                                                      'shiftZ;\n'),
                                                                     ('        slot->bones[track].pos.x += moveX;\n'
                                                                      '        slot->bones[track].pos.y += moveY;\n'
                                                                      '        slot->bones[track].pos.z += moveZ;\n',
                                                                      '        slot->bones[track].pos.x += shiftX;\n'
                                                                      '        slot->bones[track].pos.y += shiftY;\n'
                                                                      '        slot->bones[track].pos.z += shiftZ;\n')],
 'blend weight in k': [('    weight = 0.75f', '    k = 0.75f'),
                       ('&yawOnly, weight);', '&yawOnly, k);'),
                       ('&trackYawOnly, weight);', '&trackYawOnly, k);'),
                       ('0.5f * weight);', '0.5f * k);')],
 'blend weight written out at each use': [('    weight = 0.75f * (1.0f - t);\n', ''),
                                          ('&yawOnly, weight);', '&yawOnly, 0.75f * (1.0f - t));'),
                                          ('&trackYawOnly, weight);', '&trackYawOnly, 0.75f * (1.0f - t));'),
                                          ('0.5f * weight);', '0.5f * (0.75f * (1.0f - t)));')],
 'no off print': [('    DEBUG_PRINT("off %f %f %f\\n", (f64)offX, (f64)offY, (f64)offZ);\n', '')],
 'off print of x only': [('    DEBUG_PRINT("off %f %f %f\\n", (f64)offX, (f64)offY, (f64)offZ);\n',
                          '    DEBUG_PRINT("off %f\\n", (f64)offX);\n')],
 'track print replaced by trackIds[i] in the condition': [('        DEBUG_PRINT("track %d\\n", (int)track);\n', ''),
                                                          ('animData->tracks[track] != NULL',
                                                           'animData->tracks[trackIds[i]] != NULL')],
 'track = BONE_ABDOMEN before the first abdomen block, no print': [('        DEBUG_PRINT("track %d\\n", (int)track);\n',
                                                                    ''),
                                                                   ('    if (t <= 1.0f && '
                                                                    'animData->tracks[BONE_ABDOMEN] != NULL) {\n'
                                                                    '        animFrame = '
                                                                    '&animData->tracks[BONE_ABDOMEN]->frames[frame];\n'
                                                                    '        JetSkiLocalToWorldForAnimation(jetSki, '
                                                                    'animFrame, &full);\n',
                                                                    '    track = BONE_ABDOMEN;\n'
                                                                    '    if (t <= 1.0f && animData->tracks[track] != '
                                                                    'NULL) {\n'
                                                                    '        animFrame = '
                                                                    '&animData->tracks[BONE_ABDOMEN]->frames[frame];\n'
                                                                    '        JetSkiLocalToWorldForAnimation(jetSki, '
                                                                    'animFrame, &full);\n')],
 'probe: track holds a value before the loop, no print': [('        DEBUG_PRINT("track %d\\n", (int)track);\n', ''),
                                                          ('    nextFrame = SampleAnimFrameToPoseSlot(playerId, slot, '
                                                           'anim, frame);\n',
                                                           '    track = jetSki->character;\n'
                                                           '    nextFrame = SampleAnimFrameToPoseSlot(playerId, slot, '
                                                           'anim, frame + track);\n')],
 'moves after the three pelvis sums': [('    moveX = pelvisX - slot->bones[BONE_PELVIS].pos.x;\n', ''),
                                       ('    moveY = pelvisY - slot->bones[BONE_PELVIS].pos.y;\n', ''),
                                       ('    moveZ = pelvisZ - slot->bones[BONE_PELVIS].pos.z;\n',
                                        '    moveX = pelvisX - slot->bones[BONE_PELVIS].pos.x;\n'
                                        '    moveY = pelvisY - slot->bones[BONE_PELVIS].pos.y;\n'
                                        '    moveZ = pelvisZ - slot->bones[BONE_PELVIS].pos.z;\n')]}

TRIED = {'track_inner': "2026-12-04: 160/33 against the source's 152/33; seeded from an earlier agent's scratch file",
 'i_first': "2026-12-04: 157/33 against the source's 152/33; seeded from an earlier agent's scratch file",
 'lean_mid': "2026-12-04: 152/33 against the source's 152/33; seeded from an earlier agent's scratch file",
 'track_after_i': "2026-12-04: 160/33 against the source's 152/33; seeded from an earlier agent's scratch file",
 'track_last': "2026-12-04: 160/33 against the source's 152/33; seeded from an earlier agent's scratch file",
 'eventFrame s32': "2026-12-04: 158/37 against the source's 152/33; seeded from an earlier agent's scratch file",
 's16': "2026-12-04: 141/28 against the source's 152/33; seeded from an earlier agent's scratch file",
 'web all': "2026-12-04: 176/37 against the source's 152/33; seeded from an earlier agent's scratch file",
 'web cond': "2026-12-04: 152/33 against the source's 152/33; seeded from an earlier agent's scratch file",
 'web two': "2026-12-04: 152/33 against the source's 152/33; seeded from an earlier agent's scratch file",
 'b3 track': "2026-12-04: 158/41 against the source's 152/33; seeded from an earlier agent's scratch file",
 'pelvis_steps_plus': "2026-12-06: 79/33 against the source's 83/33",
 'pelvis_steps_inc': "2026-12-05: 152/37 against the source's 152/33",
 'pelvis_interleave': "2026-12-05: 148/33 against the source's 152/33",
 'lean_after_k': "2026-12-06: 84/28 against the source's 83/33",
 'after_legs_oldX': "2026-12-06: 92/35 against the source's 83/33",
 'between_ik_oldX': "2026-12-06: 94/37 against the source's 83/33",
 'after_legs_oldY': "2026-12-06: 86/35 against the source's 83/33",
 'between_ik_oldY': "2026-12-06: 88/37 against the source's 83/33",
 'after_legs_oldZ': "2026-12-06: 91/34 against the source's 83/33",
 'between_ik_oldZ': "2026-12-06: 93/36 against the source's 83/33",
 'after_legs_dx': "2026-12-06: 87/36 against the source's 83/33",
 'between_ik_dx': "2026-12-06: 89/38 against the source's 83/33",
 'after_legs_lean': "2026-12-06: 85/35 against the source's 83/33",
 'between_ik_lean': "2026-12-06: 87/37 against the source's 83/33",
 'after_legs_k': "2026-12-06: 85/35 against the source's 83/33",
 'between_ik_k': "2026-12-06: 87/37 against the source's 83/33",
 'none': "2026-12-17: 92/0 against the source's 12/0; 2026-12-17 wt1 (Fable), after the pelvis block matched: the GPRs "
         'left, and the alternatives to the weight reuse and the prints',
 'tracks_ptr': "2026-12-06: 162/37 against the source's 83/33",
 'tracks_only': "2026-12-06: 86/37 against the source's 83/33",
 'frames': "2026-12-06: 88/37 against the source's 83/33",
 'trackIds': "2026-12-06: 160/33 against the source's 83/33",
 'numFrames': "2026-12-06: 86/37 against the source's 83/33",
 'void': "2026-12-06: 83/33 against the source's 83/33",
 'lean_after_k+steps': "2026-12-06: 80/28 against the source's 83/33",
 'lean_first': "2026-12-17: 83/33 against the source's 84/28",
 'lean_decl_first': "2026-12-06: 83/33 against the source's 83/33",
 'k_lean_decl_first': "2026-12-06: 83/33 against the source's 83/33",
 'vecold_after_pelvis': "2026-12-06: 107/51 against the source's 83/33",
 'vecold_after_pelvis+lk': "2026-12-06: 108/46 against the source's 83/33",
 'vecold_after_pelvis_end': "2026-12-06: 127/71 against the source's 83/33",
 'vecold_before_pelvis': "2026-12-06: 107/51 against the source's 83/33",
 'vecold_before_pelvis+lk': "2026-12-06: 108/46 against the source's 83/33",
 'k_from_dot_mul': "2026-12-17: 83/40 against the source's 84/28; 2026-12-17 wt1: leads 1 and 2: old position read for "
                   'd straight from the slot or copied (pelvis Vec holding the old position then copied into '
                   'oldX/oldY/oldZ); k and lean scaled in place; moves holding the old value',
 'k_from_dot': "2026-12-17: 83/40 against the source's 84/28",
 'moveX_before_stores': "2026-12-06: 84/28 against the source's 84/28",
 'cse_oldY+early': "2026-12-06: 113/52 against the source's 84/28",
 'cse_oldZ+early': "2026-12-06: 109/48 against the source's 84/28",
 'cse_oldYZ+early': "2026-12-06: 130/70 against the source's 84/28",
 'cse_oldX+early': "2026-12-06: 110/58 against the source's 84/28",
 'cse_oldXY+early': "2026-12-06: 131/70 against the source's 84/28",
 'cse_oldXZ+early': "2026-12-06: 130/76 against the source's 84/28",
 'lean_before_k': "2026-12-06: 83/33 against the source's 84/28",
 'oldX_cse_only': "2026-12-06: 90/38 against the source's 84/28",
 'bones_plus_165': "2026-12-06: 84/28 against the source's 84/28",
 'bones_plus_166': "2026-12-06: 84/28 against the source's 84/28",
 'move_after_stores': "2026-12-06: 84/28 against the source's 84/28",
 'oldX_decl_late': "2026-12-06: 92/28 against the source's 84/28",
 'weight_late_inline_first': "2026-12-06: 106/40 against the source's 84/28",
 'weight_late_inline_first_b': "2026-12-06: 106/40 against the source's 84/28",
 'both_inline': "2026-12-07: 119/57 against the source's 84/28",
 'both_inline_rev': "2026-12-07: 119/57 against the source's 84/28",
 'coord_helper': "2026-12-07: 124/68 against the source's 84/28",
 'dot+lean': "2026-12-07: 124/66 against the source's 84/28",
 'dot_helper': "2026-12-07: 104/48 against the source's 84/28",
 'dot_helper2': "2026-12-07: 123/81 against the source's 84/28",
 'height+lean': "2026-12-07: 127/71 against the source's 84/28",
 'height_helper': "2026-12-07: 104/48 against the source's 84/28",
 'height_inline_use': "2026-12-07: 118/57 against the source's 84/28",
 'k_inline': "2026-12-07: 98/39 against the source's 84/28",
 'k_inline_rev': "2026-12-07: 98/39 against the source's 84/28",
 'k_rev_lean_inl': "2026-12-07: 116/46 against the source's 84/28",
 'lean_helper': "2026-12-07: 104/48 against the source's 84/28",
 'lean_inline': "2026-12-07: 104/48 against the source's 84/28",
 'lean_inline_rev': "2026-12-07: 104/48 against the source's 84/28",
 'lean_reg': "2026-12-07: 84/28 against the source's 84/28",
 'loop_inline': "2026-12-08: 114/44 against the source's 84/28",
 'all_inline': "2026-12-08: 142/69 against the source's 84/28",
 'X_xm': "2026-12-10: 89/38 against the source's 84/28",
 'X_xm_s': "2026-12-10: 89/38 against the source's 84/28",
 'X_allm_s': "2026-12-10: 90/38 against the source's 84/28",
 'XYZ_xm': "2026-12-10: 91/28 against the source's 84/28",
 'XYZ_xm_s': "2026-12-10: 90/28 against the source's 84/28",
 'XYZ_allm_s': "2026-12-10: 91/32 against the source's 84/28",
 'XY_xm': "2026-12-10: 91/28 against the source's 84/28",
 'XY_xm_s': "2026-12-10: 90/28 against the source's 84/28",
 'XY_allm_s': "2026-12-10: 91/32 against the source's 84/28",
 'XZ_xm': "2026-12-10: 89/38 against the source's 84/28",
 'XZ_xm_s': "2026-12-10: 89/38 against the source's 84/28",
 'XZ_allm_s': "2026-12-10: 90/38 against the source's 84/28",
 'none_xm': "2026-12-10: 84/28 against the source's 84/28",
 'none_xm_s': "2026-12-10: 84/28 against the source's 84/28",
 'none_xms': "2026-12-10: 119/43 against the source's 84/28",
 'XYZ_xm arr kl': "2026-12-10: 129/71 against the source's 84/28",
 'XYZ_xm arr lk': "2026-12-10: 129/71 against the source's 84/28",
 'XYZ_xm vec': "2026-12-10: 129/71 against the source's 84/28",
 'XYZ_xm vec2': "2026-12-10: 129/71 against the source's 84/28",
 'none_xm arr kl': "2026-12-10: 127/71 against the source's 84/28",
 'chain': "2026-12-10: 119/43 against the source's 84/28",
 'chain_movesafter': "2026-12-10: 119/43 against the source's 84/28",
 'lean_a': "2026-12-10: 104/48 against the source's 84/28",
 'lean_b': "2026-12-10: 124/66 against the source's 84/28",
 'dot': "2026-12-10: 104/48 against the source's 84/28",
 'kh': "2026-12-10: 104/48 against the source's 84/28",
 'kh2': "2026-12-10: 124/66 against the source's 84/28",
 'lean_a+dot': "2026-12-10: 124/66 against the source's 84/28",
 'lean_a+kh': "2026-12-10: 127/71 against the source's 84/28",
 'lean_a+kh2': "2026-12-10: 127/74 against the source's 84/28",
 'lean_b+dot': "2026-12-10: 124/69 against the source's 84/28",
 'lean_b+kh': "2026-12-10: 127/74 against the source's 84/28",
 'lean_b+kh2': "2026-12-10: 127/78 against the source's 84/28",
 'lean_a nonum': "2026-12-10: 104/48 against the source's 84/28",
 'lean_b nonum': "2026-12-10: 124/66 against the source's 84/28",
 'dot nonum': "2026-12-10: 104/48 against the source's 84/28",
 'kh nonum': "2026-12-10: 104/48 against the source's 84/28",
 'kh2 nonum': "2026-12-10: 124/66 against the source's 84/28",
 'moves_inline': "2026-12-10: 84/28 against the source's 84/28",
 'no_d': "2026-12-10: 132/67 against the source's 84/28",
 'plain': "2026-12-10: 104/48 against the source's 84/28",
 'plain+moves_inline': "2026-12-10: 106/53 against the source's 84/28",
 'X_afterd': "2026-12-10: 109/58 against the source's 84/28",
 'X_afterk': "2026-12-10: 109/58 against the source's 84/28",
 'X_afterlean': "2026-12-10: 109/58 against the source's 84/28",
 'X_beforestore': "2026-12-10: 110/58 against the source's 84/28",
 'XYZ_afterd': "2026-12-10: 128/66 against the source's 84/28",
 'XYZ_afterk': "2026-12-10: 128/66 against the source's 84/28",
 'XYZ_afterlean': "2026-12-10: 128/66 against the source's 84/28",
 'XYZ_beforestore': "2026-12-10: 131/70 against the source's 84/28",
 'XY_afterd': "2026-12-10: 131/66 against the source's 84/28",
 'XY_afterk': "2026-12-10: 131/66 against the source's 84/28",
 'XY_afterlean': "2026-12-10: 131/66 against the source's 84/28",
 'XY_beforestore': "2026-12-10: 131/70 against the source's 84/28",
 'all_reread': "2026-12-10: 131/70 against the source's 84/28",
 'pelvis sum P+K+L+d': "2026-12-11: 80/28 against the source's 84/28; 80/28, but tree_diff.py: the adds of lean * left "
                       'and position + k * up take their operands the other way round in all three components (the '
                       'masked count hides it); wrong',
 'pelvis sum d+(P+K+L)': "2026-12-11: 80/28 against the source's 84/28; 80/28, but tree_diff.py: the adds of lean * "
                         'left and position + k * up take their operands the other way round in all three components '
                         '(the masked count hides it); wrong',
 'pelvis f32[3]': "2026-12-11: 84/28 against the source's 84/28",
 'lean inline': "2026-12-11: 104/48 against the source's 84/28",
 'XYZ_xm k inline': "2026-12-11: 105/39 against the source's 84/28",
 'second moves in dx': "2026-12-11: 84/28 against the source's 84/28",
 'second moves own locals': "2026-12-11: 84/28 against the source's 84/28",
 'first moves in dx': "2026-12-11: 84/28 against the source's 84/28",
 'dx += pelvis, Vec kept': "2026-12-11: 80/32 against the source's 84/28",
 'dx += pelvis': "2026-12-11: 100/52 against the source's 84/28",
 'pos pointer local': "2026-12-11: 83/27 against the source's 84/28",
 'up pointer local': "2026-12-11: 83/27 against the source's 84/28",
 'left pointer local': "2026-12-11: 83/27 against the source's 84/28",
 'pos up left pointer locals': "2026-12-11: 102/41 against the source's 84/28",
 'track RiderBone': "2026-12-11: 161/28 against the source's 84/28",
 'track long': "2026-12-11: 84/28 against the source's 84/28",
 'trackIds RiderBone': "2026-12-11: 84/28 against the source's 84/28",
 'track s16': "2026-12-11: 162/29 against the source's 84/28",
 'old Vec': "2026-12-11: 88/28 against the source's 84/28",
 'moves Vec': "2026-12-11: 86/33 against the source's 84/28",
 'd Vec pelvis named': "2026-12-11: 89/33 against the source's 84/28",
 'XYZ_xm moves Vec': "2026-12-11: 92/28 against the source's 84/28",
 'k factor then k *= dot': "2026-12-11: 84/28 against the source's 84/28",
 'lean = slip; lean *= table': "2026-12-17: 84/33 against the source's 84/28; 2026-12-17 wt1: leads 1 and 2: old "
                               'position read for d straight from the slot or copied (pelvis Vec holding the old '
                               'position then copied into oldX/oldY/oldZ); k and lean scaled in place; moves holding '
                               'the old value',
 '(s32)track in the yaw-only call': "2026-12-11: 78/28 against the source's 84/28; blocks the IR CSE of track * 36 "
                                    "between the two calls: the original's r20/r21 in the track loop (84 to 78, 28 "
                                    'masked); a no-op cast, kept out; fakematch',
 '(s32)track in the lerp call': "2026-12-11: 78/28 against the source's 84/28; blocks the IR CSE of track * 36 between "
                                "the two calls: the original's r20/r21 in the track loop (84 to 78, 28 masked); a "
                                'no-op cast, kept out; fakematch',
 'lean offsets off_first': "2026-12-17: 123/71 against the source's 84/28; 2026-12-17 wt3: none beats the source",
 'lean offsets off_after_old': "2026-12-17: 123/71 against the source's 84/28; 2026-12-17 wt3: none beats the source",
 'lean offsets off_after_d': "2026-12-17: 123/71 against the source's 84/28; 2026-12-17 wt3: none beats the source",
 'lean offsets off_after_k': "2026-12-17: 124/66 against the source's 84/28; 2026-12-17 wt3: none beats the source",
 'lean offsets off_first2': "2026-12-17: 123/71 against the source's 84/28; 2026-12-17 wt3: none beats the source",
 'old struct copy': "2026-12-17: 163/105 against the source's 84/28; 2026-12-17 wt3: none beats the source",
 'pelvis struct stores': "2026-12-17: 126/68 against the source's 84/28; 2026-12-17 wt3: none beats the source",
 'pelvis struct stores, moves after': "2026-12-17: 126/66 against the source's 84/28; 2026-12-17 wt3: none beats the "
                                      'source',
 'abdomen struct store': "2026-12-17: 126/56 against the source's 84/28; 2026-12-17 wt3: none beats the source",
 'old copy + pelvis stores': "2026-12-17: 164/113 against the source's 84/28; 2026-12-17 wt3: none beats the source",
 'moves reread after stores': "2026-12-17: 93/35 against the source's 84/28; 2026-12-17 wt3: none beats the source",
 'abdomen reread': "2026-12-17: 89/35 against the source's 84/28; 2026-12-17 wt3: none beats the source",
 'moves at end': "2026-12-17: 84/28 against the source's 84/28; 2026-12-17 wt3: none beats the source",
 'pelvis block locals in an inner inner block 0 oldX,oldY,oldZ,dx,dy,dz,k,lean': '2026-12-17: 91/32 against the '
                                                                                 "source's 84/28; 2026-12-17 wt3: none "
                                                                                 'beats the source',
 'pelvis block locals in an inner inner block 0 oldX,oldY,oldZ,dx,dy,dz,k,lean vec': '2026-12-17: 111/52 against the '
                                                                                     "source's 84/28; 2026-12-17 wt3: "
                                                                                     'none beats the source',
 'pelvis block locals in an inner inner block 1 lean,k,dz,dy,dx,oldZ,oldY,oldX': '2026-12-17: 88/28 against the '
                                                                                 "source's 84/28; 2026-12-17 wt3: none "
                                                                                 'beats the source',
 'pelvis block locals in an inner inner block 1 lean,k,dz,dy,dx,oldZ,oldY,oldX vec': '2026-12-17: 108/48 against the '
                                                                                     "source's 84/28; 2026-12-17 wt3: "
                                                                                     'none beats the source',
 'old ptr before reads': "2026-12-17: 111/48 against the source's 84/28",
 'left ptr before pelvis': "2026-12-17: 83/27 against the source's 84/28",
 'up ptr before k': "2026-12-17: 83/27 against the source's 84/28",
 'pos ptr before d': "2026-12-17: 83/27 against the source's 84/28",
 'pos ptr before pelvis': "2026-12-17: 107/33 against the source's 84/28",
 'animTrack local': "2026-12-17: 174/40 against the source's 84/28",
 'skeleton first block': "2026-12-17: 112/48 against the source's 84/28",
 'skeleton first block, animData outer': "2026-12-17: 107/48 against the source's 84/28",
 'eventFrame ternary': "2026-12-17: 107/45 against the source's 84/28",
 'eventFrame ternary le': "2026-12-17: 84/28 against the source's 84/28",
 'eventFrame ternary, local first': "2026-12-17: 90/28 against the source's 84/28",
 'weight ternary': "2026-12-17: 119/55 against the source's 84/28",
 'k_scaled': "2026-12-17: 83/40 against the source's 84/28",
 'k_lean_scaled': "2026-12-17: 80/42 against the source's 84/28",
 'k_pre_lean_scaled': "2026-12-17: 80/42 against the source's 84/28",
 'k_scaled_leaninl': "2026-12-17: 80/30 against the source's 84/28",
 'kpre_leaninl': "2026-12-17: 80/30 against the source's 84/28",
 'along_k': "2026-12-17: 124/73 against the source's 84/28",
 'oldY first': "2026-12-17: 90/38 against the source's 84/28; 2026-12-17 wt1 old-read and move orders",
 'lean between k steps': "2026-12-17: 80/41 against the source's 84/28",
 'pelvis y z x': "2026-12-17: 84/21 against the source's 84/28",
 'JP best order (oldY first, lean between k steps, pelvis y z x)': "2026-12-17: 121/35 against the source's 84/28",
 'oldY first, lean between k steps': "2026-12-17: 104/51 against the source's 84/28",
 'lean_after_oldZ': "2026-12-17: 83/33 against the source's 84/28",
 'lean_after_dz_pelvis_yzx': "2026-12-17: 85/19 against the source's 84/28",
 'fresh target lean0': "2026-12-17: 120/73 against the source's 84/28; 2026-12-17 wt1: fresh rewrite of the pelvis "
                       'block from the asm (height and scale locals, a target point Vec or floats, sink or offset '
                       'Vecs, the pelvis Vec moved in place, each move after its store)',
 'fresh target lean1': "2026-12-17: 119/78 against the source's 84/28; 2026-12-17 wt1: fresh rewrite of the pelvis "
                       'block from the asm (height and scale locals, a target point Vec or floats, sink or offset '
                       'Vecs, the pelvis Vec moved in place, each move after its store)',
 'move after each store': "2026-12-17: 84/28 against the source's 84/28; 2026-12-17 wt1: fresh rewrite of the pelvis "
                          'block from the asm (height and scale locals, a target point Vec or floats, sink or offset '
                          'Vecs, the pelvis Vec moved in place, each move after its store)',
 'no old moves first': "2026-12-17: 131/70 against the source's 84/28; 2026-12-17 wt1: fresh rewrite of the pelvis "
                       'block from the asm (height and scale locals, a target point Vec or floats, sink or offset '
                       'Vecs, the pelvis Vec moved in place, each move after its store)',
 'offset vec': "2026-12-17: 124/73 against the source's 84/28; 2026-12-17 wt1: fresh rewrite of the pelvis block from "
               'the asm (height and scale locals, a target point Vec or floats, sink or offset Vecs, the pelvis Vec '
               'moved in place, each move after its store)',
 'pelvis from old': "2026-12-17: 131/70 against the source's 84/28; 2026-12-17 wt1: fresh rewrite of the pelvis block "
                    'from the asm (height and scale locals, a target point Vec or floats, sink or offset Vecs, the '
                    'pelvis Vec moved in place, each move after its store)',
 'scale height height-lean-scale': "2026-12-17: 123/71 against the source's 84/28; 2026-12-17 wt1: fresh rewrite of "
                                   'the pelvis block from the asm (height and scale locals, a target point Vec or '
                                   'floats, sink or offset Vecs, the pelvis Vec moved in place, each move after its '
                                   'store)',
 'scale height height-scale-lean': "2026-12-17: 123/71 against the source's 84/28; 2026-12-17 wt1: fresh rewrite of "
                                   'the pelvis block from the asm (height and scale locals, a target point Vec or '
                                   'floats, sink or offset Vecs, the pelvis Vec moved in place, each move after its '
                                   'store)',
 'scale height inline k': "2026-12-17: 119/77 against the source's 84/28; 2026-12-17 wt1: fresh rewrite of the pelvis "
                          'block from the asm (height and scale locals, a target point Vec or floats, sink or offset '
                          'Vecs, the pelvis Vec moved in place, each move after its store)',
 'scale height lean-height-scale': "2026-12-17: 123/71 against the source's 84/28; 2026-12-17 wt1: fresh rewrite of "
                                   'the pelvis block from the asm (height and scale locals, a target point Vec or '
                                   'floats, sink or offset Vecs, the pelvis Vec moved in place, each move after its '
                                   'store)',
 'scale height lean-scale-height': "2026-12-17: 123/71 against the source's 84/28; 2026-12-17 wt1: fresh rewrite of "
                                   'the pelvis block from the asm (height and scale locals, a target point Vec or '
                                   'floats, sink or offset Vecs, the pelvis Vec moved in place, each move after its '
                                   'store)',
 'scale height scale-height-lean': "2026-12-17: 123/71 against the source's 84/28; 2026-12-17 wt1: fresh rewrite of "
                                   'the pelvis block from the asm (height and scale locals, a target point Vec or '
                                   'floats, sink or offset Vecs, the pelvis Vec moved in place, each move after its '
                                   'store)',
 'scale height scale-lean-height': "2026-12-17: 123/71 against the source's 84/28; 2026-12-17 wt1: fresh rewrite of "
                                   'the pelvis block from the asm (height and scale locals, a target point Vec or '
                                   'floats, sink or offset Vecs, the pelvis Vec moved in place, each move after its '
                                   'store)',
 'sink vec': "2026-12-17: 124/73 against the source's 84/28; 2026-12-17 wt1: fresh rewrite of the pelvis block from "
             'the asm (height and scale locals, a target point Vec or floats, sink or offset Vecs, the pelvis Vec '
             'moved in place, each move after its store)',
 'target floats': "2026-12-17: 120/66 against the source's 84/28; 2026-12-17 wt1: fresh rewrite of the pelvis block "
                  'from the asm (height and scale locals, a target point Vec or floats, sink or offset Vecs, the '
                  'pelvis Vec moved in place, each move after its store)',
 'y_direct_old_after_lean': "2026-12-17: 108/48 against the source's 84/28; 2026-12-17 wt1: leads 1 and 2: old "
                            'position read for d straight from the slot or copied (pelvis Vec holding the old position '
                            'then copied into oldX/oldY/oldZ); k and lean scaled in place; moves holding the old value',
 'y_direct_old_after_dy': "2026-12-17: 108/48 against the source's 84/28; 2026-12-17 wt1: leads 1 and 2: old position "
                          'read for d straight from the slot or copied (pelvis Vec holding the old position then '
                          'copied into oldX/oldY/oldZ); k and lean scaled in place; moves holding the old value',
 'y_direct_old_before_moves': "2026-12-17: 113/52 against the source's 84/28; 2026-12-17 wt1: leads 1 and 2: old "
                              'position read for d straight from the slot or copied (pelvis Vec holding the old '
                              'position then copied into oldX/oldY/oldZ); k and lean scaled in place; moves holding '
                              'the old value',
 'xyz_direct_old_each_before_pelvis': "2026-12-17: 128/66 against the source's 84/28; 2026-12-17 wt1: leads 1 and 2: "
                                      'old position read for d straight from the slot or copied (pelvis Vec holding '
                                      'the old position then copied into oldX/oldY/oldZ); k and lean scaled in place; '
                                      'moves holding the old value',
 'y_assign_in_dy': "2026-12-17: 84/28 against the source's 84/28; 2026-12-17 wt1: leads 1 and 2: old position read for "
                   'd straight from the slot or copied (pelvis Vec holding the old position then copied into '
                   'oldX/oldY/oldZ); k and lean scaled in place; moves holding the old value',
 'd_in_pelvis': "2026-12-17: 84/28 against the source's 84/28; 2026-12-17 wt1: leads 1 and 2: old position read for d "
                'straight from the slot or copied (pelvis Vec holding the old position then copied into '
                'oldX/oldY/oldZ); k and lean scaled in place; moves holding the old value',
 'd_as_pelvis': "2026-12-17: 132/67 against the source's 84/28; 2026-12-17 wt1: leads 1 and 2: old position read for d "
                'straight from the slot or copied (pelvis Vec holding the old position then copied into '
                'oldX/oldY/oldZ); k and lean scaled in place; moves holding the old value',
 'lean_in_place': "2026-12-17: 84/33 against the source's 84/28; 2026-12-17 wt1: leads 1 and 2: old position read for "
                  'd straight from the slot or copied (pelvis Vec holding the old position then copied into '
                  'oldX/oldY/oldZ); k and lean scaled in place; moves holding the old value',
 'copy_d_old_y': "2026-12-17: 112/26 against the source's 84/28; 2026-12-17 wt1: leads 1 and 2: old position read for "
                 'd straight from the slot or copied (pelvis Vec holding the old position then copied into '
                 'oldX/oldY/oldZ); k and lean scaled in place; moves holding the old value',
 'copy_d_old_xyz': "2026-12-17: 119/47 against the source's 84/28; 2026-12-17 wt1: leads 1 and 2: old position read "
                   'for d straight from the slot or copied (pelvis Vec holding the old position then copied into '
                   'oldX/oldY/oldZ); k and lean scaled in place; moves holding the old value',
 'copy_old_d_y': "2026-12-17: 84/28 against the source's 84/28; 2026-12-17 wt1: leads 1 and 2: old position read for d "
                 'straight from the slot or copied (pelvis Vec holding the old position then copied into '
                 'oldX/oldY/oldZ); k and lean scaled in place; moves holding the old value',
 'chain_old_d_y': "2026-12-17: 112/26 against the source's 84/28; 2026-12-17 wt1: leads 1 and 2: old position read for "
                  'd straight from the slot or copied (pelvis Vec holding the old position then copied into '
                  'oldX/oldY/oldZ); k and lean scaled in place; moves holding the old value',
 'copy_d_old_z': "2026-12-17: 83/39 against the source's 84/28; 2026-12-17 wt1: leads 1 and 2: old position read for d "
                 'straight from the slot or copied (pelvis Vec holding the old position then copied into '
                 'oldX/oldY/oldZ); k and lean scaled in place; moves holding the old value',
 'move_holds_old_y': "2026-12-17: 106/49 against the source's 84/28; 2026-12-17 wt1: leads 1 and 2: old position read "
                     'for d straight from the slot or copied (pelvis Vec holding the old position then copied into '
                     'oldX/oldY/oldZ); k and lean scaled in place; moves holding the old value',
 'move_holds_old_xyz': "2026-12-17: 132/67 against the source's 84/28; 2026-12-17 wt1: leads 1 and 2: old position "
                       'read for d straight from the slot or copied (pelvis Vec holding the old position then copied '
                       'into oldX/oldY/oldZ); k and lean scaled in place; moves holding the old value',
 'pelvis_holds_old_x_after_d': "2026-12-17: 88/29 against the source's 84/28; 2026-12-17 wt1: leads 1 and 2: old "
                               'position read for d straight from the slot or copied (pelvis Vec holding the old '
                               'position then copied into oldX/oldY/oldZ); k and lean scaled in place; moves holding '
                               'the old value',
 'pelvis_holds_old_y_after_d': "2026-12-17: 88/28 against the source's 84/28; 2026-12-17 wt1: leads 1 and 2: old "
                               'position read for d straight from the slot or copied (pelvis Vec holding the old '
                               'position then copied into oldX/oldY/oldZ); k and lean scaled in place; moves holding '
                               'the old value',
 'pelvis_holds_old_z_after_d': "2026-12-17: 87/27 against the source's 84/28; 2026-12-17 wt1: leads 1 and 2: old "
                               'position read for d straight from the slot or copied (pelvis Vec holding the old '
                               'position then copied into oldX/oldY/oldZ); k and lean scaled in place; moves holding '
                               'the old value',
 'pelvis_holds_old_xy_after_d': "2026-12-17: 91/28 against the source's 84/28; 2026-12-17 wt1: leads 1 and 2: old "
                                'position read for d straight from the slot or copied (pelvis Vec holding the old '
                                'position then copied into oldX/oldY/oldZ); k and lean scaled in place; moves holding '
                                'the old value',
 'pelvis_holds_old_xz_after_d': "2026-12-17: 92/29 against the source's 84/28; 2026-12-17 wt1: leads 1 and 2: old "
                                'position read for d straight from the slot or copied (pelvis Vec holding the old '
                                'position then copied into oldX/oldY/oldZ); k and lean scaled in place; moves holding '
                                'the old value',
 'pelvis_holds_old_yz_after_d': "2026-12-17: 89/28 against the source's 84/28; 2026-12-17 wt1: leads 1 and 2: old "
                                'position read for d straight from the slot or copied (pelvis Vec holding the old '
                                'position then copied into oldX/oldY/oldZ); k and lean scaled in place; moves holding '
                                'the old value',
 'pelvis_holds_old_xyz_after_d': "2026-12-17: 88/28 against the source's 84/28; 2026-12-17 wt1: leads 1 and 2: old "
                                 'position read for d straight from the slot or copied (pelvis Vec holding the old '
                                 'position then copied into oldX/oldY/oldZ); k and lean scaled in place; moves holding '
                                 'the old value',
 'old_cse_first_plain_plain': "2026-12-17: 83/28 against the source's 84/28; 2026-12-17 wt1: leads 1 and 2: old "
                              'position read for d straight from the slot or copied (pelvis Vec holding the old '
                              'position then copied into oldX/oldY/oldZ); k and lean scaled in place; moves holding '
                              'the old value',
 'old_cse_first_copy_cse_first': "2026-12-17: 84/28 against the source's 84/28; 2026-12-17 wt1: leads 1 and 2: old "
                                 'position read for d straight from the slot or copied (pelvis Vec holding the old '
                                 'position then copied into oldX/oldY/oldZ); k and lean scaled in place; moves holding '
                                 'the old value',
 'old_plain_cse_plain': "2026-12-17: 108/48 against the source's 84/28; 2026-12-17 wt1: leads 1 and 2: old position "
                        'read for d straight from the slot or copied (pelvis Vec holding the old position then copied '
                        'into oldX/oldY/oldZ); k and lean scaled in place; moves holding the old value',
 'old_cse_copy_plain': "2026-12-17: 112/58 against the source's 84/28; 2026-12-17 wt1: leads 1 and 2: old position "
                       'read for d straight from the slot or copied (pelvis Vec holding the old position then copied '
                       'into oldX/oldY/oldZ); k and lean scaled in place; moves holding the old value',
 'oldy_copy copy after k': "2026-12-17: 88/28 against the source's 84/28; wt1 2026-12-17: old y copied through the "
                           'pelvis Vec (lead) with old x shapes; 84/28 at best (cse x z), and the lead itself is 95/34 '
                           'on GWRJ01 (80/34 without), 85+ with a Vec there',
 'oldy_copy copy after lean': "2026-12-17: 88/28 against the source's 84/28; wt1 2026-12-17: old y copied through the "
                              'pelvis Vec (lead) with old x shapes; 84/28 at best (cse x z), and the lead itself is '
                              '95/34 on GWRJ01 (80/34 without), 85+ with a Vec there',
 'oldy_copy cse x': "2026-12-17: 87/28 against the source's 84/28; wt1 2026-12-17: old y copied through the pelvis Vec "
                    '(lead) with old x shapes; 84/28 at best (cse x z), and the lead itself is 95/34 on GWRJ01 (80/34 '
                    'without), 85+ with a Vec there',
 'oldy_copy cse x dx first': "2026-12-17: 107/48 against the source's 84/28; wt1 2026-12-17: old y copied through the "
                             'pelvis Vec (lead) with old x shapes; 84/28 at best (cse x z), and the lead itself is '
                             '95/34 on GWRJ01 (80/34 without), 85+ with a Vec there',
 'oldy_copy cse x oldX after lean': "2026-12-17: 112/58 against the source's 84/28; wt1 2026-12-17: old y copied "
                                    'through the pelvis Vec (lead) with old x shapes; 84/28 at best (cse x z), and the '
                                    'lead itself is 95/34 on GWRJ01 (80/34 without), 85+ with a Vec there',
 'oldy_copy dx after dz': "2026-12-17: 88/28 against the source's 84/28; wt1 2026-12-17: old y copied through the "
                          'pelvis Vec (lead) with old x shapes; 84/28 at best (cse x z), and the lead itself is 95/34 '
                          'on GWRJ01 (80/34 without), 85+ with a Vec there',
 'oldy_copy dx first': "2026-12-17: 88/28 against the source's 84/28; wt1 2026-12-17: old y copied through the pelvis "
                       'Vec (lead) with old x shapes; 84/28 at best (cse x z), and the lead itself is 95/34 on GWRJ01 '
                       '(80/34 without), 85+ with a Vec there',
 'oldy_copy each move stored': "2026-12-17: 122/43 against the source's 84/28; wt1 2026-12-17: old y copied through "
                               'the pelvis Vec (lead) with old x shapes; 84/28 at best (cse x z), and the lead itself '
                               'is 95/34 on GWRJ01 (80/34 without), 85+ with a Vec there',
 'oldy_copy moveX holds old': "2026-12-17: 112/58 against the source's 84/28; wt1 2026-12-17: old y copied through the "
                              'pelvis Vec (lead) with old x shapes; 84/28 at best (cse x z), and the lead itself is '
                              '95/34 on GWRJ01 (80/34 without), 85+ with a Vec there',
 'oldy_copy x loaded last': "2026-12-17: 95/38 against the source's 84/28; wt1 2026-12-17: old y copied through the "
                            'pelvis Vec (lead) with old x shapes; 84/28 at best (cse x z), and the lead itself is '
                            '95/34 on GWRJ01 (80/34 without), 85+ with a Vec there',
 'oldy_copy x move before store': "2026-12-17: 103/43 against the source's 84/28; wt1 2026-12-17: old y copied through "
                                  'the pelvis Vec (lead) with old x shapes; 84/28 at best (cse x z), and the lead '
                                  'itself is 95/34 on GWRJ01 (80/34 without), 85+ with a Vec there',
 'oldy_copy x moves first': "2026-12-17: 103/43 against the source's 84/28; wt1 2026-12-17: old y copied through the "
                            'pelvis Vec (lead) with old x shapes; 84/28 at best (cse x z), and the lead itself is '
                            '95/34 on GWRJ01 (80/34 without), 85+ with a Vec there',
 'oldy_copy x reread': "2026-12-17: 115/58 against the source's 84/28; wt1 2026-12-17: old y copied through the pelvis "
                       'Vec (lead) with old x shapes; 84/28 at best (cse x z), and the lead itself is 95/34 on GWRJ01 '
                       '(80/34 without), 85+ with a Vec there',
 'dot xyz left swap': "2026-12-17: 84/28 against the source's 84/28; 2026-12-17 wt1 operand orders of the commutative "
                      'ops; pelvis m-type ones swap two adds (tree_diff)',
 'dot xyz right': "2026-12-17: 111/62 against the source's 84/28; 2026-12-17 wt1 operand orders of the commutative "
                  'ops; pelvis m-type ones swap two adds (tree_diff)',
 'dot xyz right swap': "2026-12-17: 111/62 against the source's 84/28; 2026-12-17 wt1 operand orders of the "
                       'commutative ops; pelvis m-type ones swap two adds (tree_diff)',
 'dot xzy left': "2026-12-17: 85/33 against the source's 84/28; 2026-12-17 wt1 operand orders of the commutative ops; "
                 'pelvis m-type ones swap two adds (tree_diff)',
 'dot xzy left swap': "2026-12-17: 85/33 against the source's 84/28; 2026-12-17 wt1 operand orders of the commutative "
                      'ops; pelvis m-type ones swap two adds (tree_diff)',
 'dot xzy right': "2026-12-17: 111/62 against the source's 84/28; 2026-12-17 wt1 operand orders of the commutative "
                  'ops; pelvis m-type ones swap two adds (tree_diff)',
 'dot xzy right swap': "2026-12-17: 111/62 against the source's 84/28; 2026-12-17 wt1 operand orders of the "
                       'commutative ops; pelvis m-type ones swap two adds (tree_diff)',
 'dot yxz left': "2026-12-17: 83/28 against the source's 84/28; 2026-12-17 wt1 operand orders of the commutative ops; "
                 'pelvis m-type ones swap two adds (tree_diff)',
 'dot yxz left swap': "2026-12-17: 84/28 against the source's 84/28; 2026-12-17 wt1 operand orders of the commutative "
                      'ops; pelvis m-type ones swap two adds (tree_diff)',
 'dot yxz right': "2026-12-17: 85/33 against the source's 84/28; 2026-12-17 wt1 operand orders of the commutative ops; "
                  'pelvis m-type ones swap two adds (tree_diff)',
 'dot yxz right swap': "2026-12-17: 85/33 against the source's 84/28; 2026-12-17 wt1 operand orders of the commutative "
                       'ops; pelvis m-type ones swap two adds (tree_diff)',
 'dot yzx left': "2026-12-17: 111/62 against the source's 84/28; 2026-12-17 wt1 operand orders of the commutative ops; "
                 'pelvis m-type ones swap two adds (tree_diff)',
 'dot yzx left swap': "2026-12-17: 111/62 against the source's 84/28; 2026-12-17 wt1 operand orders of the commutative "
                      'ops; pelvis m-type ones swap two adds (tree_diff)',
 'dot yzx right': "2026-12-17: 84/33 against the source's 84/28; 2026-12-17 wt1 operand orders of the commutative ops; "
                  'pelvis m-type ones swap two adds (tree_diff)',
 'dot yzx right swap': "2026-12-17: 85/33 against the source's 84/28; 2026-12-17 wt1 operand orders of the commutative "
                       'ops; pelvis m-type ones swap two adds (tree_diff)',
 'dot zxy left': "2026-12-17: 84/33 against the source's 84/28; 2026-12-17 wt1 operand orders of the commutative ops; "
                 'pelvis m-type ones swap two adds (tree_diff)',
 'dot zxy left swap': "2026-12-17: 85/33 against the source's 84/28; 2026-12-17 wt1 operand orders of the commutative "
                      'ops; pelvis m-type ones swap two adds (tree_diff)',
 'dot zxy right': "2026-12-17: 84/28 against the source's 84/28; 2026-12-17 wt1 operand orders of the commutative ops; "
                  'pelvis m-type ones swap two adds (tree_diff)',
 'dot zxy right swap': "2026-12-17: 84/28 against the source's 84/28; 2026-12-17 wt1 operand orders of the commutative "
                       'ops; pelvis m-type ones swap two adds (tree_diff)',
 'dot zyx left': "2026-12-17: 111/62 against the source's 84/28; 2026-12-17 wt1 operand orders of the commutative ops; "
                 'pelvis m-type ones swap two adds (tree_diff)',
 'dot zyx left swap': "2026-12-17: 111/62 against the source's 84/28; 2026-12-17 wt1 operand orders of the commutative "
                      'ops; pelvis m-type ones swap two adds (tree_diff)',
 'dot zyx right': "2026-12-17: 83/28 against the source's 84/28; 2026-12-17 wt1 operand orders of the commutative ops; "
                  'pelvis m-type ones swap two adds (tree_diff)',
 'dot zyx right swap': "2026-12-17: 84/28 against the source's 84/28; 2026-12-17 wt1 operand orders of the commutative "
                       'ops; pelvis m-type ones swap two adds (tree_diff)',
 'fac sway first': "2026-12-17: 84/28 against the source's 84/28; 2026-12-17 wt1 operand orders of the commutative "
                   'ops; pelvis m-type ones swap two adds (tree_diff)',
 'k dot first': "2026-12-17: 84/28 against the source's 84/28; 2026-12-17 wt1 operand orders of the commutative ops; "
                'pelvis m-type ones swap two adds (tree_diff)',
 'lean table first': "2026-12-17: 84/28 against the source's 84/28; 2026-12-17 wt1 operand orders of the commutative "
                     'ops; pelvis m-type ones swap two adds (tree_diff)',
 'pelvis u': "2026-12-17: 84/28 against the source's 84/28; 2026-12-17 wt1 operand orders of the commutative ops; "
             'pelvis m-type ones swap two adds (tree_diff)',
 'pelvis l': "2026-12-17: 84/28 against the source's 84/28; 2026-12-17 wt1 operand orders of the commutative ops; "
             'pelvis m-type ones swap two adds (tree_diff)',
 'pelvis p': "2026-12-17: 84/28 against the source's 84/28; 2026-12-17 wt1 operand orders of the commutative ops; "
             'pelvis m-type ones swap two adds (tree_diff)',
 'pelvis m': "2026-12-17: 80/28 against the source's 84/28; 2026-12-17 wt1 operand orders of the commutative ops; "
             'pelvis m-type ones swap two adds (tree_diff)',
 'pelvis o': "2026-12-17: 84/28 against the source's 84/28; 2026-12-17 wt1 operand orders of the commutative ops; "
             'pelvis m-type ones swap two adds (tree_diff)',
 'pelvis ul': "2026-12-17: 84/28 against the source's 84/28; 2026-12-17 wt1 operand orders of the commutative ops; "
              'pelvis m-type ones swap two adds (tree_diff)',
 'pelvis pm': "2026-12-17: 80/28 against the source's 84/28; 2026-12-17 wt1 operand orders of the commutative ops; "
              'pelvis m-type ones swap two adds (tree_diff)',
 'pelvis pmo': "2026-12-17: 80/28 against the source's 84/28; 2026-12-17 wt1 operand orders of the commutative ops; "
               'pelvis m-type ones swap two adds (tree_diff)',
 'pelvis ulpmo': "2026-12-17: 80/28 against the source's 84/28; 2026-12-17 wt1 operand orders of the commutative ops; "
                 'pelvis m-type ones swap two adds (tree_diff)',
 'moves zyx': "2026-12-17: 84/28 against the source's 84/28; 2026-12-17 wt1 old-read and move orders",
 'moves zyx after pelvis stores': "2026-12-17: 84/28 against the source's 84/28; 2026-12-17 wt1 old-read and move "
                                  'orders',
 'old z x y': "2026-12-17: 84/28 against the source's 84/28; 2026-12-17 wt1 old-read and move orders",
 'old each then d': "2026-12-17: 84/28 against the source's 84/28; 2026-12-17 wt1 old-read and move orders",
 'blend weight in a local of its own, declared before t': "2026-12-17: 19/0 against the source's 12/0; 2026-12-17 wt1 "
                                                          '(Fable), after the pelvis block matched: the GPRs left, and '
                                                          'the alternatives to the weight reuse and the prints',
 'blend weight local and abdomen moves as locals between it and t': "2026-12-17: 12/0 against the source's 12/0; "
                                                                    '2026-12-17 wt1 (Fable), after the pelvis block '
                                                                    'matched: the GPRs left, and the alternatives to '
                                                                    'the weight reuse and the prints',
 'blend weight in k': "2026-12-17: 12/0 against the source's 12/0; 2026-12-17 wt1 (Fable), after the pelvis block "
                      'matched: the GPRs left, and the alternatives to the weight reuse and the prints',
 'blend weight written out at each use': "2026-12-17: 41/12 against the source's 12/0; 2026-12-17 wt1 (Fable), after "
                                         'the pelvis block matched: the GPRs left, and the alternatives to the weight '
                                         'reuse and the prints',
 'no off print': "2026-12-17: 124/71 against the source's 12/0; 2026-12-17 wt1 (Fable), after the pelvis block "
                 'matched: the GPRs left, and the alternatives to the weight reuse and the prints',
 'off print of x only': "2026-12-17: 117/57 against the source's 12/0; 2026-12-17 wt1 (Fable), after the pelvis block "
                        'matched: the GPRs left, and the alternatives to the weight reuse and the prints',
 'track print replaced by trackIds[i] in the condition': "2026-12-17: 12/0 against the source's 12/0; 2026-12-17 wt1 "
                                                         '(Fable), after the pelvis block matched: the GPRs left, and '
                                                         'the alternatives to the weight reuse and the prints',
 'track = BONE_ABDOMEN before the first abdomen block, no print': "2026-12-17: 92/0 against the source's 12/0; "
                                                                  '2026-12-17 wt1 (Fable), after the pelvis block '
                                                                  'matched: the GPRs left, and the alternatives to the '
                                                                  'weight reuse and the prints',
 'probe: track holds a value before the loop, no print': "2026-12-17: 121/5 against the source's 12/0; 2026-12-17 wt1 "
                                                         '(Fable), after the pelvis block matched: the GPRs left, and '
                                                         'the alternatives to the weight reuse and the prints',
 'moves after the three pelvis sums': "2026-12-17: 65/0 against the source's 12/0; 2026-12-17 wt1 (Fable), after the "
                                      'pelvis block matched: the GPRs left, and the alternatives to the weight reuse '
                                      'and the prints'}
