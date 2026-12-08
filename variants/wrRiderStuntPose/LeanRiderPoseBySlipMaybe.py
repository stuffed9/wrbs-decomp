# Spellings tried on wrRiderStuntPose:LeanRiderPoseBySlipMaybe, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'w_early_used': [('    weight = 0.75f * (1.0f - t);\n', ''),
                  ('    t = fabsf(eventFrame - frame) / 10.0f;\n',
                   '    t = fabsf(eventFrame - frame) / 10.0f;\n    weight = 0.75f * (1.0f - t);\n'),
                  ('&yawOnly, 0.75f * (1.0f - t));', '&yawOnly, weight);')],
 'w_early': [('    weight = 0.75f * (1.0f - t);\n', ''),
             ('    t = fabsf(eventFrame - frame) / 10.0f;\n',
              '    t = fabsf(eventFrame - frame) / 10.0f;\n    weight = 0.75f * (1.0f - t);\n')],
 'w_used_both': [('    weight = 0.75f * (1.0f - t);\n', ''),
                 ('    t = fabsf(eventFrame - frame) / 10.0f;\n',
                  '    t = fabsf(eventFrame - frame) / 10.0f;\n    weight = 0.75f * (1.0f - t);\n'),
                 ('&yawOnly, 0.75f * (1.0f - t));', '&yawOnly, weight);'),
                 ('&yawOnly2, 0.375f * (1.0f - t));', '&yawOnly2, 0.5f * weight);')],
 'w_before_num': [('    weight = 0.75f * (1.0f - t);\n', ''),
                  ('    numTracks = jetSki->anim', '    weight = 0.75f * (1.0f - t);\n    numTracks = jetSki->anim')],
 'w_before_moves': [('    weight = 0.75f * (1.0f - t);\n', ''),
                    ('    moveX = slot->bones[BONE_PELVIS].pos.x - slot->bones[BONE_ABDOMEN].pos.x;\n',
                     '    weight = 0.75f * (1.0f - t);\n'
                     '    moveX = slot->bones[BONE_PELVIS].pos.x - slot->bones[BONE_ABDOMEN].pos.x;\n')],
 'moveZ_last': [('    f32 moveZ;\n', ''), ('    f32 hintZ;\n', '    f32 hintZ;\n    f32 moveZ;\n')],
 'moveZ_lenSqA_last': [('    f32 moveZ;\n', ''),
                       ('    f32 lenSqA;\n', ''),
                       ('    f32 hintZ;\n', '    f32 hintZ;\n    f32 lenSqA;\n    f32 moveZ;\n')],
 'lenSqA_moveZ_last': [('    f32 moveZ;\n', ''),
                       ('    f32 lenSqA;\n', ''),
                       ('    f32 hintZ;\n', '    f32 hintZ;\n    f32 moveZ;\n    f32 lenSqA;\n')],
 'swapAB': [('    f32 lenSqA;\n    f32 lenSqB;\n', '    f32 lenSqB;\n    f32 lenSqA;\n')],
 'A last': [('    f32 lenSqA;\n', ''),
            ('    f32 hintZ;\n    s32 trackIds', '    f32 hintZ;\n    f32 lenSqA;\n    s32 trackIds')],
 'AB last': [('    f32 lenSqA;\n    f32 lenSqB;\n', ''),
             ('    f32 hintZ;\n    s32 trackIds',
              '    f32 hintZ;\n    f32 lenSqA;\n    f32 lenSqB;\n    s32 trackIds')],
 'BA last': [('    f32 lenSqA;\n    f32 lenSqB;\n', ''),
             ('    f32 hintZ;\n    s32 trackIds',
              '    f32 hintZ;\n    f32 lenSqB;\n    f32 lenSqA;\n    s32 trackIds')],
 'legs A first': [('    lenSqB = RiderSkeletonDims.dims[skeleton].shinLength * '
                   'RiderSkeletonDims.dims[skeleton].shinLength;\n'
                   '    lenSqA = RiderSkeletonDims.dims[skeleton].thighLength * '
                   'RiderSkeletonDims.dims[skeleton].thighLength;\n',
                   '    lenSqA = RiderSkeletonDims.dims[skeleton].thighLength * '
                   'RiderSkeletonDims.dims[skeleton].thighLength;\n'
                   '    lenSqB = RiderSkeletonDims.dims[skeleton].shinLength * '
                   'RiderSkeletonDims.dims[skeleton].shinLength;\n')],
 'u8top': [('void LeanRiderPoseBySlipMaybe(JetSki* jetSki, AnimData* anim, PoseSlot* slot, s32 frame, s32 eventFrame, '
            'f32 lean) {\n',
            'void LeanRiderPoseBySlipMaybe(JetSki* jetSki, AnimData* anim, PoseSlot* slot, s32 frame, s32 eventFrame, '
            'f32 lean) {\n'
            '    u8 _[8];\n')],
 'u8top4': [('void LeanRiderPoseBySlipMaybe(JetSki* jetSki, AnimData* anim, PoseSlot* slot, s32 frame, s32 eventFrame, '
             'f32 lean) {\n',
             'void LeanRiderPoseBySlipMaybe(JetSki* jetSki, AnimData* anim, PoseSlot* slot, s32 frame, s32 eventFrame, '
             'f32 lean) {\n'
             '    u8 _[4];\n')],
 'rev_ternary': [('    numTracks = jetSki->anim != ANIM_FLIP_SUB ? 7 : 5;\n',
                  '    if (jetSki->anim != ANIM_FLIP_SUB) {\n'
                  '        numTracks = 7;\n'
                  '    } else {\n'
                  '        numTracks = 5;\n'
                  '    }\n')],
 'rev_i': [('    s32 i;\n    s32 skeleton = jetSki', '    s32 skeleton = jetSki'),
           ('    s32 numTracks;\n', '    s32 numTracks;\n    s32 i;\n')],
 'rev_track': [('    s32 track;\n    BoneFrame* root;\n', '    BoneFrame* root;\n'),
               ('    s32 numTracks;\n', '    s32 numTracks;\n    s32 track;\n')],
 'before dx': [('s32 frame, s32 eventFrame, f32 lean) {\n', 's32 frame, s32 eventFrame, f32 leanArg) {\n'),
               ('    f32 dx = slot', '    f32 lean = leanArg;\n    f32 dx = slot')],
 'before newDist': [('s32 frame, s32 eventFrame, f32 lean) {\n', 's32 frame, s32 eventFrame, f32 leanArg) {\n'),
                    ('    f32 newDist;\n', '    f32 lean = leanArg;\n    f32 newDist;\n')],
 'before scale': [('s32 frame, s32 eventFrame, f32 lean) {\n', 's32 frame, s32 eventFrame, f32 leanArg) {\n'),
                  ('    f32 scale;\n', '    f32 lean = leanArg;\n    f32 scale;\n')],
 'before moveY': [('s32 frame, s32 eventFrame, f32 lean) {\n', 's32 frame, s32 eventFrame, f32 leanArg) {\n'),
                  ('    f32 moveY;\n', '    f32 lean = leanArg;\n    f32 moveY;\n')],
 'before moveX': [('s32 frame, s32 eventFrame, f32 lean) {\n', 's32 frame, s32 eventFrame, f32 leanArg) {\n'),
                  ('    f32 moveX;\n', '    f32 lean = leanArg;\n    f32 moveX;\n')],
 'before moveZ': [('s32 frame, s32 eventFrame, f32 lean) {\n', 's32 frame, s32 eventFrame, f32 leanArg) {\n'),
                  ('    f32 moveZ;\n', '    f32 lean = leanArg;\n    f32 moveZ;\n')],
 'before t': [('s32 frame, s32 eventFrame, f32 lean) {\n', 's32 frame, s32 eventFrame, f32 leanArg) {\n'),
              ('    f32 t;\n    f32 lenSqA', '    f32 lean = leanArg;\n    f32 t;\n    f32 lenSqA')],
 'before lenSqA': [('s32 frame, s32 eventFrame, f32 lean) {\n', 's32 frame, s32 eventFrame, f32 leanArg) {\n'),
                   ('    f32 lenSqA;\n', '    f32 lean = leanArg;\n    f32 lenSqA;\n')],
 'before lenSqB': [('s32 frame, s32 eventFrame, f32 lean) {\n', 's32 frame, s32 eventFrame, f32 leanArg) {\n'),
                   ('    f32 lenSqB;\n', '    f32 lean = leanArg;\n    f32 lenSqB;\n')],
 'before weight': [('s32 frame, s32 eventFrame, f32 lean) {\n', 's32 frame, s32 eventFrame, f32 leanArg) {\n'),
                   ('    f32 weight;\n', '    f32 lean = leanArg;\n    f32 weight;\n')],
 'before hintZ': [('s32 frame, s32 eventFrame, f32 lean) {\n', 's32 frame, s32 eventFrame, f32 leanArg) {\n'),
                  ('    f32 hintZ;\n', '    f32 lean = leanArg;\n    f32 hintZ;\n')],
 'dp_track': [('        track = trackIds[i];\n        if (t <= 1.0f && anim->tracks[track] != NULL) {\n',
               '        track = trackIds[i];\n'
               '        DEBUG_PRINT("track %d\\n", (int)track);\n'
               '        if (t <= 1.0f && anim->tracks[track] != NULL) {\n')],
 'dp_weight_loop': [('        track = trackIds[i];\n        if (t <= 1.0f && anim->tracks[track] != NULL) {\n',
                     '        track = trackIds[i];\n'
                     '        DEBUG_PRINT("weight %f\\n", (int)weight);\n'
                     '        if (t <= 1.0f && anim->tracks[track] != NULL) {\n')],
 'dp_numTracks': [('    weight = 0.75f * (1.0f - t);\n    for (i = 0; i < numTracks; i++) {\n',
                   '    weight = 0.75f * (1.0f - t);\n'
                   '    for (i = 0; i < numTracks; i++) {\n'
                   '        DEBUG_PRINT("tracks %d\\n", (int)numTracks);\n')],
 'armsBA': [('    lenSqA = RiderSkeletonDims.dims[skeleton].upperArmLength * '
             'RiderSkeletonDims.dims[skeleton].upperArmLength;\n'
             '    lenSqB = RiderSkeletonDims.dims[skeleton].forearmLength * '
             'RiderSkeletonDims.dims[skeleton].forearmLength;\n',
             '    lenSqB = RiderSkeletonDims.dims[skeleton].forearmLength * '
             'RiderSkeletonDims.dims[skeleton].forearmLength;\n'
             '    lenSqA = RiderSkeletonDims.dims[skeleton].upperArmLength * '
             'RiderSkeletonDims.dims[skeleton].upperArmLength;\n')],
 'arms_lensq_first': [('    lenSqA = RiderSkeletonDims.dims[skeleton].upperArmLength * '
                       'RiderSkeletonDims.dims[skeleton].upperArmLength;\n'
                       '    lenSqB = RiderSkeletonDims.dims[skeleton].forearmLength * '
                       'RiderSkeletonDims.dims[skeleton].forearmLength;\n',
                       ''),
                      ('    hintX = slot->bones[BONE_LEFT_FOREARM].pos.x',
                       '    lenSqA = RiderSkeletonDims.dims[skeleton].upperArmLength * '
                       'RiderSkeletonDims.dims[skeleton].upperArmLength;\n'
                       '    lenSqB = RiderSkeletonDims.dims[skeleton].forearmLength * '
                       'RiderSkeletonDims.dims[skeleton].forearmLength;\n'
                       '    hintX = slot->bones[BONE_LEFT_FOREARM].pos.x')],
 'arms_lensqBA_first': [('    lenSqA = RiderSkeletonDims.dims[skeleton].upperArmLength * '
                         'RiderSkeletonDims.dims[skeleton].upperArmLength;\n'
                         '    lenSqB = RiderSkeletonDims.dims[skeleton].forearmLength * '
                         'RiderSkeletonDims.dims[skeleton].forearmLength;\n',
                         ''),
                        ('    hintX = slot->bones[BONE_LEFT_FOREARM].pos.x',
                         '    lenSqB = RiderSkeletonDims.dims[skeleton].forearmLength * '
                         'RiderSkeletonDims.dims[skeleton].forearmLength;\n'
                         '    lenSqA = RiderSkeletonDims.dims[skeleton].upperArmLength * '
                         'RiderSkeletonDims.dims[skeleton].upperArmLength;\n'
                         '    hintX = slot->bones[BONE_LEFT_FOREARM].pos.x')],
 'w_decl_before_t': [('    f32 weight;\n', ''), ('    f32 t;\n', '    f32 weight;\n    f32 t;\n')],
 'w_decl_after_t': [('    f32 weight;\n', ''), ('    f32 t;\n', '    f32 t;\n    f32 weight;\n')],
 'print_xyz': [('    DEBUG_PRINT("move z %d\\n", (int)moveZ);\n',
                '    DEBUG_PRINT("move %d %d %d\\n", (int)moveX, (int)moveY, (int)moveZ);\n')],
 'print_z_void': [('    DEBUG_PRINT("move z %d\\n", (int)moveZ);\n',
                   '    DEBUG_PRINT("move z %f\\n", (void)moveZ);\n')],
 'print_z_f64': [('    DEBUG_PRINT("move z %d\\n", (int)moveZ);\n', '    DEBUG_PRINT("move z %f\\n", (f64)moveZ);\n')],
 'print_z_float': [('    DEBUG_PRINT("move z %d\\n", (int)moveZ);\n',
                    '    DEBUG_PRINT("move z %f\\n", (float)moveZ);\n')],
 'print_z_none': [('    DEBUG_PRINT("move z %d\\n", (int)moveZ);\n', '')],
 'interleave': [('    moveX = slot->bones[BONE_PELVIS].pos.x - slot->bones[BONE_ABDOMEN].pos.x;\n'
                 '    moveY = slot->bones[BONE_PELVIS].pos.y - slot->bones[BONE_ABDOMEN].pos.y;\n'
                 '    moveZ = slot->bones[BONE_PELVIS].pos.z - slot->bones[BONE_ABDOMEN].pos.z;\n'
                 '    slot->bones[BONE_ABDOMEN].pos.x += moveX;\n'
                 '    slot->bones[BONE_ABDOMEN].pos.y += moveY;\n'
                 '    slot->bones[BONE_ABDOMEN].pos.z += moveZ;\n'
                 '    numTracks = jetSki->anim != ANIM_FLIP_SUB ? 7 : 5;\n',
                 '    moveX = slot->bones[BONE_PELVIS].pos.x - slot->bones[BONE_ABDOMEN].pos.x;\n'
                 '    slot->bones[BONE_ABDOMEN].pos.x += moveX;\n'
                 '    moveY = slot->bones[BONE_PELVIS].pos.y - slot->bones[BONE_ABDOMEN].pos.y;\n'
                 '    slot->bones[BONE_ABDOMEN].pos.y += moveY;\n'
                 '    moveZ = slot->bones[BONE_PELVIS].pos.z - slot->bones[BONE_ABDOMEN].pos.z;\n'
                 '    slot->bones[BONE_ABDOMEN].pos.z += moveZ;\n'
                 '    numTracks = jetSki->anim != ANIM_FLIP_SUB ? 7 : 5;\n')],
 'adds_zyx': [('    moveX = slot->bones[BONE_PELVIS].pos.x - slot->bones[BONE_ABDOMEN].pos.x;\n'
               '    moveY = slot->bones[BONE_PELVIS].pos.y - slot->bones[BONE_ABDOMEN].pos.y;\n'
               '    moveZ = slot->bones[BONE_PELVIS].pos.z - slot->bones[BONE_ABDOMEN].pos.z;\n'
               '    slot->bones[BONE_ABDOMEN].pos.x += moveX;\n'
               '    slot->bones[BONE_ABDOMEN].pos.y += moveY;\n'
               '    slot->bones[BONE_ABDOMEN].pos.z += moveZ;\n'
               '    numTracks = jetSki->anim != ANIM_FLIP_SUB ? 7 : 5;\n',
               '    moveX = slot->bones[BONE_PELVIS].pos.x - slot->bones[BONE_ABDOMEN].pos.x;\n'
               '    moveY = slot->bones[BONE_PELVIS].pos.y - slot->bones[BONE_ABDOMEN].pos.y;\n'
               '    moveZ = slot->bones[BONE_PELVIS].pos.z - slot->bones[BONE_ABDOMEN].pos.z;\n'
               '    slot->bones[BONE_ABDOMEN].pos.z += moveZ;\n'
               '    slot->bones[BONE_ABDOMEN].pos.y += moveY;\n'
               '    slot->bones[BONE_ABDOMEN].pos.x += moveX;\n'
               '    numTracks = jetSki->anim != ANIM_FLIP_SUB ? 7 : 5;\n')],
 'adds_yzx': [('    moveX = slot->bones[BONE_PELVIS].pos.x - slot->bones[BONE_ABDOMEN].pos.x;\n'
               '    moveY = slot->bones[BONE_PELVIS].pos.y - slot->bones[BONE_ABDOMEN].pos.y;\n'
               '    moveZ = slot->bones[BONE_PELVIS].pos.z - slot->bones[BONE_ABDOMEN].pos.z;\n'
               '    slot->bones[BONE_ABDOMEN].pos.x += moveX;\n'
               '    slot->bones[BONE_ABDOMEN].pos.y += moveY;\n'
               '    slot->bones[BONE_ABDOMEN].pos.z += moveZ;\n'
               '    numTracks = jetSki->anim != ANIM_FLIP_SUB ? 7 : 5;\n',
               '    moveX = slot->bones[BONE_PELVIS].pos.x - slot->bones[BONE_ABDOMEN].pos.x;\n'
               '    moveY = slot->bones[BONE_PELVIS].pos.y - slot->bones[BONE_ABDOMEN].pos.y;\n'
               '    moveZ = slot->bones[BONE_PELVIS].pos.z - slot->bones[BONE_ABDOMEN].pos.z;\n'
               '    slot->bones[BONE_ABDOMEN].pos.y += moveY;\n'
               '    slot->bones[BONE_ABDOMEN].pos.z += moveZ;\n'
               '    slot->bones[BONE_ABDOMEN].pos.x += moveX;\n'
               '    numTracks = jetSki->anim != ANIM_FLIP_SUB ? 7 : 5;\n')],
 'adds_yxz': [('    moveX = slot->bones[BONE_PELVIS].pos.x - slot->bones[BONE_ABDOMEN].pos.x;\n'
               '    moveY = slot->bones[BONE_PELVIS].pos.y - slot->bones[BONE_ABDOMEN].pos.y;\n'
               '    moveZ = slot->bones[BONE_PELVIS].pos.z - slot->bones[BONE_ABDOMEN].pos.z;\n'
               '    slot->bones[BONE_ABDOMEN].pos.x += moveX;\n'
               '    slot->bones[BONE_ABDOMEN].pos.y += moveY;\n'
               '    slot->bones[BONE_ABDOMEN].pos.z += moveZ;\n'
               '    numTracks = jetSki->anim != ANIM_FLIP_SUB ? 7 : 5;\n',
               '    moveX = slot->bones[BONE_PELVIS].pos.x - slot->bones[BONE_ABDOMEN].pos.x;\n'
               '    moveY = slot->bones[BONE_PELVIS].pos.y - slot->bones[BONE_ABDOMEN].pos.y;\n'
               '    moveZ = slot->bones[BONE_PELVIS].pos.z - slot->bones[BONE_ABDOMEN].pos.z;\n'
               '    slot->bones[BONE_ABDOMEN].pos.y += moveY;\n'
               '    slot->bones[BONE_ABDOMEN].pos.x += moveX;\n'
               '    slot->bones[BONE_ABDOMEN].pos.z += moveZ;\n'
               '    numTracks = jetSki->anim != ANIM_FLIP_SUB ? 7 : 5;\n')],
 'adds_xzy': [('    moveX = slot->bones[BONE_PELVIS].pos.x - slot->bones[BONE_ABDOMEN].pos.x;\n'
               '    moveY = slot->bones[BONE_PELVIS].pos.y - slot->bones[BONE_ABDOMEN].pos.y;\n'
               '    moveZ = slot->bones[BONE_PELVIS].pos.z - slot->bones[BONE_ABDOMEN].pos.z;\n'
               '    slot->bones[BONE_ABDOMEN].pos.x += moveX;\n'
               '    slot->bones[BONE_ABDOMEN].pos.y += moveY;\n'
               '    slot->bones[BONE_ABDOMEN].pos.z += moveZ;\n'
               '    numTracks = jetSki->anim != ANIM_FLIP_SUB ? 7 : 5;\n',
               '    moveX = slot->bones[BONE_PELVIS].pos.x - slot->bones[BONE_ABDOMEN].pos.x;\n'
               '    moveY = slot->bones[BONE_PELVIS].pos.y - slot->bones[BONE_ABDOMEN].pos.y;\n'
               '    moveZ = slot->bones[BONE_PELVIS].pos.z - slot->bones[BONE_ABDOMEN].pos.z;\n'
               '    slot->bones[BONE_ABDOMEN].pos.x += moveX;\n'
               '    slot->bones[BONE_ABDOMEN].pos.z += moveZ;\n'
               '    slot->bones[BONE_ABDOMEN].pos.y += moveY;\n'
               '    numTracks = jetSki->anim != ANIM_FLIP_SUB ? 7 : 5;\n')],
 'numTracks_first': [('    moveX = slot->bones[BONE_PELVIS].pos.x - slot->bones[BONE_ABDOMEN].pos.x;\n'
                      '    moveY = slot->bones[BONE_PELVIS].pos.y - slot->bones[BONE_ABDOMEN].pos.y;\n'
                      '    moveZ = slot->bones[BONE_PELVIS].pos.z - slot->bones[BONE_ABDOMEN].pos.z;\n'
                      '    slot->bones[BONE_ABDOMEN].pos.x += moveX;\n'
                      '    slot->bones[BONE_ABDOMEN].pos.y += moveY;\n'
                      '    slot->bones[BONE_ABDOMEN].pos.z += moveZ;\n'
                      '    numTracks = jetSki->anim != ANIM_FLIP_SUB ? 7 : 5;\n',
                      '    numTracks = jetSki->anim != ANIM_FLIP_SUB ? 7 : 5;\n'
                      '    moveX = slot->bones[BONE_PELVIS].pos.x - slot->bones[BONE_ABDOMEN].pos.x;\n'
                      '    moveY = slot->bones[BONE_PELVIS].pos.y - slot->bones[BONE_ABDOMEN].pos.y;\n'
                      '    moveZ = slot->bones[BONE_PELVIS].pos.z - slot->bones[BONE_ABDOMEN].pos.z;\n'
                      '    slot->bones[BONE_ABDOMEN].pos.x += moveX;\n'
                      '    slot->bones[BONE_ABDOMEN].pos.y += moveY;\n'
                      '    slot->bones[BONE_ABDOMEN].pos.z += moveZ;\n')],
 'numTracks_mid': [('    moveX = slot->bones[BONE_PELVIS].pos.x - slot->bones[BONE_ABDOMEN].pos.x;\n'
                    '    moveY = slot->bones[BONE_PELVIS].pos.y - slot->bones[BONE_ABDOMEN].pos.y;\n'
                    '    moveZ = slot->bones[BONE_PELVIS].pos.z - slot->bones[BONE_ABDOMEN].pos.z;\n'
                    '    slot->bones[BONE_ABDOMEN].pos.x += moveX;\n'
                    '    slot->bones[BONE_ABDOMEN].pos.y += moveY;\n'
                    '    slot->bones[BONE_ABDOMEN].pos.z += moveZ;\n'
                    '    numTracks = jetSki->anim != ANIM_FLIP_SUB ? 7 : 5;\n',
                    '    moveX = slot->bones[BONE_PELVIS].pos.x - slot->bones[BONE_ABDOMEN].pos.x;\n'
                    '    moveY = slot->bones[BONE_PELVIS].pos.y - slot->bones[BONE_ABDOMEN].pos.y;\n'
                    '    moveZ = slot->bones[BONE_PELVIS].pos.z - slot->bones[BONE_ABDOMEN].pos.z;\n'
                    '    numTracks = jetSki->anim != ANIM_FLIP_SUB ? 7 : 5;\n'
                    '    slot->bones[BONE_ABDOMEN].pos.x += moveX;\n'
                    '    slot->bones[BONE_ABDOMEN].pos.y += moveY;\n'
                    '    slot->bones[BONE_ABDOMEN].pos.z += moveZ;\n')],
 'abd_set_pelvis_assign': [('    moveX = slot->bones[BONE_PELVIS].pos.x - slot->bones[BONE_ABDOMEN].pos.x;\n'
                            '    moveY = slot->bones[BONE_PELVIS].pos.y - slot->bones[BONE_ABDOMEN].pos.y;\n'
                            '    moveZ = slot->bones[BONE_PELVIS].pos.z - slot->bones[BONE_ABDOMEN].pos.z;\n'
                            '    slot->bones[BONE_ABDOMEN].pos.x += moveX;\n'
                            '    slot->bones[BONE_ABDOMEN].pos.y += moveY;\n'
                            '    slot->bones[BONE_ABDOMEN].pos.z += moveZ;\n'
                            '    numTracks = jetSki->anim != ANIM_FLIP_SUB ? 7 : 5;\n',
                            '    moveX = slot->bones[BONE_PELVIS].pos.x - slot->bones[BONE_ABDOMEN].pos.x;\n'
                            '    moveY = slot->bones[BONE_PELVIS].pos.y - slot->bones[BONE_ABDOMEN].pos.y;\n'
                            '    moveZ = slot->bones[BONE_PELVIS].pos.z - slot->bones[BONE_ABDOMEN].pos.z;\n'
                            '    slot->bones[BONE_ABDOMEN].pos.x = slot->bones[BONE_ABDOMEN].pos.x + moveX;\n'
                            '    slot->bones[BONE_ABDOMEN].pos.y += moveY;\n'
                            '    slot->bones[BONE_ABDOMEN].pos.z += moveZ;\n'
                            '    numTracks = jetSki->anim != ANIM_FLIP_SUB ? 7 : 5;\n')],
 'ptr_loop': [('void LeanRiderPoseBySlipMaybe(JetSki* jetSki, AnimData* anim, PoseSlot* slot, s32 frame, s32 '
               'eventFrame, f32 lean) {\n',
               'static inline void MoveBonePos(BoneFrame* bone, f32 x, f32 y, f32 z) {\n'
               '    bone->pos.x += x;\n'
               '    bone->pos.y += y;\n'
               '    bone->pos.z += z;\n'
               '}\n'
               '\n'
               'void LeanRiderPoseBySlipMaybe(JetSki* jetSki, AnimData* anim, PoseSlot* slot, s32 frame, s32 '
               'eventFrame, f32 lean) {\n'),
              ('        slot->bones[track].pos.x += moveX;\n'
               '        slot->bones[track].pos.y += moveY;\n'
               '        slot->bones[track].pos.z += moveZ;\n',
               '        MoveBonePos(&slot->bones[track], moveX, moveY, moveZ);\n')],
 'ptr_loop_abd': [('void LeanRiderPoseBySlipMaybe(JetSki* jetSki, AnimData* anim, PoseSlot* slot, s32 frame, s32 '
                   'eventFrame, f32 lean) {\n',
                   'static inline void MoveBonePos(BoneFrame* bone, f32 x, f32 y, f32 z) {\n'
                   '    bone->pos.x += x;\n'
                   '    bone->pos.y += y;\n'
                   '    bone->pos.z += z;\n'
                   '}\n'
                   '\n'
                   'void LeanRiderPoseBySlipMaybe(JetSki* jetSki, AnimData* anim, PoseSlot* slot, s32 frame, s32 '
                   'eventFrame, f32 lean) {\n'),
                  ('        slot->bones[track].pos.x += moveX;\n'
                   '        slot->bones[track].pos.y += moveY;\n'
                   '        slot->bones[track].pos.z += moveZ;\n',
                   '        MoveBonePos(&slot->bones[track], moveX, moveY, moveZ);\n'),
                  ('    slot->bones[BONE_ABDOMEN].pos.x += moveX;\n'
                   '    slot->bones[BONE_ABDOMEN].pos.y += moveY;\n'
                   '    slot->bones[BONE_ABDOMEN].pos.z += moveZ;\n',
                   '    MoveBonePos(&slot->bones[BONE_ABDOMEN], moveX, moveY, moveZ);\n')],
 'ptr_all': [('void LeanRiderPoseBySlipMaybe(JetSki* jetSki, AnimData* anim, PoseSlot* slot, s32 frame, s32 '
              'eventFrame, f32 lean) {\n',
              'static inline void MoveBonePos(BoneFrame* bone, f32 x, f32 y, f32 z) {\n'
              '    bone->pos.x += x;\n'
              '    bone->pos.y += y;\n'
              '    bone->pos.z += z;\n'
              '}\n'
              '\n'
              'void LeanRiderPoseBySlipMaybe(JetSki* jetSki, AnimData* anim, PoseSlot* slot, s32 frame, s32 '
              'eventFrame, f32 lean) {\n'),
             ('        slot->bones[track].pos.x += moveX;\n'
              '        slot->bones[track].pos.y += moveY;\n'
              '        slot->bones[track].pos.z += moveZ;\n',
              '        MoveBonePos(&slot->bones[track], moveX, moveY, moveZ);\n'),
             ('    slot->bones[BONE_ABDOMEN].pos.x += moveX;\n'
              '    slot->bones[BONE_ABDOMEN].pos.y += moveY;\n'
              '    slot->bones[BONE_ABDOMEN].pos.z += moveZ;\n',
              '    MoveBonePos(&slot->bones[BONE_ABDOMEN], moveX, moveY, moveZ);\n'),
             ('    slot->bones[BONE_LEFT_THIGH].pos.x += moveX;\n'
              '    slot->bones[BONE_LEFT_THIGH].pos.y += moveY;\n'
              '    slot->bones[BONE_LEFT_THIGH].pos.z += moveZ;\n'
              '    slot->bones[BONE_RIGHT_THIGH].pos.x += moveX;\n'
              '    slot->bones[BONE_RIGHT_THIGH].pos.y += moveY;\n'
              '    slot->bones[BONE_RIGHT_THIGH].pos.z += moveZ;\n'
              '    if (lean < 0.0f)',
              '    MoveBonePos(&slot->bones[BONE_LEFT_THIGH], moveX, moveY, moveZ);\n'
              '    MoveBonePos(&slot->bones[BONE_RIGHT_THIGH], moveX, moveY, moveZ);\n'
              '    if (lean < 0.0f)')],
 'ptr_loop_thl': [('void LeanRiderPoseBySlipMaybe(JetSki* jetSki, AnimData* anim, PoseSlot* slot, s32 frame, s32 '
                   'eventFrame, f32 lean) {\n',
                   'static inline void MoveBonePos(BoneFrame* bone, f32 x, f32 y, f32 z) {\n'
                   '    bone->pos.x += x;\n'
                   '    bone->pos.y += y;\n'
                   '    bone->pos.z += z;\n'
                   '}\n'
                   '\n'
                   'void LeanRiderPoseBySlipMaybe(JetSki* jetSki, AnimData* anim, PoseSlot* slot, s32 frame, s32 '
                   'eventFrame, f32 lean) {\n'),
                  ('        slot->bones[track].pos.x += moveX;\n'
                   '        slot->bones[track].pos.y += moveY;\n'
                   '        slot->bones[track].pos.z += moveZ;\n',
                   '        MoveBonePos(&slot->bones[track], moveX, moveY, moveZ);\n'),
                  ('    slot->bones[BONE_LEFT_THIGH].pos.x += moveX;\n'
                   '    slot->bones[BONE_LEFT_THIGH].pos.y += moveY;\n'
                   '    slot->bones[BONE_LEFT_THIGH].pos.z += moveZ;\n'
                   '    slot->bones[BONE_RIGHT_THIGH].pos.x += moveX;\n'
                   '    slot->bones[BONE_RIGHT_THIGH].pos.y += moveY;\n'
                   '    slot->bones[BONE_RIGHT_THIGH].pos.z += moveZ;\n'
                   '    if (lean < 0.0f)',
                   '    MoveBonePos(&slot->bones[BONE_LEFT_THIGH], moveX, moveY, moveZ);\n'
                   '    MoveBonePos(&slot->bones[BONE_RIGHT_THIGH], moveX, moveY, moveZ);\n'
                   '    if (lean < 0.0f)')],
 'idx_loop': [('void LeanRiderPoseBySlipMaybe(JetSki* jetSki, AnimData* anim, PoseSlot* slot, s32 frame, s32 '
               'eventFrame, f32 lean) {\n',
               'static inline void MoveBonePos(PoseSlot* slot, s32 i, f32 x, f32 y, f32 z) {\n'
               '    slot->bones[i].pos.x += x;\n'
               '    slot->bones[i].pos.y += y;\n'
               '    slot->bones[i].pos.z += z;\n'
               '}\n'
               '\n'
               'void LeanRiderPoseBySlipMaybe(JetSki* jetSki, AnimData* anim, PoseSlot* slot, s32 frame, s32 '
               'eventFrame, f32 lean) {\n'),
              ('        slot->bones[track].pos.x += moveX;\n'
               '        slot->bones[track].pos.y += moveY;\n'
               '        slot->bones[track].pos.z += moveZ;\n',
               '        MoveBonePos(slot, track, moveX, moveY, moveZ);\n')],
 'idx_loop_abd': [('void LeanRiderPoseBySlipMaybe(JetSki* jetSki, AnimData* anim, PoseSlot* slot, s32 frame, s32 '
                   'eventFrame, f32 lean) {\n',
                   'static inline void MoveBonePos(PoseSlot* slot, s32 i, f32 x, f32 y, f32 z) {\n'
                   '    slot->bones[i].pos.x += x;\n'
                   '    slot->bones[i].pos.y += y;\n'
                   '    slot->bones[i].pos.z += z;\n'
                   '}\n'
                   '\n'
                   'void LeanRiderPoseBySlipMaybe(JetSki* jetSki, AnimData* anim, PoseSlot* slot, s32 frame, s32 '
                   'eventFrame, f32 lean) {\n'),
                  ('        slot->bones[track].pos.x += moveX;\n'
                   '        slot->bones[track].pos.y += moveY;\n'
                   '        slot->bones[track].pos.z += moveZ;\n',
                   '        MoveBonePos(slot, track, moveX, moveY, moveZ);\n'),
                  ('    slot->bones[BONE_ABDOMEN].pos.x += moveX;\n'
                   '    slot->bones[BONE_ABDOMEN].pos.y += moveY;\n'
                   '    slot->bones[BONE_ABDOMEN].pos.z += moveZ;\n',
                   '    MoveBonePos(slot, BONE_ABDOMEN, moveX, moveY, moveZ);\n')],
 'idx_all': [('void LeanRiderPoseBySlipMaybe(JetSki* jetSki, AnimData* anim, PoseSlot* slot, s32 frame, s32 '
              'eventFrame, f32 lean) {\n',
              'static inline void MoveBonePos(PoseSlot* slot, s32 i, f32 x, f32 y, f32 z) {\n'
              '    slot->bones[i].pos.x += x;\n'
              '    slot->bones[i].pos.y += y;\n'
              '    slot->bones[i].pos.z += z;\n'
              '}\n'
              '\n'
              'void LeanRiderPoseBySlipMaybe(JetSki* jetSki, AnimData* anim, PoseSlot* slot, s32 frame, s32 '
              'eventFrame, f32 lean) {\n'),
             ('        slot->bones[track].pos.x += moveX;\n'
              '        slot->bones[track].pos.y += moveY;\n'
              '        slot->bones[track].pos.z += moveZ;\n',
              '        MoveBonePos(slot, track, moveX, moveY, moveZ);\n'),
             ('    slot->bones[BONE_ABDOMEN].pos.x += moveX;\n'
              '    slot->bones[BONE_ABDOMEN].pos.y += moveY;\n'
              '    slot->bones[BONE_ABDOMEN].pos.z += moveZ;\n',
              '    MoveBonePos(slot, BONE_ABDOMEN, moveX, moveY, moveZ);\n'),
             ('    slot->bones[BONE_LEFT_THIGH].pos.x += moveX;\n'
              '    slot->bones[BONE_LEFT_THIGH].pos.y += moveY;\n'
              '    slot->bones[BONE_LEFT_THIGH].pos.z += moveZ;\n'
              '    slot->bones[BONE_RIGHT_THIGH].pos.x += moveX;\n'
              '    slot->bones[BONE_RIGHT_THIGH].pos.y += moveY;\n'
              '    slot->bones[BONE_RIGHT_THIGH].pos.z += moveZ;\n'
              '    if (lean < 0.0f)',
              '    MoveBonePos(slot, BONE_LEFT_THIGH, moveX, moveY, moveZ);\n'
              '    MoveBonePos(slot, BONE_RIGHT_THIGH, moveX, moveY, moveZ);\n'
              '    if (lean < 0.0f)')],
 'idx_loop_thl': [('void LeanRiderPoseBySlipMaybe(JetSki* jetSki, AnimData* anim, PoseSlot* slot, s32 frame, s32 '
                   'eventFrame, f32 lean) {\n',
                   'static inline void MoveBonePos(PoseSlot* slot, s32 i, f32 x, f32 y, f32 z) {\n'
                   '    slot->bones[i].pos.x += x;\n'
                   '    slot->bones[i].pos.y += y;\n'
                   '    slot->bones[i].pos.z += z;\n'
                   '}\n'
                   '\n'
                   'void LeanRiderPoseBySlipMaybe(JetSki* jetSki, AnimData* anim, PoseSlot* slot, s32 frame, s32 '
                   'eventFrame, f32 lean) {\n'),
                  ('        slot->bones[track].pos.x += moveX;\n'
                   '        slot->bones[track].pos.y += moveY;\n'
                   '        slot->bones[track].pos.z += moveZ;\n',
                   '        MoveBonePos(slot, track, moveX, moveY, moveZ);\n'),
                  ('    slot->bones[BONE_LEFT_THIGH].pos.x += moveX;\n'
                   '    slot->bones[BONE_LEFT_THIGH].pos.y += moveY;\n'
                   '    slot->bones[BONE_LEFT_THIGH].pos.z += moveZ;\n'
                   '    slot->bones[BONE_RIGHT_THIGH].pos.x += moveX;\n'
                   '    slot->bones[BONE_RIGHT_THIGH].pos.y += moveY;\n'
                   '    slot->bones[BONE_RIGHT_THIGH].pos.z += moveZ;\n'
                   '    if (lean < 0.0f)',
                   '    MoveBonePos(slot, BONE_LEFT_THIGH, moveX, moveY, moveZ);\n'
                   '    MoveBonePos(slot, BONE_RIGHT_THIGH, moveX, moveY, moveZ);\n'
                   '    if (lean < 0.0f)')],
 'w_inline_loop': [('    weight = 0.75f * (1.0f - t);\n', ''),
                   ('&trackYawOnly, weight);', '&trackYawOnly, 0.75f * (1.0f - t));'),
                   ('    f32 weight;\n', '')],
 'abd_nested_assign': [('    slot->bones[BONE_ABDOMEN].pos.x += moveX;\n',
                        '    slot->bones[BONE_ABDOMEN].pos.x += (moveX = slot->bones[BONE_PELVIS].pos.x - '
                        'slot->bones[BONE_ABDOMEN].pos.x);\n'),
                       ('    moveX = slot->bones[BONE_PELVIS].pos.x - slot->bones[BONE_ABDOMEN].pos.x;\n', '')],
 'w_local_all': [('    numTracks = jetSki->anim', '    weight = 0.75f * (1.0f - t);\n    numTracks = jetSki->anim'),
                 ('&trackYawOnly, 0.75f * (1.0f - t));', '&trackYawOnly, weight);'),
                 ('    f32 hintX;\n', '    f32 weight;\n    f32 hintX;\n')],
 'leg2_helperH': [('void LeanRiderPoseBySlipMaybe(JetSki* jetSki, AnimData* anim, PoseSlot* slot, s32 frame, s32 '
                   'eventFrame, f32 lean) {\n'
                   '    f32 dx',
                   'static inline void SolveLegH(BoneFrame* root, BoneFrame* mid, BoneFrame* end, f32 lenSqA, f32 '
                   'lenSqB, f32 hintX, f32 hintY, f32 hintZ) {\n'
                   '    SolveTwoBoneIkMaybe(&mid->pos.x, &mid->pos.y, &mid->pos.z, root->pos.x, root->pos.y, '
                   'root->pos.z, end->pos.x,\n'
                   '                        end->pos.y, end->pos.z, lenSqA, lenSqB, hintX, hintY, hintZ);\n'
                   '    VEC3_SUB(root->dir, mid->pos, root->pos);\n'
                   '    OrthonormalizeBoneFrame(root);\n'
                   '    VEC3_SUB(mid->dir, end->pos, mid->pos);\n'
                   '    OrthonormalizeBoneFrame(mid);\n'
                   '}\n'
                   '\n'
                   'void LeanRiderPoseBySlipMaybe(JetSki* jetSki, AnimData* anim, PoseSlot* slot, s32 frame, s32 '
                   'eventFrame, f32 lean) {\n'
                   '    f32 dx'),
                  ('    SolveTwoBoneIkMaybe(&mid->pos.x, &mid->pos.y, &mid->pos.z, root->pos.x, root->pos.y, '
                   'root->pos.z, end->pos.x,\n'
                   '                        end->pos.y, end->pos.z, thighLenSq, shinLenSq, hintX, hintY, hintZ);\n'
                   '    VEC3_SUB(root->dir, mid->pos, root->pos);\n'
                   '    OrthonormalizeBoneFrame(root);\n'
                   '    VEC3_SUB(mid->dir, end->pos, mid->pos);\n'
                   '    OrthonormalizeBoneFrame(mid);\n',
                   '    SolveLegH(root, mid, end, thighLenSq, shinLenSq, hintX, hintY, hintZ);\n')],
 'legs_helperH_both': [('void LeanRiderPoseBySlipMaybe(JetSki* jetSki, AnimData* anim, PoseSlot* slot, s32 frame, s32 '
                        'eventFrame, f32 lean) {\n'
                        '    f32 dx',
                        'static inline void SolveLegH(BoneFrame* root, BoneFrame* mid, BoneFrame* end, f32 lenSqA, f32 '
                        'lenSqB, f32 hintX, f32 hintY, f32 hintZ) {\n'
                        '    SolveTwoBoneIkMaybe(&mid->pos.x, &mid->pos.y, &mid->pos.z, root->pos.x, root->pos.y, '
                        'root->pos.z, end->pos.x,\n'
                        '                        end->pos.y, end->pos.z, lenSqA, lenSqB, hintX, hintY, hintZ);\n'
                        '    VEC3_SUB(root->dir, mid->pos, root->pos);\n'
                        '    OrthonormalizeBoneFrame(root);\n'
                        '    VEC3_SUB(mid->dir, end->pos, mid->pos);\n'
                        '    OrthonormalizeBoneFrame(mid);\n'
                        '}\n'
                        '\n'
                        'void LeanRiderPoseBySlipMaybe(JetSki* jetSki, AnimData* anim, PoseSlot* slot, s32 frame, s32 '
                        'eventFrame, f32 lean) {\n'
                        '    f32 dx'),
                       ('    SolveTwoBoneIkMaybe(&mid->pos.x, &mid->pos.y, &mid->pos.z, root->pos.x, root->pos.y, '
                        'root->pos.z, end->pos.x,\n'
                        '                        end->pos.y, end->pos.z, thighLenSq, shinLenSq, hintX, hintY, hintZ);\n'
                        '    VEC3_SUB(root->dir, mid->pos, root->pos);\n'
                        '    OrthonormalizeBoneFrame(root);\n'
                        '    VEC3_SUB(mid->dir, end->pos, mid->pos);\n'
                        '    OrthonormalizeBoneFrame(mid);\n',
                        '    SolveLegH(root, mid, end, thighLenSq, shinLenSq, hintX, hintY, hintZ);\n'),
                       ('    SolveTwoBoneIkMaybe(&mid->pos.x, &mid->pos.y, &mid->pos.z, root->pos.x, root->pos.y, '
                        'root->pos.z, end->pos.x,\n'
                        '                        end->pos.y, end->pos.z, thighLenSq, shinLenSq, hintX, hintY, hintZ);\n'
                        '    VEC3_SUB(root->dir, mid->pos, root->pos);\n'
                        '    OrthonormalizeBoneFrame(root);\n'
                        '    VEC3_SUB(mid->dir, end->pos, mid->pos);\n'
                        '    OrthonormalizeBoneFrame(mid);\n',
                        '    SolveLegH(root, mid, end, thighLenSq, shinLenSq, hintX, hintY, hintZ);\n')],
 'arm2_outs_slot': [('    SolveTwoBoneIkMaybe(&elbow->pos.x, &elbow->pos.y, &elbow->pos.z, shoulder->pos.x, '
                     'shoulder->pos.y, shoulder->pos.z, hand->pos.x,\n'
                     '                        hand->pos.y, hand->pos.z, upperArmLenSq, forearmLenSq, hintX, hintY, '
                     'hintZ);\n'
                     '    VEC3_SUB(shoulder->dir, elbow->pos, shoulder->pos);\n'
                     '    OrthonormalizeBoneFrame(shoulder);\n'
                     '    VEC3_SUB(elbow->dir, hand->pos, elbow->pos);\n'
                     '    OrthonormalizeBoneFrame(elbow);\n',
                     '    SolveTwoBoneIkMaybe(&slot->bones[BONE_RIGHT_FOREARM].pos.x, '
                     '&slot->bones[BONE_RIGHT_FOREARM].pos.y, &slot->bones[BONE_RIGHT_FOREARM].pos.z, shoulder->pos.x, '
                     'shoulder->pos.y, shoulder->pos.z, hand->pos.x,\n'
                     '                        hand->pos.y, hand->pos.z, upperArmLenSq, forearmLenSq, hintX, hintY, '
                     'hintZ);\n'
                     '    VEC3_SUB(shoulder->dir, elbow->pos, shoulder->pos);\n'
                     '    OrthonormalizeBoneFrame(shoulder);\n'
                     '    VEC3_SUB(elbow->dir, hand->pos, elbow->pos);\n'
                     '    OrthonormalizeBoneFrame(elbow);\n')],
 'arm2_dir_slot': [('    SolveTwoBoneIkMaybe(&elbow->pos.x, &elbow->pos.y, &elbow->pos.z, shoulder->pos.x, '
                    'shoulder->pos.y, shoulder->pos.z, hand->pos.x,\n'
                    '                        hand->pos.y, hand->pos.z, upperArmLenSq, forearmLenSq, hintX, hintY, '
                    'hintZ);\n'
                    '    VEC3_SUB(shoulder->dir, elbow->pos, shoulder->pos);\n'
                    '    OrthonormalizeBoneFrame(shoulder);\n'
                    '    VEC3_SUB(elbow->dir, hand->pos, elbow->pos);\n'
                    '    OrthonormalizeBoneFrame(elbow);\n',
                    '    SolveTwoBoneIkMaybe(&elbow->pos.x, &elbow->pos.y, &elbow->pos.z, shoulder->pos.x, '
                    'shoulder->pos.y, shoulder->pos.z, hand->pos.x,\n'
                    '                        hand->pos.y, hand->pos.z, upperArmLenSq, forearmLenSq, hintX, hintY, '
                    'hintZ);\n'
                    '    VEC3_SUB(shoulder->dir, elbow->pos, shoulder->pos);\n'
                    '    OrthonormalizeBoneFrame(shoulder);\n'
                    '    VEC3_SUB(slot->bones[BONE_RIGHT_FOREARM].dir, hand->pos, elbow->pos);\n'
                    '    OrthonormalizeBoneFrame(elbow);\n')]}

