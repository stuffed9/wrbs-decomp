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
                   '    lean = jetSki->sideSlipMaybe * StandingSlipLean[jetSki->character];\n')]}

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
 'pelvis_steps_plus': "2026-12-05: 148/33 against the source's 152/33",
 'pelvis_steps_inc': "2026-12-05: 152/37 against the source's 152/33",
 'pelvis_interleave': "2026-12-05: 148/33 against the source's 152/33",
 'lean_after_k': "2026-12-05: 153/28 against the source's 152/33"}
