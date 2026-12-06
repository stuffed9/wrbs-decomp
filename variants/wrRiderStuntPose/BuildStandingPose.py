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
                                ('    numTracks = 5;\n', '    weight = 0.75f * (1.0f - t);\n    numTracks = 5;\n')]}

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
 'none': "2026-12-06: 160/33 against the source's 83/33",
 'tracks_ptr': "2026-12-06: 162/37 against the source's 83/33",
 'tracks_only': "2026-12-06: 86/37 against the source's 83/33",
 'frames': "2026-12-06: 88/37 against the source's 83/33",
 'trackIds': "2026-12-06: 160/33 against the source's 83/33",
 'numFrames': "2026-12-06: 86/37 against the source's 83/33",
 'void': "2026-12-06: 83/33 against the source's 83/33",
 'lean_after_k+steps': "2026-12-06: 80/28 against the source's 83/33",
 'lean_first': "2026-12-06: 83/33 against the source's 83/33",
 'lean_decl_first': "2026-12-06: 83/33 against the source's 83/33",
 'k_lean_decl_first': "2026-12-06: 83/33 against the source's 83/33",
 'vecold_after_pelvis': "2026-12-06: 107/51 against the source's 83/33",
 'vecold_after_pelvis+lk': "2026-12-06: 108/46 against the source's 83/33",
 'vecold_after_pelvis_end': "2026-12-06: 127/71 against the source's 83/33",
 'vecold_before_pelvis': "2026-12-06: 107/51 against the source's 83/33",
 'vecold_before_pelvis+lk': "2026-12-06: 108/46 against the source's 83/33",
 'k_from_dot_mul': "2026-12-06: 83/40 against the source's 84/28",
 'k_from_dot': "2026-12-06: 83/40 against the source's 84/28",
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
 'weight_late_inline_first_b': "2026-12-06: 106/40 against the source's 84/28"}
