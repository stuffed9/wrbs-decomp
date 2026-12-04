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
               '        LerpBoneFrame(&slot->bones[track], &full2, &yawOnly2, 0.5f * weight);')]}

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
 'b3 track': "2026-12-04: 158/41 against the source's 152/33; seeded from an earlier agent's scratch file"}