TRIED = {'w_early_used': "2026-12-04: 93/15 against the source's 68/2; seeded from an earlier agent's scratch file",
 'w_early': "2026-12-04: 94/16 against the source's 68/2; seeded from an earlier agent's scratch file",
 'w_used_both': "2026-12-04: 119/22 against the source's 68/2; seeded from an earlier agent's scratch file",
 'w_before_num': "2026-12-04: 62/7 against the source's 68/2; seeded from an earlier agent's scratch file",
 'w_before_moves': "2026-12-04: 96/12 against the source's 68/2; seeded from an earlier agent's scratch file",
 'moveZ_last': "2026-12-04: 68/2 against the source's 68/2; seeded from an earlier agent's scratch file",
 'moveZ_lenSqA_last': "2026-12-04: 71/2 against the source's 68/2; seeded from an earlier agent's scratch file",
 'lenSqA_moveZ_last': "2026-12-04: 71/2 against the source's 68/2; seeded from an earlier agent's scratch file",
 'swapAB': "2026-12-04: 71/2 against the source's 68/2; seeded from an earlier agent's scratch file",
 'A last': "2026-12-04: 71/2 against the source's 68/2; seeded from an earlier agent's scratch file",
 'AB last': "2026-12-04: 68/2 against the source's 68/2; seeded from an earlier agent's scratch file",
 'BA last': "2026-12-04: 71/2 against the source's 68/2; seeded from an earlier agent's scratch file",
 'legs A first': "2026-12-04: 74/6 against the source's 68/2; seeded from an earlier agent's scratch file",
 'u8top': "2026-12-04: 89/16 against the source's 68/2; seeded from an earlier agent's scratch file",
 'u8top4': "2026-12-04: 89/16 against the source's 68/2; seeded from an earlier agent's scratch file",
 'rev_ternary': "2026-12-04: 103/2 against the source's 68/2; seeded from an earlier agent's scratch file",
 'rev_i': "2026-12-04: 88/2 against the source's 68/2; seeded from an earlier agent's scratch file",
 'rev_track': "2026-12-04: 122/15 against the source's 68/2; seeded from an earlier agent's scratch file",
 'before dx': "2026-12-04: 89/10 against the source's 68/2; seeded from an earlier agent's scratch file; fakematch (a "
              'copy of the parameter)',
 'before newDist': "2026-12-04: 75/2 against the source's 68/2; seeded from an earlier agent's scratch file; fakematch "
                   '(a copy of the parameter)',
 'before scale': "2026-12-04: 75/2 against the source's 68/2; seeded from an earlier agent's scratch file; fakematch "
                 '(a copy of the parameter)',
 'before moveY': "2026-12-04: 75/2 against the source's 68/2; seeded from an earlier agent's scratch file; fakematch "
                 '(a copy of the parameter)',
 'before moveX': "2026-12-04: 71/2 against the source's 68/2; seeded from an earlier agent's scratch file; fakematch "
                 '(a copy of the parameter)',
 'before moveZ': "2026-12-04: 47/0 against the source's 68/2; seeded from an earlier agent's scratch file; fakematch "
                 '(a copy of the parameter)',
 'before t': "2026-12-04: 71/2 against the source's 68/2; seeded from an earlier agent's scratch file; fakematch (a "
             'copy of the parameter)',
 'before lenSqA': "2026-12-04: 71/2 against the source's 68/2; seeded from an earlier agent's scratch file; fakematch "
                  '(a copy of the parameter)',
 'before lenSqB': "2026-12-04: 69/2 against the source's 68/2; seeded from an earlier agent's scratch file; fakematch "
                  '(a copy of the parameter)',
 'before weight': "2026-12-04: 68/2 against the source's 68/2; seeded from an earlier agent's scratch file; fakematch "
                  '(a copy of the parameter)',
 'before hintZ': "2026-12-04: 68/2 against the source's 68/2; seeded from an earlier agent's scratch file; fakematch "
                 '(a copy of the parameter)',
 'dp_track': "2026-12-06: 183/15 against the source's 39/2",
 'dp_weight_loop': "2026-12-06: 41/4 against the source's 39/2",
 'dp_numTracks': "2026-12-06: 39/2 against the source's 39/2",
 'armsBA': "2026-12-06: 39/4 against the source's 39/2",
 'arms_lensq_first': "2026-12-06: 39/2 against the source's 39/2",
 'arms_lensqBA_first': "2026-12-06: 39/4 against the source's 39/2",
 'w_decl_before_t': "2026-12-06: 39/2 against the source's 39/2",
 'w_decl_after_t': "2026-12-06: 39/2 against the source's 39/2",
 'print_xyz': "2026-12-06: 65/26 against the source's 39/2",
 'print_z_void': "2026-12-06: 79/2 against the source's 39/2",
 'print_z_f64': "2026-12-06: 79/2 against the source's 39/2",
 'print_z_float': "2026-12-06: 79/2 against the source's 39/2",
 'print_z_none': "2026-12-06: 79/2 against the source's 39/2",
 'interleave': "2026-12-08: 95/12 against the source's 68/2",
 'adds_zyx': "2026-12-08: 83/13 against the source's 68/2",
 'adds_yzx': "2026-12-08: 87/19 against the source's 68/2",
 'adds_yxz': "2026-12-08: 88/19 against the source's 68/2",
 'adds_xzy': "2026-12-08: 75/10 against the source's 68/2",
 'numTracks_first': "2026-12-08: 110/24 against the source's 68/2",
 'numTracks_mid': "2026-12-08: 89/29 against the source's 68/2",
 'abd_set_pelvis_assign': "2026-12-08: 68/2 against the source's 68/2",
 'ptr_loop': "2026-12-08: 203/16 against the source's 68/2",
 'ptr_loop_abd': "2026-12-08: 247/56 against the source's 68/2",
 'ptr_all': "2026-12-08: 259/80 against the source's 68/2",
 'ptr_loop_thl': "2026-12-08: 215/40 against the source's 68/2",
 'idx_loop': "2026-12-08: 68/2 against the source's 68/2",
 'idx_loop_abd': "2026-12-08: 70/4 against the source's 68/2",
 'idx_all': "2026-12-08: 70/4 against the source's 68/2",
 'idx_loop_thl': "2026-12-08: 68/2 against the source's 68/2",
 'w_inline_loop': "2026-12-08: 11/0 against the source's 11/0",
 'abd_nested_assign': "2026-12-08: 19/0 against the source's 11/0",
 'w_local_all': "2026-12-08: 22/7 against the source's 11/0",
 'leg2_helperH': "2026-12-08: 11/0 against the source's 11/0",
 'legs_helperH_both': "2026-12-08: 11/0 against the source's 11/0",
 'arm2_outs_slot': "2026-12-08: 35/5 against the source's 11/0",
 'arm2_dir_slot': "2026-12-08: 17/6 against the source's 11/0"}
