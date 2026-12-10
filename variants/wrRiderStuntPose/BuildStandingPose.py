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
                ('    f32 oldX;\n', '')]}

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
 'all_reread': "2026-12-10: 131/70 against the source's 84/28"}
