# Spellings tried on wrRiderStuntPose:BuildHandstandPose, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'dist0': [('    if (anim >= 26) {\n', '    dist = 0.0f;\n    if (anim >= 26) {\n')],
 'jetSki last': [('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                  '    JetSki* jetSki = &JetSkis[playerId];\n',
                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'),
                 ('    s32 start;\n'
                  '    f32 range;\n'
                  '\n'
                  '    if (anim >= 26) {\n'
                  '        return -1;\n'
                  '    }\n'
                  '    animData = RiderAnimSets[skeleton][anim];',
                  '    s32 start;\n'
                  '    f32 range;\n'
                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                  '\n'
                  '    if (anim >= 26) {\n'
                  '        return -1;\n'
                  '    }\n'
                  '    animData = RiderAnimSets[skeleton][anim];')],
 'label before ey': [('    ey = y - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                      'split:;\n    ey = y - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'elbow direct': [('    elbow = &slot->bones[BONE_LEFT_FOREARM];\n', ''),
                  ('    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                   '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                   '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n',
                   '    hint0x = slot->bones[BONE_LEFT_FOREARM].pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                   '    hint0y = slot->bones[BONE_LEFT_FOREARM].pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                   '    hint0z = slot->bones[BONE_LEFT_FOREARM].pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n')],
 'hand direct': [('    hand = &slot->bones[BONE_LEFT_HAND];\n', ''),
                 ('    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n',
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + slot->bones[BONE_LEFT_HAND].pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + slot->bones[BONE_LEFT_HAND].pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + slot->bones[BONE_LEFT_HAND].pos.z);\n')],
 'shoulder direct': [('    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n', ''),
                     ('    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                      '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                      '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n',
                      '    hint0x = elbow->pos.x - 0.5 * (slot->bones[BONE_LEFT_UPPER_ARM].pos.x + hand->pos.x);\n'
                      '    hint0y = elbow->pos.y - 0.5 * (slot->bones[BONE_LEFT_UPPER_ARM].pos.y + hand->pos.y);\n'
                      '    hint0z = elbow->pos.z - 0.5 * (slot->bones[BONE_LEFT_UPPER_ARM].pos.z + hand->pos.z);\n')],
 'elbow+hand direct': [('    elbow = &slot->bones[BONE_LEFT_FOREARM];\n', ''),
                       ('    hand = &slot->bones[BONE_LEFT_HAND];\n', ''),
                       ('    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                        '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                        '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n',
                        '    hint0x = slot->bones[BONE_LEFT_FOREARM].pos.x - 0.5 * (shoulder->pos.x + '
                        'slot->bones[BONE_LEFT_HAND].pos.x);\n'
                        '    hint0y = slot->bones[BONE_LEFT_FOREARM].pos.y - 0.5 * (shoulder->pos.y + '
                        'slot->bones[BONE_LEFT_HAND].pos.y);\n'
                        '    hint0z = slot->bones[BONE_LEFT_FOREARM].pos.z - 0.5 * (shoulder->pos.z + '
                        'slot->bones[BONE_LEFT_HAND].pos.z);\n')],
 'elbow+shoulder direct': [('    elbow = &slot->bones[BONE_LEFT_FOREARM];\n', ''),
                           ('    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n', ''),
                           ('    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                            '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                            '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n',
                            '    hint0x = slot->bones[BONE_LEFT_FOREARM].pos.x - 0.5 * '
                            '(slot->bones[BONE_LEFT_UPPER_ARM].pos.x + hand->pos.x);\n'
                            '    hint0y = slot->bones[BONE_LEFT_FOREARM].pos.y - 0.5 * '
                            '(slot->bones[BONE_LEFT_UPPER_ARM].pos.y + hand->pos.y);\n'
                            '    hint0z = slot->bones[BONE_LEFT_FOREARM].pos.z - 0.5 * '
                            '(slot->bones[BONE_LEFT_UPPER_ARM].pos.z + hand->pos.z);\n')],
 'diag const idx': [('    lean = jetSki->sideSlipMaybe * lbl_802BCBC8[jetSki->character];\n',
                     '    lean = jetSki->sideSlipMaybe * lbl_802BCBC8[0];\n')],
 'jetSki after animData, assigned first': [('    JetSki* jetSki = &JetSkis[playerId];\n', ''),
                                           ('    AnimData* animData;\n',
                                            '    AnimData* animData;\n    JetSki* jetSki;\n'),
                                           ('    if (anim >= 26) {\n'
                                            '        return -1;\n'
                                            '    }\n'
                                            '    animData = RiderAnimSets',
                                            '    jetSki = &JetSkis[playerId];\n'
                                            '    if (anim >= 26) {\n'
                                            '        return -1;\n'
                                            '    }\n'
                                            '    animData = RiderAnimSets')],
 'both as statements': [('    JetSki* jetSki = &JetSkis[playerId];\n', ''),
                        ('    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                         '    s32 skeleton;\n'),
                        ('    AnimData* animData;\n', '    AnimData* animData;\n    JetSki* jetSki;\n'),
                        ('    if (anim >= 26) {\n        return -1;\n    }\n    animData = RiderAnimSets',
                         '    jetSki = &JetSkis[playerId];\n'
                         '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                         '    if (anim >= 26) {\n'
                         '        return -1;\n'
                         '    }\n'
                         '    animData = RiderAnimSets')],
 'k dot first': [('    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n',
                  '    k = (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z) * '
                  '(jetSki->riderVertSwayRatio - 1.0f);\n')],
 'k zyx': [('    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
            'jetSki->upDir.z);\n',
            '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dz * jetSki->upDir.z + dy * jetSki->upDir.y + dx * '
            'jetSki->upDir.x);\n')],
 'k x(y+z)': [('    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
               'jetSki->upDir.z);\n',
               '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + (dy * jetSki->upDir.y + dz * '
               'jetSki->upDir.z));\n')],
 'k u*d': [('    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
            'jetSki->upDir.z);\n',
            '    k = (jetSki->riderVertSwayRatio - 1.0f) * (jetSki->upDir.x * dx + jetSki->upDir.y * dy + '
            'jetSki->upDir.z * dz);\n')],
 'lean swap': [('    lean = jetSki->sideSlipMaybe * lbl_802BCBC8[jetSki->character];\n',
                '    lean = lbl_802BCBC8[jetSki->character] * jetSki->sideSlipMaybe;\n')],
 'diag x temp': [('    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n',
                  '    x = shoulder->pos.x;\n    hint0x = elbow->pos.x - 0.5 * (x + hand->pos.x);\n')],
 'diag dx split': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n',
                    '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x;\n    dx -= jetSki->position.x;\n')],
 'diag x in dx': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n',
                   '    x = slot->bones[BONE_LEFT_UPPER_ARM].pos.x;\n    dx = x - jetSki->position.x;\n'),
                  ('    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n',
                   '    hint0x = elbow->pos.x - 0.5 * (x + hand->pos.x);\n')],
 'skel via jetSki': [('    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                      '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n')],
 'stmts, skel via jetSki, decl after animData': [('    JetSki* jetSki = &JetSkis[playerId];\n', ''),
                                                 ('    s32 skeleton = '
                                                  'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                  '    s32 skeleton;\n'),
                                                 ('    AnimData* animData;\n',
                                                  '    AnimData* animData;\n    JetSki* jetSki;\n'),
                                                 ('    if (anim >= 26) {\n'
                                                  '        return -1;\n'
                                                  '    }\n'
                                                  '    animData = RiderAnimSets',
                                                  '    jetSki = &JetSkis[playerId];\n'
                                                  '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                                                  '    if (anim >= 26) {\n'
                                                  '        return -1;\n'
                                                  '    }\n'
                                                  '    animData = RiderAnimSets')],
 'stmts, skel via jetSki, decl after track': [('    JetSki* jetSki = &JetSkis[playerId];\n', ''),
                                              ('    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                               '    s32 skeleton;\n'),
                                              ('    AnimTrack* track;\n',
                                               '    AnimTrack* track;\n    JetSki* jetSki;\n'),
                                              ('    if (anim >= 26) {\n'
                                               '        return -1;\n'
                                               '    }\n'
                                               '    animData = RiderAnimSets',
                                               '    jetSki = &JetSkis[playerId];\n'
                                               '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                                               '    if (anim >= 26) {\n'
                                               '        return -1;\n'
                                               '    }\n'
                                               '    animData = RiderAnimSets')],
 'stmts, skel via JetSkis, decl after track': [('    JetSki* jetSki = &JetSkis[playerId];\n', ''),
                                               ('    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                '    s32 skeleton;\n'),
                                               ('    AnimTrack* track;\n',
                                                '    AnimTrack* track;\n    JetSki* jetSki;\n'),
                                               ('    if (anim >= 26) {\n'
                                                '        return -1;\n'
                                                '    }\n'
                                                '    animData = RiderAnimSets',
                                                '    jetSki = &JetSkis[playerId];\n'
                                                '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                                '    if (anim >= 26) {\n'
                                                '        return -1;\n'
                                                '    }\n'
                                                '    animData = RiderAnimSets')],
 'skel init via jetSki? no; jetSki stmt, decl after track': [('    JetSki* jetSki = &JetSkis[playerId];\n', ''),
                                                             ('    AnimTrack* track;\n',
                                                              '    AnimTrack* track;\n    JetSki* jetSki;\n'),
                                                             ('    if (anim >= 26) {\n'
                                                              '        return -1;\n'
                                                              '    }\n'
                                                              '    animData = RiderAnimSets',
                                                              '    jetSki = &JetSkis[playerId];\n'
                                                              '    if (anim >= 26) {\n'
                                                              '        return -1;\n'
                                                              '    }\n'
                                                              '    animData = RiderAnimSets')],
 'stmts, skel via jetSki, decl after handstand': [('    JetSki* jetSki = &JetSkis[playerId];\n', ''),
                                                  ('    s32 skeleton = '
                                                   'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                   '    s32 skeleton;\n'),
                                                  ('    PoseSlot* handstand = &lbl_80690888;\n',
                                                   '    PoseSlot* handstand = &lbl_80690888;\n    JetSki* jetSki;\n'),
                                                  ('    if (anim >= 26) {\n'
                                                   '        return -1;\n'
                                                   '    }\n'
                                                   '    animData = RiderAnimSets',
                                                   '    jetSki = &JetSkis[playerId];\n'
                                                   '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                                                   '    if (anim >= 26) {\n'
                                                   '        return -1;\n'
                                                   '    }\n'
                                                   '    animData = RiderAnimSets')],
 'stmts, skel via JetSkis, decl after handstand': [('    JetSki* jetSki = &JetSkis[playerId];\n', ''),
                                                   ('    s32 skeleton = '
                                                    'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                    '    s32 skeleton;\n'),
                                                   ('    PoseSlot* handstand = &lbl_80690888;\n',
                                                    '    PoseSlot* handstand = &lbl_80690888;\n    JetSki* jetSki;\n'),
                                                   ('    if (anim >= 26) {\n'
                                                    '        return -1;\n'
                                                    '    }\n'
                                                    '    animData = RiderAnimSets',
                                                    '    jetSki = &JetSkis[playerId];\n'
                                                    '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                                    '    if (anim >= 26) {\n'
                                                    '        return -1;\n'
                                                    '    }\n'
                                                    '    animData = RiderAnimSets')],
 'skel init via jetSki? no; jetSki stmt, decl after handstand': [('    JetSki* jetSki = &JetSkis[playerId];\n', ''),
                                                                 ('    PoseSlot* handstand = &lbl_80690888;\n',
                                                                  '    PoseSlot* handstand = &lbl_80690888;\n'
                                                                  '    JetSki* jetSki;\n'),
                                                                 ('    if (anim >= 26) {\n'
                                                                  '        return -1;\n'
                                                                  '    }\n'
                                                                  '    animData = RiderAnimSets',
                                                                  '    jetSki = &JetSkis[playerId];\n'
                                                                  '    if (anim >= 26) {\n'
                                                                  '        return -1;\n'
                                                                  '    }\n'
                                                                  '    animData = RiderAnimSets')],
 'stmts, skel via jetSki, decl after nextFrame': [('    JetSki* jetSki = &JetSkis[playerId];\n', ''),
                                                  ('    s32 skeleton = '
                                                   'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                   '    s32 skeleton;\n'),
                                                  ('    s32 nextFrame;\n', '    s32 nextFrame;\n    JetSki* jetSki;\n'),
                                                  ('    if (anim >= 26) {\n'
                                                   '        return -1;\n'
                                                   '    }\n'
                                                   '    animData = RiderAnimSets',
                                                   '    jetSki = &JetSkis[playerId];\n'
                                                   '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                                                   '    if (anim >= 26) {\n'
                                                   '        return -1;\n'
                                                   '    }\n'
                                                   '    animData = RiderAnimSets')],
 'stmts, skel via JetSkis, decl after nextFrame': [('    JetSki* jetSki = &JetSkis[playerId];\n', ''),
                                                   ('    s32 skeleton = '
                                                    'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                    '    s32 skeleton;\n'),
                                                   ('    s32 nextFrame;\n',
                                                    '    s32 nextFrame;\n    JetSki* jetSki;\n'),
                                                   ('    if (anim >= 26) {\n'
                                                    '        return -1;\n'
                                                    '    }\n'
                                                    '    animData = RiderAnimSets',
                                                    '    jetSki = &JetSkis[playerId];\n'
                                                    '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                                    '    if (anim >= 26) {\n'
                                                    '        return -1;\n'
                                                    '    }\n'
                                                    '    animData = RiderAnimSets')],
 'skel init via jetSki? no; jetSki stmt, decl after nextFrame': [('    JetSki* jetSki = &JetSkis[playerId];\n', ''),
                                                                 ('    s32 nextFrame;\n',
                                                                  '    s32 nextFrame;\n    JetSki* jetSki;\n'),
                                                                 ('    if (anim >= 26) {\n'
                                                                  '        return -1;\n'
                                                                  '    }\n'
                                                                  '    animData = RiderAnimSets',
                                                                  '    jetSki = &JetSkis[playerId];\n'
                                                                  '    if (anim >= 26) {\n'
                                                                  '        return -1;\n'
                                                                  '    }\n'
                                                                  '    animData = RiderAnimSets')],
 'stmts, skel via jetSki, decl after i': [('    JetSki* jetSki = &JetSkis[playerId];\n', ''),
                                          ('    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                           '    s32 skeleton;\n'),
                                          ('    s32 i;\n', '    s32 i;\n    JetSki* jetSki;\n'),
                                          ('    if (anim >= 26) {\n'
                                           '        return -1;\n'
                                           '    }\n'
                                           '    animData = RiderAnimSets',
                                           '    jetSki = &JetSkis[playerId];\n'
                                           '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                                           '    if (anim >= 26) {\n'
                                           '        return -1;\n'
                                           '    }\n'
                                           '    animData = RiderAnimSets')],
 'stmts, skel via JetSkis, decl after i': [('    JetSki* jetSki = &JetSkis[playerId];\n', ''),
                                           ('    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                            '    s32 skeleton;\n'),
                                           ('    s32 i;\n', '    s32 i;\n    JetSki* jetSki;\n'),
                                           ('    if (anim >= 26) {\n'
                                            '        return -1;\n'
                                            '    }\n'
                                            '    animData = RiderAnimSets',
                                            '    jetSki = &JetSkis[playerId];\n'
                                            '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                            '    if (anim >= 26) {\n'
                                            '        return -1;\n'
                                            '    }\n'
                                            '    animData = RiderAnimSets')],
 'skel init via jetSki? no; jetSki stmt, decl after i': [('    JetSki* jetSki = &JetSkis[playerId];\n', ''),
                                                         ('    s32 i;\n', '    s32 i;\n    JetSki* jetSki;\n'),
                                                         ('    if (anim >= 26) {\n'
                                                          '        return -1;\n'
                                                          '    }\n'
                                                          '    animData = RiderAnimSets',
                                                          '    jetSki = &JetSkis[playerId];\n'
                                                          '    if (anim >= 26) {\n'
                                                          '        return -1;\n'
                                                          '    }\n'
                                                          '    animData = RiderAnimSets')],
 'J+S(jetSki) after animData': [('    JetSki* jetSki = &JetSkis[playerId];\n'
                                 '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                 ''),
                                ('    AnimData* animData;\n',
                                 '    AnimData* animData;\n'
                                 '    JetSki* jetSki = &JetSkis[playerId];\n'
                                 '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n')],
 'J+S(JetSkis) after animData': [('    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  ''),
                                 ('    AnimData* animData;\n',
                                  '    AnimData* animData;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n')],
 'J after animData, S(jetSki) first': [('    JetSki* jetSki = &JetSkis[playerId];\n'
                                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'),
                                       ('    AnimData* animData;\n',
                                        '    AnimData* animData;\n    JetSki* jetSki = &JetSkis[playerId];\n')],
 'J+S(jetSki) after track': [('    JetSki* jetSki = &JetSkis[playerId];\n'
                              '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                              ''),
                             ('    AnimTrack* track;\n',
                              '    AnimTrack* track;\n'
                              '    JetSki* jetSki = &JetSkis[playerId];\n'
                              '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n')],
 'J+S(JetSkis) after track': [('    JetSki* jetSki = &JetSkis[playerId];\n'
                               '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                               ''),
                              ('    AnimTrack* track;\n',
                               '    AnimTrack* track;\n'
                               '    JetSki* jetSki = &JetSkis[playerId];\n'
                               '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n')],
 'J after track, S(jetSki) first': [('    JetSki* jetSki = &JetSkis[playerId];\n'
                                     '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                     '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'),
                                    ('    AnimTrack* track;\n',
                                     '    AnimTrack* track;\n    JetSki* jetSki = &JetSkis[playerId];\n')],
 'J+S(jetSki) after nextFrame': [('    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  ''),
                                 ('    s32 nextFrame;\n',
                                  '    s32 nextFrame;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n')],
 'J+S(JetSkis) after nextFrame': [('    JetSki* jetSki = &JetSkis[playerId];\n'
                                   '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                   ''),
                                  ('    s32 nextFrame;\n',
                                   '    s32 nextFrame;\n'
                                   '    JetSki* jetSki = &JetSkis[playerId];\n'
                                   '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n')],
 'J after nextFrame, S(jetSki) first': [('    JetSki* jetSki = &JetSkis[playerId];\n'
                                         '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                         '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'),
                                        ('    s32 nextFrame;\n',
                                         '    s32 nextFrame;\n    JetSki* jetSki = &JetSkis[playerId];\n')],
 'J+S(jetSki) after i': [('    JetSki* jetSki = &JetSkis[playerId];\n'
                          '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                          ''),
                         ('    s32 i;\n',
                          '    s32 i;\n'
                          '    JetSki* jetSki = &JetSkis[playerId];\n'
                          '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n')],
 'J+S(JetSkis) after i': [('    JetSki* jetSki = &JetSkis[playerId];\n'
                           '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                           ''),
                          ('    s32 i;\n',
                           '    s32 i;\n'
                           '    JetSki* jetSki = &JetSkis[playerId];\n'
                           '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n')],
 'J after i, S(jetSki) first': [('    JetSki* jetSki = &JetSkis[playerId];\n'
                                 '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                 '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'),
                                ('    s32 i;\n', '    s32 i;\n    JetSki* jetSki = &JetSkis[playerId];\n')],
 'J+S(jetSki) after id': [('    JetSki* jetSki = &JetSkis[playerId];\n'
                           '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                           ''),
                          ('    s32 id;\n',
                           '    s32 id;\n'
                           '    JetSki* jetSki = &JetSkis[playerId];\n'
                           '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n')],
 'J+S(JetSkis) after id': [('    JetSki* jetSki = &JetSkis[playerId];\n'
                            '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                            ''),
                           ('    s32 id;\n',
                            '    s32 id;\n'
                            '    JetSki* jetSki = &JetSkis[playerId];\n'
                            '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n')],
 'J after id, S(jetSki) first': [('    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'),
                                 ('    s32 id;\n', '    s32 id;\n    JetSki* jetSki = &JetSkis[playerId];\n')],
 'J+S(jetSki) after range': [('    JetSki* jetSki = &JetSkis[playerId];\n'
                              '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                              ''),
                             ('    f32 range;\n',
                              '    f32 range;\n'
                              '    JetSki* jetSki = &JetSkis[playerId];\n'
                              '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n')],
 'J+S(JetSkis) after range': [('    JetSki* jetSki = &JetSkis[playerId];\n'
                               '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                               ''),
                              ('    f32 range;\n',
                               '    f32 range;\n'
                               '    JetSki* jetSki = &JetSkis[playerId];\n'
                               '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n')],
 'no_track_both': [('        track = animData->tracks[id];\n'
                    '        if (track != NULL) {\n'
                    '            JetSkiLocalToWorldForAnimation(jetSki, &track->frames[frame], &slot->bones[id]);\n'
                    '        }',
                    '        if (animData->tracks[id] != NULL) {\n'
                    '            JetSkiLocalToWorldForAnimation(jetSki, &animData->tracks[id]->frames[frame], '
                    '&slot->bones[id]);\n'
                    '        }'),
                   ('        track = animData->tracks[id];\n'
                    '        if (track != NULL) {\n'
                    '            AnimFrameLocalToWorldYawOnly(jetSki, &track->frames[frame], &slot->bones[id]);\n'
                    '        }',
                    '        if (animData->tracks[id] != NULL) {\n'
                    '            AnimFrameLocalToWorldYawOnly(jetSki, &animData->tracks[id]->frames[frame], '
                    '&slot->bones[id]);\n'
                    '        }')],
 'no_track_first': [('        track = animData->tracks[id];\n'
                     '        if (track != NULL) {\n'
                     '            JetSkiLocalToWorldForAnimation(jetSki, &track->frames[frame], &slot->bones[id]);\n'
                     '        }',
                     '        if (animData->tracks[id] != NULL) {\n'
                     '            JetSkiLocalToWorldForAnimation(jetSki, &animData->tracks[id]->frames[frame], '
                     '&slot->bones[id]);\n'
                     '        }')],
 'no_track_second': [('        track = animData->tracks[id];\n'
                      '        if (track != NULL) {\n'
                      '            AnimFrameLocalToWorldYawOnly(jetSki, &track->frames[frame], &slot->bones[id]);\n'
                      '        }',
                      '        if (animData->tracks[id] != NULL) {\n'
                      '            AnimFrameLocalToWorldYawOnly(jetSki, &animData->tracks[id]->frames[frame], '
                      '&slot->bones[id]);\n'
                      '        }')],
 'lean+offs after k': [('    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                        '    offX = lean * jetSki->leftDir.x;\n'
                        '    offY = lean * jetSki->leftDir.y;\n'
                        '    offZ = lean * jetSki->leftDir.z;\n',
                        ''),
                       ('    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + '
                        'dz * jetSki->upDir.z);\n'
                        '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n',
                        '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + '
                        'dz * jetSki->upDir.z);\n'
                        '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                        '    offX = lean * jetSki->leftDir.x;\n'
                        '    offY = lean * jetSki->leftDir.y;\n'
                        '    offZ = lean * jetSki->leftDir.z;\n'
                        '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n')],
 'lean after k': [('    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n', ''),
                  ('    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                   'jetSki->upDir.z);\n'
                   '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n',
                   '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                   'jetSki->upDir.z);\n'
                   '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                   '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n')],
 'lean before dx': [('    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n', ''),
                    ('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n',
                     '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                     '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n')],
 'lean+offs before dx': [('    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                          '    offX = lean * jetSki->leftDir.x;\n'
                          '    offY = lean * jetSki->leftDir.y;\n'
                          '    offZ = lean * jetSki->leftDir.z;\n',
                          ''),
                         ('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n',
                          '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                          '    offX = lean * jetSki->leftDir.x;\n'
                          '    offY = lean * jetSki->leftDir.y;\n'
                          '    offZ = lean * jetSki->leftDir.z;\n'
                          '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n')],
 'ex after y store': [('    ex = x - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                       '    y = slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                       'jetSki->upDir.y);\n',
                       '    y = slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                       'jetSki->upDir.y);\n'
                       '    ex = x - slot->bones[BONE_LEFT_HAND].pos.x;\n')],
 'ex ey ez after z store': [('    ex = x - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                             '    y = slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                             'jetSki->upDir.y);\n'
                             '    ey = y - slot->bones[BONE_LEFT_HAND].pos.y;\n'
                             '    z = slot->bones[BONE_LEFT_FOREARM].pos.z = offZ + (jetSki->position.z + dz + k * '
                             'jetSki->upDir.z);\n'
                             '    ez = z - slot->bones[BONE_LEFT_HAND].pos.z;\n',
                             '    y = slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                             'jetSki->upDir.y);\n'
                             '    z = slot->bones[BONE_LEFT_FOREARM].pos.z = offZ + (jetSki->position.z + dz + k * '
                             'jetSki->upDir.z);\n'
                             '    ex = x - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                             '    ey = y - slot->bones[BONE_LEFT_HAND].pos.y;\n'
                             '    ez = z - slot->bones[BONE_LEFT_HAND].pos.z;\n')],
 'x y z then ex ey ez, k in two steps': [('    ex = x - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                                          '    y = slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + '
                                          'dy + k * jetSki->upDir.y);\n'
                                          '    ey = y - slot->bones[BONE_LEFT_HAND].pos.y;\n'
                                          '    z = slot->bones[BONE_LEFT_FOREARM].pos.z = offZ + (jetSki->position.z + '
                                          'dz + k * jetSki->upDir.z);\n'
                                          '    ez = z - slot->bones[BONE_LEFT_HAND].pos.z;\n',
                                          '    y = slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + '
                                          'dy + k * jetSki->upDir.y);\n'
                                          '    z = slot->bones[BONE_LEFT_FOREARM].pos.z = offZ + (jetSki->position.z + '
                                          'dz + k * jetSki->upDir.z);\n'
                                          '    ex = x - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                                          '    ey = y - slot->bones[BONE_LEFT_HAND].pos.y;\n'
                                          '    ez = z - slot->bones[BONE_LEFT_HAND].pos.z;\n'),
                                         ('    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * '
                                          'jetSki->upDir.y + dz * jetSki->upDir.z);\n'
                                          '    shoulder',
                                          '    k = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                                          'jetSki->upDir.z;\n'
                                          '    k = (jetSki->riderVertSwayRatio - 1.0f) * k;\n'
                                          '    shoulder')],
 'k in two steps': [('    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz '
                     '* jetSki->upDir.z);\n'
                     '    shoulder',
                     '    k = dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * jetSki->upDir.z;\n'
                     '    k = (jetSki->riderVertSwayRatio - 1.0f) * k;\n'
                     '    shoulder')],
 'hint1 before lean': [('    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                        '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                        '    offX = lean * jetSki->leftDir.x;\n'
                        '    offY = lean * jetSki->leftDir.y;\n'
                        '    offZ = lean * jetSki->leftDir.z;\n'
                        '    hint1x = slot->bones[BONE_RIGHT_FOREARM].pos.x - 0.5 * '
                        '(slot->bones[BONE_RIGHT_UPPER_ARM].pos.x + slot->bones[BONE_RIGHT_HAND].pos.x);\n'
                        '    hint1y = slot->bones[BONE_RIGHT_FOREARM].pos.y - 0.5 * '
                        '(slot->bones[BONE_RIGHT_UPPER_ARM].pos.y + slot->bones[BONE_RIGHT_HAND].pos.y);\n'
                        '    hint1z = slot->bones[BONE_RIGHT_FOREARM].pos.z - 0.5 * '
                        '(slot->bones[BONE_RIGHT_UPPER_ARM].pos.z + slot->bones[BONE_RIGHT_HAND].pos.z);\n',
                        '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                        '    hint1x = slot->bones[BONE_RIGHT_FOREARM].pos.x - 0.5 * '
                        '(slot->bones[BONE_RIGHT_UPPER_ARM].pos.x + slot->bones[BONE_RIGHT_HAND].pos.x);\n'
                        '    hint1y = slot->bones[BONE_RIGHT_FOREARM].pos.y - 0.5 * '
                        '(slot->bones[BONE_RIGHT_UPPER_ARM].pos.y + slot->bones[BONE_RIGHT_HAND].pos.y);\n'
                        '    hint1z = slot->bones[BONE_RIGHT_FOREARM].pos.z - 0.5 * '
                        '(slot->bones[BONE_RIGHT_UPPER_ARM].pos.z + slot->bones[BONE_RIGHT_HAND].pos.z);\n'
                        '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                        '    offX = lean * jetSki->leftDir.x;\n'
                        '    offY = lean * jetSki->leftDir.y;\n'
                        '    offZ = lean * jetSki->leftDir.z;\n')],
 'lean as table times slip': [('lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];',
                               'lean = HandstandSlipLean[jetSki->character] * jetSki->sideSlipMaybe;')],
 'J+S(JetSkis) after BoneFrame* hand;': [('    JetSki* jetSki = &JetSkis[playerId];\n'
                                          '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                          ''),
                                         ('    BoneFrame* hand;\n',
                                          '    BoneFrame* hand;\n'
                                          '    JetSki* jetSki = &JetSkis[playerId];\n'
                                          '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n')],
 'S(JetSkis) stays, J after BoneFrame* hand;, skel via ptr no': [('    JetSki* jetSki = &JetSkis[playerId];\n', ''),
                                                                 ('    BoneFrame* hand;\n',
                                                                  '    BoneFrame* hand;\n'
                                                                  '    JetSki* jetSki = &JetSkis[playerId];\n')],
 'J+S(jetSki) after BoneFrame* hand;': [('    JetSki* jetSki = &JetSkis[playerId];\n'
                                         '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                         ''),
                                        ('    BoneFrame* hand;\n',
                                         '    BoneFrame* hand;\n'
                                         '    JetSki* jetSki = &JetSkis[playerId];\n'
                                         '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n')],
 'J+S(JetSkis) after s32 yawOnlyTracks[9] = { BONE_': [('    JetSki* jetSki = &JetSkis[playerId];\n'
                                                        '    s32 skeleton = '
                                                        'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                        ''),
                                                       ('    s32 yawOnlyTracks[9] = { BONE_LEFT_FOOT, BONE_LEFT_SHIN, '
                                                        'BONE_LEFT_THIGH, BONE_RIGHT_FOOT, BONE_RIGHT_SHIN,\n'
                                                        '                             BONE_RIGHT_THIGH, BONE_PELVIS, '
                                                        'BONE_ABDOMEN, BONE_HEAD };\n',
                                                        '    s32 yawOnlyTracks[9] = { BONE_LEFT_FOOT, BONE_LEFT_SHIN, '
                                                        'BONE_LEFT_THIGH, BONE_RIGHT_FOOT, BONE_RIGHT_SHIN,\n'
                                                        '                             BONE_RIGHT_THIGH, BONE_PELVIS, '
                                                        'BONE_ABDOMEN, BONE_HEAD };\n'
                                                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                                                        '    s32 skeleton = '
                                                        'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n')],
 'S(JetSkis) stays, J after s32 yawOnlyTracks[9] = { BONE_, skel via ptr no': [('    JetSki* jetSki = '
                                                                                '&JetSkis[playerId];\n',
                                                                                ''),
                                                                               ('    s32 yawOnlyTracks[9] = { '
                                                                                'BONE_LEFT_FOOT, BONE_LEFT_SHIN, '
                                                                                'BONE_LEFT_THIGH, BONE_RIGHT_FOOT, '
                                                                                'BONE_RIGHT_SHIN,\n'
                                                                                '                             '
                                                                                'BONE_RIGHT_THIGH, BONE_PELVIS, '
                                                                                'BONE_ABDOMEN, BONE_HEAD };\n',
                                                                                '    s32 yawOnlyTracks[9] = { '
                                                                                'BONE_LEFT_FOOT, BONE_LEFT_SHIN, '
                                                                                'BONE_LEFT_THIGH, BONE_RIGHT_FOOT, '
                                                                                'BONE_RIGHT_SHIN,\n'
                                                                                '                             '
                                                                                'BONE_RIGHT_THIGH, BONE_PELVIS, '
                                                                                'BONE_ABDOMEN, BONE_HEAD };\n'
                                                                                '    JetSki* jetSki = '
                                                                                '&JetSkis[playerId];\n')],
 'J+S(jetSki) after s32 yawOnlyTracks[9] = { BONE_': [('    JetSki* jetSki = &JetSkis[playerId];\n'
                                                       '    s32 skeleton = '
                                                       'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                       ''),
                                                      ('    s32 yawOnlyTracks[9] = { BONE_LEFT_FOOT, BONE_LEFT_SHIN, '
                                                       'BONE_LEFT_THIGH, BONE_RIGHT_FOOT, BONE_RIGHT_SHIN,\n'
                                                       '                             BONE_RIGHT_THIGH, BONE_PELVIS, '
                                                       'BONE_ABDOMEN, BONE_HEAD };\n',
                                                       '    s32 yawOnlyTracks[9] = { BONE_LEFT_FOOT, BONE_LEFT_SHIN, '
                                                       'BONE_LEFT_THIGH, BONE_RIGHT_FOOT, BONE_RIGHT_SHIN,\n'
                                                       '                             BONE_RIGHT_THIGH, BONE_PELVIS, '
                                                       'BONE_ABDOMEN, BONE_HEAD };\n'
                                                       '    JetSki* jetSki = &JetSkis[playerId];\n'
                                                       '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n')],
 'J+S(JetSkis) after PoseSlot* handstand = &Handsta': [('    JetSki* jetSki = &JetSkis[playerId];\n'
                                                        '    s32 skeleton = '
                                                        'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                        ''),
                                                       ('    PoseSlot* handstand = &HandstandPoseSlot;\n',
                                                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                                                        '    s32 skeleton = '
                                                        'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n')],
 'S(JetSkis) stays, J after PoseSlot* handstand = &Handsta, skel via ptr no': [('    JetSki* jetSki = '
                                                                                '&JetSkis[playerId];\n',
                                                                                ''),
                                                                               ('    PoseSlot* handstand = '
                                                                                '&HandstandPoseSlot;\n',
                                                                                '    PoseSlot* handstand = '
                                                                                '&HandstandPoseSlot;\n'
                                                                                '    JetSki* jetSki = '
                                                                                '&JetSkis[playerId];\n')],
 'J+S(jetSki) after PoseSlot* handstand = &Handsta': [('    JetSki* jetSki = &JetSkis[playerId];\n'
                                                       '    s32 skeleton = '
                                                       'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                       ''),
                                                      ('    PoseSlot* handstand = &HandstandPoseSlot;\n',
                                                       '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                                       '    JetSki* jetSki = &JetSkis[playerId];\n'
                                                       '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n')],
 'J+S(JetSkis) after AnimFrame* animFrame;': [('    JetSki* jetSki = &JetSkis[playerId];\n'
                                               '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                               ''),
                                              ('    AnimFrame* animFrame;\n',
                                               '    AnimFrame* animFrame;\n'
                                               '    JetSki* jetSki = &JetSkis[playerId];\n'
                                               '    s32 skeleton = '
                                               'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n')],
 'S(JetSkis) stays, J after AnimFrame* animFrame;, skel via ptr no': [('    JetSki* jetSki = &JetSkis[playerId];\n',
                                                                       ''),
                                                                      ('    AnimFrame* animFrame;\n',
                                                                       '    AnimFrame* animFrame;\n'
                                                                       '    JetSki* jetSki = &JetSkis[playerId];\n')],
 'J+S(jetSki) after AnimFrame* animFrame;': [('    JetSki* jetSki = &JetSkis[playerId];\n'
                                              '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                              ''),
                                             ('    AnimFrame* animFrame;\n',
                                              '    AnimFrame* animFrame;\n'
                                              '    JetSki* jetSki = &JetSkis[playerId];\n'
                                              '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n')],
 'diag: ey in y statement (cut before z)': [('    y = slot->bones[BONE_LEFT_FOREARM].pos.y = offY + '
                                             '(jetSki->position.y + dy + k * jetSki->upDir.y);\n'
                                             '    ey = y - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                                             '    ey = (y = slot->bones[BONE_LEFT_FOREARM].pos.y = offY + '
                                             '(jetSki->position.y + dy + k * jetSki->upDir.y)) - '
                                             'slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'diag: ex in x statement': [('    x = slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                              'jetSki->upDir.x);\n'
                              '    ex = x - slot->bones[BONE_LEFT_HAND].pos.x;\n',
                              '    ex = (x = slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + '
                              'k * jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n')],
 'diag: both': [('    y = slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                 'jetSki->upDir.y);\n'
                 '    ey = y - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                 '    ey = (y = slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                 'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n'),
                ('    x = slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                 'jetSki->upDir.x);\n'
                 '    ex = x - slot->bones[BONE_LEFT_HAND].pos.x;\n',
                 '    ex = (x = slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                 'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n')],
 'hint1 via shoulder/elbow/hand': [('    hint1x = slot->bones[BONE_RIGHT_FOREARM].pos.x - 0.5 * '
                                    '(slot->bones[BONE_RIGHT_UPPER_ARM].pos.x + slot->bones[BONE_RIGHT_HAND].pos.x);\n'
                                    '    hint1y = slot->bones[BONE_RIGHT_FOREARM].pos.y - 0.5 * '
                                    '(slot->bones[BONE_RIGHT_UPPER_ARM].pos.y + slot->bones[BONE_RIGHT_HAND].pos.y);\n'
                                    '    hint1z = slot->bones[BONE_RIGHT_FOREARM].pos.z - 0.5 * '
                                    '(slot->bones[BONE_RIGHT_UPPER_ARM].pos.z + slot->bones[BONE_RIGHT_HAND].pos.z);\n',
                                    '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                                    '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                                    '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                                    '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                                    '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                                    '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n')],
 'hint1 via elbow': [('    hint1x = slot->bones[BONE_RIGHT_FOREARM].pos.x - 0.5 * '
                      '(slot->bones[BONE_RIGHT_UPPER_ARM].pos.x + slot->bones[BONE_RIGHT_HAND].pos.x);\n'
                      '    hint1y = slot->bones[BONE_RIGHT_FOREARM].pos.y - 0.5 * '
                      '(slot->bones[BONE_RIGHT_UPPER_ARM].pos.y + slot->bones[BONE_RIGHT_HAND].pos.y);\n'
                      '    hint1z = slot->bones[BONE_RIGHT_FOREARM].pos.z - 0.5 * '
                      '(slot->bones[BONE_RIGHT_UPPER_ARM].pos.z + slot->bones[BONE_RIGHT_HAND].pos.z);\n',
                      '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                      '    hint1x = elbow->pos.x - 0.5 * (slot->bones[BONE_RIGHT_UPPER_ARM].pos.x + '
                      'slot->bones[BONE_RIGHT_HAND].pos.x);\n'
                      '    hint1y = elbow->pos.y - 0.5 * (slot->bones[BONE_RIGHT_UPPER_ARM].pos.y + '
                      'slot->bones[BONE_RIGHT_HAND].pos.y);\n'
                      '    hint1z = elbow->pos.z - 0.5 * (slot->bones[BONE_RIGHT_UPPER_ARM].pos.z + '
                      'slot->bones[BONE_RIGHT_HAND].pos.z);\n')],
 'offs x z y': [('    offX = lean * jetSki->leftDir.x;\n'
                 '    offY = lean * jetSki->leftDir.y;\n'
                 '    offZ = lean * jetSki->leftDir.z;\n',
                 '    offX = lean * jetSki->leftDir.x;\n'
                 '    offZ = lean * jetSki->leftDir.z;\n'
                 '    offY = lean * jetSki->leftDir.y;\n')],
 'Vec off, declared after id': [('    offX = lean * jetSki->leftDir.x;\n', '    off.x = lean * jetSki->leftDir.x;\n'),
                                ('    offY = lean * jetSki->leftDir.y;\n', '    off.y = lean * jetSki->leftDir.y;\n'),
                                ('    offZ = lean * jetSki->leftDir.z;\n', '    off.z = lean * jetSki->leftDir.z;\n'),
                                ('    x = slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                                 'jetSki->upDir.x);\n',
                                 '    x = slot->bones[BONE_LEFT_FOREARM].pos.x = off.x + (jetSki->position.x + dx + k '
                                 '* jetSki->upDir.x);\n'),
                                ('    y = slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                                 'jetSki->upDir.y);\n',
                                 '    y = slot->bones[BONE_LEFT_FOREARM].pos.y = off.y + (jetSki->position.y + dy + k '
                                 '* jetSki->upDir.y);\n'),
                                ('    z = slot->bones[BONE_LEFT_FOREARM].pos.z = offZ + (jetSki->position.z + dz + k * '
                                 'jetSki->upDir.z);\n',
                                 '    z = slot->bones[BONE_LEFT_FOREARM].pos.z = off.z + (jetSki->position.z + dz + k '
                                 '* jetSki->upDir.z);\n'),
                                ('    x = slot->bones[BONE_RIGHT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k '
                                 '* jetSki->upDir.x);\n',
                                 '    x = slot->bones[BONE_RIGHT_FOREARM].pos.x = off.x + (jetSki->position.x + dx + k '
                                 '* jetSki->upDir.x);\n'),
                                ('    y = slot->bones[BONE_RIGHT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k '
                                 '* jetSki->upDir.y);\n',
                                 '    y = slot->bones[BONE_RIGHT_FOREARM].pos.y = off.y + (jetSki->position.y + dy + k '
                                 '* jetSki->upDir.y);\n'),
                                ('    z = slot->bones[BONE_RIGHT_FOREARM].pos.z = offZ + (jetSki->position.z + dz + k '
                                 '* jetSki->upDir.z);\n',
                                 '    z = slot->bones[BONE_RIGHT_FOREARM].pos.z = off.z + (jetSki->position.z + dz + k '
                                 '* jetSki->upDir.z);\n'),
                                ('    f32 offX;\n', ''),
                                ('    f32 offY;\n', ''),
                                ('    f32 offZ;\n', ''),
                                ('    s32 id;\n', '    s32 id;\n    Vec off;\n')],
 'Vec off, declared after range': [('    offX = lean * jetSki->leftDir.x;\n',
                                    '    off.x = lean * jetSki->leftDir.x;\n'),
                                   ('    offY = lean * jetSki->leftDir.y;\n',
                                    '    off.y = lean * jetSki->leftDir.y;\n'),
                                   ('    offZ = lean * jetSki->leftDir.z;\n',
                                    '    off.z = lean * jetSki->leftDir.z;\n'),
                                   ('    x = slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + '
                                    'k * jetSki->upDir.x);\n',
                                    '    x = slot->bones[BONE_LEFT_FOREARM].pos.x = off.x + (jetSki->position.x + dx + '
                                    'k * jetSki->upDir.x);\n'),
                                   ('    y = slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + '
                                    'k * jetSki->upDir.y);\n',
                                    '    y = slot->bones[BONE_LEFT_FOREARM].pos.y = off.y + (jetSki->position.y + dy + '
                                    'k * jetSki->upDir.y);\n'),
                                   ('    z = slot->bones[BONE_LEFT_FOREARM].pos.z = offZ + (jetSki->position.z + dz + '
                                    'k * jetSki->upDir.z);\n',
                                    '    z = slot->bones[BONE_LEFT_FOREARM].pos.z = off.z + (jetSki->position.z + dz + '
                                    'k * jetSki->upDir.z);\n'),
                                   ('    x = slot->bones[BONE_RIGHT_FOREARM].pos.x = offX + (jetSki->position.x + dx + '
                                    'k * jetSki->upDir.x);\n',
                                    '    x = slot->bones[BONE_RIGHT_FOREARM].pos.x = off.x + (jetSki->position.x + dx '
                                    '+ k * jetSki->upDir.x);\n'),
                                   ('    y = slot->bones[BONE_RIGHT_FOREARM].pos.y = offY + (jetSki->position.y + dy + '
                                    'k * jetSki->upDir.y);\n',
                                    '    y = slot->bones[BONE_RIGHT_FOREARM].pos.y = off.y + (jetSki->position.y + dy '
                                    '+ k * jetSki->upDir.y);\n'),
                                   ('    z = slot->bones[BONE_RIGHT_FOREARM].pos.z = offZ + (jetSki->position.z + dz + '
                                    'k * jetSki->upDir.z);\n',
                                    '    z = slot->bones[BONE_RIGHT_FOREARM].pos.z = off.z + (jetSki->position.z + dz '
                                    '+ k * jetSki->upDir.z);\n'),
                                   ('    f32 offX;\n', ''),
                                   ('    f32 offY;\n', ''),
                                   ('    f32 offZ;\n', ''),
                                   ('    f32 range;\n', '    f32 range;\n    Vec off;\n')],
 'Vec off, declared after k': [('    offX = lean * jetSki->leftDir.x;\n', '    off.x = lean * jetSki->leftDir.x;\n'),
                               ('    offY = lean * jetSki->leftDir.y;\n', '    off.y = lean * jetSki->leftDir.y;\n'),
                               ('    offZ = lean * jetSki->leftDir.z;\n', '    off.z = lean * jetSki->leftDir.z;\n'),
                               ('    x = slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                                'jetSki->upDir.x);\n',
                                '    x = slot->bones[BONE_LEFT_FOREARM].pos.x = off.x + (jetSki->position.x + dx + k * '
                                'jetSki->upDir.x);\n'),
                               ('    y = slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                                'jetSki->upDir.y);\n',
                                '    y = slot->bones[BONE_LEFT_FOREARM].pos.y = off.y + (jetSki->position.y + dy + k * '
                                'jetSki->upDir.y);\n'),
                               ('    z = slot->bones[BONE_LEFT_FOREARM].pos.z = offZ + (jetSki->position.z + dz + k * '
                                'jetSki->upDir.z);\n',
                                '    z = slot->bones[BONE_LEFT_FOREARM].pos.z = off.z + (jetSki->position.z + dz + k * '
                                'jetSki->upDir.z);\n'),
                               ('    x = slot->bones[BONE_RIGHT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                                'jetSki->upDir.x);\n',
                                '    x = slot->bones[BONE_RIGHT_FOREARM].pos.x = off.x + (jetSki->position.x + dx + k '
                                '* jetSki->upDir.x);\n'),
                               ('    y = slot->bones[BONE_RIGHT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                                'jetSki->upDir.y);\n',
                                '    y = slot->bones[BONE_RIGHT_FOREARM].pos.y = off.y + (jetSki->position.y + dy + k '
                                '* jetSki->upDir.y);\n'),
                               ('    z = slot->bones[BONE_RIGHT_FOREARM].pos.z = offZ + (jetSki->position.z + dz + k * '
                                'jetSki->upDir.z);\n',
                                '    z = slot->bones[BONE_RIGHT_FOREARM].pos.z = off.z + (jetSki->position.z + dz + k '
                                '* jetSki->upDir.z);\n'),
                               ('    f32 offX;\n', ''),
                               ('    f32 offY;\n', ''),
                               ('    f32 offZ;\n', ''),
                               ('    f32 k;\n', '    f32 k;\n    Vec off;\n')],
 'Vec off, declared after lean': [('    offX = lean * jetSki->leftDir.x;\n', '    off.x = lean * jetSki->leftDir.x;\n'),
                                  ('    offY = lean * jetSki->leftDir.y;\n', '    off.y = lean * jetSki->leftDir.y;\n'),
                                  ('    offZ = lean * jetSki->leftDir.z;\n', '    off.z = lean * jetSki->leftDir.z;\n'),
                                  ('    x = slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k '
                                   '* jetSki->upDir.x);\n',
                                   '    x = slot->bones[BONE_LEFT_FOREARM].pos.x = off.x + (jetSki->position.x + dx + '
                                   'k * jetSki->upDir.x);\n'),
                                  ('    y = slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k '
                                   '* jetSki->upDir.y);\n',
                                   '    y = slot->bones[BONE_LEFT_FOREARM].pos.y = off.y + (jetSki->position.y + dy + '
                                   'k * jetSki->upDir.y);\n'),
                                  ('    z = slot->bones[BONE_LEFT_FOREARM].pos.z = offZ + (jetSki->position.z + dz + k '
                                   '* jetSki->upDir.z);\n',
                                   '    z = slot->bones[BONE_LEFT_FOREARM].pos.z = off.z + (jetSki->position.z + dz + '
                                   'k * jetSki->upDir.z);\n'),
                                  ('    x = slot->bones[BONE_RIGHT_FOREARM].pos.x = offX + (jetSki->position.x + dx + '
                                   'k * jetSki->upDir.x);\n',
                                   '    x = slot->bones[BONE_RIGHT_FOREARM].pos.x = off.x + (jetSki->position.x + dx + '
                                   'k * jetSki->upDir.x);\n'),
                                  ('    y = slot->bones[BONE_RIGHT_FOREARM].pos.y = offY + (jetSki->position.y + dy + '
                                   'k * jetSki->upDir.y);\n',
                                   '    y = slot->bones[BONE_RIGHT_FOREARM].pos.y = off.y + (jetSki->position.y + dy + '
                                   'k * jetSki->upDir.y);\n'),
                                  ('    z = slot->bones[BONE_RIGHT_FOREARM].pos.z = offZ + (jetSki->position.z + dz + '
                                   'k * jetSki->upDir.z);\n',
                                   '    z = slot->bones[BONE_RIGHT_FOREARM].pos.z = off.z + (jetSki->position.z + dz + '
                                   'k * jetSki->upDir.z);\n'),
                                  ('    f32 offX;\n', ''),
                                  ('    f32 offY;\n', ''),
                                  ('    f32 offZ;\n', ''),
                                  ('    f32 lean;\n', '    f32 lean;\n    Vec off;\n')],
 'Vec off and hints': [('    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n',
                        '    hint0.x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'),
                       ('    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n',
                        '    hint0.y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'),
                       ('    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n',
                        '    hint0.z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'),
                       ('    offX = lean * jetSki->leftDir.x;\n', '    off.x = lean * jetSki->leftDir.x;\n'),
                       ('    offY = lean * jetSki->leftDir.y;\n', '    off.y = lean * jetSki->leftDir.y;\n'),
                       ('    offZ = lean * jetSki->leftDir.z;\n', '    off.z = lean * jetSki->leftDir.z;\n'),
                       ('    hint1x = slot->bones[BONE_RIGHT_FOREARM].pos.x - 0.5 * '
                        '(slot->bones[BONE_RIGHT_UPPER_ARM].pos.x + slot->bones[BONE_RIGHT_HAND].pos.x);\n',
                        '    hint1.x = slot->bones[BONE_RIGHT_FOREARM].pos.x - 0.5 * '
                        '(slot->bones[BONE_RIGHT_UPPER_ARM].pos.x + slot->bones[BONE_RIGHT_HAND].pos.x);\n'),
                       ('    hint1y = slot->bones[BONE_RIGHT_FOREARM].pos.y - 0.5 * '
                        '(slot->bones[BONE_RIGHT_UPPER_ARM].pos.y + slot->bones[BONE_RIGHT_HAND].pos.y);\n',
                        '    hint1.y = slot->bones[BONE_RIGHT_FOREARM].pos.y - 0.5 * '
                        '(slot->bones[BONE_RIGHT_UPPER_ARM].pos.y + slot->bones[BONE_RIGHT_HAND].pos.y);\n'),
                       ('    hint1z = slot->bones[BONE_RIGHT_FOREARM].pos.z - 0.5 * '
                        '(slot->bones[BONE_RIGHT_UPPER_ARM].pos.z + slot->bones[BONE_RIGHT_HAND].pos.z);\n',
                        '    hint1.z = slot->bones[BONE_RIGHT_FOREARM].pos.z - 0.5 * '
                        '(slot->bones[BONE_RIGHT_UPPER_ARM].pos.z + slot->bones[BONE_RIGHT_HAND].pos.z);\n'),
                       ('    x = slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                        'jetSki->upDir.x);\n',
                        '    x = slot->bones[BONE_LEFT_FOREARM].pos.x = off.x + (jetSki->position.x + dx + k * '
                        'jetSki->upDir.x);\n'),
                       ('    y = slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                        'jetSki->upDir.y);\n',
                        '    y = slot->bones[BONE_LEFT_FOREARM].pos.y = off.y + (jetSki->position.y + dy + k * '
                        'jetSki->upDir.y);\n'),
                       ('    z = slot->bones[BONE_LEFT_FOREARM].pos.z = offZ + (jetSki->position.z + dz + k * '
                        'jetSki->upDir.z);\n',
                        '    z = slot->bones[BONE_LEFT_FOREARM].pos.z = off.z + (jetSki->position.z + dz + k * '
                        'jetSki->upDir.z);\n'),
                       ('    x = slot->bones[BONE_RIGHT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                        'jetSki->upDir.x);\n',
                        '    x = slot->bones[BONE_RIGHT_FOREARM].pos.x = off.x + (jetSki->position.x + dx + k * '
                        'jetSki->upDir.x);\n'),
                       ('    y = slot->bones[BONE_RIGHT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                        'jetSki->upDir.y);\n',
                        '    y = slot->bones[BONE_RIGHT_FOREARM].pos.y = off.y + (jetSki->position.y + dy + k * '
                        'jetSki->upDir.y);\n'),
                       ('    z = slot->bones[BONE_RIGHT_FOREARM].pos.z = offZ + (jetSki->position.z + dz + k * '
                        'jetSki->upDir.z);\n',
                        '    z = slot->bones[BONE_RIGHT_FOREARM].pos.z = off.z + (jetSki->position.z + dz + k * '
                        'jetSki->upDir.z);\n'),
                       ('                        slot->bones[BONE_LEFT_HAND].pos.z, DIMS.upperArmLength * '
                        'DIMS.upperArmLength, DIMS.forearmLength * DIMS.forearmLength, hint0x, hint0y, hint0z);\n',
                        '                        slot->bones[BONE_LEFT_HAND].pos.z, DIMS.upperArmLength * '
                        'DIMS.upperArmLength, DIMS.forearmLength * DIMS.forearmLength, hint0.x, hint0.y, hint0.z);\n'),
                       ('                        slot->bones[BONE_RIGHT_HAND].pos.z, DIMS.upperArmLength * '
                        'DIMS.upperArmLength, DIMS.forearmLength * DIMS.forearmLength, hint1x, hint1y, hint1z);\n',
                        '                        slot->bones[BONE_RIGHT_HAND].pos.z, DIMS.upperArmLength * '
                        'DIMS.upperArmLength, DIMS.forearmLength * DIMS.forearmLength, hint1.x, hint1.y, hint1.z);\n'),
                       ('    f32 offX;\n', ''),
                       ('    f32 offY;\n', ''),
                       ('    f32 offZ;\n', ''),
                       ('    f32 hint0x;\n', ''),
                       ('    f32 hint0y;\n', ''),
                       ('    f32 hint0z;\n', ''),
                       ('    f32 hint1x;\n', ''),
                       ('    f32 hint1y;\n', ''),
                       ('    f32 hint1z;\n', ''),
                       ('    s32 id;\n', '    s32 id;\n    Vec off;\n    Vec hint0;\n    Vec hint1;\n')],
 'Vec hints': [('    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n',
                '    hint0.x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'),
               ('    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n',
                '    hint0.y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'),
               ('    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n',
                '    hint0.z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'),
               ('    hint1x = slot->bones[BONE_RIGHT_FOREARM].pos.x - 0.5 * (slot->bones[BONE_RIGHT_UPPER_ARM].pos.x + '
                'slot->bones[BONE_RIGHT_HAND].pos.x);\n',
                '    hint1.x = slot->bones[BONE_RIGHT_FOREARM].pos.x - 0.5 * (slot->bones[BONE_RIGHT_UPPER_ARM].pos.x '
                '+ slot->bones[BONE_RIGHT_HAND].pos.x);\n'),
               ('    hint1y = slot->bones[BONE_RIGHT_FOREARM].pos.y - 0.5 * (slot->bones[BONE_RIGHT_UPPER_ARM].pos.y + '
                'slot->bones[BONE_RIGHT_HAND].pos.y);\n',
                '    hint1.y = slot->bones[BONE_RIGHT_FOREARM].pos.y - 0.5 * (slot->bones[BONE_RIGHT_UPPER_ARM].pos.y '
                '+ slot->bones[BONE_RIGHT_HAND].pos.y);\n'),
               ('    hint1z = slot->bones[BONE_RIGHT_FOREARM].pos.z - 0.5 * (slot->bones[BONE_RIGHT_UPPER_ARM].pos.z + '
                'slot->bones[BONE_RIGHT_HAND].pos.z);\n',
                '    hint1.z = slot->bones[BONE_RIGHT_FOREARM].pos.z - 0.5 * (slot->bones[BONE_RIGHT_UPPER_ARM].pos.z '
                '+ slot->bones[BONE_RIGHT_HAND].pos.z);\n'),
               ('                        slot->bones[BONE_LEFT_HAND].pos.z, DIMS.upperArmLength * DIMS.upperArmLength, '
                'DIMS.forearmLength * DIMS.forearmLength, hint0x, hint0y, hint0z);\n',
                '                        slot->bones[BONE_LEFT_HAND].pos.z, DIMS.upperArmLength * DIMS.upperArmLength, '
                'DIMS.forearmLength * DIMS.forearmLength, hint0.x, hint0.y, hint0.z);\n'),
               ('                        slot->bones[BONE_RIGHT_HAND].pos.z, DIMS.upperArmLength * '
                'DIMS.upperArmLength, DIMS.forearmLength * DIMS.forearmLength, hint1x, hint1y, hint1z);\n',
                '                        slot->bones[BONE_RIGHT_HAND].pos.z, DIMS.upperArmLength * '
                'DIMS.upperArmLength, DIMS.forearmLength * DIMS.forearmLength, hint1.x, hint1.y, hint1.z);\n'),
               ('    f32 hint0x;\n', ''),
               ('    f32 hint0y;\n', ''),
               ('    f32 hint0z;\n', ''),
               ('    f32 hint1x;\n', ''),
               ('    f32 hint1y;\n', ''),
               ('    f32 hint1z;\n', ''),
               ('    s32 id;\n', '    s32 id;\n    Vec hint0;\n    Vec hint1;\n')],
 'hint helper f32, hint0': [('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n',
                             'static inline f32 ElbowHint(f32 elbow, f32 shoulder, f32 hand) {\n'
                             '    return elbow - 0.5 * (shoulder + hand);\n'
                             '}\n'
                             '\n'
                             's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'),
                            ('    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                             '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                             '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n',
                             '    hint0x = ElbowHint(elbow->pos.x, shoulder->pos.x, hand->pos.x);\n'
                             '    hint0y = ElbowHint(elbow->pos.y, shoulder->pos.y, hand->pos.y);\n'
                             '    hint0z = ElbowHint(elbow->pos.z, shoulder->pos.z, hand->pos.z);\n')],
 'hint helper f32, both': [('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n',
                            'static inline f32 ElbowHint(f32 elbow, f32 shoulder, f32 hand) {\n'
                            '    return elbow - 0.5 * (shoulder + hand);\n'
                            '}\n'
                            '\n'
                            's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'),
                           ('    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                            '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                            '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n',
                            '    hint0x = ElbowHint(elbow->pos.x, shoulder->pos.x, hand->pos.x);\n'
                            '    hint0y = ElbowHint(elbow->pos.y, shoulder->pos.y, hand->pos.y);\n'
                            '    hint0z = ElbowHint(elbow->pos.z, shoulder->pos.z, hand->pos.z);\n'),
                           ('    hint1x = slot->bones[BONE_RIGHT_FOREARM].pos.x - 0.5 * '
                            '(slot->bones[BONE_RIGHT_UPPER_ARM].pos.x + slot->bones[BONE_RIGHT_HAND].pos.x);\n'
                            '    hint1y = slot->bones[BONE_RIGHT_FOREARM].pos.y - 0.5 * '
                            '(slot->bones[BONE_RIGHT_UPPER_ARM].pos.y + slot->bones[BONE_RIGHT_HAND].pos.y);\n'
                            '    hint1z = slot->bones[BONE_RIGHT_FOREARM].pos.z - 0.5 * '
                            '(slot->bones[BONE_RIGHT_UPPER_ARM].pos.z + slot->bones[BONE_RIGHT_HAND].pos.z);\n',
                            '    hint1x = ElbowHint(slot->bones[BONE_RIGHT_FOREARM].pos.x, '
                            'slot->bones[BONE_RIGHT_UPPER_ARM].pos.x, slot->bones[BONE_RIGHT_HAND].pos.x);\n'
                            '    hint1y = ElbowHint(slot->bones[BONE_RIGHT_FOREARM].pos.y, '
                            'slot->bones[BONE_RIGHT_UPPER_ARM].pos.y, slot->bones[BONE_RIGHT_HAND].pos.y);\n'
                            '    hint1z = ElbowHint(slot->bones[BONE_RIGHT_FOREARM].pos.z, '
                            'slot->bones[BONE_RIGHT_UPPER_ARM].pos.z, slot->bones[BONE_RIGHT_HAND].pos.z);\n')],
 'hint helper f32, both direct': [('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) '
                                   '{\n',
                                   'static inline f32 ElbowHint(f32 elbow, f32 shoulder, f32 hand) {\n'
                                   '    return elbow - 0.5 * (shoulder + hand);\n'
                                   '}\n'
                                   '\n'
                                   's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) '
                                   '{\n'),
                                  ('    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                                   '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                                   '    hand = &slot->bones[BONE_LEFT_HAND];\n',
                                   ''),
                                  ('    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                                   '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                                   '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n',
                                   '    hint0x = ElbowHint(slot->bones[BONE_LEFT_FOREARM].pos.x, '
                                   'slot->bones[BONE_LEFT_UPPER_ARM].pos.x, slot->bones[BONE_LEFT_HAND].pos.x);\n'
                                   '    hint0y = ElbowHint(slot->bones[BONE_LEFT_FOREARM].pos.y, '
                                   'slot->bones[BONE_LEFT_UPPER_ARM].pos.y, slot->bones[BONE_LEFT_HAND].pos.y);\n'
                                   '    hint0z = ElbowHint(slot->bones[BONE_LEFT_FOREARM].pos.z, '
                                   'slot->bones[BONE_LEFT_UPPER_ARM].pos.z, slot->bones[BONE_LEFT_HAND].pos.z);\n'),
                                  ('    hint1x = slot->bones[BONE_RIGHT_FOREARM].pos.x - 0.5 * '
                                   '(slot->bones[BONE_RIGHT_UPPER_ARM].pos.x + slot->bones[BONE_RIGHT_HAND].pos.x);\n'
                                   '    hint1y = slot->bones[BONE_RIGHT_FOREARM].pos.y - 0.5 * '
                                   '(slot->bones[BONE_RIGHT_UPPER_ARM].pos.y + slot->bones[BONE_RIGHT_HAND].pos.y);\n'
                                   '    hint1z = slot->bones[BONE_RIGHT_FOREARM].pos.z - 0.5 * '
                                   '(slot->bones[BONE_RIGHT_UPPER_ARM].pos.z + slot->bones[BONE_RIGHT_HAND].pos.z);\n',
                                   '    hint1x = ElbowHint(slot->bones[BONE_RIGHT_FOREARM].pos.x, '
                                   'slot->bones[BONE_RIGHT_UPPER_ARM].pos.x, slot->bones[BONE_RIGHT_HAND].pos.x);\n'
                                   '    hint1y = ElbowHint(slot->bones[BONE_RIGHT_FOREARM].pos.y, '
                                   'slot->bones[BONE_RIGHT_UPPER_ARM].pos.y, slot->bones[BONE_RIGHT_HAND].pos.y);\n'
                                   '    hint1z = ElbowHint(slot->bones[BONE_RIGHT_FOREARM].pos.z, '
                                   'slot->bones[BONE_RIGHT_UPPER_ARM].pos.z, slot->bones[BONE_RIGHT_HAND].pos.z);\n')],
 'left: (p + d + k*u) + off': [('    x = slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                                'jetSki->upDir.x);\n',
                                '    x = slot->bones[BONE_LEFT_FOREARM].pos.x = jetSki->position.x + dx + k * '
                                'jetSki->upDir.x + offX;\n'),
                               ('    y = slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                                'jetSki->upDir.y);\n',
                                '    y = slot->bones[BONE_LEFT_FOREARM].pos.y = jetSki->position.y + dy + k * '
                                'jetSki->upDir.y + offY;\n'),
                               ('    z = slot->bones[BONE_LEFT_FOREARM].pos.z = offZ + (jetSki->position.z + dz + k * '
                                'jetSki->upDir.z);\n',
                                '    z = slot->bones[BONE_LEFT_FOREARM].pos.z = jetSki->position.z + dz + k * '
                                'jetSki->upDir.z + offZ;\n')],
 'left: off + (d + p + k*u)': [('    x = slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                                'jetSki->upDir.x);\n',
                                '    x = slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (dx + jetSki->position.x + k * '
                                'jetSki->upDir.x);\n'),
                               ('    y = slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                                'jetSki->upDir.y);\n',
                                '    y = slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (dy + jetSki->position.y + k * '
                                'jetSki->upDir.y);\n'),
                               ('    z = slot->bones[BONE_LEFT_FOREARM].pos.z = offZ + (jetSki->position.z + dz + k * '
                                'jetSki->upDir.z);\n',
                                '    z = slot->bones[BONE_LEFT_FOREARM].pos.z = offZ + (dz + jetSki->position.z + k * '
                                'jetSki->upDir.z);\n')],
 'left: off + (p + d) + k*u': [('    x = slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                                'jetSki->upDir.x);\n',
                                '    x = slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx) + k * '
                                'jetSki->upDir.x;\n'),
                               ('    y = slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                                'jetSki->upDir.y);\n',
                                '    y = slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy) + k * '
                                'jetSki->upDir.y;\n'),
                               ('    z = slot->bones[BONE_LEFT_FOREARM].pos.z = offZ + (jetSki->position.z + dz + k * '
                                'jetSki->upDir.z);\n',
                                '    z = slot->bones[BONE_LEFT_FOREARM].pos.z = offZ + (jetSki->position.z + dz) + k * '
                                'jetSki->upDir.z;\n')],
 'left: off + (p + (d + k*u))': [('    x = slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k '
                                  '* jetSki->upDir.x);\n',
                                  '    x = slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + (dx + k '
                                  '* jetSki->upDir.x));\n'),
                                 ('    y = slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k '
                                  '* jetSki->upDir.y);\n',
                                  '    y = slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + (dy + k '
                                  '* jetSki->upDir.y));\n'),
                                 ('    z = slot->bones[BONE_LEFT_FOREARM].pos.z = offZ + (jetSki->position.z + dz + k '
                                  '* jetSki->upDir.z);\n',
                                  '    z = slot->bones[BONE_LEFT_FOREARM].pos.z = offZ + (jetSki->position.z + (dz + k '
                                  '* jetSki->upDir.z));\n')],
 'left: off + (k*u + (p + d))': [('    x = slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k '
                                  '* jetSki->upDir.x);\n',
                                  '    x = slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (k * jetSki->upDir.x + '
                                  '(jetSki->position.x + dx));\n'),
                                 ('    y = slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k '
                                  '* jetSki->upDir.y);\n',
                                  '    y = slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (k * jetSki->upDir.y + '
                                  '(jetSki->position.y + dy));\n'),
                                 ('    z = slot->bones[BONE_LEFT_FOREARM].pos.z = offZ + (jetSki->position.z + dz + k '
                                  '* jetSki->upDir.z);\n',
                                  '    z = slot->bones[BONE_LEFT_FOREARM].pos.z = offZ + (k * jetSki->upDir.z + '
                                  '(jetSki->position.z + dz));\n')],
 'lean inline in offs': [('    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                          '    offX = lean * jetSki->leftDir.x;\n'
                          '    offY = lean * jetSki->leftDir.y;\n'
                          '    offZ = lean * jetSki->leftDir.z;\n',
                          '    offX = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character] * '
                          'jetSki->leftDir.x;\n'
                          '    offY = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character] * '
                          'jetSki->leftDir.y;\n'
                          '    offZ = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character] * '
                          'jetSki->leftDir.z;\n'),
                         ('    f32 lean;\n', '')],
 'ptrs before dx': [('    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                     '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                     '    hand = &slot->bones[BONE_LEFT_HAND];\n',
                     ''),
                    ('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                     '    dy = slot->bones[BONE_LEFT_UPPER_ARM]',
                     '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                     '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                     '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                     '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                     '    dy = slot->bones[BONE_LEFT_UPPER_ARM]')],
 'ptrs before comment': [('    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                          '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                          '    hand = &slot->bones[BONE_LEFT_HAND];\n',
                          ''),
                         ('    // The elbows lean with the side slip',
                          '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                          '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                          '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                          '\n'
                          '    // The elbows lean with the side slip')],
 'ptrs before k': [('    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                    'jetSki->upDir.z);\n'
                    '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                    '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                    '    hand = &slot->bones[BONE_LEFT_HAND];\n',
                    '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                    '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                    '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                    '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                    'jetSki->upDir.z);\n')],
 'ptrs before dx, dx via shoulder': [('    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                                      '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                                      '    hand = &slot->bones[BONE_LEFT_HAND];\n',
                                      ''),
                                     ('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                                      '    dy = slot->bones[BONE_LEFT_UPPER_ARM]',
                                      '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                                      '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                                      '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                                      '    dx = shoulder->pos.x - jetSki->position.x;\n'
                                      '    dy = slot->bones[BONE_LEFT_UPPER_ARM]')],
 'ptrs before dx, dxyz via shoulder': [('    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                                        '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                                        '    hand = &slot->bones[BONE_LEFT_HAND];\n',
                                        ''),
                                       ('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                                        '    dy = slot->bones[BONE_LEFT_UPPER_ARM]',
                                        '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                                        '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                                        '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                                        '    dx = shoulder->pos.x - jetSki->position.x;\n'
                                        '    dy = slot->bones[BONE_LEFT_UPPER_ARM]'),
                                       ('    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                                        '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z',
                                        '    dy = shoulder->pos.y - jetSki->position.y;\n    dz = shoulder->pos.z')],
 'chains store first': [('    x = slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                         'jetSki->upDir.x);\n',
                         '    slot->bones[BONE_LEFT_FOREARM].pos.x = x = offX + (jetSki->position.x + dx + k * '
                         'jetSki->upDir.x);\n'),
                        ('    y = slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                         'jetSki->upDir.y);\n',
                         '    slot->bones[BONE_LEFT_FOREARM].pos.y = y = offY + (jetSki->position.y + dy + k * '
                         'jetSki->upDir.y);\n'),
                        ('    z = slot->bones[BONE_LEFT_FOREARM].pos.z = offZ + (jetSki->position.z + dz + k * '
                         'jetSki->upDir.z);\n',
                         '    slot->bones[BONE_LEFT_FOREARM].pos.z = z = offZ + (jetSki->position.z + dz + k * '
                         'jetSki->upDir.z);\n'),
                        ('    x = slot->bones[BONE_RIGHT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                         'jetSki->upDir.x);\n',
                         '    slot->bones[BONE_RIGHT_FOREARM].pos.x = x = offX + (jetSki->position.x + dx + k * '
                         'jetSki->upDir.x);\n'),
                        ('    y = slot->bones[BONE_RIGHT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                         'jetSki->upDir.y);\n',
                         '    slot->bones[BONE_RIGHT_FOREARM].pos.y = y = offY + (jetSki->position.y + dy + k * '
                         'jetSki->upDir.y);\n'),
                        ('    z = slot->bones[BONE_RIGHT_FOREARM].pos.z = offZ + (jetSki->position.z + dz + k * '
                         'jetSki->upDir.z);\n',
                         '    slot->bones[BONE_RIGHT_FOREARM].pos.z = z = offZ + (jetSki->position.z + dz + k * '
                         'jetSki->upDir.z);\n')],
 'chains store first + hand direct in hint0': [('    x = slot->bones[BONE_LEFT_FOREARM].pos.x = offX + '
                                                '(jetSki->position.x + dx + k * jetSki->upDir.x);\n',
                                                '    slot->bones[BONE_LEFT_FOREARM].pos.x = x = offX + '
                                                '(jetSki->position.x + dx + k * jetSki->upDir.x);\n'),
                                               ('    y = slot->bones[BONE_LEFT_FOREARM].pos.y = offY + '
                                                '(jetSki->position.y + dy + k * jetSki->upDir.y);\n',
                                                '    slot->bones[BONE_LEFT_FOREARM].pos.y = y = offY + '
                                                '(jetSki->position.y + dy + k * jetSki->upDir.y);\n'),
                                               ('    z = slot->bones[BONE_LEFT_FOREARM].pos.z = offZ + '
                                                '(jetSki->position.z + dz + k * jetSki->upDir.z);\n',
                                                '    slot->bones[BONE_LEFT_FOREARM].pos.z = z = offZ + '
                                                '(jetSki->position.z + dz + k * jetSki->upDir.z);\n'),
                                               ('    x = slot->bones[BONE_RIGHT_FOREARM].pos.x = offX + '
                                                '(jetSki->position.x + dx + k * jetSki->upDir.x);\n',
                                                '    slot->bones[BONE_RIGHT_FOREARM].pos.x = x = offX + '
                                                '(jetSki->position.x + dx + k * jetSki->upDir.x);\n'),
                                               ('    y = slot->bones[BONE_RIGHT_FOREARM].pos.y = offY + '
                                                '(jetSki->position.y + dy + k * jetSki->upDir.y);\n',
                                                '    slot->bones[BONE_RIGHT_FOREARM].pos.y = y = offY + '
                                                '(jetSki->position.y + dy + k * jetSki->upDir.y);\n'),
                                               ('    z = slot->bones[BONE_RIGHT_FOREARM].pos.z = offZ + '
                                                '(jetSki->position.z + dz + k * jetSki->upDir.z);\n',
                                                '    slot->bones[BONE_RIGHT_FOREARM].pos.z = z = offZ + '
                                                '(jetSki->position.z + dz + k * jetSki->upDir.z);\n'),
                                               ('    hand = &slot->bones[BONE_LEFT_HAND];\n', ''),
                                               ('    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                                                '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                                                '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n',
                                                '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + '
                                                'slot->bones[BONE_LEFT_HAND].pos.x);\n'
                                                '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + '
                                                'slot->bones[BONE_LEFT_HAND].pos.y);\n'
                                                '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + '
                                                'slot->bones[BONE_LEFT_HAND].pos.z);\n')],
 'extent: dx via shoulder + k holds lean + hint0 direct + chains store first': [('    dx = '
                                                                                 'slot->bones[BONE_LEFT_UPPER_ARM].pos.x '
                                                                                 '- jetSki->position.x;\n',
                                                                                 '    shoulder = '
                                                                                 '&slot->bones[BONE_LEFT_UPPER_ARM];\n'
                                                                                 '    dx = shoulder->pos.x - '
                                                                                 'jetSki->position.x;\n'),
                                                                                ('    dz = '
                                                                                 'slot->bones[BONE_LEFT_UPPER_ARM].pos.z '
                                                                                 '- jetSki->position.z;\n',
                                                                                 '    dz = '
                                                                                 'slot->bones[BONE_LEFT_UPPER_ARM].pos.z '
                                                                                 '- jetSki->position.z;\n'
                                                                                 '    k = jetSki->sideSlipMaybe * '
                                                                                 'HandstandSlipLean[jetSki->character];\n'
                                                                                 '    offX = k * jetSki->leftDir.x;\n'
                                                                                 '    offY = k * jetSki->leftDir.y;\n'
                                                                                 '    offZ = k * jetSki->leftDir.z;\n'),
                                                                                ('    shoulder = '
                                                                                 '&slot->bones[BONE_LEFT_UPPER_ARM];\n'
                                                                                 '    elbow = '
                                                                                 '&slot->bones[BONE_LEFT_FOREARM];\n'
                                                                                 '    hand = '
                                                                                 '&slot->bones[BONE_LEFT_HAND];\n'
                                                                                 '    hint0x = elbow->pos.x - 0.5 * '
                                                                                 '(shoulder->pos.x + hand->pos.x);\n'
                                                                                 '    hint0y = elbow->pos.y - 0.5 * '
                                                                                 '(shoulder->pos.y + hand->pos.y);\n'
                                                                                 '    hint0z = elbow->pos.z - 0.5 * '
                                                                                 '(shoulder->pos.z + hand->pos.z);\n'
                                                                                 '    lean = jetSki->sideSlipMaybe * '
                                                                                 'HandstandSlipLean[jetSki->character];\n'
                                                                                 '    offX = lean * '
                                                                                 'jetSki->leftDir.x;\n'
                                                                                 '    offY = lean * '
                                                                                 'jetSki->leftDir.y;\n'
                                                                                 '    offZ = lean * '
                                                                                 'jetSki->leftDir.z;\n',
                                                                                 '    hint0x = '
                                                                                 'slot->bones[BONE_LEFT_FOREARM].pos.x '
                                                                                 '- 0.5 * (shoulder->pos.x + '
                                                                                 'slot->bones[BONE_LEFT_HAND].pos.x);\n'
                                                                                 '    hint0y = '
                                                                                 'slot->bones[BONE_LEFT_FOREARM].pos.y '
                                                                                 '- 0.5 * (shoulder->pos.y + '
                                                                                 'slot->bones[BONE_LEFT_HAND].pos.y);\n'
                                                                                 '    hint0z = '
                                                                                 'slot->bones[BONE_LEFT_FOREARM].pos.z '
                                                                                 '- 0.5 * (shoulder->pos.z + '
                                                                                 'slot->bones[BONE_LEFT_HAND].pos.z);\n'),
                                                                                ('    x = '
                                                                                 'slot->bones[BONE_LEFT_FOREARM].pos.x '
                                                                                 '= offX + (jetSki->position.x + dx + '
                                                                                 'k * jetSki->upDir.x);\n',
                                                                                 '    '
                                                                                 'slot->bones[BONE_LEFT_FOREARM].pos.x '
                                                                                 '= x = offX + (jetSki->position.x + '
                                                                                 'dx + k * jetSki->upDir.x);\n'),
                                                                                ('    y = '
                                                                                 'slot->bones[BONE_LEFT_FOREARM].pos.y '
                                                                                 '= offY + (jetSki->position.y + dy + '
                                                                                 'k * jetSki->upDir.y);\n',
                                                                                 '    '
                                                                                 'slot->bones[BONE_LEFT_FOREARM].pos.y '
                                                                                 '= y = offY + (jetSki->position.y + '
                                                                                 'dy + k * jetSki->upDir.y);\n'),
                                                                                ('    z = '
                                                                                 'slot->bones[BONE_LEFT_FOREARM].pos.z '
                                                                                 '= offZ + (jetSki->position.z + dz + '
                                                                                 'k * jetSki->upDir.z);\n',
                                                                                 '    '
                                                                                 'slot->bones[BONE_LEFT_FOREARM].pos.z '
                                                                                 '= z = offZ + (jetSki->position.z + '
                                                                                 'dz + k * jetSki->upDir.z);\n'),
                                                                                ('    x = '
                                                                                 'slot->bones[BONE_RIGHT_FOREARM].pos.x '
                                                                                 '= offX + (jetSki->position.x + dx + '
                                                                                 'k * jetSki->upDir.x);\n',
                                                                                 '    '
                                                                                 'slot->bones[BONE_RIGHT_FOREARM].pos.x '
                                                                                 '= x = offX + (jetSki->position.x + '
                                                                                 'dx + k * jetSki->upDir.x);\n'),
                                                                                ('    y = '
                                                                                 'slot->bones[BONE_RIGHT_FOREARM].pos.y '
                                                                                 '= offY + (jetSki->position.y + dy + '
                                                                                 'k * jetSki->upDir.y);\n',
                                                                                 '    '
                                                                                 'slot->bones[BONE_RIGHT_FOREARM].pos.y '
                                                                                 '= y = offY + (jetSki->position.y + '
                                                                                 'dy + k * jetSki->upDir.y);\n'),
                                                                                ('    z = '
                                                                                 'slot->bones[BONE_RIGHT_FOREARM].pos.z '
                                                                                 '= offZ + (jetSki->position.z + dz + '
                                                                                 'k * jetSki->upDir.z);\n',
                                                                                 '    '
                                                                                 'slot->bones[BONE_RIGHT_FOREARM].pos.z '
                                                                                 '= z = offZ + (jetSki->position.z + '
                                                                                 'dz + k * jetSki->upDir.z);\n')],
 'stores as separate statements (both arms)': [('    f32 ex;\n', '    f32 x;\n    f32 y;\n    f32 z;\n    f32 ex;\n'),
                                               ('    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + '
                                                '(jetSki->position.x + dx + k * jetSki->upDir.x)) - '
                                                'slot->bones[BONE_LEFT_HAND].pos.x;\n',
                                                '    x = offX + (jetSki->position.x + dx + k * jetSki->upDir.x);\n'
                                                '    slot->bones[BONE_LEFT_FOREARM].pos.x = x;\n'
                                                '    ex = x - slot->bones[BONE_LEFT_HAND].pos.x;\n'),
                                               ('    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + '
                                                '(jetSki->position.y + dy + k * jetSki->upDir.y)) - '
                                                'slot->bones[BONE_LEFT_HAND].pos.y;\n',
                                                '    y = offY + (jetSki->position.y + dy + k * jetSki->upDir.y);\n'
                                                '    slot->bones[BONE_LEFT_FOREARM].pos.y = y;\n'
                                                '    ey = y - slot->bones[BONE_LEFT_HAND].pos.y;\n'),
                                               ('    ez = (slot->bones[BONE_LEFT_FOREARM].pos.z = offZ + '
                                                '(jetSki->position.z + dz + k * jetSki->upDir.z)) - '
                                                'slot->bones[BONE_LEFT_HAND].pos.z;\n',
                                                '    z = offZ + (jetSki->position.z + dz + k * jetSki->upDir.z);\n'
                                                '    slot->bones[BONE_LEFT_FOREARM].pos.z = z;\n'
                                                '    ez = z - slot->bones[BONE_LEFT_HAND].pos.z;\n'),
                                               ('    ex = (slot->bones[BONE_RIGHT_FOREARM].pos.x = offX + '
                                                '(jetSki->position.x + dx + k * jetSki->upDir.x)) - '
                                                'slot->bones[BONE_RIGHT_HAND].pos.x;\n',
                                                '    x = offX + (jetSki->position.x + dx + k * jetSki->upDir.x);\n'
                                                '    slot->bones[BONE_RIGHT_FOREARM].pos.x = x;\n'
                                                '    ex = x - slot->bones[BONE_RIGHT_HAND].pos.x;\n'),
                                               ('    ey = (slot->bones[BONE_RIGHT_FOREARM].pos.y = offY + '
                                                '(jetSki->position.y + dy + k * jetSki->upDir.y)) - '
                                                'slot->bones[BONE_RIGHT_HAND].pos.y;\n',
                                                '    y = offY + (jetSki->position.y + dy + k * jetSki->upDir.y);\n'
                                                '    slot->bones[BONE_RIGHT_FOREARM].pos.y = y;\n'
                                                '    ey = y - slot->bones[BONE_RIGHT_HAND].pos.y;\n'),
                                               ('    ez = (slot->bones[BONE_RIGHT_FOREARM].pos.z = offZ + '
                                                '(jetSki->position.z + dz + k * jetSki->upDir.z)) - '
                                                'slot->bones[BONE_RIGHT_HAND].pos.z;\n',
                                                '    z = offZ + (jetSki->position.z + dz + k * jetSki->upDir.z);\n'
                                                '    slot->bones[BONE_RIGHT_FOREARM].pos.z = z;\n'
                                                '    ez = z - slot->bones[BONE_RIGHT_HAND].pos.z;\n')],
 'stores chained into x/y/z (both arms)': [('    f32 ex;\n', '    f32 x;\n    f32 y;\n    f32 z;\n    f32 ex;\n'),
                                           ('    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + '
                                            '(jetSki->position.x + dx + k * jetSki->upDir.x)) - '
                                            'slot->bones[BONE_LEFT_HAND].pos.x;\n',
                                            '    x = slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x '
                                            '+ dx + k * jetSki->upDir.x);\n'
                                            '    ex = x - slot->bones[BONE_LEFT_HAND].pos.x;\n'),
                                           ('    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + '
                                            '(jetSki->position.y + dy + k * jetSki->upDir.y)) - '
                                            'slot->bones[BONE_LEFT_HAND].pos.y;\n',
                                            '    y = slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y '
                                            '+ dy + k * jetSki->upDir.y);\n'
                                            '    ey = y - slot->bones[BONE_LEFT_HAND].pos.y;\n'),
                                           ('    ez = (slot->bones[BONE_LEFT_FOREARM].pos.z = offZ + '
                                            '(jetSki->position.z + dz + k * jetSki->upDir.z)) - '
                                            'slot->bones[BONE_LEFT_HAND].pos.z;\n',
                                            '    z = slot->bones[BONE_LEFT_FOREARM].pos.z = offZ + (jetSki->position.z '
                                            '+ dz + k * jetSki->upDir.z);\n'
                                            '    ez = z - slot->bones[BONE_LEFT_HAND].pos.z;\n'),
                                           ('    ex = (slot->bones[BONE_RIGHT_FOREARM].pos.x = offX + '
                                            '(jetSki->position.x + dx + k * jetSki->upDir.x)) - '
                                            'slot->bones[BONE_RIGHT_HAND].pos.x;\n',
                                            '    x = slot->bones[BONE_RIGHT_FOREARM].pos.x = offX + '
                                            '(jetSki->position.x + dx + k * jetSki->upDir.x);\n'
                                            '    ex = x - slot->bones[BONE_RIGHT_HAND].pos.x;\n'),
                                           ('    ey = (slot->bones[BONE_RIGHT_FOREARM].pos.y = offY + '
                                            '(jetSki->position.y + dy + k * jetSki->upDir.y)) - '
                                            'slot->bones[BONE_RIGHT_HAND].pos.y;\n',
                                            '    y = slot->bones[BONE_RIGHT_FOREARM].pos.y = offY + '
                                            '(jetSki->position.y + dy + k * jetSki->upDir.y);\n'
                                            '    ey = y - slot->bones[BONE_RIGHT_HAND].pos.y;\n'),
                                           ('    ez = (slot->bones[BONE_RIGHT_FOREARM].pos.z = offZ + '
                                            '(jetSki->position.z + dz + k * jetSki->upDir.z)) - '
                                            'slot->bones[BONE_RIGHT_HAND].pos.z;\n',
                                            '    z = slot->bones[BONE_RIGHT_FOREARM].pos.z = offZ + '
                                            '(jetSki->position.z + dz + k * jetSki->upDir.z);\n'
                                            '    ez = z - slot->bones[BONE_RIGHT_HAND].pos.z;\n')],
 'stores as separate statements (left arm)': [('    f32 ex;\n', '    f32 x;\n    f32 y;\n    f32 z;\n    f32 ex;\n'),
                                              ('    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + '
                                               '(jetSki->position.x + dx + k * jetSki->upDir.x)) - '
                                               'slot->bones[BONE_LEFT_HAND].pos.x;\n',
                                               '    x = offX + (jetSki->position.x + dx + k * jetSki->upDir.x);\n'
                                               '    slot->bones[BONE_LEFT_FOREARM].pos.x = x;\n'
                                               '    ex = x - slot->bones[BONE_LEFT_HAND].pos.x;\n'),
                                              ('    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + '
                                               '(jetSki->position.y + dy + k * jetSki->upDir.y)) - '
                                               'slot->bones[BONE_LEFT_HAND].pos.y;\n',
                                               '    y = offY + (jetSki->position.y + dy + k * jetSki->upDir.y);\n'
                                               '    slot->bones[BONE_LEFT_FOREARM].pos.y = y;\n'
                                               '    ey = y - slot->bones[BONE_LEFT_HAND].pos.y;\n'),
                                              ('    ez = (slot->bones[BONE_LEFT_FOREARM].pos.z = offZ + '
                                               '(jetSki->position.z + dz + k * jetSki->upDir.z)) - '
                                               'slot->bones[BONE_LEFT_HAND].pos.z;\n',
                                               '    z = offZ + (jetSki->position.z + dz + k * jetSki->upDir.z);\n'
                                               '    slot->bones[BONE_LEFT_FOREARM].pos.z = z;\n'
                                               '    ez = z - slot->bones[BONE_LEFT_HAND].pos.z;\n')],
 'k reused for the squared length and the distance': [('    if (ex * ex + ey * ey + ez * ez > (DIMS.forearmLength + '
                                                       'DIMS.upperArmLength) * (DIMS.forearmLength + '
                                                       'DIMS.upperArmLength)) {\n'
                                                       '        dist = sqrtf(ex * ex + ey * ey + ez * ez);\n'
                                                       '        scale = (DIMS.forearmLength + DIMS.upperArmLength) / '
                                                       'dist;\n',
                                                       '    k = ex * ex + ey * ey + ez * ez;\n'
                                                       '    if (k > (DIMS.forearmLength + DIMS.upperArmLength) * '
                                                       '(DIMS.forearmLength + DIMS.upperArmLength)) {\n'
                                                       '        k = sqrtf(k);\n'
                                                       '        scale = (DIMS.forearmLength + DIMS.upperArmLength) / '
                                                       'k;\n'),
                                                      ('    if (ex * ex + ey * ey + ez * ez > (DIMS.forearmLength + '
                                                       'DIMS.upperArmLength) * (DIMS.forearmLength + '
                                                       'DIMS.upperArmLength)) {\n'
                                                       '        dist = sqrtf(ex * ex + ey * ey + ez * ez);\n'
                                                       '        scale = (DIMS.forearmLength + DIMS.upperArmLength) / '
                                                       'dist;\n',
                                                       '    k = ex * ex + ey * ey + ez * ez;\n'
                                                       '    if (k > (DIMS.forearmLength + DIMS.upperArmLength) * '
                                                       '(DIMS.forearmLength + DIMS.upperArmLength)) {\n'
                                                       '        k = sqrtf(k);\n'
                                                       '        scale = (DIMS.forearmLength + DIMS.upperArmLength) / '
                                                       'k;\n')],
 'distSq local': [('    f32 dist;\n', '    f32 dist;\n    f32 distSq;\n'),
                  ('    if (ex * ex + ey * ey + ez * ez > (DIMS.forearmLength + DIMS.upperArmLength) * '
                   '(DIMS.forearmLength + DIMS.upperArmLength)) {\n'
                   '        dist = sqrtf(ex * ex + ey * ey + ez * ez);\n'
                   '        scale = (DIMS.forearmLength + DIMS.upperArmLength) / dist;\n',
                   '    distSq = ex * ex + ey * ey + ez * ez;\n'
                   '    if (distSq > (DIMS.forearmLength + DIMS.upperArmLength) * (DIMS.forearmLength + '
                   'DIMS.upperArmLength)) {\n'
                   '        dist = sqrtf(distSq);\n'
                   '        scale = (DIMS.forearmLength + DIMS.upperArmLength) / dist;\n'),
                  ('    if (ex * ex + ey * ey + ez * ez > (DIMS.forearmLength + DIMS.upperArmLength) * '
                   '(DIMS.forearmLength + DIMS.upperArmLength)) {\n'
                   '        dist = sqrtf(ex * ex + ey * ey + ez * ez);\n'
                   '        scale = (DIMS.forearmLength + DIMS.upperArmLength) / dist;\n',
                   '    distSq = ex * ex + ey * ey + ez * ez;\n'
                   '    if (distSq > (DIMS.forearmLength + DIMS.upperArmLength) * (DIMS.forearmLength + '
                   'DIMS.upperArmLength)) {\n'
                   '        dist = sqrtf(distSq);\n'
                   '        scale = (DIMS.forearmLength + DIMS.upperArmLength) / dist;\n')],
 'dist declared last': [('    BoneFrame* hand;\n    f32 dist;\n', '    BoneFrame* hand;\n'),
                        ('    f32 range;\n', '    f32 range;\n    f32 dist;\n')],
 'no dist (scale = r / sqrtf)': [('    BoneFrame* hand;\n    f32 dist;\n', '    BoneFrame* hand;\n'),
                                 ('    if (ex * ex + ey * ey + ez * ez > (DIMS.forearmLength + DIMS.upperArmLength) * '
                                  '(DIMS.forearmLength + DIMS.upperArmLength)) {\n'
                                  '        dist = sqrtf(ex * ex + ey * ey + ez * ez);\n'
                                  '        scale = (DIMS.forearmLength + DIMS.upperArmLength) / dist;\n',
                                  '    if (ex * ex + ey * ey + ez * ez > (DIMS.forearmLength + DIMS.upperArmLength) * '
                                  '(DIMS.forearmLength + DIMS.upperArmLength)) {\n'
                                  '        scale = (DIMS.forearmLength + DIMS.upperArmLength) / sqrtf(ex * ex + ey * '
                                  'ey + ez * ez);\n'),
                                 ('    if (ex * ex + ey * ey + ez * ez > (DIMS.forearmLength + DIMS.upperArmLength) * '
                                  '(DIMS.forearmLength + DIMS.upperArmLength)) {\n'
                                  '        dist = sqrtf(ex * ex + ey * ey + ez * ez);\n'
                                  '        scale = (DIMS.forearmLength + DIMS.upperArmLength) / dist;\n',
                                  '    if (ex * ex + ey * ey + ez * ez > (DIMS.forearmLength + DIMS.upperArmLength) * '
                                  '(DIMS.forearmLength + DIMS.upperArmLength)) {\n'
                                  '        scale = (DIMS.forearmLength + DIMS.upperArmLength) / sqrtf(ex * ex + ey * '
                                  'ey + ez * ez);\n')],
 'slip lean print at the end': [('    return nextFrame;\n}\n\ns32 BuildHeelClickerPose',
                                 '    DEBUG_PRINT("slip lean %f\\n", HandstandSlipLean[playerId]);\n'
                                 '    return nextFrame;\n'
                                 '}\n'
                                 '\n'
                                 's32 BuildHeelClickerPose')],
 'D K H0 L H1': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'D K H0 H1 L': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'D K L H0 H1': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'D K L H1 H0': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'D K H1 H0 L': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'D K H1 L H0': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'D H0 K L H1': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'D H0 K H1 L': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'D H0 L K H1': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'D H0 L H1 K': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'D H0 H1 K L': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'D L K H0 H1': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'D L K H1 H0': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'D L H0 K H1': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'D L H0 H1 K': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'D L H1 K H0': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'D L H1 H0 K': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'D H1 K H0 L': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'D H1 K L H0': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'D H1 H0 K L': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'D H1 H0 L K': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'D H1 L K H0': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'D H1 L H0 K': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'H0 D K L H1': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'H0 D K H1 L': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'H0 D L K H1': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'H0 D L H1 K': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'H0 D H1 K L': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'H0 D H1 L K': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'H0 L D K H1': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'H0 L D H1 K': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'H0 L H1 D K': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'H0 H1 D K L': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'H0 H1 D L K': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'H0 H1 L D K': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'L D K H0 H1': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'L D K H1 H0': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'L D H0 K H1': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'L D H1 K H0': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'L D H1 H0 K': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'L H0 D K H1': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'L H0 D H1 K': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'L H0 H1 D K': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'L H1 D K H0': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'L H1 D H0 K': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'L H1 H0 D K': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'H1 D K H0 L': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'H1 D K L H0': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'H1 D H0 K L': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'H1 D H0 L K': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'H1 D L K H0': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'H1 D L H0 K': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'H1 H0 D K L': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'H1 H0 D L K': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'H1 H0 L D K': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'H1 L D K H0': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'H1 L D H0 K': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'H1 L H0 D K': [('    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n',
                  '    shoulder = &slot->bones[BONE_RIGHT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_RIGHT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_RIGHT_HAND];\n'
                  '    hint1x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint1y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint1z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    lean = jetSki->sideSlipMaybe * HandstandSlipLean[jetSki->character];\n'
                  '    offX = lean * jetSki->leftDir.x;\n'
                  '    offY = lean * jetSki->leftDir.y;\n'
                  '    offZ = lean * jetSki->leftDir.z;\n'
                  '    shoulder = &slot->bones[BONE_LEFT_UPPER_ARM];\n'
                  '    elbow = &slot->bones[BONE_LEFT_FOREARM];\n'
                  '    hand = &slot->bones[BONE_LEFT_HAND];\n'
                  '    hint0x = elbow->pos.x - 0.5 * (shoulder->pos.x + hand->pos.x);\n'
                  '    hint0y = elbow->pos.y - 0.5 * (shoulder->pos.y + hand->pos.y);\n'
                  '    hint0z = elbow->pos.z - 0.5 * (shoulder->pos.z + hand->pos.z);\n'
                  '    dx = slot->bones[BONE_LEFT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                  '    dy = slot->bones[BONE_LEFT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                  '    dz = slot->bones[BONE_LEFT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                  '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                  'jetSki->upDir.z);\n'
                  '    ex = (slot->bones[BONE_LEFT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                  'jetSki->upDir.x)) - slot->bones[BONE_LEFT_HAND].pos.x;\n'
                  '    ey = (slot->bones[BONE_LEFT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                  'jetSki->upDir.y)) - slot->bones[BONE_LEFT_HAND].pos.y;\n')],
 'J, S decl after animData, J then S assigned (S via jetSki)': [('    JetSki* jetSki = &JetSkis[playerId];\n', ''),
                                                                ('    s32 skeleton = '
                                                                 'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                                 ''),
                                                                ('    AnimData* animData;\n',
                                                                 '    AnimData* animData;\n'
                                                                 '    JetSki* jetSki;\n'
                                                                 '    s32 skeleton;\n'),
                                                                ('\n    if (anim >= 26) {',
                                                                 '\n'
                                                                 '    jetSki = &JetSkis[playerId];\n'
                                                                 '    skeleton = '
                                                                 'jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                                                                 '    if (anim >= 26) {')],
 'J, S decl after animData, J then S assigned (S via JetSkis)': [('    JetSki* jetSki = &JetSkis[playerId];\n', ''),
                                                                 ('    s32 skeleton = '
                                                                  'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                                  ''),
                                                                 ('    AnimData* animData;\n',
                                                                  '    AnimData* animData;\n'
                                                                  '    JetSki* jetSki;\n'
                                                                  '    s32 skeleton;\n'),
                                                                 ('\n    if (anim >= 26) {',
                                                                  '\n'
                                                                  '    jetSki = &JetSkis[playerId];\n'
                                                                  '    skeleton = '
                                                                  'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                                                  '    if (anim >= 26) {')],
 'J, S decl after track, J then S assigned (S via jetSki)': [('    JetSki* jetSki = &JetSkis[playerId];\n', ''),
                                                             ('    s32 skeleton = '
                                                              'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                              ''),
                                                             ('    AnimTrack* track;\n',
                                                              '    AnimTrack* track;\n'
                                                              '    JetSki* jetSki;\n'
                                                              '    s32 skeleton;\n'),
                                                             ('\n    if (anim >= 26) {',
                                                              '\n'
                                                              '    jetSki = &JetSkis[playerId];\n'
                                                              '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                                                              '    if (anim >= 26) {')],
 'J, S decl after track, J then S assigned (S via JetSkis)': [('    JetSki* jetSki = &JetSkis[playerId];\n', ''),
                                                              ('    s32 skeleton = '
                                                               'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                               ''),
                                                              ('    AnimTrack* track;\n',
                                                               '    AnimTrack* track;\n'
                                                               '    JetSki* jetSki;\n'
                                                               '    s32 skeleton;\n'),
                                                              ('\n    if (anim >= 26) {',
                                                               '\n'
                                                               '    jetSki = &JetSkis[playerId];\n'
                                                               '    skeleton = '
                                                               'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                                               '    if (anim >= 26) {')],
 'J decl after handstand, assigned first': [('    JetSki* jetSki = &JetSkis[playerId];\n', ''),
                                            ('    PoseSlot* handstand = &HandstandPoseSlot;\n',
                                             '    PoseSlot* handstand = &HandstandPoseSlot;\n    JetSki* jetSki;\n'),
                                            ('\n    if (anim >= 26) {',
                                             '\n    jetSki = &JetSkis[playerId];\n    if (anim >= 26) {')],
 'J, S decl after handstand, J then S assigned (S via jetSki)': [('    JetSki* jetSki = &JetSkis[playerId];\n', ''),
                                                                 ('    s32 skeleton = '
                                                                  'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                                  ''),
                                                                 ('    PoseSlot* handstand = &HandstandPoseSlot;\n',
                                                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                                                  '    JetSki* jetSki;\n'
                                                                  '    s32 skeleton;\n'),
                                                                 ('\n    if (anim >= 26) {',
                                                                  '\n'
                                                                  '    jetSki = &JetSkis[playerId];\n'
                                                                  '    skeleton = '
                                                                  'jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                                                                  '    if (anim >= 26) {')],
 'J, S decl after handstand, J then S assigned (S via JetSkis)': [('    JetSki* jetSki = &JetSkis[playerId];\n', ''),
                                                                  ('    s32 skeleton = '
                                                                   'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                                   ''),
                                                                  ('    PoseSlot* handstand = &HandstandPoseSlot;\n',
                                                                   '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                                                   '    JetSki* jetSki;\n'
                                                                   '    s32 skeleton;\n'),
                                                                  ('\n    if (anim >= 26) {',
                                                                   '\n'
                                                                   '    jetSki = &JetSkis[playerId];\n'
                                                                   '    skeleton = '
                                                                   'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                                                   '    if (anim >= 26) {')],
 'J, S decl after nextFrame, J then S assigned (S via jetSki)': [('    JetSki* jetSki = &JetSkis[playerId];\n', ''),
                                                                 ('    s32 skeleton = '
                                                                  'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                                  ''),
                                                                 ('    s32 nextFrame;\n',
                                                                  '    s32 nextFrame;\n'
                                                                  '    JetSki* jetSki;\n'
                                                                  '    s32 skeleton;\n'),
                                                                 ('\n    if (anim >= 26) {',
                                                                  '\n'
                                                                  '    jetSki = &JetSkis[playerId];\n'
                                                                  '    skeleton = '
                                                                  'jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                                                                  '    if (anim >= 26) {')],
 'J, S decl after nextFrame, J then S assigned (S via JetSkis)': [('    JetSki* jetSki = &JetSkis[playerId];\n', ''),
                                                                  ('    s32 skeleton = '
                                                                   'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                                   ''),
                                                                  ('    s32 nextFrame;\n',
                                                                   '    s32 nextFrame;\n'
                                                                   '    JetSki* jetSki;\n'
                                                                   '    s32 skeleton;\n'),
                                                                  ('\n    if (anim >= 26) {',
                                                                   '\n'
                                                                   '    jetSki = &JetSkis[playerId];\n'
                                                                   '    skeleton = '
                                                                   'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                                                   '    if (anim >= 26) {')],
 'J, S decl after i, J then S assigned (S via jetSki)': [('    JetSki* jetSki = &JetSkis[playerId];\n', ''),
                                                         ('    s32 skeleton = '
                                                          'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                          ''),
                                                         ('    s32 i;\n',
                                                          '    s32 i;\n    JetSki* jetSki;\n    s32 skeleton;\n'),
                                                         ('\n    if (anim >= 26) {',
                                                          '\n'
                                                          '    jetSki = &JetSkis[playerId];\n'
                                                          '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                                                          '    if (anim >= 26) {')],
 'J, S decl after i, J then S assigned (S via JetSkis)': [('    JetSki* jetSki = &JetSkis[playerId];\n', ''),
                                                          ('    s32 skeleton = '
                                                           'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                           ''),
                                                          ('    s32 i;\n',
                                                           '    s32 i;\n    JetSki* jetSki;\n    s32 skeleton;\n'),
                                                          ('\n    if (anim >= 26) {',
                                                           '\n'
                                                           '    jetSki = &JetSkis[playerId];\n'
                                                           '    skeleton = '
                                                           'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                                           '    if (anim >= 26) {')],
 'J decl after id, assigned first': [('    JetSki* jetSki = &JetSkis[playerId];\n', ''),
                                     ('    s32 id;\n', '    s32 id;\n    JetSki* jetSki;\n'),
                                     ('\n    if (anim >= 26) {',
                                      '\n    jetSki = &JetSkis[playerId];\n    if (anim >= 26) {')],
 'J, S decl after id, J then S assigned (S via jetSki)': [('    JetSki* jetSki = &JetSkis[playerId];\n', ''),
                                                          ('    s32 skeleton = '
                                                           'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                           ''),
                                                          ('    s32 id;\n',
                                                           '    s32 id;\n    JetSki* jetSki;\n    s32 skeleton;\n'),
                                                          ('\n    if (anim >= 26) {',
                                                           '\n'
                                                           '    jetSki = &JetSkis[playerId];\n'
                                                           '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                                                           '    if (anim >= 26) {')],
 'J, S decl after id, J then S assigned (S via JetSkis)': [('    JetSki* jetSki = &JetSkis[playerId];\n', ''),
                                                           ('    s32 skeleton = '
                                                            'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                            ''),
                                                           ('    s32 id;\n',
                                                            '    s32 id;\n    JetSki* jetSki;\n    s32 skeleton;\n'),
                                                           ('\n    if (anim >= 26) {',
                                                            '\n'
                                                            '    jetSki = &JetSkis[playerId];\n'
                                                            '    skeleton = '
                                                            'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                                            '    if (anim >= 26) {')],
 'J decl after animFrame, assigned first': [('    JetSki* jetSki = &JetSkis[playerId];\n', ''),
                                            ('    AnimFrame* animFrame;\n',
                                             '    AnimFrame* animFrame;\n    JetSki* jetSki;\n'),
                                            ('\n    if (anim >= 26) {',
                                             '\n    jetSki = &JetSkis[playerId];\n    if (anim >= 26) {')],
 'J, S decl after animFrame, J then S assigned (S via jetSki)': [('    JetSki* jetSki = &JetSkis[playerId];\n', ''),
                                                                 ('    s32 skeleton = '
                                                                  'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                                  ''),
                                                                 ('    AnimFrame* animFrame;\n',
                                                                  '    AnimFrame* animFrame;\n'
                                                                  '    JetSki* jetSki;\n'
                                                                  '    s32 skeleton;\n'),
                                                                 ('\n    if (anim >= 26) {',
                                                                  '\n'
                                                                  '    jetSki = &JetSkis[playerId];\n'
                                                                  '    skeleton = '
                                                                  'jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                                                                  '    if (anim >= 26) {')],
 'J, S decl after animFrame, J then S assigned (S via JetSkis)': [('    JetSki* jetSki = &JetSkis[playerId];\n', ''),
                                                                  ('    s32 skeleton = '
                                                                   'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                                   ''),
                                                                  ('    AnimFrame* animFrame;\n',
                                                                   '    AnimFrame* animFrame;\n'
                                                                   '    JetSki* jetSki;\n'
                                                                   '    s32 skeleton;\n'),
                                                                  ('\n    if (anim >= 26) {',
                                                                   '\n'
                                                                   '    jetSki = &JetSkis[playerId];\n'
                                                                   '    skeleton = '
                                                                   'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                                                   '    if (anim >= 26) {')],
 'between | J after animData | print': [('    JetSki* jetSki = &JetSkis[playerId];\n', ''),
                                        ('    AnimData* animData;\n', '    AnimData* animData;\n    JetSki* jetSki;\n'),
                                        ('\n    if (anim >= 26) {',
                                         '\n    jetSki = &JetSkis[playerId];\n    if (anim >= 26) {'),
                                        ('    return nextFrame;\n}\n\ns32 BuildHeelClickerPose',
                                         '    DEBUG_PRINT("slip lean %f\\n", HandstandSlipLean[playerId]);\n'
                                         '    return nextFrame;\n'
                                         '}\n'
                                         '\n'
                                         's32 BuildHeelClickerPose')],
 'between | J+init after animData | print': [('    JetSki* jetSki = &JetSkis[playerId];\n', ''),
                                             ('    AnimData* animData;\n',
                                              '    AnimData* animData;\n    JetSki* jetSki = &JetSkis[playerId];\n'),
                                             ('    return nextFrame;\n}\n\ns32 BuildHeelClickerPose',
                                              '    DEBUG_PRINT("slip lean %f\\n", HandstandSlipLean[playerId]);\n'
                                              '    return nextFrame;\n'
                                              '}\n'
                                              '\n'
                                              's32 BuildHeelClickerPose')],
 'S first no init, J+init after animData, S = via jetSki': [('    JetSki* jetSki = &JetSkis[playerId];\n', ''),
                                                            ('    s32 skeleton = '
                                                             'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                             '    s32 skeleton;\n'),
                                                            ('    AnimData* animData;\n',
                                                             '    AnimData* animData;\n'
                                                             '    JetSki* jetSki = &JetSkis[playerId];\n'),
                                                            ('\n    if (anim >= 26) {',
                                                             '\n'
                                                             '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                                                             '    if (anim >= 26) {')],
 'S first no init, J+init after animData, S = via JetSkis': [('    JetSki* jetSki = &JetSkis[playerId];\n', ''),
                                                             ('    s32 skeleton = '
                                                              'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                              '    s32 skeleton;\n'),
                                                             ('    AnimData* animData;\n',
                                                              '    AnimData* animData;\n'
                                                              '    JetSki* jetSki = &JetSkis[playerId];\n'),
                                                             ('\n    if (anim >= 26) {',
                                                              '\n'
                                                              '    skeleton = '
                                                              'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                                              '    if (anim >= 26) {')],
 'S first no init, J+init after track, S = via jetSki': [('    JetSki* jetSki = &JetSkis[playerId];\n', ''),
                                                         ('    s32 skeleton = '
                                                          'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                          '    s32 skeleton;\n'),
                                                         ('    AnimTrack* track;\n',
                                                          '    AnimTrack* track;\n'
                                                          '    JetSki* jetSki = &JetSkis[playerId];\n'),
                                                         ('\n    if (anim >= 26) {',
                                                          '\n'
                                                          '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                                                          '    if (anim >= 26) {')],
 'S first no init, J+init after track, S = via JetSkis': [('    JetSki* jetSki = &JetSkis[playerId];\n', ''),
                                                          ('    s32 skeleton = '
                                                           'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                           '    s32 skeleton;\n'),
                                                          ('    AnimTrack* track;\n',
                                                           '    AnimTrack* track;\n'
                                                           '    JetSki* jetSki = &JetSkis[playerId];\n'),
                                                          ('\n    if (anim >= 26) {',
                                                           '\n'
                                                           '    skeleton = '
                                                           'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                                           '    if (anim >= 26) {')],
 'S first no init, J+init after nextFrame, S = via jetSki': [('    JetSki* jetSki = &JetSkis[playerId];\n', ''),
                                                             ('    s32 skeleton = '
                                                              'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                              '    s32 skeleton;\n'),
                                                             ('    s32 nextFrame;\n',
                                                              '    s32 nextFrame;\n'
                                                              '    JetSki* jetSki = &JetSkis[playerId];\n'),
                                                             ('\n    if (anim >= 26) {',
                                                              '\n'
                                                              '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                                                              '    if (anim >= 26) {')],
 'S first no init, J+init after nextFrame, S = via JetSkis': [('    JetSki* jetSki = &JetSkis[playerId];\n', ''),
                                                              ('    s32 skeleton = '
                                                               'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                               '    s32 skeleton;\n'),
                                                              ('    s32 nextFrame;\n',
                                                               '    s32 nextFrame;\n'
                                                               '    JetSki* jetSki = &JetSkis[playerId];\n'),
                                                              ('\n    if (anim >= 26) {',
                                                               '\n'
                                                               '    skeleton = '
                                                               'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                                               '    if (anim >= 26) {')],
 'S first no init, J+init after handstand, S = via jetSki': [('    JetSki* jetSki = &JetSkis[playerId];\n', ''),
                                                             ('    s32 skeleton = '
                                                              'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                              '    s32 skeleton;\n'),
                                                             ('    PoseSlot* handstand = &HandstandPoseSlot;\n',
                                                              '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                                              '    JetSki* jetSki = &JetSkis[playerId];\n'),
                                                             ('\n    if (anim >= 26) {',
                                                              '\n'
                                                              '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                                                              '    if (anim >= 26) {')],
 'S first no init, J after handstand, J then S assigned via jetSki': [('    JetSki* jetSki = &JetSkis[playerId];\n',
                                                                       ''),
                                                                      ('    s32 skeleton = '
                                                                       'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                                       '    s32 skeleton;\n'),
                                                                      ('    PoseSlot* handstand = '
                                                                       '&HandstandPoseSlot;\n',
                                                                       '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                                                       '    JetSki* jetSki;\n'),
                                                                      ('\n    if (anim >= 26) {',
                                                                       '\n'
                                                                       '    jetSki = &JetSkis[playerId];\n'
                                                                       '    skeleton = '
                                                                       'jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                                                                       '    if (anim >= 26) {')],
 'S first no init, J+init after handstand, S = via JetSkis': [('    JetSki* jetSki = &JetSkis[playerId];\n', ''),
                                                              ('    s32 skeleton = '
                                                               'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                               '    s32 skeleton;\n'),
                                                              ('    PoseSlot* handstand = &HandstandPoseSlot;\n',
                                                               '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                                               '    JetSki* jetSki = &JetSkis[playerId];\n'),
                                                              ('\n    if (anim >= 26) {',
                                                               '\n'
                                                               '    skeleton = '
                                                               'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                                               '    if (anim >= 26) {')],
 'S first no init, J after handstand, J then S assigned via JetSkis': [('    JetSki* jetSki = &JetSkis[playerId];\n',
                                                                        ''),
                                                                       ('    s32 skeleton = '
                                                                        'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                                        '    s32 skeleton;\n'),
                                                                       ('    PoseSlot* handstand = '
                                                                        '&HandstandPoseSlot;\n',
                                                                        '    PoseSlot* handstand = '
                                                                        '&HandstandPoseSlot;\n'
                                                                        '    JetSki* jetSki;\n'),
                                                                       ('\n    if (anim >= 26) {',
                                                                        '\n'
                                                                        '    jetSki = &JetSkis[playerId];\n'
                                                                        '    skeleton = '
                                                                        'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                                                        '    if (anim >= 26) {')],
 'S first no init, J+init after id, S = via jetSki': [('    JetSki* jetSki = &JetSkis[playerId];\n', ''),
                                                      ('    s32 skeleton = '
                                                       'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                       '    s32 skeleton;\n'),
                                                      ('    s32 id;\n',
                                                       '    s32 id;\n    JetSki* jetSki = &JetSkis[playerId];\n'),
                                                      ('\n    if (anim >= 26) {',
                                                       '\n'
                                                       '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                                                       '    if (anim >= 26) {')],
 'S first no init, J after id, J then S assigned via jetSki': [('    JetSki* jetSki = &JetSkis[playerId];\n', ''),
                                                               ('    s32 skeleton = '
                                                                'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                                '    s32 skeleton;\n'),
                                                               ('    s32 id;\n', '    s32 id;\n    JetSki* jetSki;\n'),
                                                               ('\n    if (anim >= 26) {',
                                                                '\n'
                                                                '    jetSki = &JetSkis[playerId];\n'
                                                                '    skeleton = '
                                                                'jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                                                                '    if (anim >= 26) {')],
 'S first no init, J+init after id, S = via JetSkis': [('    JetSki* jetSki = &JetSkis[playerId];\n', ''),
                                                       ('    s32 skeleton = '
                                                        'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                        '    s32 skeleton;\n'),
                                                       ('    s32 id;\n',
                                                        '    s32 id;\n    JetSki* jetSki = &JetSkis[playerId];\n'),
                                                       ('\n    if (anim >= 26) {',
                                                        '\n'
                                                        '    skeleton = '
                                                        'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                                        '    if (anim >= 26) {')],
 'S first no init, J after id, J then S assigned via JetSkis': [('    JetSki* jetSki = &JetSkis[playerId];\n', ''),
                                                                ('    s32 skeleton = '
                                                                 'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                                 '    s32 skeleton;\n'),
                                                                ('    s32 id;\n', '    s32 id;\n    JetSki* jetSki;\n'),
                                                                ('\n    if (anim >= 26) {',
                                                                 '\n'
                                                                 '    jetSki = &JetSkis[playerId];\n'
                                                                 '    skeleton = '
                                                                 'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                                                 '    if (anim >= 26) {')],
 '2026-12-16 no jetSki local': [('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                 '    JetSki* jetSki = &JetSkis[playerId];\n',
                                 '#define jetSki (&JetSkis[playerId])\n'
                                 's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'),
                                ('s32 BuildHeelClickerPose(', '#undef jetSki\ns32 BuildHeelClickerPose(')],
 '2026-12-16 no jetSki local, skel via': [('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 '
                                           'frame) {\n'
                                           '    JetSki* jetSki = &JetSkis[playerId];\n'
                                           '    s32 skeleton = JetSkis[playerId].e00',
                                           '#define jetSki (&JetSkis[playerId])\n'
                                           's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 '
                                           'frame) {\n'
                                           '    s32 skeleton = jetSki->e00'),
                                          ('s32 BuildHeelClickerPose(', '#undef jetSki\ns32 BuildHeelClickerPose(')],
 '2026-12-16 J after animData, S after track': [('    JetSki* jetSki = &JetSkis[playerId];\n'
                                                 '    s32 skeleton = '
                                                 'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                 ''),
                                                ('    AnimData* animData;\n',
                                                 '    AnimData* animData;\n    JetSki* jetSki = &JetSkis[playerId];\n'),
                                                ('    AnimTrack* track;\n',
                                                 '    AnimTrack* track;\n'
                                                 '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n')],
 '2026-12-16 J after animData, S after animFrame': [('    JetSki* jetSki = &JetSkis[playerId];\n'
                                                     '    s32 skeleton = '
                                                     'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                     ''),
                                                    ('    AnimData* animData;\n',
                                                     '    AnimData* animData;\n'
                                                     '    JetSki* jetSki = &JetSkis[playerId];\n'),
                                                    ('    AnimFrame* animFrame;\n',
                                                     '    AnimFrame* animFrame;\n'
                                                     '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n')],
 '2026-12-16 J after animData, S after nextFrame': [('    JetSki* jetSki = &JetSkis[playerId];\n'
                                                     '    s32 skeleton = '
                                                     'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                     ''),
                                                    ('    AnimData* animData;\n',
                                                     '    AnimData* animData;\n'
                                                     '    JetSki* jetSki = &JetSkis[playerId];\n'),
                                                    ('    s32 nextFrame;\n',
                                                     '    s32 nextFrame;\n'
                                                     '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n')],
 '2026-12-16 J after animData, S after i': [('    JetSki* jetSki = &JetSkis[playerId];\n'
                                             '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                             ''),
                                            ('    AnimData* animData;\n',
                                             '    AnimData* animData;\n    JetSki* jetSki = &JetSkis[playerId];\n'),
                                            ('    s32 i;\n',
                                             '    s32 i;\n'
                                             '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n')],
 '2026-12-16 J after animData, S after id': [('    JetSki* jetSki = &JetSkis[playerId];\n'
                                              '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                              ''),
                                             ('    AnimData* animData;\n',
                                              '    AnimData* animData;\n    JetSki* jetSki = &JetSkis[playerId];\n'),
                                             ('    s32 id;\n',
                                              '    s32 id;\n'
                                              '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n')],
 '2026-12-16 J after track, S after animFrame': [('    JetSki* jetSki = &JetSkis[playerId];\n'
                                                  '    s32 skeleton = '
                                                  'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                  ''),
                                                 ('    AnimTrack* track;\n',
                                                  '    AnimTrack* track;\n    JetSki* jetSki = &JetSkis[playerId];\n'),
                                                 ('    AnimFrame* animFrame;\n',
                                                  '    AnimFrame* animFrame;\n'
                                                  '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n')],
 '2026-12-16 J after track, S after nextFrame': [('    JetSki* jetSki = &JetSkis[playerId];\n'
                                                  '    s32 skeleton = '
                                                  'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                  ''),
                                                 ('    AnimTrack* track;\n',
                                                  '    AnimTrack* track;\n    JetSki* jetSki = &JetSkis[playerId];\n'),
                                                 ('    s32 nextFrame;\n',
                                                  '    s32 nextFrame;\n'
                                                  '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n')],
 '2026-12-16 J after track, S after i': [('    JetSki* jetSki = &JetSkis[playerId];\n'
                                          '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                          ''),
                                         ('    AnimTrack* track;\n',
                                          '    AnimTrack* track;\n    JetSki* jetSki = &JetSkis[playerId];\n'),
                                         ('    s32 i;\n',
                                          '    s32 i;\n    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n')],
 '2026-12-16 J after track, S after id': [('    JetSki* jetSki = &JetSkis[playerId];\n'
                                           '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                           ''),
                                          ('    AnimTrack* track;\n',
                                           '    AnimTrack* track;\n    JetSki* jetSki = &JetSkis[playerId];\n'),
                                          ('    s32 id;\n',
                                           '    s32 id;\n    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n')],
 '2026-12-16 J after animFrame, S after nextFrame': [('    JetSki* jetSki = &JetSkis[playerId];\n'
                                                      '    s32 skeleton = '
                                                      'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                      ''),
                                                     ('    AnimFrame* animFrame;\n',
                                                      '    AnimFrame* animFrame;\n'
                                                      '    JetSki* jetSki = &JetSkis[playerId];\n'),
                                                     ('    s32 nextFrame;\n',
                                                      '    s32 nextFrame;\n'
                                                      '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n')],
 '2026-12-16 J after animFrame, S after i': [('    JetSki* jetSki = &JetSkis[playerId];\n'
                                              '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                              ''),
                                             ('    AnimFrame* animFrame;\n',
                                              '    AnimFrame* animFrame;\n    JetSki* jetSki = &JetSkis[playerId];\n'),
                                             ('    s32 i;\n',
                                              '    s32 i;\n'
                                              '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n')],
 '2026-12-16 J after animFrame, S after id': [('    JetSki* jetSki = &JetSkis[playerId];\n'
                                               '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                               ''),
                                              ('    AnimFrame* animFrame;\n',
                                               '    AnimFrame* animFrame;\n    JetSki* jetSki = &JetSkis[playerId];\n'),
                                              ('    s32 id;\n',
                                               '    s32 id;\n'
                                               '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n')],
 '2026-12-16 J after nextFrame, S after i': [('    JetSki* jetSki = &JetSkis[playerId];\n'
                                              '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                              ''),
                                             ('    s32 nextFrame;\n',
                                              '    s32 nextFrame;\n    JetSki* jetSki = &JetSkis[playerId];\n'),
                                             ('    s32 i;\n',
                                              '    s32 i;\n'
                                              '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n')],
 '2026-12-16 J after nextFrame, S after id': [('    JetSki* jetSki = &JetSkis[playerId];\n'
                                               '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                               ''),
                                              ('    s32 nextFrame;\n',
                                               '    s32 nextFrame;\n    JetSki* jetSki = &JetSkis[playerId];\n'),
                                              ('    s32 id;\n',
                                               '    s32 id;\n'
                                               '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n')],
 '2026-12-16 J after i, S after id': [('    JetSki* jetSki = &JetSkis[playerId];\n'
                                       '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                       ''),
                                      ('    s32 i;\n', '    s32 i;\n    JetSki* jetSki = &JetSkis[playerId];\n'),
                                      ('    s32 id;\n',
                                       '    s32 id;\n    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n')],
 '2026-12-16 S first, J+init after range, S = jetSki-> stmt': [('    JetSki* jetSki = &JetSkis[playerId];\n'
                                                                '    s32 skeleton = '
                                                                'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                                '    s32 skeleton;\n'),
                                                               ('    f32 range;\n',
                                                                '    f32 range;\n'
                                                                '    JetSki* jetSki = &JetSkis[playerId];\n'),
                                                               ('    if (anim >= 26) {\n'
                                                                '        return -1;\n'
                                                                '    }\n'
                                                                '    animData = RiderAnimSets',
                                                                '    skeleton = '
                                                                'jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                                                                '    if (anim >= 26) {\n'
                                                                '        return -1;\n'
                                                                '    }\n'
                                                                '    animData = RiderAnimSets')],
 '2026-12-16 S first, J after range, both stmts, S = jetSki->': [('    JetSki* jetSki = &JetSkis[playerId];\n'
                                                                  '    s32 skeleton = '
                                                                  'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                                  '    s32 skeleton;\n'),
                                                                 ('    f32 range;\n',
                                                                  '    f32 range;\n    JetSki* jetSki;\n'),
                                                                 ('    if (anim >= 26) {\n'
                                                                  '        return -1;\n'
                                                                  '    }\n'
                                                                  '    animData = RiderAnimSets',
                                                                  '    jetSki = &JetSkis[playerId];\n'
                                                                  '    skeleton = '
                                                                  'jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                                                                  '    if (anim >= 26) {\n'
                                                                  '        return -1;\n'
                                                                  '    }\n'
                                                                  '    animData = RiderAnimSets')],
 '2026-12-16 S first, J+init after range, S = JetSkis[playerId]. stmt': [('    JetSki* jetSki = &JetSkis[playerId];\n'
                                                                          '    s32 skeleton = '
                                                                          'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                                          '    s32 skeleton;\n'),
                                                                         ('    f32 range;\n',
                                                                          '    f32 range;\n'
                                                                          '    JetSki* jetSki = &JetSkis[playerId];\n'),
                                                                         ('    if (anim >= 26) {\n'
                                                                          '        return -1;\n'
                                                                          '    }\n'
                                                                          '    animData = RiderAnimSets',
                                                                          '    skeleton = '
                                                                          'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                                                          '    if (anim >= 26) {\n'
                                                                          '        return -1;\n'
                                                                          '    }\n'
                                                                          '    animData = RiderAnimSets')],
 '2026-12-16 S first, J after range, both stmts, S = JetSkis[playerId].': [('    JetSki* jetSki = &JetSkis[playerId];\n'
                                                                            '    s32 skeleton = '
                                                                            'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                                            '    s32 skeleton;\n'),
                                                                           ('    f32 range;\n',
                                                                            '    f32 range;\n    JetSki* jetSki;\n'),
                                                                           ('    if (anim >= 26) {\n'
                                                                            '        return -1;\n'
                                                                            '    }\n'
                                                                            '    animData = RiderAnimSets',
                                                                            '    jetSki = &JetSkis[playerId];\n'
                                                                            '    skeleton = '
                                                                            'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                                                            '    if (anim >= 26) {\n'
                                                                            '        return -1;\n'
                                                                            '    }\n'
                                                                            '    animData = RiderAnimSets')],
 '2026-12-16 HAJS S via JetSkis': [('    PoseSlot* handstand = &HandstandPoseSlot;\n    AnimData* animData;\n', ''),
                                   ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) '
                                    '{\n'
                                    '    JetSki* jetSki = &JetSkis[playerId];\n'
                                    '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                    's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) '
                                    '{\n'
                                    '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                    '    AnimData* animData;\n'
                                    '    JetSki* jetSki = &JetSkis[playerId];\n'
                                    '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n')],
 '2026-12-16 AHJS S via JetSkis': [('    PoseSlot* handstand = &HandstandPoseSlot;\n    AnimData* animData;\n', ''),
                                   ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) '
                                    '{\n'
                                    '    JetSki* jetSki = &JetSkis[playerId];\n'
                                    '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                    's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) '
                                    '{\n'
                                    '    AnimData* animData;\n'
                                    '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                    '    JetSki* jetSki = &JetSkis[playerId];\n'
                                    '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n')],
 '2026-12-16 SHAJ S via JetSkis': [('    PoseSlot* handstand = &HandstandPoseSlot;\n    AnimData* animData;\n', ''),
                                   ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) '
                                    '{\n'
                                    '    JetSki* jetSki = &JetSkis[playerId];\n'
                                    '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                    's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) '
                                    '{\n'
                                    '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                    '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                    '    AnimData* animData;\n'
                                    '    JetSki* jetSki = &JetSkis[playerId];\n')],
 '2026-12-16 HSAJ S via JetSkis': [('    PoseSlot* handstand = &HandstandPoseSlot;\n    AnimData* animData;\n', ''),
                                   ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) '
                                    '{\n'
                                    '    JetSki* jetSki = &JetSkis[playerId];\n'
                                    '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                    's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) '
                                    '{\n'
                                    '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                    '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                    '    AnimData* animData;\n'
                                    '    JetSki* jetSki = &JetSkis[playerId];\n')],
 '2026-12-16 HJAS S via JetSkis': [('    PoseSlot* handstand = &HandstandPoseSlot;\n    AnimData* animData;\n', ''),
                                   ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) '
                                    '{\n'
                                    '    JetSki* jetSki = &JetSkis[playerId];\n'
                                    '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                    's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) '
                                    '{\n'
                                    '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                    '    JetSki* jetSki = &JetSkis[playerId];\n'
                                    '    AnimData* animData;\n'
                                    '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n')],
 '2026-12-16 AJHS S via JetSkis': [('    PoseSlot* handstand = &HandstandPoseSlot;\n    AnimData* animData;\n', ''),
                                   ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) '
                                    '{\n'
                                    '    JetSki* jetSki = &JetSkis[playerId];\n'
                                    '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                    's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) '
                                    '{\n'
                                    '    AnimData* animData;\n'
                                    '    JetSki* jetSki = &JetSkis[playerId];\n'
                                    '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                    '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n')],
 '2026-12-16 SAHJ S via JetSkis': [('    PoseSlot* handstand = &HandstandPoseSlot;\n    AnimData* animData;\n', ''),
                                   ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) '
                                    '{\n'
                                    '    JetSki* jetSki = &JetSkis[playerId];\n'
                                    '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                    's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) '
                                    '{\n'
                                    '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                    '    AnimData* animData;\n'
                                    '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                    '    JetSki* jetSki = &JetSkis[playerId];\n')],
 '2026-12-16 HAJS S via jetSki': [('    PoseSlot* handstand = &HandstandPoseSlot;\n    AnimData* animData;\n', ''),
                                  ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                   '    JetSki* jetSki = &JetSkis[playerId];\n'
                                   '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                   's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                   '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                   '    AnimData* animData;\n'
                                   '    JetSki* jetSki = &JetSkis[playerId];\n'
                                   '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n')],
 '2026-12-16 AHJS S via jetSki': [('    PoseSlot* handstand = &HandstandPoseSlot;\n    AnimData* animData;\n', ''),
                                  ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                   '    JetSki* jetSki = &JetSkis[playerId];\n'
                                   '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                   's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                   '    AnimData* animData;\n'
                                   '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                   '    JetSki* jetSki = &JetSkis[playerId];\n'
                                   '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n')],
 '2026-12-16 HJAS S via jetSki': [('    PoseSlot* handstand = &HandstandPoseSlot;\n    AnimData* animData;\n', ''),
                                  ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                   '    JetSki* jetSki = &JetSkis[playerId];\n'
                                   '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                   's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                   '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                   '    JetSki* jetSki = &JetSkis[playerId];\n'
                                   '    AnimData* animData;\n'
                                   '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n')],
 '2026-12-16 AJHS S via jetSki': [('    PoseSlot* handstand = &HandstandPoseSlot;\n    AnimData* animData;\n', ''),
                                  ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                   '    JetSki* jetSki = &JetSkis[playerId];\n'
                                   '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                   's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                   '    AnimData* animData;\n'
                                   '    JetSki* jetSki = &JetSkis[playerId];\n'
                                   '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                   '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n')],
 '2026-12-16 H S A J, S stmt jetSki->': [('    PoseSlot* handstand = &HandstandPoseSlot;\n    AnimData* animData;\n',
                                          ''),
                                         ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 '
                                          'frame) {\n'
                                          '    JetSki* jetSki = &JetSkis[playerId];\n'
                                          '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                          's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 '
                                          'frame) {\n'
                                          '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                          '    s32 skeleton;\n'
                                          '    AnimData* animData;\n'
                                          '    JetSki* jetSki = &JetSkis[playerId];\n'),
                                         ('    if (anim >= 26) {\n'
                                          '        return -1;\n'
                                          '    }\n'
                                          '    animData = RiderAnimSets',
                                          '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                                          '    if (anim >= 26) {\n'
                                          '        return -1;\n'
                                          '    }\n'
                                          '    animData = RiderAnimSets')],
 '2026-12-16 H S A J, S J stmts jetSki->': [('    PoseSlot* handstand = &HandstandPoseSlot;\n    AnimData* animData;\n',
                                             ''),
                                            ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 '
                                             'frame) {\n'
                                             '    JetSki* jetSki = &JetSkis[playerId];\n'
                                             '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                             's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 '
                                             'frame) {\n'
                                             '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                             '    s32 skeleton;\n'
                                             '    AnimData* animData;\n'
                                             '    JetSki* jetSki;\n'),
                                            ('    if (anim >= 26) {\n'
                                             '        return -1;\n'
                                             '    }\n'
                                             '    animData = RiderAnimSets',
                                             '    jetSki = &JetSkis[playerId];\n'
                                             '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                                             '    if (anim >= 26) {\n'
                                             '        return -1;\n'
                                             '    }\n'
                                             '    animData = RiderAnimSets')],
 '2026-12-16 S H A J, S stmt jetSki->': [('    PoseSlot* handstand = &HandstandPoseSlot;\n    AnimData* animData;\n',
                                          ''),
                                         ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 '
                                          'frame) {\n'
                                          '    JetSki* jetSki = &JetSkis[playerId];\n'
                                          '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                          's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 '
                                          'frame) {\n'
                                          '    s32 skeleton;\n'
                                          '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                          '    AnimData* animData;\n'
                                          '    JetSki* jetSki = &JetSkis[playerId];\n'),
                                         ('    if (anim >= 26) {\n'
                                          '        return -1;\n'
                                          '    }\n'
                                          '    animData = RiderAnimSets',
                                          '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                                          '    if (anim >= 26) {\n'
                                          '        return -1;\n'
                                          '    }\n'
                                          '    animData = RiderAnimSets')],
 '2026-12-16 H S A J, S stmt JetSkis[playerId].': [('    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                                    '    AnimData* animData;\n',
                                                    ''),
                                                   ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim '
                                                    'anim, s32 frame) {\n'
                                                    '    JetSki* jetSki = &JetSkis[playerId];\n'
                                                    '    s32 skeleton = '
                                                    'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                    's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim '
                                                    'anim, s32 frame) {\n'
                                                    '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                                    '    s32 skeleton;\n'
                                                    '    AnimData* animData;\n'
                                                    '    JetSki* jetSki = &JetSkis[playerId];\n'),
                                                   ('    if (anim >= 26) {\n'
                                                    '        return -1;\n'
                                                    '    }\n'
                                                    '    animData = RiderAnimSets',
                                                    '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                                    '    if (anim >= 26) {\n'
                                                    '        return -1;\n'
                                                    '    }\n'
                                                    '    animData = RiderAnimSets')],
 '2026-12-16 H S A J, S J stmts JetSkis[playerId].': [('    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                                       '    AnimData* animData;\n',
                                                       ''),
                                                      ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim '
                                                       'anim, s32 frame) {\n'
                                                       '    JetSki* jetSki = &JetSkis[playerId];\n'
                                                       '    s32 skeleton = '
                                                       'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                       's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim '
                                                       'anim, s32 frame) {\n'
                                                       '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                                       '    s32 skeleton;\n'
                                                       '    AnimData* animData;\n'
                                                       '    JetSki* jetSki;\n'),
                                                      ('    if (anim >= 26) {\n'
                                                       '        return -1;\n'
                                                       '    }\n'
                                                       '    animData = RiderAnimSets',
                                                       '    jetSki = &JetSkis[playerId];\n'
                                                       '    skeleton = '
                                                       'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                                       '    if (anim >= 26) {\n'
                                                       '        return -1;\n'
                                                       '    }\n'
                                                       '    animData = RiderAnimSets')],
 '2026-12-16 S H A J, S stmt JetSkis[playerId].': [('    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                                    '    AnimData* animData;\n',
                                                    ''),
                                                   ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim '
                                                    'anim, s32 frame) {\n'
                                                    '    JetSki* jetSki = &JetSkis[playerId];\n'
                                                    '    s32 skeleton = '
                                                    'JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                                    's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim '
                                                    'anim, s32 frame) {\n'
                                                    '    s32 skeleton;\n'
                                                    '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                                    '    AnimData* animData;\n'
                                                    '    JetSki* jetSki = &JetSkis[playerId];\n'),
                                                   ('    if (anim >= 26) {\n'
                                                    '        return -1;\n'
                                                    '    }\n'
                                                    '    animData = RiderAnimSets',
                                                    '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                                    '    if (anim >= 26) {\n'
                                                    '        return -1;\n'
                                                    '    }\n'
                                                    '    animData = RiderAnimSets')],
 '2026-12-16 no handstand local': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                   ('SampleAnimFrameToPoseSlot(playerId, handstand, ANIM_HANDSTAND, frame)',
                                    'SampleAnimFrameToPoseSlot(playerId, &HandstandPoseSlot, ANIM_HANDSTAND, frame)'),
                                   ('BlendPoseSlotsMaybe(slot, handstand, slot,',
                                    'BlendPoseSlotsMaybe(slot, &HandstandPoseSlot, slot,'),
                                   ('SampleAnimFrameToPoseSlot(playerId, handstand, ANIM_HANDSTAND, frame)',
                                    'SampleAnimFrameToPoseSlot(playerId, &HandstandPoseSlot, ANIM_HANDSTAND, frame)'),
                                   ('BlendPoseSlotsMaybe(slot, slot, handstand,',
                                    'BlendPoseSlotsMaybe(slot, slot, &HandstandPoseSlot,')],
 '2026-12-16 handstand no init, set before blend': [('    PoseSlot* handstand = &HandstandPoseSlot;\n',
                                                     '    PoseSlot* handstand;\n'),
                                                    ('    // Blend in from the handstand pose until the middle event '
                                                     'frame, then back out to it\n',
                                                     '    // Blend in from the handstand pose until the middle event '
                                                     'frame, then back out to it\n'
                                                     '    handstand = &HandstandPoseSlot;\n')],
 '2026-12-16 handstand no init, set first': [('    PoseSlot* handstand = &HandstandPoseSlot;\n',
                                              '    PoseSlot* handstand;\n'),
                                             ('    if (anim >= 26) {\n        return -1;\n    }\n    animData =',
                                              '    handstand = &HandstandPoseSlot;\n'
                                              '    if (anim >= 26) {\n'
                                              '        return -1;\n'
                                              '    }\n'
                                              '    animData =')],
 '2026-12-16 register jetSki': [('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                 '    JetSki* jetSki',
                                 's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                 '    register JetSki* jetSki')],
 '2026-12-16 register handstand': [('    PoseSlot* handstand = &HandstandPoseSlot;\n',
                                    '    register PoseSlot* handstand = &HandstandPoseSlot;\n')],
 '2026-12-16 register animData': [('    PoseSlot* handstand = &HandstandPoseSlot;\n    AnimData* animData;\n',
                                   '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                   '    register AnimData* animData;\n')],
 '2026-12-16 register h+a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n    AnimData* animData;\n',
                              '    register PoseSlot* handstand = &HandstandPoseSlot;\n'
                              '    register AnimData* animData;\n')],
 'no offset print': [('    DEBUG_PRINT("off %f %f %f\\n", (f64)offX, (f64)offY, (f64)offZ);\n', '')],
 'offset print without the f64 casts': [('    DEBUG_PRINT("off %f %f %f\\n", (f64)offX, (f64)offY, (f64)offZ);\n',
                                         '    DEBUG_PRINT("off %f %f %f\\n", offX, offY, offZ);\n')],
 'offset print with lean, no casts': [('    DEBUG_PRINT("off %f %f %f\\n", (f64)offX, (f64)offY, (f64)offZ);\n',
                                       '    DEBUG_PRINT("lean %f off %f %f %f\\n", lean, offX, offY, offZ);\n')],
 'offset print of x only': [('    DEBUG_PRINT("off %f %f %f\\n", (f64)offX, (f64)offY, (f64)offZ);\n',
                             '    DEBUG_PRINT("off x %f\\n", (f64)offX);\n')],
 'k declared after dy': [('    f32 dx;\n    f32 k;\n    f32 dy;\n    f32 dz;\n',
                          '    f32 dx;\n    f32 dy;\n    f32 k;\n    f32 dz;\n')],
 'k declared after dz': [('    f32 dx;\n    f32 k;\n    f32 dy;\n    f32 dz;\n',
                          '    f32 dx;\n    f32 dy;\n    f32 dz;\n    f32 k;\n')],
 'R dot after dz': [('    dz = slot->bones[BONE_RIGHT_UPPER_ARM].pos.z - jetSki->position.z;\n',
                     '    dz = slot->bones[BONE_RIGHT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                     '    DEBUG_PRINT("right height %f\\n", (f64)(dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                     'jetSki->upDir.z));\n')],
 'R dot after k': [('    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                    'jetSki->upDir.z);\n'
                    '    ex = (slot->bones[BONE_RIGHT_FOREARM]',
                    '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                    'jetSki->upDir.z);\n'
                    '    DEBUG_PRINT("right height %f\\n", (f64)(dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                    'jetSki->upDir.z));\n'
                    '    ex = (slot->bones[BONE_RIGHT_FOREARM]')],
 'R sway after dz': [('    dz = slot->bones[BONE_RIGHT_UPPER_ARM].pos.z - jetSki->position.z;\n',
                      '    dz = slot->bones[BONE_RIGHT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                      '    DEBUG_PRINT("sway %f\\n", (f64)(jetSki->riderVertSwayRatio - 1.0f));\n')],
 'R sway before dx': [('    dx = slot->bones[BONE_RIGHT_UPPER_ARM].pos.x - jetSki->position.x;\n',
                       '    DEBUG_PRINT("sway %f\\n", (f64)(jetSki->riderVertSwayRatio - 1.0f));\n'
                       '    dx = slot->bones[BONE_RIGHT_UPPER_ARM].pos.x - jetSki->position.x;\n')],
 'R elbow pos after k': [('    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y '
                          '+ dz * jetSki->upDir.z);\n'
                          '    ex = (slot->bones[BONE_RIGHT_FOREARM]',
                          '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y '
                          '+ dz * jetSki->upDir.z);\n'
                          '    DEBUG_PRINT("right elbow %f %f %f\\n", (f64)(jetSki->position.x + dx + k * '
                          'jetSki->upDir.x), (f64)(jetSki->position.y + dy + k * jetSki->upDir.y), '
                          '(f64)(jetSki->position.z + dz + k * jetSki->upDir.z));\n'
                          '    ex = (slot->bones[BONE_RIGHT_FOREARM]')],
 'R pos+d after dz': [('    dz = slot->bones[BONE_RIGHT_UPPER_ARM].pos.z - jetSki->position.z;\n',
                       '    dz = slot->bones[BONE_RIGHT_UPPER_ARM].pos.z - jetSki->position.z;\n'
                       '    DEBUG_PRINT("right shoulder %f %f %f\\n", (f64)(jetSki->position.x + dx), '
                       '(f64)(jetSki->position.y + dy), (f64)(jetSki->position.z + dz));\n')],
 'R dy pos after dy': [('    dy = slot->bones[BONE_RIGHT_UPPER_ARM].pos.y - jetSki->position.y;\n',
                        '    dy = slot->bones[BONE_RIGHT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                        '    DEBUG_PRINT("right shoulder y %f\\n", (f64)(jetSki->position.y + dy));\n')],
 'R elbow after ez': [('    ez = (slot->bones[BONE_RIGHT_FOREARM].pos.z = offZ + (jetSki->position.z + dz + k * '
                       'jetSki->upDir.z)) - slot->bones[BONE_RIGHT_HAND].pos.z;\n',
                       '    ez = (slot->bones[BONE_RIGHT_FOREARM].pos.z = offZ + (jetSki->position.z + dz + k * '
                       'jetSki->upDir.z)) - slot->bones[BONE_RIGHT_HAND].pos.z;\n'
                       '    DEBUG_PRINT("right elbow %f %f %f\\n", (f64)slot->bones[BONE_RIGHT_FOREARM].pos.x, '
                       '(f64)slot->bones[BONE_RIGHT_FOREARM].pos.y, (f64)slot->bones[BONE_RIGHT_FOREARM].pos.z);\n')],
 'R len after ez': [('    ez = (slot->bones[BONE_RIGHT_FOREARM].pos.z = offZ + (jetSki->position.z + dz + k * '
                     'jetSki->upDir.z)) - slot->bones[BONE_RIGHT_HAND].pos.z;\n',
                     '    ez = (slot->bones[BONE_RIGHT_FOREARM].pos.z = offZ + (jetSki->position.z + dz + k * '
                     'jetSki->upDir.z)) - slot->bones[BONE_RIGHT_HAND].pos.z;\n'
                     '    DEBUG_PRINT("right reach %f\\n", (f64)(ex * ex + ey * ey + ez * ez));\n')],
 'R ey elbow after ey': [('    ey = (slot->bones[BONE_RIGHT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                          'jetSki->upDir.y)) - slot->bones[BONE_RIGHT_HAND].pos.y;\n',
                          '    ey = (slot->bones[BONE_RIGHT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                          'jetSki->upDir.y)) - slot->bones[BONE_RIGHT_HAND].pos.y;\n'
                          '    DEBUG_PRINT("right elbow y %f\\n", (f64)(jetSki->position.y + dy + k * '
                          'jetSki->upDir.y));\n')],
 'R ky+dy after ex': [('    ex = (slot->bones[BONE_RIGHT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                       'jetSki->upDir.x)) - slot->bones[BONE_RIGHT_HAND].pos.x;\n',
                       '    ex = (slot->bones[BONE_RIGHT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                       'jetSki->upDir.x)) - slot->bones[BONE_RIGHT_HAND].pos.x;\n'
                       '    DEBUG_PRINT("y %f\\n", (f64)(jetSki->position.y + dy + k * jetSki->upDir.y));\n')],
 'R k after ex': [('    ex = (slot->bones[BONE_RIGHT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                   'jetSki->upDir.x)) - slot->bones[BONE_RIGHT_HAND].pos.x;\n',
                   '    ex = (slot->bones[BONE_RIGHT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                   'jetSki->upDir.x)) - slot->bones[BONE_RIGHT_HAND].pos.x;\n'
                   '    DEBUG_PRINT("k %f\\n", (f64)k);\n')],
 'R dx*up.x after dx': [('    dx = slot->bones[BONE_RIGHT_UPPER_ARM].pos.x - jetSki->position.x;\n',
                         '    dx = slot->bones[BONE_RIGHT_UPPER_ARM].pos.x - jetSki->position.x;\n'
                         '    DEBUG_PRINT("dx %f\\n", (f64)(dx * jetSki->upDir.x));\n')],
 'R dy*up.y after dy': [('    dy = slot->bones[BONE_RIGHT_UPPER_ARM].pos.y - jetSki->position.y;\n',
                         '    dy = slot->bones[BONE_RIGHT_UPPER_ARM].pos.y - jetSki->position.y;\n'
                         '    DEBUG_PRINT("dy %f\\n", (f64)(dy * jetSki->upDir.y));\n')],
 'R k*up after k': [('    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz '
                     '* jetSki->upDir.z);\n'
                     '    ex = (slot->bones[BONE_RIGHT_FOREARM]',
                     '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz '
                     '* jetSki->upDir.z);\n'
                     '    DEBUG_PRINT("k %f %f %f\\n", (f64)(k * jetSki->upDir.x), (f64)(k * jetSki->upDir.y), (f64)(k '
                     '* jetSki->upDir.z));\n'
                     '    ex = (slot->bones[BONE_RIGHT_FOREARM]')],
 'R ky after ex': [('    ex = (slot->bones[BONE_RIGHT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                    'jetSki->upDir.x)) - slot->bones[BONE_RIGHT_HAND].pos.x;\n',
                    '    ex = (slot->bones[BONE_RIGHT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                    'jetSki->upDir.x)) - slot->bones[BONE_RIGHT_HAND].pos.x;\n'
                    '    DEBUG_PRINT("ky %f\\n", (f64)(k * jetSki->upDir.y));\n')],
 'R ky after k': [('    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                   'jetSki->upDir.z);\n'
                   '    ex = (slot->bones[BONE_RIGHT_FOREARM]',
                   '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz * '
                   'jetSki->upDir.z);\n'
                   '    DEBUG_PRINT("ky %f\\n", (f64)(k * jetSki->upDir.y));\n'
                   '    ex = (slot->bones[BONE_RIGHT_FOREARM]')],
 'R kz after ex': [('    ex = (slot->bones[BONE_RIGHT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                    'jetSki->upDir.x)) - slot->bones[BONE_RIGHT_HAND].pos.x;\n',
                    '    ex = (slot->bones[BONE_RIGHT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                    'jetSki->upDir.x)) - slot->bones[BONE_RIGHT_HAND].pos.x;\n'
                    '    DEBUG_PRINT("kz %f\\n", (f64)(k * jetSki->upDir.z));\n')],
 'R kz after ey': [('    ey = (slot->bones[BONE_RIGHT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                    'jetSki->upDir.y)) - slot->bones[BONE_RIGHT_HAND].pos.y;\n',
                    '    ey = (slot->bones[BONE_RIGHT_FOREARM].pos.y = offY + (jetSki->position.y + dy + k * '
                    'jetSki->upDir.y)) - slot->bones[BONE_RIGHT_HAND].pos.y;\n'
                    '    DEBUG_PRINT("kz %f\\n", (f64)(k * jetSki->upDir.z));\n')],
 'R upy after ex': [('    ex = (slot->bones[BONE_RIGHT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                     'jetSki->upDir.x)) - slot->bones[BONE_RIGHT_HAND].pos.x;\n',
                     '    ex = (slot->bones[BONE_RIGHT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                     'jetSki->upDir.x)) - slot->bones[BONE_RIGHT_HAND].pos.x;\n'
                     '    DEBUG_PRINT("up y %f\\n", (f64)jetSki->upDir.y);\n')],
 'R ky ex after ex': [('    ex = (slot->bones[BONE_RIGHT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                       'jetSki->upDir.x)) - slot->bones[BONE_RIGHT_HAND].pos.x;\n',
                       '    ex = (slot->bones[BONE_RIGHT_FOREARM].pos.x = offX + (jetSki->position.x + dx + k * '
                       'jetSki->upDir.x)) - slot->bones[BONE_RIGHT_HAND].pos.x;\n'
                       '    DEBUG_PRINT("ex %f ky %f\\n", (f64)ex, (f64)(k * jetSki->upDir.y));\n')],
 'k before dx': [('    f32 dx;\n    f32 k;\n    f32 dy;\n    f32 dz;\n    f32 lean;\n',
                  '    f32 k;\n    f32 dx;\n    f32 dy;\n    f32 dz;\n    f32 lean;\n')],
 'k after lean': [('    f32 dx;\n    f32 k;\n    f32 dy;\n    f32 dz;\n    f32 lean;\n',
                   '    f32 dx;\n    f32 dy;\n    f32 dz;\n    f32 lean;\n    f32 k;\n')],
 'dy dx k dz': [('    f32 dx;\n    f32 k;\n    f32 dy;\n    f32 dz;\n    f32 lean;\n',
                 '    f32 dy;\n    f32 dx;\n    f32 k;\n    f32 dz;\n    f32 lean;\n')],
 'dx k dz dy': [('    f32 dx;\n    f32 k;\n    f32 dy;\n    f32 dz;\n    f32 lean;\n',
                 '    f32 dx;\n    f32 k;\n    f32 dz;\n    f32 dy;\n    f32 lean;\n')],
 'dx dz k dy': [('    f32 dx;\n    f32 k;\n    f32 dy;\n    f32 dz;\n    f32 lean;\n',
                 '    f32 dx;\n    f32 dz;\n    f32 k;\n    f32 dy;\n    f32 lean;\n')],
 'JSHA S via JetSkis': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                        ('    AnimData* animData;\n', ''),
                        ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                         '    JetSki* jetSki = &JetSkis[playerId];\n'
                         '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                         's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                         '    JetSki* jetSki = &JetSkis[playerId];\n'
                         '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                         '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                         '    AnimData* animData;\n')],
 'JSHA S via jetSki': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    AnimData* animData;\n')],
 'JSAH S via JetSkis': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                        ('    AnimData* animData;\n', ''),
                        ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                         '    JetSki* jetSki = &JetSkis[playerId];\n'
                         '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                         's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                         '    JetSki* jetSki = &JetSkis[playerId];\n'
                         '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                         '    AnimData* animData;\n'
                         '    PoseSlot* handstand = &HandstandPoseSlot;\n')],
 'JSAH S via jetSki': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    AnimData* animData;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n')],
 'JHSA S via JetSkis': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                        ('    AnimData* animData;\n', ''),
                        ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                         '    JetSki* jetSki = &JetSkis[playerId];\n'
                         '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                         's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                         '    JetSki* jetSki = &JetSkis[playerId];\n'
                         '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                         '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                         '    AnimData* animData;\n')],
 'JHSA S via jetSki': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    AnimData* animData;\n')],
 'JHAS S via JetSkis': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                        ('    AnimData* animData;\n', ''),
                        ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                         '    JetSki* jetSki = &JetSkis[playerId];\n'
                         '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                         's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                         '    JetSki* jetSki = &JetSkis[playerId];\n'
                         '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                         '    AnimData* animData;\n'
                         '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n')],
 'JHAS S via jetSki': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    AnimData* animData;\n'
                        '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n')],
 'JASH S via JetSkis': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                        ('    AnimData* animData;\n', ''),
                        ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                         '    JetSki* jetSki = &JetSkis[playerId];\n'
                         '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                         's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                         '    JetSki* jetSki = &JetSkis[playerId];\n'
                         '    AnimData* animData;\n'
                         '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                         '    PoseSlot* handstand = &HandstandPoseSlot;\n')],
 'JASH S via jetSki': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    AnimData* animData;\n'
                        '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n')],
 'JAHS S via JetSkis': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                        ('    AnimData* animData;\n', ''),
                        ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                         '    JetSki* jetSki = &JetSkis[playerId];\n'
                         '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                         's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                         '    JetSki* jetSki = &JetSkis[playerId];\n'
                         '    AnimData* animData;\n'
                         '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                         '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n')],
 'JAHS S via jetSki': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    AnimData* animData;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n')],
 'SJHA S via JetSkis': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                        ('    AnimData* animData;\n', ''),
                        ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                         '    JetSki* jetSki = &JetSkis[playerId];\n'
                         '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                         's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                         '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                         '    JetSki* jetSki = &JetSkis[playerId];\n'
                         '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                         '    AnimData* animData;\n')],
 'SJAH S via JetSkis': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                        ('    AnimData* animData;\n', ''),
                        ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                         '    JetSki* jetSki = &JetSkis[playerId];\n'
                         '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                         's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                         '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                         '    JetSki* jetSki = &JetSkis[playerId];\n'
                         '    AnimData* animData;\n'
                         '    PoseSlot* handstand = &HandstandPoseSlot;\n')],
 'SHJA S via JetSkis': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                        ('    AnimData* animData;\n', ''),
                        ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                         '    JetSki* jetSki = &JetSkis[playerId];\n'
                         '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                         's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                         '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                         '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                         '    JetSki* jetSki = &JetSkis[playerId];\n'
                         '    AnimData* animData;\n')],
 'SAJH S via JetSkis': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                        ('    AnimData* animData;\n', ''),
                        ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                         '    JetSki* jetSki = &JetSkis[playerId];\n'
                         '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                         's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                         '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                         '    AnimData* animData;\n'
                         '    JetSki* jetSki = &JetSkis[playerId];\n'
                         '    PoseSlot* handstand = &HandstandPoseSlot;\n')],
 'HJSA S via JetSkis': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                        ('    AnimData* animData;\n', ''),
                        ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                         '    JetSki* jetSki = &JetSkis[playerId];\n'
                         '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                         's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                         '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                         '    JetSki* jetSki = &JetSkis[playerId];\n'
                         '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                         '    AnimData* animData;\n')],
 'HJSA S via jetSki': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    AnimData* animData;\n')],
 'HSJA S via JetSkis': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                        ('    AnimData* animData;\n', ''),
                        ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                         '    JetSki* jetSki = &JetSkis[playerId];\n'
                         '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                         's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                         '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                         '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                         '    JetSki* jetSki = &JetSkis[playerId];\n'
                         '    AnimData* animData;\n')],
 'HASJ S via JetSkis': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                        ('    AnimData* animData;\n', ''),
                        ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                         '    JetSki* jetSki = &JetSkis[playerId];\n'
                         '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                         's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                         '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                         '    AnimData* animData;\n'
                         '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                         '    JetSki* jetSki = &JetSkis[playerId];\n')],
 'AJSH S via JetSkis': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                        ('    AnimData* animData;\n', ''),
                        ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                         '    JetSki* jetSki = &JetSkis[playerId];\n'
                         '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                         's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                         '    AnimData* animData;\n'
                         '    JetSki* jetSki = &JetSkis[playerId];\n'
                         '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                         '    PoseSlot* handstand = &HandstandPoseSlot;\n')],
 'AJSH S via jetSki': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    AnimData* animData;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n')],
 'ASJH S via JetSkis': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                        ('    AnimData* animData;\n', ''),
                        ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                         '    JetSki* jetSki = &JetSkis[playerId];\n'
                         '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                         's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                         '    AnimData* animData;\n'
                         '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                         '    JetSki* jetSki = &JetSkis[playerId];\n'
                         '    PoseSlot* handstand = &HandstandPoseSlot;\n')],
 'ASHJ S via JetSkis': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                        ('    AnimData* animData;\n', ''),
                        ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                         '    JetSki* jetSki = &JetSkis[playerId];\n'
                         '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                         's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                         '    AnimData* animData;\n'
                         '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                         '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                         '    JetSki* jetSki = &JetSkis[playerId];\n')],
 'AHSJ S via JetSkis': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                        ('    AnimData* animData;\n', ''),
                        ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                         '    JetSki* jetSki = &JetSkis[playerId];\n'
                         '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                         's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                         '    AnimData* animData;\n'
                         '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                         '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                         '    JetSki* jetSki = &JetSkis[playerId];\n')],
 'S stmt via jetSki before check': [('    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                     '    s32 skeleton;\n'),
                                    ('    if (anim >= 26) {\n',
                                     '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n    if (anim >= 26) {\n')],
 'S stmt via JetSkis before check': [('    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                      '    s32 skeleton;\n'),
                                     ('    if (anim >= 26) {\n',
                                      '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                      '    if (anim >= 26) {\n')],
 'S J stmts via jetSki before check': [('    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                        '    s32 skeleton;\n'),
                                       ('    JetSki* jetSki = &JetSkis[playerId];\n', '    JetSki* jetSki;\n'),
                                       ('    if (anim >= 26) {\n',
                                        '    jetSki = &JetSkis[playerId];\n'
                                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                                        '    if (anim >= 26) {\n')],
 'S stmt via jetSki after check': [('    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                    '    s32 skeleton;\n'),
                                   ('    if (anim >= 26) {\n'
                                    '        return -1;\n'
                                    '    }\n'
                                    '    animData = RiderAnimSets[skeleton][anim];\n',
                                    '    if (anim >= 26) {\n'
                                    '        return -1;\n'
                                    '    }\n'
                                    '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                                    '    animData = RiderAnimSets[skeleton][anim];\n')],
 'no skeleton, animData via jetSki': [('    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n', ''),
                                      ('RiderAnimSets[skeleton][anim]',
                                       'RiderAnimSets[jetSki->e00_riderOrSkeletonIndexMaybe][anim]')],
 'S J stmts, J after check': [('    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                               '    s32 skeleton;\n'),
                              ('    JetSki* jetSki = &JetSkis[playerId];\n', '    JetSki* jetSki;\n'),
                              ('    if (anim >= 26) {\n', '    jetSki = &JetSkis[playerId];\n    if (anim >= 26) {\n'),
                              ('    if (anim >= 26) {\n'
                               '        return -1;\n'
                               '    }\n'
                               '    animData = RiderAnimSets[skeleton][anim];\n',
                               '    if (anim >= 26) {\n'
                               '        return -1;\n'
                               '    }\n'
                               '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                               '    animData = RiderAnimSets[skeleton][anim];\n')],
 'up left k only': [('    f32 dz;\n', '    f32 dz;\n    f32 upX;\n    f32 upY;\n    f32 upZ;\n'),
                    ('    DEBUG_PRINT("off %f %f %f\\n", (f64)offX, (f64)offY, (f64)offZ);\n'
                     '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y + dz '
                     '* jetSki->upDir.z);\n',
                     '    DEBUG_PRINT("off %f %f %f\\n", (f64)offX, (f64)offY, (f64)offZ);\n'
                     '    upX = jetSki->upDir.x;\n'
                     '    upY = jetSki->upDir.y;\n'
                     '    upZ = jetSki->upDir.z;\n'
                     '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * upX + dy * upY + dz * upZ);\n')],
 'up left k only declK': [('    f32 k;\n', '    f32 k;\n    f32 upX;\n    f32 upY;\n    f32 upZ;\n'),
                          ('    DEBUG_PRINT("off %f %f %f\\n", (f64)offX, (f64)offY, (f64)offZ);\n'
                           '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * jetSki->upDir.x + dy * jetSki->upDir.y '
                           '+ dz * jetSki->upDir.z);\n',
                           '    DEBUG_PRINT("off %f %f %f\\n", (f64)offX, (f64)offY, (f64)offZ);\n'
                           '    upX = jetSki->upDir.x;\n'
                           '    upY = jetSki->upDir.y;\n'
                           '    upZ = jetSki->upDir.z;\n'
                           '    k = (jetSki->riderVertSwayRatio - 1.0f) * (dx * upX + dy * upY + dz * upZ);\n')],
 'ShAJ S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    s32 skeleton;\n'
                        '    PoseSlot* handstand;\n'
                        '    AnimData* animData;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'ShAJ S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    s32 skeleton;\n'
                        '    PoseSlot* handstand;\n'
                        '    AnimData* animData;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    if (anim >= 26) {\n')],
 'ShAJ S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    s32 skeleton;\n'
                                  '    PoseSlot* handstand;\n'
                                  '    AnimData* animData;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'ShAJ S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    s32 skeleton;\n'
                                  '    PoseSlot* handstand;\n'
                                  '    AnimData* animData;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    if (anim >= 26) {\n')],
 'SHAj S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    s32 skeleton;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    AnimData* animData;\n'
                        '    JetSki* jetSki;\n'),
                       ('    if (anim >= 26) {\n',
                        '    jetSki = &JetSkis[playerId];\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'SHAj S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    s32 skeleton;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    AnimData* animData;\n'
                        '    JetSki* jetSki;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'SHAj S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    s32 skeleton;\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    AnimData* animData;\n'
                                  '    JetSki* jetSki;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'SHAj S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    s32 skeleton;\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    AnimData* animData;\n'
                                  '    JetSki* jetSki;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')],
 'ShAj S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    s32 skeleton;\n'
                        '    PoseSlot* handstand;\n'
                        '    AnimData* animData;\n'
                        '    JetSki* jetSki;\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'ShAj S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    s32 skeleton;\n'
                        '    PoseSlot* handstand;\n'
                        '    AnimData* animData;\n'
                        '    JetSki* jetSki;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'ShAj S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    s32 skeleton;\n'
                                  '    PoseSlot* handstand;\n'
                                  '    AnimData* animData;\n'
                                  '    JetSki* jetSki;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'ShAj S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    s32 skeleton;\n'
                                  '    PoseSlot* handstand;\n'
                                  '    AnimData* animData;\n'
                                  '    JetSki* jetSki;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')],
 'SHJA S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    s32 skeleton;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    AnimData* animData;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n    if (anim >= 26) {\n')],
 'SHJA S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    s32 skeleton;\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    AnimData* animData;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'ShJA S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    s32 skeleton;\n'
                        '    PoseSlot* handstand;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    AnimData* animData;\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'ShJA S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    s32 skeleton;\n'
                        '    PoseSlot* handstand;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    AnimData* animData;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    if (anim >= 26) {\n')],
 'ShJA S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    s32 skeleton;\n'
                                  '    PoseSlot* handstand;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    AnimData* animData;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'ShJA S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    s32 skeleton;\n'
                                  '    PoseSlot* handstand;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    AnimData* animData;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    if (anim >= 26) {\n')],
 'SHjA S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    s32 skeleton;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    JetSki* jetSki;\n'
                        '    AnimData* animData;\n'),
                       ('    if (anim >= 26) {\n',
                        '    jetSki = &JetSkis[playerId];\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'SHjA S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    s32 skeleton;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    JetSki* jetSki;\n'
                        '    AnimData* animData;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'SHjA S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    s32 skeleton;\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    JetSki* jetSki;\n'
                                  '    AnimData* animData;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'SHjA S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    s32 skeleton;\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    JetSki* jetSki;\n'
                                  '    AnimData* animData;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')],
 'ShjA S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    s32 skeleton;\n'
                        '    PoseSlot* handstand;\n'
                        '    JetSki* jetSki;\n'
                        '    AnimData* animData;\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'ShjA S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    s32 skeleton;\n'
                        '    PoseSlot* handstand;\n'
                        '    JetSki* jetSki;\n'
                        '    AnimData* animData;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'ShjA S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    s32 skeleton;\n'
                                  '    PoseSlot* handstand;\n'
                                  '    JetSki* jetSki;\n'
                                  '    AnimData* animData;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'ShjA S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    s32 skeleton;\n'
                                  '    PoseSlot* handstand;\n'
                                  '    JetSki* jetSki;\n'
                                  '    AnimData* animData;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')],
 'SAHJ S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    s32 skeleton;\n'
                        '    AnimData* animData;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n    if (anim >= 26) {\n')],
 'SAHJ S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    s32 skeleton;\n'
                                  '    AnimData* animData;\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'SAhJ S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    s32 skeleton;\n'
                        '    AnimData* animData;\n'
                        '    PoseSlot* handstand;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'SAhJ S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    s32 skeleton;\n'
                        '    AnimData* animData;\n'
                        '    PoseSlot* handstand;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    if (anim >= 26) {\n')],
 'SAhJ S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    s32 skeleton;\n'
                                  '    AnimData* animData;\n'
                                  '    PoseSlot* handstand;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'SAhJ S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    s32 skeleton;\n'
                                  '    AnimData* animData;\n'
                                  '    PoseSlot* handstand;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    if (anim >= 26) {\n')],
 'SAHj S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    s32 skeleton;\n'
                        '    AnimData* animData;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    JetSki* jetSki;\n'),
                       ('    if (anim >= 26) {\n',
                        '    jetSki = &JetSkis[playerId];\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'SAHj S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    s32 skeleton;\n'
                        '    AnimData* animData;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    JetSki* jetSki;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'SAHj S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    s32 skeleton;\n'
                                  '    AnimData* animData;\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    JetSki* jetSki;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'SAHj S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    s32 skeleton;\n'
                                  '    AnimData* animData;\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    JetSki* jetSki;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')],
 'SAhj S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    s32 skeleton;\n'
                        '    AnimData* animData;\n'
                        '    PoseSlot* handstand;\n'
                        '    JetSki* jetSki;\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'SAhj S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    s32 skeleton;\n'
                        '    AnimData* animData;\n'
                        '    PoseSlot* handstand;\n'
                        '    JetSki* jetSki;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'SAhj S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    s32 skeleton;\n'
                                  '    AnimData* animData;\n'
                                  '    PoseSlot* handstand;\n'
                                  '    JetSki* jetSki;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'SAhj S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    s32 skeleton;\n'
                                  '    AnimData* animData;\n'
                                  '    PoseSlot* handstand;\n'
                                  '    JetSki* jetSki;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')],
 'SAJH S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    s32 skeleton;\n'
                        '    AnimData* animData;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n    if (anim >= 26) {\n')],
 'SAJH S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    s32 skeleton;\n'
                                  '    AnimData* animData;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'SAJh S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    s32 skeleton;\n'
                        '    AnimData* animData;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    PoseSlot* handstand;\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'SAJh S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    s32 skeleton;\n'
                        '    AnimData* animData;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    PoseSlot* handstand;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    if (anim >= 26) {\n')],
 'SAJh S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    s32 skeleton;\n'
                                  '    AnimData* animData;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    PoseSlot* handstand;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'SAJh S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    s32 skeleton;\n'
                                  '    AnimData* animData;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    PoseSlot* handstand;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    if (anim >= 26) {\n')],
 'SAjH S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    s32 skeleton;\n'
                        '    AnimData* animData;\n'
                        '    JetSki* jetSki;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'),
                       ('    if (anim >= 26) {\n',
                        '    jetSki = &JetSkis[playerId];\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'SAjH S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    s32 skeleton;\n'
                        '    AnimData* animData;\n'
                        '    JetSki* jetSki;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'SAjH S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    s32 skeleton;\n'
                                  '    AnimData* animData;\n'
                                  '    JetSki* jetSki;\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'SAjH S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    s32 skeleton;\n'
                                  '    AnimData* animData;\n'
                                  '    JetSki* jetSki;\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')],
 'SAjh S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    s32 skeleton;\n'
                        '    AnimData* animData;\n'
                        '    JetSki* jetSki;\n'
                        '    PoseSlot* handstand;\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'SAjh S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    s32 skeleton;\n'
                        '    AnimData* animData;\n'
                        '    JetSki* jetSki;\n'
                        '    PoseSlot* handstand;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'SAjh S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    s32 skeleton;\n'
                                  '    AnimData* animData;\n'
                                  '    JetSki* jetSki;\n'
                                  '    PoseSlot* handstand;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'SAjh S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    s32 skeleton;\n'
                                  '    AnimData* animData;\n'
                                  '    JetSki* jetSki;\n'
                                  '    PoseSlot* handstand;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')],
 'SJHA S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    s32 skeleton;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    AnimData* animData;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n    if (anim >= 26) {\n')],
 'SJHA S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    s32 skeleton;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    AnimData* animData;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'SJhA S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    s32 skeleton;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    PoseSlot* handstand;\n'
                        '    AnimData* animData;\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'SJhA S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    s32 skeleton;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    PoseSlot* handstand;\n'
                        '    AnimData* animData;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    if (anim >= 26) {\n')],
 'SJhA S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    s32 skeleton;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    PoseSlot* handstand;\n'
                                  '    AnimData* animData;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'SJhA S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    s32 skeleton;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    PoseSlot* handstand;\n'
                                  '    AnimData* animData;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    if (anim >= 26) {\n')],
 'SjHA S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    s32 skeleton;\n'
                        '    JetSki* jetSki;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    AnimData* animData;\n'),
                       ('    if (anim >= 26) {\n',
                        '    jetSki = &JetSkis[playerId];\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'SjHA S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    s32 skeleton;\n'
                        '    JetSki* jetSki;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    AnimData* animData;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'SjHA S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    s32 skeleton;\n'
                                  '    JetSki* jetSki;\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    AnimData* animData;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'SjHA S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    s32 skeleton;\n'
                                  '    JetSki* jetSki;\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    AnimData* animData;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')],
 'SjhA S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    s32 skeleton;\n'
                        '    JetSki* jetSki;\n'
                        '    PoseSlot* handstand;\n'
                        '    AnimData* animData;\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'SjhA S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    s32 skeleton;\n'
                        '    JetSki* jetSki;\n'
                        '    PoseSlot* handstand;\n'
                        '    AnimData* animData;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'SjhA S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    s32 skeleton;\n'
                                  '    JetSki* jetSki;\n'
                                  '    PoseSlot* handstand;\n'
                                  '    AnimData* animData;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'SjhA S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    s32 skeleton;\n'
                                  '    JetSki* jetSki;\n'
                                  '    PoseSlot* handstand;\n'
                                  '    AnimData* animData;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')],
 'SJAH S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    s32 skeleton;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    AnimData* animData;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n    if (anim >= 26) {\n')],
 'SJAH S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    s32 skeleton;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    AnimData* animData;\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'SJAh S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    s32 skeleton;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    AnimData* animData;\n'
                        '    PoseSlot* handstand;\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'SJAh S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    s32 skeleton;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    AnimData* animData;\n'
                        '    PoseSlot* handstand;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    if (anim >= 26) {\n')],
 'SJAh S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    s32 skeleton;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    AnimData* animData;\n'
                                  '    PoseSlot* handstand;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'SJAh S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    s32 skeleton;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    AnimData* animData;\n'
                                  '    PoseSlot* handstand;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    if (anim >= 26) {\n')],
 'SjAH S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    s32 skeleton;\n'
                        '    JetSki* jetSki;\n'
                        '    AnimData* animData;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'),
                       ('    if (anim >= 26) {\n',
                        '    jetSki = &JetSkis[playerId];\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'SjAH S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    s32 skeleton;\n'
                        '    JetSki* jetSki;\n'
                        '    AnimData* animData;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'SjAH S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    s32 skeleton;\n'
                                  '    JetSki* jetSki;\n'
                                  '    AnimData* animData;\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'SjAH S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    s32 skeleton;\n'
                                  '    JetSki* jetSki;\n'
                                  '    AnimData* animData;\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')],
 'SjAh S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    s32 skeleton;\n'
                        '    JetSki* jetSki;\n'
                        '    AnimData* animData;\n'
                        '    PoseSlot* handstand;\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'SjAh S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    s32 skeleton;\n'
                        '    JetSki* jetSki;\n'
                        '    AnimData* animData;\n'
                        '    PoseSlot* handstand;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'SjAh S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    s32 skeleton;\n'
                                  '    JetSki* jetSki;\n'
                                  '    AnimData* animData;\n'
                                  '    PoseSlot* handstand;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'SjAh S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    s32 skeleton;\n'
                                  '    JetSki* jetSki;\n'
                                  '    AnimData* animData;\n'
                                  '    PoseSlot* handstand;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')],
 'hSAJ S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    PoseSlot* handstand;\n'
                        '    s32 skeleton;\n'
                        '    AnimData* animData;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'hSAJ S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    PoseSlot* handstand;\n'
                        '    s32 skeleton;\n'
                        '    AnimData* animData;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    if (anim >= 26) {\n')],
 'hSAJ S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    PoseSlot* handstand;\n'
                                  '    s32 skeleton;\n'
                                  '    AnimData* animData;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'hSAJ S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    PoseSlot* handstand;\n'
                                  '    s32 skeleton;\n'
                                  '    AnimData* animData;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    if (anim >= 26) {\n')],
 'HSAj S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    s32 skeleton;\n'
                        '    AnimData* animData;\n'
                        '    JetSki* jetSki;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'HSAj S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    s32 skeleton;\n'
                                  '    AnimData* animData;\n'
                                  '    JetSki* jetSki;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')],
 'hSAj S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    PoseSlot* handstand;\n'
                        '    s32 skeleton;\n'
                        '    AnimData* animData;\n'
                        '    JetSki* jetSki;\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'hSAj S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    PoseSlot* handstand;\n'
                        '    s32 skeleton;\n'
                        '    AnimData* animData;\n'
                        '    JetSki* jetSki;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'hSAj S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    PoseSlot* handstand;\n'
                                  '    s32 skeleton;\n'
                                  '    AnimData* animData;\n'
                                  '    JetSki* jetSki;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'hSAj S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    PoseSlot* handstand;\n'
                                  '    s32 skeleton;\n'
                                  '    AnimData* animData;\n'
                                  '    JetSki* jetSki;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')],
 'HSJA S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    s32 skeleton;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    AnimData* animData;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n    if (anim >= 26) {\n')],
 'HSJA S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    s32 skeleton;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    AnimData* animData;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'hSJA S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    PoseSlot* handstand;\n'
                        '    s32 skeleton;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    AnimData* animData;\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'hSJA S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    PoseSlot* handstand;\n'
                        '    s32 skeleton;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    AnimData* animData;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    if (anim >= 26) {\n')],
 'hSJA S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    PoseSlot* handstand;\n'
                                  '    s32 skeleton;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    AnimData* animData;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'hSJA S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    PoseSlot* handstand;\n'
                                  '    s32 skeleton;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    AnimData* animData;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    if (anim >= 26) {\n')],
 'HSjA S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    s32 skeleton;\n'
                        '    JetSki* jetSki;\n'
                        '    AnimData* animData;\n'),
                       ('    if (anim >= 26) {\n',
                        '    jetSki = &JetSkis[playerId];\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'HSjA S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    s32 skeleton;\n'
                        '    JetSki* jetSki;\n'
                        '    AnimData* animData;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'HSjA S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    s32 skeleton;\n'
                                  '    JetSki* jetSki;\n'
                                  '    AnimData* animData;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'HSjA S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    s32 skeleton;\n'
                                  '    JetSki* jetSki;\n'
                                  '    AnimData* animData;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')],
 'hSjA S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    PoseSlot* handstand;\n'
                        '    s32 skeleton;\n'
                        '    JetSki* jetSki;\n'
                        '    AnimData* animData;\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'hSjA S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    PoseSlot* handstand;\n'
                        '    s32 skeleton;\n'
                        '    JetSki* jetSki;\n'
                        '    AnimData* animData;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'hSjA S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    PoseSlot* handstand;\n'
                                  '    s32 skeleton;\n'
                                  '    JetSki* jetSki;\n'
                                  '    AnimData* animData;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'hSjA S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    PoseSlot* handstand;\n'
                                  '    s32 skeleton;\n'
                                  '    JetSki* jetSki;\n'
                                  '    AnimData* animData;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')],
 'HASJ S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    AnimData* animData;\n'
                        '    s32 skeleton;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n    if (anim >= 26) {\n')],
 'HASJ S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    AnimData* animData;\n'
                                  '    s32 skeleton;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'hASJ S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    PoseSlot* handstand;\n'
                        '    AnimData* animData;\n'
                        '    s32 skeleton;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'hASJ S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    PoseSlot* handstand;\n'
                        '    AnimData* animData;\n'
                        '    s32 skeleton;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    if (anim >= 26) {\n')],
 'hASJ S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    PoseSlot* handstand;\n'
                                  '    AnimData* animData;\n'
                                  '    s32 skeleton;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'hASJ S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    PoseSlot* handstand;\n'
                                  '    AnimData* animData;\n'
                                  '    s32 skeleton;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    if (anim >= 26) {\n')],
 'HASj S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    AnimData* animData;\n'
                        '    s32 skeleton;\n'
                        '    JetSki* jetSki;\n'),
                       ('    if (anim >= 26) {\n',
                        '    jetSki = &JetSkis[playerId];\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'HASj S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    AnimData* animData;\n'
                        '    s32 skeleton;\n'
                        '    JetSki* jetSki;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'HASj S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    AnimData* animData;\n'
                                  '    s32 skeleton;\n'
                                  '    JetSki* jetSki;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'HASj S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    AnimData* animData;\n'
                                  '    s32 skeleton;\n'
                                  '    JetSki* jetSki;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')],
 'hASj S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    PoseSlot* handstand;\n'
                        '    AnimData* animData;\n'
                        '    s32 skeleton;\n'
                        '    JetSki* jetSki;\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'hASj S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    PoseSlot* handstand;\n'
                        '    AnimData* animData;\n'
                        '    s32 skeleton;\n'
                        '    JetSki* jetSki;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'hASj S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    PoseSlot* handstand;\n'
                                  '    AnimData* animData;\n'
                                  '    s32 skeleton;\n'
                                  '    JetSki* jetSki;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'hASj S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    PoseSlot* handstand;\n'
                                  '    AnimData* animData;\n'
                                  '    s32 skeleton;\n'
                                  '    JetSki* jetSki;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')],
 'HAJS S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    AnimData* animData;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n    if (anim >= 26) {\n')],
 'HAJS S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    AnimData* animData;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'hAJS S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    PoseSlot* handstand;\n'
                        '    AnimData* animData;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton;\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'hAJS S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    PoseSlot* handstand;\n'
                        '    AnimData* animData;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    if (anim >= 26) {\n')],
 'hAJS S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    PoseSlot* handstand;\n'
                                  '    AnimData* animData;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'hAJS S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    PoseSlot* handstand;\n'
                                  '    AnimData* animData;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    if (anim >= 26) {\n')],
 'HAjS S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    AnimData* animData;\n'
                        '    JetSki* jetSki;\n'
                        '    s32 skeleton;\n'),
                       ('    if (anim >= 26) {\n',
                        '    jetSki = &JetSkis[playerId];\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'HAjS S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    AnimData* animData;\n'
                        '    JetSki* jetSki;\n'
                        '    s32 skeleton;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'HAjS S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    AnimData* animData;\n'
                                  '    JetSki* jetSki;\n'
                                  '    s32 skeleton;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'HAjS S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    AnimData* animData;\n'
                                  '    JetSki* jetSki;\n'
                                  '    s32 skeleton;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')],
 'hAjS S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    PoseSlot* handstand;\n'
                        '    AnimData* animData;\n'
                        '    JetSki* jetSki;\n'
                        '    s32 skeleton;\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'hAjS S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    PoseSlot* handstand;\n'
                        '    AnimData* animData;\n'
                        '    JetSki* jetSki;\n'
                        '    s32 skeleton;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'hAjS S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    PoseSlot* handstand;\n'
                                  '    AnimData* animData;\n'
                                  '    JetSki* jetSki;\n'
                                  '    s32 skeleton;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'hAjS S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    PoseSlot* handstand;\n'
                                  '    AnimData* animData;\n'
                                  '    JetSki* jetSki;\n'
                                  '    s32 skeleton;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')],
 'HJSA S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton;\n'
                        '    AnimData* animData;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n    if (anim >= 26) {\n')],
 'HJSA S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton;\n'
                                  '    AnimData* animData;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'hJSA S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    PoseSlot* handstand;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton;\n'
                        '    AnimData* animData;\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'hJSA S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    PoseSlot* handstand;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton;\n'
                        '    AnimData* animData;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    if (anim >= 26) {\n')],
 'hJSA S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    PoseSlot* handstand;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton;\n'
                                  '    AnimData* animData;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'hJSA S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    PoseSlot* handstand;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton;\n'
                                  '    AnimData* animData;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    if (anim >= 26) {\n')],
 'HjSA S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    JetSki* jetSki;\n'
                        '    s32 skeleton;\n'
                        '    AnimData* animData;\n'),
                       ('    if (anim >= 26) {\n',
                        '    jetSki = &JetSkis[playerId];\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'HjSA S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    JetSki* jetSki;\n'
                        '    s32 skeleton;\n'
                        '    AnimData* animData;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'HjSA S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    JetSki* jetSki;\n'
                                  '    s32 skeleton;\n'
                                  '    AnimData* animData;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'HjSA S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    JetSki* jetSki;\n'
                                  '    s32 skeleton;\n'
                                  '    AnimData* animData;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')],
 'hjSA S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    PoseSlot* handstand;\n'
                        '    JetSki* jetSki;\n'
                        '    s32 skeleton;\n'
                        '    AnimData* animData;\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'hjSA S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    PoseSlot* handstand;\n'
                        '    JetSki* jetSki;\n'
                        '    s32 skeleton;\n'
                        '    AnimData* animData;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'hjSA S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    PoseSlot* handstand;\n'
                                  '    JetSki* jetSki;\n'
                                  '    s32 skeleton;\n'
                                  '    AnimData* animData;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'hjSA S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    PoseSlot* handstand;\n'
                                  '    JetSki* jetSki;\n'
                                  '    s32 skeleton;\n'
                                  '    AnimData* animData;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')],
 'HJAS S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    AnimData* animData;\n'
                        '    s32 skeleton;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n    if (anim >= 26) {\n')],
 'HJAS S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    AnimData* animData;\n'
                                  '    s32 skeleton;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'hJAS S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    PoseSlot* handstand;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    AnimData* animData;\n'
                        '    s32 skeleton;\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'hJAS S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    PoseSlot* handstand;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    AnimData* animData;\n'
                        '    s32 skeleton;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    if (anim >= 26) {\n')],
 'hJAS S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    PoseSlot* handstand;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    AnimData* animData;\n'
                                  '    s32 skeleton;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'hJAS S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    PoseSlot* handstand;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    AnimData* animData;\n'
                                  '    s32 skeleton;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    if (anim >= 26) {\n')],
 'HjAS S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    JetSki* jetSki;\n'
                        '    AnimData* animData;\n'
                        '    s32 skeleton;\n'),
                       ('    if (anim >= 26) {\n',
                        '    jetSki = &JetSkis[playerId];\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'HjAS S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    JetSki* jetSki;\n'
                        '    AnimData* animData;\n'
                        '    s32 skeleton;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'HjAS S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    JetSki* jetSki;\n'
                                  '    AnimData* animData;\n'
                                  '    s32 skeleton;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'HjAS S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    JetSki* jetSki;\n'
                                  '    AnimData* animData;\n'
                                  '    s32 skeleton;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')],
 'hjAS S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    PoseSlot* handstand;\n'
                        '    JetSki* jetSki;\n'
                        '    AnimData* animData;\n'
                        '    s32 skeleton;\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'hjAS S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    PoseSlot* handstand;\n'
                        '    JetSki* jetSki;\n'
                        '    AnimData* animData;\n'
                        '    s32 skeleton;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'hjAS S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    PoseSlot* handstand;\n'
                                  '    JetSki* jetSki;\n'
                                  '    AnimData* animData;\n'
                                  '    s32 skeleton;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'hjAS S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    PoseSlot* handstand;\n'
                                  '    JetSki* jetSki;\n'
                                  '    AnimData* animData;\n'
                                  '    s32 skeleton;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')],
 'ASHJ S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    AnimData* animData;\n'
                        '    s32 skeleton;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n    if (anim >= 26) {\n')],
 'ASHJ S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    AnimData* animData;\n'
                                  '    s32 skeleton;\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'AShJ S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    AnimData* animData;\n'
                        '    s32 skeleton;\n'
                        '    PoseSlot* handstand;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'AShJ S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    AnimData* animData;\n'
                        '    s32 skeleton;\n'
                        '    PoseSlot* handstand;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    if (anim >= 26) {\n')],
 'AShJ S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    AnimData* animData;\n'
                                  '    s32 skeleton;\n'
                                  '    PoseSlot* handstand;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'AShJ S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    AnimData* animData;\n'
                                  '    s32 skeleton;\n'
                                  '    PoseSlot* handstand;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    if (anim >= 26) {\n')],
 'ASHj S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    AnimData* animData;\n'
                        '    s32 skeleton;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    JetSki* jetSki;\n'),
                       ('    if (anim >= 26) {\n',
                        '    jetSki = &JetSkis[playerId];\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'ASHj S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    AnimData* animData;\n'
                        '    s32 skeleton;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    JetSki* jetSki;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'ASHj S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    AnimData* animData;\n'
                                  '    s32 skeleton;\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    JetSki* jetSki;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'ASHj S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    AnimData* animData;\n'
                                  '    s32 skeleton;\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    JetSki* jetSki;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')],
 'AShj S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    AnimData* animData;\n'
                        '    s32 skeleton;\n'
                        '    PoseSlot* handstand;\n'
                        '    JetSki* jetSki;\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'AShj S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    AnimData* animData;\n'
                        '    s32 skeleton;\n'
                        '    PoseSlot* handstand;\n'
                        '    JetSki* jetSki;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'AShj S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    AnimData* animData;\n'
                                  '    s32 skeleton;\n'
                                  '    PoseSlot* handstand;\n'
                                  '    JetSki* jetSki;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'AShj S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    AnimData* animData;\n'
                                  '    s32 skeleton;\n'
                                  '    PoseSlot* handstand;\n'
                                  '    JetSki* jetSki;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')],
 'ASJH S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    AnimData* animData;\n'
                        '    s32 skeleton;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n    if (anim >= 26) {\n')],
 'ASJH S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    AnimData* animData;\n'
                                  '    s32 skeleton;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'ASJh S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    AnimData* animData;\n'
                        '    s32 skeleton;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    PoseSlot* handstand;\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'ASJh S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    AnimData* animData;\n'
                        '    s32 skeleton;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    PoseSlot* handstand;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    if (anim >= 26) {\n')],
 'ASJh S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    AnimData* animData;\n'
                                  '    s32 skeleton;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    PoseSlot* handstand;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'ASJh S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    AnimData* animData;\n'
                                  '    s32 skeleton;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    PoseSlot* handstand;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    if (anim >= 26) {\n')],
 'ASjH S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    AnimData* animData;\n'
                        '    s32 skeleton;\n'
                        '    JetSki* jetSki;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'),
                       ('    if (anim >= 26) {\n',
                        '    jetSki = &JetSkis[playerId];\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'ASjH S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    AnimData* animData;\n'
                        '    s32 skeleton;\n'
                        '    JetSki* jetSki;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'ASjH S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    AnimData* animData;\n'
                                  '    s32 skeleton;\n'
                                  '    JetSki* jetSki;\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'ASjH S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    AnimData* animData;\n'
                                  '    s32 skeleton;\n'
                                  '    JetSki* jetSki;\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')],
 'ASjh S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    AnimData* animData;\n'
                        '    s32 skeleton;\n'
                        '    JetSki* jetSki;\n'
                        '    PoseSlot* handstand;\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'ASjh S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    AnimData* animData;\n'
                        '    s32 skeleton;\n'
                        '    JetSki* jetSki;\n'
                        '    PoseSlot* handstand;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'ASjh S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    AnimData* animData;\n'
                                  '    s32 skeleton;\n'
                                  '    JetSki* jetSki;\n'
                                  '    PoseSlot* handstand;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'ASjh S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    AnimData* animData;\n'
                                  '    s32 skeleton;\n'
                                  '    JetSki* jetSki;\n'
                                  '    PoseSlot* handstand;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')],
 'AHSJ S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    AnimData* animData;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    s32 skeleton;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n    if (anim >= 26) {\n')],
 'AHSJ S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    AnimData* animData;\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    s32 skeleton;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'AhSJ S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    AnimData* animData;\n'
                        '    PoseSlot* handstand;\n'
                        '    s32 skeleton;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'AhSJ S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    AnimData* animData;\n'
                        '    PoseSlot* handstand;\n'
                        '    s32 skeleton;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    if (anim >= 26) {\n')],
 'AhSJ S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    AnimData* animData;\n'
                                  '    PoseSlot* handstand;\n'
                                  '    s32 skeleton;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'AhSJ S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    AnimData* animData;\n'
                                  '    PoseSlot* handstand;\n'
                                  '    s32 skeleton;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    if (anim >= 26) {\n')],
 'AHSj S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    AnimData* animData;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    s32 skeleton;\n'
                        '    JetSki* jetSki;\n'),
                       ('    if (anim >= 26) {\n',
                        '    jetSki = &JetSkis[playerId];\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'AHSj S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    AnimData* animData;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    s32 skeleton;\n'
                        '    JetSki* jetSki;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'AHSj S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    AnimData* animData;\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    s32 skeleton;\n'
                                  '    JetSki* jetSki;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'AHSj S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    AnimData* animData;\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    s32 skeleton;\n'
                                  '    JetSki* jetSki;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')],
 'AhSj S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    AnimData* animData;\n'
                        '    PoseSlot* handstand;\n'
                        '    s32 skeleton;\n'
                        '    JetSki* jetSki;\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'AhSj S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    AnimData* animData;\n'
                        '    PoseSlot* handstand;\n'
                        '    s32 skeleton;\n'
                        '    JetSki* jetSki;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'AhSj S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    AnimData* animData;\n'
                                  '    PoseSlot* handstand;\n'
                                  '    s32 skeleton;\n'
                                  '    JetSki* jetSki;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'AhSj S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    AnimData* animData;\n'
                                  '    PoseSlot* handstand;\n'
                                  '    s32 skeleton;\n'
                                  '    JetSki* jetSki;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')],
 'AHJS S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    AnimData* animData;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n    if (anim >= 26) {\n')],
 'AHJS S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    AnimData* animData;\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'AhJS S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    AnimData* animData;\n'
                        '    PoseSlot* handstand;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton;\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'AhJS S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    AnimData* animData;\n'
                        '    PoseSlot* handstand;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    if (anim >= 26) {\n')],
 'AhJS S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    AnimData* animData;\n'
                                  '    PoseSlot* handstand;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'AhJS S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    AnimData* animData;\n'
                                  '    PoseSlot* handstand;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    if (anim >= 26) {\n')],
 'AHjS S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    AnimData* animData;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    JetSki* jetSki;\n'
                        '    s32 skeleton;\n'),
                       ('    if (anim >= 26) {\n',
                        '    jetSki = &JetSkis[playerId];\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'AHjS S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    AnimData* animData;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    JetSki* jetSki;\n'
                        '    s32 skeleton;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'AHjS S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    AnimData* animData;\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    JetSki* jetSki;\n'
                                  '    s32 skeleton;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'AHjS S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    AnimData* animData;\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    JetSki* jetSki;\n'
                                  '    s32 skeleton;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')],
 'AhjS S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    AnimData* animData;\n'
                        '    PoseSlot* handstand;\n'
                        '    JetSki* jetSki;\n'
                        '    s32 skeleton;\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'AhjS S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    AnimData* animData;\n'
                        '    PoseSlot* handstand;\n'
                        '    JetSki* jetSki;\n'
                        '    s32 skeleton;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'AhjS S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    AnimData* animData;\n'
                                  '    PoseSlot* handstand;\n'
                                  '    JetSki* jetSki;\n'
                                  '    s32 skeleton;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'AhjS S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    AnimData* animData;\n'
                                  '    PoseSlot* handstand;\n'
                                  '    JetSki* jetSki;\n'
                                  '    s32 skeleton;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')],
 'AJSH S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    AnimData* animData;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n    if (anim >= 26) {\n')],
 'AJSH S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    AnimData* animData;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton;\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'AJSh S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    AnimData* animData;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton;\n'
                        '    PoseSlot* handstand;\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'AJSh S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    AnimData* animData;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton;\n'
                        '    PoseSlot* handstand;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    if (anim >= 26) {\n')],
 'AJSh S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    AnimData* animData;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton;\n'
                                  '    PoseSlot* handstand;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'AJSh S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    AnimData* animData;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton;\n'
                                  '    PoseSlot* handstand;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    if (anim >= 26) {\n')],
 'AjSH S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    AnimData* animData;\n'
                        '    JetSki* jetSki;\n'
                        '    s32 skeleton;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'),
                       ('    if (anim >= 26) {\n',
                        '    jetSki = &JetSkis[playerId];\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'AjSH S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    AnimData* animData;\n'
                        '    JetSki* jetSki;\n'
                        '    s32 skeleton;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'AjSH S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    AnimData* animData;\n'
                                  '    JetSki* jetSki;\n'
                                  '    s32 skeleton;\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'AjSH S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    AnimData* animData;\n'
                                  '    JetSki* jetSki;\n'
                                  '    s32 skeleton;\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')],
 'AjSh S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    AnimData* animData;\n'
                        '    JetSki* jetSki;\n'
                        '    s32 skeleton;\n'
                        '    PoseSlot* handstand;\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'AjSh S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    AnimData* animData;\n'
                        '    JetSki* jetSki;\n'
                        '    s32 skeleton;\n'
                        '    PoseSlot* handstand;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'AjSh S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    AnimData* animData;\n'
                                  '    JetSki* jetSki;\n'
                                  '    s32 skeleton;\n'
                                  '    PoseSlot* handstand;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'AjSh S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    AnimData* animData;\n'
                                  '    JetSki* jetSki;\n'
                                  '    s32 skeleton;\n'
                                  '    PoseSlot* handstand;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')],
 'AJHS S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    AnimData* animData;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    s32 skeleton;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n    if (anim >= 26) {\n')],
 'AJHS S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    AnimData* animData;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    s32 skeleton;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'AJhS S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    AnimData* animData;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    PoseSlot* handstand;\n'
                        '    s32 skeleton;\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'AJhS S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    AnimData* animData;\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    PoseSlot* handstand;\n'
                        '    s32 skeleton;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    if (anim >= 26) {\n')],
 'AJhS S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    AnimData* animData;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    PoseSlot* handstand;\n'
                                  '    s32 skeleton;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'AJhS S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    AnimData* animData;\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    PoseSlot* handstand;\n'
                                  '    s32 skeleton;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    if (anim >= 26) {\n')],
 'AjHS S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    AnimData* animData;\n'
                        '    JetSki* jetSki;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    s32 skeleton;\n'),
                       ('    if (anim >= 26) {\n',
                        '    jetSki = &JetSkis[playerId];\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'AjHS S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    AnimData* animData;\n'
                        '    JetSki* jetSki;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    s32 skeleton;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'AjHS S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    AnimData* animData;\n'
                                  '    JetSki* jetSki;\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    s32 skeleton;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'AjHS S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    AnimData* animData;\n'
                                  '    JetSki* jetSki;\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    s32 skeleton;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')],
 'AjhS S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    AnimData* animData;\n'
                        '    JetSki* jetSki;\n'
                        '    PoseSlot* handstand;\n'
                        '    s32 skeleton;\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'AjhS S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    AnimData* animData;\n'
                        '    JetSki* jetSki;\n'
                        '    PoseSlot* handstand;\n'
                        '    s32 skeleton;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'AjhS S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    AnimData* animData;\n'
                                  '    JetSki* jetSki;\n'
                                  '    PoseSlot* handstand;\n'
                                  '    s32 skeleton;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'AjhS S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    AnimData* animData;\n'
                                  '    JetSki* jetSki;\n'
                                  '    PoseSlot* handstand;\n'
                                  '    s32 skeleton;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')],
 'JSHA S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    AnimData* animData;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n    if (anim >= 26) {\n')],
 'JSHA S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton;\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    AnimData* animData;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'JShA S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton;\n'
                        '    PoseSlot* handstand;\n'
                        '    AnimData* animData;\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'JShA S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton;\n'
                        '    PoseSlot* handstand;\n'
                        '    AnimData* animData;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    if (anim >= 26) {\n')],
 'JShA S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton;\n'
                                  '    PoseSlot* handstand;\n'
                                  '    AnimData* animData;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'JShA S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton;\n'
                                  '    PoseSlot* handstand;\n'
                                  '    AnimData* animData;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    if (anim >= 26) {\n')],
 'jSHA S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki;\n'
                        '    s32 skeleton;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    AnimData* animData;\n'),
                       ('    if (anim >= 26) {\n',
                        '    jetSki = &JetSkis[playerId];\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'jSHA S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki;\n'
                        '    s32 skeleton;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    AnimData* animData;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'jSHA S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki;\n'
                                  '    s32 skeleton;\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    AnimData* animData;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'jSHA S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki;\n'
                                  '    s32 skeleton;\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    AnimData* animData;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')],
 'jShA S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki;\n'
                        '    s32 skeleton;\n'
                        '    PoseSlot* handstand;\n'
                        '    AnimData* animData;\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'jShA S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki;\n'
                        '    s32 skeleton;\n'
                        '    PoseSlot* handstand;\n'
                        '    AnimData* animData;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'jShA S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki;\n'
                                  '    s32 skeleton;\n'
                                  '    PoseSlot* handstand;\n'
                                  '    AnimData* animData;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'jShA S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki;\n'
                                  '    s32 skeleton;\n'
                                  '    PoseSlot* handstand;\n'
                                  '    AnimData* animData;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')],
 'JSAH S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton;\n'
                        '    AnimData* animData;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n    if (anim >= 26) {\n')],
 'JSAH S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton;\n'
                                  '    AnimData* animData;\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'JSAh S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton;\n'
                        '    AnimData* animData;\n'
                        '    PoseSlot* handstand;\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'JSAh S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton;\n'
                        '    AnimData* animData;\n'
                        '    PoseSlot* handstand;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    if (anim >= 26) {\n')],
 'JSAh S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton;\n'
                                  '    AnimData* animData;\n'
                                  '    PoseSlot* handstand;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'JSAh S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton;\n'
                                  '    AnimData* animData;\n'
                                  '    PoseSlot* handstand;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    if (anim >= 26) {\n')],
 'jSAH S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki;\n'
                        '    s32 skeleton;\n'
                        '    AnimData* animData;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'),
                       ('    if (anim >= 26) {\n',
                        '    jetSki = &JetSkis[playerId];\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'jSAH S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki;\n'
                        '    s32 skeleton;\n'
                        '    AnimData* animData;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'jSAH S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki;\n'
                                  '    s32 skeleton;\n'
                                  '    AnimData* animData;\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'jSAH S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki;\n'
                                  '    s32 skeleton;\n'
                                  '    AnimData* animData;\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')],
 'jSAh S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki;\n'
                        '    s32 skeleton;\n'
                        '    AnimData* animData;\n'
                        '    PoseSlot* handstand;\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'jSAh S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki;\n'
                        '    s32 skeleton;\n'
                        '    AnimData* animData;\n'
                        '    PoseSlot* handstand;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'jSAh S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki;\n'
                                  '    s32 skeleton;\n'
                                  '    AnimData* animData;\n'
                                  '    PoseSlot* handstand;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'jSAh S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki;\n'
                                  '    s32 skeleton;\n'
                                  '    AnimData* animData;\n'
                                  '    PoseSlot* handstand;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')],
 'JHSA S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    s32 skeleton;\n'
                        '    AnimData* animData;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n    if (anim >= 26) {\n')],
 'JHSA S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    s32 skeleton;\n'
                                  '    AnimData* animData;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'JhSA S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    PoseSlot* handstand;\n'
                        '    s32 skeleton;\n'
                        '    AnimData* animData;\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'JhSA S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    PoseSlot* handstand;\n'
                        '    s32 skeleton;\n'
                        '    AnimData* animData;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    if (anim >= 26) {\n')],
 'JhSA S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    PoseSlot* handstand;\n'
                                  '    s32 skeleton;\n'
                                  '    AnimData* animData;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'JhSA S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    PoseSlot* handstand;\n'
                                  '    s32 skeleton;\n'
                                  '    AnimData* animData;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    if (anim >= 26) {\n')],
 'jHSA S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    s32 skeleton;\n'
                        '    AnimData* animData;\n'),
                       ('    if (anim >= 26) {\n',
                        '    jetSki = &JetSkis[playerId];\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'jHSA S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    s32 skeleton;\n'
                        '    AnimData* animData;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'jHSA S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki;\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    s32 skeleton;\n'
                                  '    AnimData* animData;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'jHSA S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki;\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    s32 skeleton;\n'
                                  '    AnimData* animData;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')],
 'jhSA S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki;\n'
                        '    PoseSlot* handstand;\n'
                        '    s32 skeleton;\n'
                        '    AnimData* animData;\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'jhSA S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki;\n'
                        '    PoseSlot* handstand;\n'
                        '    s32 skeleton;\n'
                        '    AnimData* animData;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'jhSA S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki;\n'
                                  '    PoseSlot* handstand;\n'
                                  '    s32 skeleton;\n'
                                  '    AnimData* animData;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'jhSA S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki;\n'
                                  '    PoseSlot* handstand;\n'
                                  '    s32 skeleton;\n'
                                  '    AnimData* animData;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')],
 'JHAS S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    AnimData* animData;\n'
                        '    s32 skeleton;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n    if (anim >= 26) {\n')],
 'JHAS S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    AnimData* animData;\n'
                                  '    s32 skeleton;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'JhAS S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    PoseSlot* handstand;\n'
                        '    AnimData* animData;\n'
                        '    s32 skeleton;\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'JhAS S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    PoseSlot* handstand;\n'
                        '    AnimData* animData;\n'
                        '    s32 skeleton;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    if (anim >= 26) {\n')],
 'JhAS S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    PoseSlot* handstand;\n'
                                  '    AnimData* animData;\n'
                                  '    s32 skeleton;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'JhAS S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    PoseSlot* handstand;\n'
                                  '    AnimData* animData;\n'
                                  '    s32 skeleton;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    if (anim >= 26) {\n')],
 'jHAS S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    AnimData* animData;\n'
                        '    s32 skeleton;\n'),
                       ('    if (anim >= 26) {\n',
                        '    jetSki = &JetSkis[playerId];\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'jHAS S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    AnimData* animData;\n'
                        '    s32 skeleton;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'jHAS S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki;\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    AnimData* animData;\n'
                                  '    s32 skeleton;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'jHAS S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki;\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    AnimData* animData;\n'
                                  '    s32 skeleton;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')],
 'jhAS S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki;\n'
                        '    PoseSlot* handstand;\n'
                        '    AnimData* animData;\n'
                        '    s32 skeleton;\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'jhAS S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki;\n'
                        '    PoseSlot* handstand;\n'
                        '    AnimData* animData;\n'
                        '    s32 skeleton;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'jhAS S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki;\n'
                                  '    PoseSlot* handstand;\n'
                                  '    AnimData* animData;\n'
                                  '    s32 skeleton;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'jhAS S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki;\n'
                                  '    PoseSlot* handstand;\n'
                                  '    AnimData* animData;\n'
                                  '    s32 skeleton;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')],
 'JASH S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    AnimData* animData;\n'
                        '    s32 skeleton;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n    if (anim >= 26) {\n')],
 'JASH S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    AnimData* animData;\n'
                                  '    s32 skeleton;\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'JASh S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    AnimData* animData;\n'
                        '    s32 skeleton;\n'
                        '    PoseSlot* handstand;\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'JASh S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    AnimData* animData;\n'
                        '    s32 skeleton;\n'
                        '    PoseSlot* handstand;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    if (anim >= 26) {\n')],
 'JASh S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    AnimData* animData;\n'
                                  '    s32 skeleton;\n'
                                  '    PoseSlot* handstand;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'JASh S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    AnimData* animData;\n'
                                  '    s32 skeleton;\n'
                                  '    PoseSlot* handstand;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    if (anim >= 26) {\n')],
 'jASH S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki;\n'
                        '    AnimData* animData;\n'
                        '    s32 skeleton;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'),
                       ('    if (anim >= 26) {\n',
                        '    jetSki = &JetSkis[playerId];\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'jASH S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki;\n'
                        '    AnimData* animData;\n'
                        '    s32 skeleton;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'jASH S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki;\n'
                                  '    AnimData* animData;\n'
                                  '    s32 skeleton;\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'jASH S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki;\n'
                                  '    AnimData* animData;\n'
                                  '    s32 skeleton;\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')],
 'jASh S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki;\n'
                        '    AnimData* animData;\n'
                        '    s32 skeleton;\n'
                        '    PoseSlot* handstand;\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'jASh S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki;\n'
                        '    AnimData* animData;\n'
                        '    s32 skeleton;\n'
                        '    PoseSlot* handstand;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'jASh S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki;\n'
                                  '    AnimData* animData;\n'
                                  '    s32 skeleton;\n'
                                  '    PoseSlot* handstand;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'jASh S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki;\n'
                                  '    AnimData* animData;\n'
                                  '    s32 skeleton;\n'
                                  '    PoseSlot* handstand;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')],
 'JAHS S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    AnimData* animData;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    s32 skeleton;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n    if (anim >= 26) {\n')],
 'JAHS S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    AnimData* animData;\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    s32 skeleton;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'JAhS S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    AnimData* animData;\n'
                        '    PoseSlot* handstand;\n'
                        '    s32 skeleton;\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'JAhS S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    AnimData* animData;\n'
                        '    PoseSlot* handstand;\n'
                        '    s32 skeleton;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    if (anim >= 26) {\n')],
 'JAhS S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    AnimData* animData;\n'
                                  '    PoseSlot* handstand;\n'
                                  '    s32 skeleton;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'JAhS S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    AnimData* animData;\n'
                                  '    PoseSlot* handstand;\n'
                                  '    s32 skeleton;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    if (anim >= 26) {\n')],
 'jAHS S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki;\n'
                        '    AnimData* animData;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    s32 skeleton;\n'),
                       ('    if (anim >= 26) {\n',
                        '    jetSki = &JetSkis[playerId];\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'jAHS S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki;\n'
                        '    AnimData* animData;\n'
                        '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                        '    s32 skeleton;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'jAHS S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki;\n'
                                  '    AnimData* animData;\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    s32 skeleton;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'jAHS S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki;\n'
                                  '    AnimData* animData;\n'
                                  '    PoseSlot* handstand = &HandstandPoseSlot;\n'
                                  '    s32 skeleton;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')],
 'jAhS S=jetSki-> a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki;\n'
                        '    AnimData* animData;\n'
                        '    PoseSlot* handstand;\n'
                        '    s32 skeleton;\n'),
                       ('    if (anim >= 26) {\n',
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    if (anim >= 26) {\n')],
 'jAhS S=jetSki-> b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                       ('    AnimData* animData;\n', ''),
                       ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki = &JetSkis[playerId];\n'
                        '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                        's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                        '    JetSki* jetSki;\n'
                        '    AnimData* animData;\n'
                        '    PoseSlot* handstand;\n'
                        '    s32 skeleton;\n'),
                       ('    if (anim >= 26) {\n',
                        '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                        '    handstand = &HandstandPoseSlot;\n'
                        '    jetSki = &JetSkis[playerId];\n'
                        '    if (anim >= 26) {\n')],
 'jAhS S=JetSkis[playerId]. a': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki;\n'
                                  '    AnimData* animData;\n'
                                  '    PoseSlot* handstand;\n'
                                  '    s32 skeleton;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    if (anim >= 26) {\n')],
 'jAhS S=JetSkis[playerId]. b': [('    PoseSlot* handstand = &HandstandPoseSlot;\n', ''),
                                 ('    AnimData* animData;\n', ''),
                                 ('s32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki = &JetSkis[playerId];\n'
                                  '    s32 skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n',
                                  's32 BuildHandstandPose(s32 playerId, PoseSlot* slot, RiderAnim anim, s32 frame) {\n'
                                  '    JetSki* jetSki;\n'
                                  '    AnimData* animData;\n'
                                  '    PoseSlot* handstand;\n'
                                  '    s32 skeleton;\n'),
                                 ('    if (anim >= 26) {\n',
                                  '    skeleton = JetSkis[playerId].e00_riderOrSkeletonIndexMaybe;\n'
                                  '    handstand = &HandstandPoseSlot;\n'
                                  '    jetSki = &JetSkis[playerId];\n'
                                  '    if (anim >= 26) {\n')]}

TRIED = {'dist0': "2026-12-04: did not compile against the source's 301/71; seeded from an earlier agent's scratch file",
 'jetSki last': "2026-12-04: 284/80 against the source's 301/71; seeded from an earlier agent's scratch file",
 'label before ey': "2026-12-04: 301/71 against the source's 301/71; seeded from an earlier agent's scratch file",
 'elbow direct': "2026-12-04: 313/83 against the source's 301/71; seeded from an earlier agent's scratch file",
 'hand direct': "2026-12-04: 269/99 against the source's 301/71; seeded from an earlier agent's scratch file",
 'shoulder direct': "2026-12-04: 333/136 against the source's 301/71; seeded from an earlier agent's scratch file",
 'elbow+hand direct': "2026-12-04: 294/123 against the source's 301/71; seeded from an earlier agent's scratch file",
 'elbow+shoulder direct': "2026-12-04: 373/114 against the source's 301/71; seeded from an earlier agent's scratch "
                          'file',
 'diag const idx': "2026-12-04: 351/77 against the source's 301/71; seeded from an earlier agent's scratch file",
 'jetSki after animData, assigned first': "2026-12-04: 284/80 against the source's 301/71; seeded from an earlier "
                                          "agent's scratch file",
 'both as statements': "2026-12-04: 299/91 against the source's 301/71; seeded from an earlier agent's scratch file",
 'k dot first': "2026-12-04: 301/71 against the source's 301/71; seeded from an earlier agent's scratch file",
 'k zyx': "2026-12-04: 330/84 against the source's 301/71; seeded from an earlier agent's scratch file",
 'k x(y+z)': "2026-12-04: 330/84 against the source's 301/71; seeded from an earlier agent's scratch file",
 'k u*d': "2026-12-04: 301/71 against the source's 301/71; seeded from an earlier agent's scratch file",
 'lean swap': "2026-12-04: 301/71 against the source's 301/71; seeded from an earlier agent's scratch file",
 'diag x temp': "2026-12-04: 301/71 against the source's 301/71; seeded from an earlier agent's scratch file",
 'diag dx split': "2026-12-04: 414/79 against the source's 301/71; seeded from an earlier agent's scratch file",
 'diag x in dx': "2026-12-04: 301/71 against the source's 301/71; seeded from an earlier agent's scratch file",
 'skel via jetSki': "2026-12-04: 304/76 against the source's 301/71; seeded from an earlier agent's scratch file",
 'stmts, skel via jetSki, decl after animData': "2026-12-04: 316/100 against the source's 301/71; seeded from an "
                                                "earlier agent's scratch file",
 'stmts, skel via jetSki, decl after track': "2026-12-04: 316/100 against the source's 301/71; seeded from an earlier "
                                             "agent's scratch file",
 'stmts, skel via JetSkis, decl after track': "2026-12-04: 299/91 against the source's 301/71; seeded from an earlier "
                                              "agent's scratch file",
 'skel init via jetSki? no; jetSki stmt, decl after track': "2026-12-04: 284/80 against the source's 301/71; seeded "
                                                            "from an earlier agent's scratch file",
 'stmts, skel via jetSki, decl after handstand': "2026-12-04: 344/100 against the source's 301/71; seeded from an "
                                                 "earlier agent's scratch file",
 'stmts, skel via JetSkis, decl after handstand': "2026-12-04: 327/91 against the source's 301/71; seeded from an "
                                                  "earlier agent's scratch file",
 'skel init via jetSki? no; jetSki stmt, decl after handstand': "2026-12-04: 312/80 against the source's 301/71; "
                                                                "seeded from an earlier agent's scratch file",
 'stmts, skel via jetSki, decl after nextFrame': "2026-12-04: 316/100 against the source's 301/71; seeded from an "
                                                 "earlier agent's scratch file",
 'stmts, skel via JetSkis, decl after nextFrame': "2026-12-04: 299/91 against the source's 301/71; seeded from an "
                                                  "earlier agent's scratch file",
 'skel init via jetSki? no; jetSki stmt, decl after nextFrame': "2026-12-04: 284/80 against the source's 301/71; "
                                                                "seeded from an earlier agent's scratch file",
 'stmts, skel via jetSki, decl after i': "2026-12-04: 316/100 against the source's 301/71; seeded from an earlier "
                                         "agent's scratch file",
 'stmts, skel via JetSkis, decl after i': "2026-12-04: 299/91 against the source's 301/71; seeded from an earlier "
                                          "agent's scratch file",
 'skel init via jetSki? no; jetSki stmt, decl after i': "2026-12-04: 284/80 against the source's 301/71; seeded from "
                                                        "an earlier agent's scratch file",
 'J+S(jetSki) after animData': "2026-12-16: 165/29 against the source's 102/0",
 'J+S(JetSkis) after animData': "2026-12-06: 341/87 against the source's 296/67",
 'J after animData, S(jetSki) first': "2026-12-04: 284/80 against the source's 301/71; seeded from an earlier agent's "
                                      'scratch file',
 'J+S(jetSki) after track': "2026-12-16: 165/29 against the source's 102/0",
 'J+S(JetSkis) after track': "2026-12-06: 341/87 against the source's 296/67",
 'J after track, S(jetSki) first': "2026-12-04: 284/80 against the source's 301/71; seeded from an earlier agent's "
                                   'scratch file',
 'J+S(jetSki) after nextFrame': "2026-12-16: 128/29 against the source's 102/0",
 'J+S(JetSkis) after nextFrame': "2026-12-06: 310/87 against the source's 296/67",
 'J after nextFrame, S(jetSki) first': "2026-12-04: 284/80 against the source's 301/71; seeded from an earlier agent's "
                                       'scratch file',
 'J+S(jetSki) after i': "2026-12-16: 128/29 against the source's 102/0",
 'J+S(JetSkis) after i': "2026-12-04: 320/91 against the source's 301/71; seeded from an earlier agent's scratch file",
 'J after i, S(jetSki) first': "2026-12-04: 284/80 against the source's 301/71; seeded from an earlier agent's scratch "
                               'file',
 'J+S(jetSki) after id': "2026-12-16: 128/29 against the source's 102/0",
 'J+S(JetSkis) after id': "2026-12-04: 320/91 against the source's 301/71; seeded from an earlier agent's scratch file",
 'J after id, S(jetSki) first': "2026-12-04: 284/80 against the source's 301/71; seeded from an earlier agent's "
                                'scratch file',
 'J+S(jetSki) after range': "2026-12-04: 337/100 against the source's 301/71; seeded from an earlier agent's scratch "
                            'file',
 'J+S(JetSkis) after range': "2026-12-04: 320/91 against the source's 301/71; seeded from an earlier agent's scratch "
                             'file',
 'no_track_both': "2026-12-05: 323/93 against the source's 301/71",
 'no_track_first': "2026-12-05: 301/71 against the source's 301/71",
 'no_track_second': "2026-12-05: 301/71 against the source's 301/71",
 'lean+offs after k': "2026-12-06: 350/79 against the source's 296/67",
 'lean after k': "2026-12-06: 294/111 against the source's 296/67",
 'lean before dx': "2026-12-06: 295/75 against the source's 296/67",
 'lean+offs before dx': "2026-12-06: 346/70 against the source's 296/67",
 'ex after y store': "2026-12-06: 300/87 against the source's 296/67",
 'ex ey ez after z store': "2026-12-06: 305/85 against the source's 296/67",
 'x y z then ex ey ez, k in two steps': "2026-12-06: 305/85 against the source's 296/67",
 'k in two steps': "2026-12-06: 296/67 against the source's 296/67",
 'hint1 before lean': "2026-12-06: 344/78 against the source's 296/67",
 'lean as table times slip': "2026-12-06: 296/67 against the source's 296/67",
 'J+S(JetSkis) after BoneFrame* hand;': "2026-12-06: 328/88 against the source's 296/67",
 'S(JetSkis) stays, J after BoneFrame* hand;, skel via ptr no': "2026-12-06: 312/76 against the source's 296/67",
 'J+S(jetSki) after BoneFrame* hand;': "2026-12-06: 329/91 against the source's 296/67",
 'J+S(JetSkis) after s32 yawOnlyTracks[9] = { BONE_': "2026-12-06: 327/87 against the source's 296/67",
 'S(JetSkis) stays, J after s32 yawOnlyTracks[9] = { BONE_, skel via ptr no': "2026-12-06: 312/76 against the source's "
                                                                              '296/67',
 'J+S(jetSki) after s32 yawOnlyTracks[9] = { BONE_': "2026-12-06: 485/96 against the source's 296/67",
 'J+S(JetSkis) after PoseSlot* handstand = &Handsta': "2026-12-06: 322/87 against the source's 296/67",
 'S(JetSkis) stays, J after PoseSlot* handstand = &Handsta, skel via ptr no': "2026-12-11: 174/43 against the source's "
                                                                              '163/34; On base5.c/base6.c: where '
                                                                              'jetSki (and skeleton) are declared and '
                                                                              'assigned',
 'J+S(jetSki) after PoseSlot* handstand = &Handsta': "2026-12-06: 339/96 against the source's 296/67",
 'J+S(JetSkis) after AnimFrame* animFrame;': "2026-12-06: 341/87 against the source's 296/67",
 'S(JetSkis) stays, J after AnimFrame* animFrame;, skel via ptr no': "2026-12-11: 139/43 against the source's 163/34; "
                                                                     'On base5.c/base6.c: where jetSki (and skeleton) '
                                                                     'are declared and assigned',
 'J+S(jetSki) after AnimFrame* animFrame;': "2026-12-16: 165/29 against the source's 102/0",
 'diag: ey in y statement (cut before z)': "2026-12-06: 308/97 against the source's 296/67; fakematch",
 'diag: ex in x statement': "2026-12-06: 296/67 against the source's 296/67; fakematch",
 'diag: both': "2026-12-06: 308/97 against the source's 296/67; fakematch",
 'hint1 via shoulder/elbow/hand': "2026-12-08: 276/174 against the source's 296/67",
 'hint1 via elbow': "2026-12-08: 281/80 against the source's 296/67",
 'offs x z y': "2026-12-08: 297/67 against the source's 296/67",
 'Vec off, declared after id': "2026-12-08: 510/123 against the source's 296/67",
 'Vec off, declared after range': "2026-12-08: 510/123 against the source's 296/67",
 'Vec off, declared after k': "2026-12-08: 510/123 against the source's 296/67",
 'Vec off, declared after lean': "2026-12-08: 510/123 against the source's 296/67",
 'Vec off and hints': "2026-12-08: 514/143 against the source's 296/67",
 'Vec hints': "2026-12-08: 433/182 against the source's 296/67",
 'hint helper f32, hint0': "2026-12-08: 371/161 against the source's 296/67",
 'hint helper f32, both': "2026-12-08: 364/136 against the source's 296/67",
 'hint helper f32, both direct': "2026-12-08: 422/141 against the source's 296/67",
 'left: (p + d + k*u) + off': "2026-12-08: 296/67 against the source's 296/67",
 'left: off + (d + p + k*u)': "2026-12-08: 296/67 against the source's 296/67",
 'left: off + (p + d) + k*u': "2026-12-08: 351/72 against the source's 296/67",
 'left: off + (p + (d + k*u))': "2026-12-08: 258/117 against the source's 296/67",
 'left: off + (k*u + (p + d))': "2026-12-08: 296/83 against the source's 296/67",
 'lean inline in offs': "2026-12-08: 304/67 against the source's 296/67",
 'ptrs before dx': "2026-12-08: 358/113 against the source's 296/67",
 'ptrs before comment': "2026-12-08: 358/113 against the source's 296/67",
 'ptrs before k': "2026-12-08: 296/67 against the source's 296/67",
 'ptrs before dx, dx via shoulder': "2026-12-08: 358/113 against the source's 296/67",
 'ptrs before dx, dxyz via shoulder': "2026-12-08: 380/128 against the source's 296/67",
 'chains store first': "2026-12-10: 325/72 against the source's 296/67; 2026-12-10",
 'chains store first + hand direct in hint0': "2026-12-10: 291/96 against the source's 296/67; 2026-12-10",
 'extent: dx via shoulder + k holds lean + hint0 direct + chains store first': '2026-12-10: 264/107 against the '
                                                                               "source's 296/67; 2026-12-10: gives the "
                                                                               "original's first elbow block extent "
                                                                               '(ey in it, next block from z); k '
                                                                               'reused for the lean, dx alone via the '
                                                                               'pointer; fakematch',
 'stores as separate statements (both arms)': "2026-12-11: 249/101 against the source's 163/34; On base9.c (the "
                                              'committed source, 2026-12-11): the spellings it replaced, one at a time',
 'stores chained into x/y/z (both arms)': "2026-12-11: 281/89 against the source's 163/34; On base9.c (the committed "
                                          'source, 2026-12-11): the spellings it replaced, one at a time',
 'stores as separate statements (left arm)': "2026-12-11: 249/101 against the source's 163/34; On base9.c (the "
                                             'committed source, 2026-12-11): the spellings it replaced, one at a time',
 'k reused for the squared length and the distance': "2026-12-11: 164/38 against the source's 163/34; On base9.c (the "
                                                     'committed source, 2026-12-11): the spellings it replaced, one at '
                                                     'a time',
 'distSq local': "2026-12-11: 195/55 against the source's 163/34; On base9.c (the committed source, 2026-12-11): the "
                 'spellings it replaced, one at a time',
 'dist declared last': "2026-12-11: 173/44 against the source's 163/34; On base9.c (the committed source, 2026-12-11): "
                       'the spellings it replaced, one at a time',
 'no dist (scale = r / sqrtf)': "2026-12-11: 225/80 against the source's 163/34; On base9.c (the committed source, "
                                '2026-12-11): the spellings it replaced, one at a time',
 'slip lean print at the end': "2026-12-11: 163/34 against the source's 163/34; On base7.c (natural f32 order): "
                               'combinations with the jetSki declaration, the distance declarations and the print',
 'D K H0 L H1': "2026-12-11: 186/49 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'D K H0 H1 L': "2026-12-11: 186/49 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'D K L H0 H1': "2026-12-11: 203/46 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'D K L H1 H0': "2026-12-11: 343/67 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'D K H1 H0 L': "2026-12-11: 365/95 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'D K H1 L H0': "2026-12-11: 343/73 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'D H0 K L H1': "2026-12-11: 186/49 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'D H0 K H1 L': "2026-12-11: 186/49 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'D H0 L K H1': "2026-12-11: 163/34 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'D H0 L H1 K': "2026-12-11: 163/34 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'D H0 H1 K L': "2026-12-11: 186/49 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'D L K H0 H1': "2026-12-11: 175/37 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'D L K H1 H0': "2026-12-11: 299/79 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'D L H0 K H1': "2026-12-11: 175/37 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'D L H0 H1 K': "2026-12-11: 175/37 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'D L H1 K H0': "2026-12-11: 299/79 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'D L H1 H0 K': "2026-12-11: 299/79 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'D H1 K H0 L': "2026-12-11: 365/95 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'D H1 K L H0': "2026-12-11: 343/73 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'D H1 H0 K L': "2026-12-11: 365/95 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'D H1 H0 L K': "2026-12-11: 329/85 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'D H1 L K H0': "2026-12-11: 300/65 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'D H1 L H0 K': "2026-12-11: 300/65 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'H0 D K L H1': "2026-12-11: 251/122 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'H0 D K H1 L': "2026-12-11: 284/100 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'H0 D L K H1': "2026-12-11: 252/104 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'H0 D L H1 K': "2026-12-11: 252/104 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'H0 D H1 K L': "2026-12-11: 284/100 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'H0 D H1 L K': "2026-12-11: 281/89 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'H0 L D K H1': "2026-12-11: 252/104 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'H0 L D H1 K': "2026-12-11: 252/104 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'H0 L H1 D K': "2026-12-11: 252/104 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'H0 H1 D K L': "2026-12-11: 284/100 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'H0 H1 D L K': "2026-12-11: 281/89 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'H0 H1 L D K': "2026-12-11: 281/89 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'L D K H0 H1': "2026-12-11: 175/37 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'L D K H1 H0': "2026-12-11: 299/79 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'L D H0 K H1': "2026-12-11: 175/37 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'L D H1 K H0': "2026-12-11: 299/79 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'L D H1 H0 K': "2026-12-11: 299/79 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'L H0 D K H1': "2026-12-11: 271/84 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'L H0 D H1 K': "2026-12-11: 271/84 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'L H0 H1 D K': "2026-12-11: 271/84 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'L H1 D K H0': "2026-12-11: 299/79 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'L H1 D H0 K': "2026-12-11: 299/79 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'L H1 H0 D K': "2026-12-11: 289/97 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'H1 D K H0 L': "2026-12-11: 365/95 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'H1 D K L H0': "2026-12-11: 343/73 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'H1 D H0 K L': "2026-12-11: 365/95 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'H1 D H0 L K': "2026-12-11: 329/85 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'H1 D L K H0': "2026-12-11: 300/65 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'H1 D L H0 K': "2026-12-11: 300/65 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'H1 H0 D K L': "2026-12-11: 305/106 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'H1 H0 D L K': "2026-12-11: 302/97 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'H1 H0 L D K': "2026-12-11: 302/97 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'H1 L D K H0': "2026-12-11: 300/65 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'H1 L D H0 K': "2026-12-11: 300/65 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'H1 L H0 D K': "2026-12-11: 263/100 against the source's 163/34; On base9.c: the units of the first elbow block in "
                'every order (dx/dy/dz before k)',
 'J, S decl after animData, J then S assigned (S via jetSki)': "2026-12-11: 226/63 against the source's 163/34; On "
                                                               'base5.c/base6.c: where jetSki (and skeleton) are '
                                                               'declared and assigned',
 'J, S decl after animData, J then S assigned (S via JetSkis)': "2026-12-11: 209/54 against the source's 163/34; On "
                                                                'base5.c/base6.c: where jetSki (and skeleton) are '
                                                                'declared and assigned',
 'J, S decl after track, J then S assigned (S via jetSki)': "2026-12-11: 226/63 against the source's 163/34; On "
                                                            'base5.c/base6.c: where jetSki (and skeleton) are declared '
                                                            'and assigned',
 'J, S decl after track, J then S assigned (S via JetSkis)': "2026-12-11: 209/54 against the source's 163/34; On "
                                                             'base5.c/base6.c: where jetSki (and skeleton) are '
                                                             'declared and assigned',
 'J decl after handstand, assigned first': "2026-12-11: 174/43 against the source's 163/34; On base5.c/base6.c: where "
                                           'jetSki (and skeleton) are declared and assigned',
 'J, S decl after handstand, J then S assigned (S via jetSki)': "2026-12-11: 206/63 against the source's 163/34; On "
                                                                'base5.c/base6.c: where jetSki (and skeleton) are '
                                                                'declared and assigned',
 'J, S decl after handstand, J then S assigned (S via JetSkis)': "2026-12-11: 189/54 against the source's 163/34; On "
                                                                 'base5.c/base6.c: where jetSki (and skeleton) are '
                                                                 'declared and assigned',
 'J, S decl after nextFrame, J then S assigned (S via jetSki)': "2026-12-11: 192/63 against the source's 163/34; On "
                                                                'base5.c/base6.c: where jetSki (and skeleton) are '
                                                                'declared and assigned',
 'J, S decl after nextFrame, J then S assigned (S via JetSkis)': "2026-12-11: 175/54 against the source's 163/34; On "
                                                                 'base5.c/base6.c: where jetSki (and skeleton) are '
                                                                 'declared and assigned',
 'J, S decl after i, J then S assigned (S via jetSki)': "2026-12-11: 192/63 against the source's 163/34; On "
                                                        'base5.c/base6.c: where jetSki (and skeleton) are declared and '
                                                        'assigned',
 'J, S decl after i, J then S assigned (S via JetSkis)': "2026-12-11: 175/54 against the source's 163/34; On "
                                                         'base5.c/base6.c: where jetSki (and skeleton) are declared '
                                                         'and assigned',
 'J decl after id, assigned first': "2026-12-11: 332/43 against the source's 163/34; On base5.c/base6.c: where jetSki "
                                    '(and skeleton) are declared and assigned',
 'J, S decl after id, J then S assigned (S via jetSki)': "2026-12-11: 192/63 against the source's 163/34; On "
                                                         'base5.c/base6.c: where jetSki (and skeleton) are declared '
                                                         'and assigned',
 'J, S decl after id, J then S assigned (S via JetSkis)': "2026-12-11: 175/54 against the source's 163/34; On "
                                                          'base5.c/base6.c: where jetSki (and skeleton) are declared '
                                                          'and assigned',
 'J decl after animFrame, assigned first': "2026-12-11: 139/43 against the source's 163/34; On base5.c/base6.c: where "
                                           'jetSki (and skeleton) are declared and assigned',
 'J, S decl after animFrame, J then S assigned (S via jetSki)': "2026-12-11: 226/63 against the source's 163/34; On "
                                                                'base5.c/base6.c: where jetSki (and skeleton) are '
                                                                'declared and assigned',
 'J, S decl after animFrame, J then S assigned (S via JetSkis)': "2026-12-11: 209/54 against the source's 163/34; On "
                                                                 'base5.c/base6.c: where jetSki (and skeleton) are '
                                                                 'declared and assigned',
 'between | J after animData | print': "2026-12-11: 139/43 against the source's 163/34; On base7.c (natural f32 "
                                       'order): combinations with the jetSki declaration, the distance declarations '
                                       'and the print',
 'between | J+init after animData | print': "2026-12-11: 139/43 against the source's 163/34; On base7.c (natural f32 "
                                            'order): combinations with the jetSki declaration, the distance '
                                            'declarations and the print',
 'S first no init, J+init after animData, S = via jetSki': "2026-12-11: 171/63 against the source's 163/34; On "
                                                           'base7.c: skeleton declared first and assigned after '
                                                           'jetSki, jetSki declared later',
 'S first no init, J+init after animData, S = via JetSkis': "2026-12-11: 154/54 against the source's 163/34; On "
                                                            'base7.c: skeleton declared first and assigned after '
                                                            'jetSki, jetSki declared later',
 'S first no init, J+init after track, S = via jetSki': "2026-12-11: 171/63 against the source's 163/34; On base7.c: "
                                                        'skeleton declared first and assigned after jetSki, jetSki '
                                                        'declared later',
 'S first no init, J+init after track, S = via JetSkis': "2026-12-11: 154/54 against the source's 163/34; On base7.c: "
                                                         'skeleton declared first and assigned after jetSki, jetSki '
                                                         'declared later',
 'S first no init, J+init after nextFrame, S = via jetSki': "2026-12-11: 171/63 against the source's 163/34; On "
                                                            'base7.c: skeleton declared first and assigned after '
                                                            'jetSki, jetSki declared later',
 'S first no init, J+init after nextFrame, S = via JetSkis': "2026-12-11: 154/54 against the source's 163/34; On "
                                                             'base7.c: skeleton declared first and assigned after '
                                                             'jetSki, jetSki declared later',
 'S first no init, J+init after handstand, S = via jetSki': "2026-12-11: 206/63 against the source's 163/34; On "
                                                            'base7.c: skeleton declared first and assigned after '
                                                            'jetSki, jetSki declared later',
 'S first no init, J after handstand, J then S assigned via jetSki': "2026-12-11: 206/63 against the source's 163/34; "
                                                                     'On base7.c: skeleton declared first and assigned '
                                                                     'after jetSki, jetSki declared later',
 'S first no init, J+init after handstand, S = via JetSkis': "2026-12-11: 189/54 against the source's 163/34; On "
                                                             'base7.c: skeleton declared first and assigned after '
                                                             'jetSki, jetSki declared later',
 'S first no init, J after handstand, J then S assigned via JetSkis': "2026-12-11: 189/54 against the source's 163/34; "
                                                                      'On base7.c: skeleton declared first and '
                                                                      'assigned after jetSki, jetSki declared later',
 'S first no init, J+init after id, S = via jetSki': "2026-12-11: 363/63 against the source's 163/34; On base7.c: "
                                                     'skeleton declared first and assigned after jetSki, jetSki '
                                                     'declared later',
 'S first no init, J after id, J then S assigned via jetSki': "2026-12-11: 363/63 against the source's 163/34; On "
                                                              'base7.c: skeleton declared first and assigned after '
                                                              'jetSki, jetSki declared later',
 'S first no init, J+init after id, S = via JetSkis': "2026-12-11: 340/54 against the source's 163/34; On base7.c: "
                                                      'skeleton declared first and assigned after jetSki, jetSki '
                                                      'declared later',
 'S first no init, J after id, J then S assigned via JetSkis': "2026-12-11: 340/54 against the source's 163/34; On "
                                                               'base7.c: skeleton declared first and assigned after '
                                                               'jetSki, jetSki declared later',
 '2026-12-16 no jetSki local': "2026-12-16: 384/195 against the source's 102/0",
 '2026-12-16 no jetSki local, skel via': "2026-12-16: 384/195 against the source's 102/0",
 '2026-12-16 J after animData, S after track': "2026-12-16: 165/29 against the source's 102/0",
 '2026-12-16 J after animData, S after animFrame': "2026-12-16: 165/29 against the source's 102/0",
 '2026-12-16 J after animData, S after nextFrame': "2026-12-16: 162/29 against the source's 102/0",
 '2026-12-16 J after animData, S after i': "2026-12-16: 162/29 against the source's 102/0",
 '2026-12-16 J after animData, S after id': "2026-12-16: 162/29 against the source's 102/0",
 '2026-12-16 J after track, S after animFrame': "2026-12-16: 165/29 against the source's 102/0",
 '2026-12-16 J after track, S after nextFrame': "2026-12-16: 162/29 against the source's 102/0",
 '2026-12-16 J after track, S after i': "2026-12-16: 162/29 against the source's 102/0",
 '2026-12-16 J after track, S after id': "2026-12-16: 162/29 against the source's 102/0",
 '2026-12-16 J after animFrame, S after nextFrame': "2026-12-16: 162/29 against the source's 102/0",
 '2026-12-16 J after animFrame, S after i': "2026-12-16: 162/29 against the source's 102/0",
 '2026-12-16 J after animFrame, S after id': "2026-12-16: 162/29 against the source's 102/0",
 '2026-12-16 J after nextFrame, S after i': "2026-12-16: 128/29 against the source's 102/0",
 '2026-12-16 J after nextFrame, S after id': "2026-12-16: 128/29 against the source's 102/0",
 '2026-12-16 J after i, S after id': "2026-12-16: 128/29 against the source's 102/0",
 '2026-12-16 S first, J+init after range, S = jetSki-> stmt': "2026-12-16: 323/29 against the source's 102/0",
 '2026-12-16 S first, J after range, both stmts, S = jetSki->': "2026-12-16: 323/29 against the source's 102/0",
 '2026-12-16 S first, J+init after range, S = JetSkis[playerId]. stmt': "2026-12-16: 300/20 against the source's 102/0",
 '2026-12-16 S first, J after range, both stmts, S = JetSkis[playerId].': "2026-12-16: 300/20 against the source's "
                                                                          '102/0',
 '2026-12-16 HAJS S via JetSkis': "2026-12-16: 117/0 against the source's 102/0",
 '2026-12-16 AHJS S via JetSkis': "2026-12-16: 117/0 against the source's 102/0",
 '2026-12-16 SHAJ S via JetSkis': "2026-12-16: 75/9 against the source's 102/0",
 '2026-12-16 HSAJ S via JetSkis': "2026-12-16: 75/9 against the source's 102/0",
 '2026-12-16 HJAS S via JetSkis': "2026-12-16: 117/0 against the source's 102/0",
 '2026-12-16 AJHS S via JetSkis': "2026-12-16: 122/0 against the source's 102/0",
 '2026-12-16 SAHJ S via JetSkis': "2026-12-16: 90/9 against the source's 102/0",
 '2026-12-16 HAJS S via jetSki': "2026-12-16: 120/5 against the source's 102/0",
 '2026-12-16 AHJS S via jetSki': "2026-12-16: 120/5 against the source's 102/0",
 '2026-12-16 HJAS S via jetSki': "2026-12-16: 120/5 against the source's 102/0",
 '2026-12-16 AJHS S via jetSki': "2026-12-16: 125/5 against the source's 102/0",
 '2026-12-16 H S A J, S stmt jetSki->': "2026-12-16: 95/17 against the source's 102/0",
 '2026-12-16 H S A J, S J stmts jetSki->': "2026-12-16: 107/29 against the source's 102/0",
 '2026-12-16 S H A J, S stmt jetSki->': "2026-12-16: 95/17 against the source's 102/0",
 '2026-12-16 H S A J, S stmt JetSkis[playerId].': "2026-12-16: 80/27 against the source's 102/0",
 '2026-12-16 H S A J, S J stmts JetSkis[playerId].': "2026-12-16: 90/20 against the source's 102/0",
 '2026-12-16 S H A J, S stmt JetSkis[playerId].': "2026-12-16: 80/27 against the source's 102/0",
 '2026-12-16 no handstand local': "2026-12-16: 313/17 against the source's 102/0",
 '2026-12-16 handstand no init, set before blend': "2026-12-16: 188/14 against the source's 102/0",
 '2026-12-16 handstand no init, set first': "2026-12-16: 102/0 against the source's 102/0",
 '2026-12-16 register jetSki': "2026-12-16: 102/0 against the source's 102/0",
 '2026-12-16 register handstand': "2026-12-16: 102/0 against the source's 102/0",
 '2026-12-16 register animData': "2026-12-16: 102/0 against the source's 102/0",
 '2026-12-16 register h+a': "2026-12-16: 102/0 against the source's 102/0",
 'no offset print': "2026-12-16: 175/34 against the source's 102/0",
 'offset print without the f64 casts': "2026-12-16: 175/34 against the source's 102/0",
 'offset print with lean, no casts': "2026-12-16: 175/34 against the source's 102/0",
 'offset print of x only': "2026-12-16: 102/0 against the source's 102/0",
 'k declared after dy': "2026-12-16: 123/0 against the source's 102/0",
 'k declared after dz': "2026-12-16: 126/0 against the source's 102/0",
 'R dot after dz': "2026-12-16: 102/0 against the source's 102/0; 2026-12-16 wt5: right-arm CSE prints",
 'R dot after k': "2026-12-16: 102/0 against the source's 102/0; 2026-12-16 wt5: right-arm CSE prints",
 'R sway after dz': "2026-12-16: 102/0 against the source's 102/0; 2026-12-16 wt5: right-arm CSE prints",
 'R sway before dx': "2026-12-16: 102/0 against the source's 102/0; 2026-12-16 wt5: right-arm CSE prints",
 'R elbow pos after k': "2026-12-16: 105/8 against the source's 102/0; 2026-12-16 wt5: right-arm CSE prints",
 'R pos+d after dz': "2026-12-16: 105/8 against the source's 102/0; 2026-12-16 wt5: right-arm CSE prints",
 'R dy pos after dy': "2026-12-16: 105/4 against the source's 102/0; 2026-12-16 wt5: right-arm CSE prints",
 'R elbow after ez': "2026-12-16: 134/4 against the source's 102/0; 2026-12-16 wt5: right-arm CSE prints",
 'R len after ez': "2026-12-16: 102/0 against the source's 102/0; 2026-12-16 wt5: right-arm CSE prints",
 'R ey elbow after ey': "2026-12-16: 103/4 against the source's 102/0; 2026-12-16 wt5: right-arm CSE prints",
 'R ky+dy after ex': "2026-12-16: 102/0 against the source's 102/0; 2026-12-16 wt5: right-arm CSE prints",
 'R k after ex': "2026-12-16: 102/0 against the source's 102/0; 2026-12-16 wt5: right-arm CSE prints",
 'R dx*up.x after dx': "2026-12-16: 101/0 against the source's 102/0; 2026-12-16 wt5: partial-product prints; "
                       'fakematch',
 'R dy*up.y after dy': "2026-12-16: 101/0 against the source's 102/0; 2026-12-16 wt5: partial-product prints; "
                       'fakematch',
 'R k*up after k': "2026-12-16: 104/4 against the source's 102/0; 2026-12-16 wt5: partial-product prints; fakematch",
 'R ky after ex': "2026-12-16: 79/4 against the source's 102/0; 2026-12-16 wt5: partial-product prints; fakematch",
 'R ky after k': "2026-12-16: 103/4 against the source's 102/0; 2026-12-16 wt5: partial-product prints; fakematch",
 'R kz after ex': "2026-12-16: 103/4 against the source's 102/0; 2026-12-16 wt5: partial-product prints; fakematch",
 'R kz after ey': "2026-12-16: 116/4 against the source's 102/0; 2026-12-16 wt5: partial-product prints; fakematch",
 'R upy after ex': "2026-12-16: 82/4 against the source's 102/0; 2026-12-16 wt5: partial-product prints; fakematch",
 'R ky ex after ex': "2026-12-16: 79/4 against the source's 102/0; 2026-12-16 wt5: partial-product prints; fakematch",
 'k before dx': "2026-12-16: 102/0 against the source's 102/0; 2026-12-16 wt5: k declaration",
 'k after lean': "2026-12-16: 126/0 against the source's 102/0; 2026-12-16 wt5: k declaration",
 'dy dx k dz': "2026-12-16: 123/0 against the source's 102/0; 2026-12-16 wt5: k declaration",
 'dx k dz dy': "2026-12-16: 136/0 against the source's 102/0; 2026-12-16 wt5: k declaration",
 'dx dz k dy': "2026-12-16: 142/0 against the source's 102/0; 2026-12-16 wt5: k declaration",
 'JSHA S via JetSkis': "2026-12-16: 72/0 against the source's 72/0",
 'JSHA S via jetSki': "2026-12-16: 75/5 against the source's 72/0",
 'JSAH S via JetSkis': "2026-12-16: 221/0 against the source's 72/0",
 'JSAH S via jetSki': "2026-12-16: 224/5 against the source's 72/0",
 'JHSA S via JetSkis': "2026-12-16: 72/0 against the source's 72/0",
 'JHSA S via jetSki': "2026-12-16: 75/5 against the source's 72/0",
 'JHAS S via JetSkis': "2026-12-16: 92/0 against the source's 72/0",
 'JHAS S via jetSki': "2026-12-16: 95/5 against the source's 72/0",
 'JASH S via JetSkis': "2026-12-16: 231/0 against the source's 72/0",
 'JASH S via jetSki': "2026-12-16: 234/5 against the source's 72/0",
 'JAHS S via JetSkis': "2026-12-16: 92/0 against the source's 72/0",
 'JAHS S via jetSki': "2026-12-16: 95/5 against the source's 72/0",
 'SJHA S via JetSkis': "2026-12-16: 88/9 against the source's 72/0",
 'SJAH S via JetSkis': "2026-12-16: 243/9 against the source's 72/0",
 'SHJA S via JetSkis': "2026-12-16: 83/9 against the source's 72/0",
 'SAJH S via JetSkis': "2026-12-16: 179/9 against the source's 72/0",
 'HJSA S via JetSkis': "2026-12-16: 67/0 against the source's 72/0",
 'HJSA S via jetSki': "2026-12-16: 70/5 against the source's 72/0",
 'HSJA S via JetSkis': "2026-12-16: 83/9 against the source's 72/0",
 'HASJ S via JetSkis': "2026-12-16: 48/9 against the source's 72/0",
 'AJSH S via JetSkis': "2026-12-16: 231/0 against the source's 72/0",
 'AJSH S via jetSki': "2026-12-16: 234/5 against the source's 72/0",
 'ASJH S via JetSkis': "2026-12-16: 198/9 against the source's 72/0",
 'ASHJ S via JetSkis': "2026-12-16: 53/9 against the source's 72/0",
 'AHSJ S via JetSkis': "2026-12-16: 48/9 against the source's 72/0",
 'S stmt via jetSki before check': "2026-12-16: 250/17 against the source's 72/0",
 'S stmt via JetSkis before check': "2026-12-16: 92/27 against the source's 72/0",
 'S J stmts via jetSki before check': "2026-12-16: 274/29 against the source's 72/0",
 'S stmt via jetSki after check': "2026-12-16: 113/29 against the source's 72/0",
 'no skeleton, animData via jetSki': "2026-12-16: did not compile against the source's 72/0",
 'S J stmts, J after check': "2026-12-16: 141/29 against the source's 72/0",
 'up left k only': "2026-12-16: 142/55 against the source's 72/0",
 'up left k only declK': "2026-12-16: 142/55 against the source's 72/0",
 'ShAJ S=jetSki-> a': "2026-12-16: 38/17 against the source's 72/0",
 'ShAJ S=jetSki-> b': "2026-12-16: 38/17 against the source's 72/0",
 'ShAJ S=JetSkis[playerId]. a': "2026-12-16: 23/27 against the source's 72/0",
 'ShAJ S=JetSkis[playerId]. b': "2026-12-16: 23/27 against the source's 72/0",
 'SHAj S=jetSki-> a': "2026-12-16: 50/29 against the source's 72/0",
 'SHAj S=jetSki-> b': "2026-12-16: 98/29 against the source's 72/0",
 'SHAj S=JetSkis[playerId]. a': "2026-12-16: 33/20 against the source's 72/0",
 'SHAj S=JetSkis[playerId]. b': "2026-12-16: 44/21 against the source's 72/0",
 'ShAj S=jetSki-> a': "2026-12-16: 50/29 against the source's 72/0",
 'ShAj S=jetSki-> b': "2026-12-16: 98/29 against the source's 72/0",
 'ShAj S=JetSkis[playerId]. a': "2026-12-16: 33/20 against the source's 72/0",
 'ShAj S=JetSkis[playerId]. b': "2026-12-16: 44/21 against the source's 72/0",
 'SHJA S=jetSki-> a': "2026-12-16: 103/17 against the source's 72/0",
 'SHJA S=JetSkis[playerId]. a': "2026-12-16: 88/27 against the source's 72/0",
 'ShJA S=jetSki-> a': "2026-12-16: 103/17 against the source's 72/0",
 'ShJA S=jetSki-> b': "2026-12-16: 103/17 against the source's 72/0",
 'ShJA S=JetSkis[playerId]. a': "2026-12-16: 88/27 against the source's 72/0",
 'ShJA S=JetSkis[playerId]. b': "2026-12-16: 88/27 against the source's 72/0",
 'SHjA S=jetSki-> a': "2026-12-16: 115/29 against the source's 72/0",
 'SHjA S=jetSki-> b': "2026-12-16: 124/29 against the source's 72/0",
 'SHjA S=JetSkis[playerId]. a': "2026-12-16: 98/20 against the source's 72/0",
 'SHjA S=JetSkis[playerId]. b': "2026-12-16: 109/21 against the source's 72/0",
 'ShjA S=jetSki-> a': "2026-12-16: 115/29 against the source's 72/0",
 'ShjA S=jetSki-> b': "2026-12-16: 124/29 against the source's 72/0",
 'ShjA S=JetSkis[playerId]. a': "2026-12-16: 98/20 against the source's 72/0",
 'ShjA S=JetSkis[playerId]. b': "2026-12-16: 109/21 against the source's 72/0",
 'SAHJ S=jetSki-> a': "2026-12-16: 186/17 against the source's 72/0",
 'SAHJ S=JetSkis[playerId]. a': "2026-12-16: 37/27 against the source's 72/0",
 'SAhJ S=jetSki-> a': "2026-12-16: 186/17 against the source's 72/0",
 'SAhJ S=jetSki-> b': "2026-12-16: 186/17 against the source's 72/0",
 'SAhJ S=JetSkis[playerId]. a': "2026-12-16: 37/27 against the source's 72/0",
 'SAhJ S=JetSkis[playerId]. b': "2026-12-16: 37/27 against the source's 72/0",
 'SAHj S=jetSki-> a': "2026-12-16: 210/29 against the source's 72/0",
 'SAHj S=jetSki-> b': "2026-12-16: 112/29 against the source's 72/0",
 'SAHj S=JetSkis[playerId]. a': "2026-12-16: 48/20 against the source's 72/0",
 'SAHj S=JetSkis[playerId]. b': "2026-12-16: 59/21 against the source's 72/0",
 'SAhj S=jetSki-> a': "2026-12-16: 210/29 against the source's 72/0",
 'SAhj S=jetSki-> b': "2026-12-16: 112/29 against the source's 72/0",
 'SAhj S=JetSkis[playerId]. a': "2026-12-16: 48/20 against the source's 72/0",
 'SAhj S=JetSkis[playerId]. b': "2026-12-16: 59/21 against the source's 72/0",
 'SAJH S=jetSki-> a': "2026-12-16: 186/17 against the source's 72/0",
 'SAJH S=JetSkis[playerId]. a': "2026-12-16: 175/27 against the source's 72/0",
 'SAJh S=jetSki-> a': "2026-12-16: 186/17 against the source's 72/0",
 'SAJh S=jetSki-> b': "2026-12-16: 186/17 against the source's 72/0",
 'SAJh S=JetSkis[playerId]. a': "2026-12-16: 175/27 against the source's 72/0",
 'SAJh S=JetSkis[playerId]. b': "2026-12-16: 175/27 against the source's 72/0",
 'SAjH S=jetSki-> a': "2026-12-16: 210/29 against the source's 72/0",
 'SAjH S=jetSki-> b': "2026-12-16: 250/29 against the source's 72/0",
 'SAjH S=JetSkis[playerId]. a': "2026-12-16: 187/20 against the source's 72/0",
 'SAjH S=JetSkis[playerId]. b': "2026-12-16: 198/21 against the source's 72/0",
 'SAjh S=jetSki-> a': "2026-12-16: 210/29 against the source's 72/0",
 'SAjh S=jetSki-> b': "2026-12-16: 250/29 against the source's 72/0",
 'SAjh S=JetSkis[playerId]. a': "2026-12-16: 187/20 against the source's 72/0",
 'SAjh S=JetSkis[playerId]. b': "2026-12-16: 198/21 against the source's 72/0",
 'SJHA S=jetSki-> a': "2026-12-16: 250/17 against the source's 72/0",
 'SJHA S=JetSkis[playerId]. a': "2026-12-16: 92/27 against the source's 72/0",
 'SJhA S=jetSki-> a': "2026-12-16: 250/17 against the source's 72/0",
 'SJhA S=jetSki-> b': "2026-12-16: 250/17 against the source's 72/0",
 'SJhA S=JetSkis[playerId]. a': "2026-12-16: 92/27 against the source's 72/0",
 'SJhA S=JetSkis[playerId]. b': "2026-12-16: 92/27 against the source's 72/0",
 'SjHA S=jetSki-> a': "2026-12-16: 274/29 against the source's 72/0",
 'SjHA S=jetSki-> b': "2026-12-16: 129/29 against the source's 72/0",
 'SjHA S=JetSkis[playerId]. a': "2026-12-16: 103/20 against the source's 72/0",
 'SjHA S=JetSkis[playerId]. b': "2026-12-16: 114/21 against the source's 72/0",
 'SjhA S=jetSki-> a': "2026-12-16: 274/29 against the source's 72/0",
 'SjhA S=jetSki-> b': "2026-12-16: 129/29 against the source's 72/0",
 'SjhA S=JetSkis[playerId]. a': "2026-12-16: 103/20 against the source's 72/0",
 'SjhA S=JetSkis[playerId]. b': "2026-12-16: 114/21 against the source's 72/0",
 'SJAH S=jetSki-> a': "2026-12-16: 250/17 against the source's 72/0",
 'SJAH S=JetSkis[playerId]. a': "2026-12-16: 239/27 against the source's 72/0",
 'SJAh S=jetSki-> a': "2026-12-16: 250/17 against the source's 72/0",
 'SJAh S=jetSki-> b': "2026-12-16: 250/17 against the source's 72/0",
 'SJAh S=JetSkis[playerId]. a': "2026-12-16: 239/27 against the source's 72/0",
 'SJAh S=JetSkis[playerId]. b': "2026-12-16: 239/27 against the source's 72/0",
 'SjAH S=jetSki-> a': "2026-12-16: 274/29 against the source's 72/0",
 'SjAH S=jetSki-> b': "2026-12-16: 282/29 against the source's 72/0",
 'SjAH S=JetSkis[playerId]. a': "2026-12-16: 251/20 against the source's 72/0",
 'SjAH S=JetSkis[playerId]. b': "2026-12-16: 262/21 against the source's 72/0",
 'SjAh S=jetSki-> a': "2026-12-16: 274/29 against the source's 72/0",
 'SjAh S=jetSki-> b': "2026-12-16: 282/29 against the source's 72/0",
 'SjAh S=JetSkis[playerId]. a': "2026-12-16: 251/20 against the source's 72/0",
 'SjAh S=JetSkis[playerId]. b': "2026-12-16: 262/21 against the source's 72/0",
 'hSAJ S=jetSki-> a': "2026-12-16: 38/17 against the source's 72/0",
 'hSAJ S=jetSki-> b': "2026-12-16: 38/17 against the source's 72/0",
 'hSAJ S=JetSkis[playerId]. a': "2026-12-16: 23/27 against the source's 72/0",
 'hSAJ S=JetSkis[playerId]. b': "2026-12-16: 23/27 against the source's 72/0",
 'HSAj S=jetSki-> b': "2026-12-16: 98/29 against the source's 72/0",
 'HSAj S=JetSkis[playerId]. b': "2026-12-16: 44/21 against the source's 72/0",
 'hSAj S=jetSki-> a': "2026-12-16: 50/29 against the source's 72/0",
 'hSAj S=jetSki-> b': "2026-12-16: 98/29 against the source's 72/0",
 'hSAj S=JetSkis[playerId]. a': "2026-12-16: 33/20 against the source's 72/0",
 'hSAj S=JetSkis[playerId]. b': "2026-12-16: 44/21 against the source's 72/0",
 'HSJA S=jetSki-> a': "2026-12-16: 103/17 against the source's 72/0",
 'HSJA S=JetSkis[playerId]. a': "2026-12-16: 88/27 against the source's 72/0",
 'hSJA S=jetSki-> a': "2026-12-16: 103/17 against the source's 72/0",
 'hSJA S=jetSki-> b': "2026-12-16: 103/17 against the source's 72/0",
 'hSJA S=JetSkis[playerId]. a': "2026-12-16: 88/27 against the source's 72/0",
 'hSJA S=JetSkis[playerId]. b': "2026-12-16: 88/27 against the source's 72/0",
 'HSjA S=jetSki-> a': "2026-12-16: 115/29 against the source's 72/0",
 'HSjA S=jetSki-> b': "2026-12-16: 124/29 against the source's 72/0",
 'HSjA S=JetSkis[playerId]. a': "2026-12-16: 98/20 against the source's 72/0",
 'HSjA S=JetSkis[playerId]. b': "2026-12-16: 109/21 against the source's 72/0",
 'hSjA S=jetSki-> a': "2026-12-16: 115/29 against the source's 72/0",
 'hSjA S=jetSki-> b': "2026-12-16: 124/29 against the source's 72/0",
 'hSjA S=JetSkis[playerId]. a': "2026-12-16: 98/20 against the source's 72/0",
 'hSjA S=JetSkis[playerId]. b': "2026-12-16: 109/21 against the source's 72/0",
 'HASJ S=jetSki-> a': "2026-12-16: 68/17 against the source's 72/0",
 'HASJ S=JetSkis[playerId]. a': "2026-12-16: 53/27 against the source's 72/0",
 'hASJ S=jetSki-> a': "2026-12-16: 68/17 against the source's 72/0",
 'hASJ S=jetSki-> b': "2026-12-16: 68/17 against the source's 72/0",
 'hASJ S=JetSkis[playerId]. a': "2026-12-16: 53/27 against the source's 72/0",
 'hASJ S=JetSkis[playerId]. b': "2026-12-16: 53/27 against the source's 72/0",
 'HASj S=jetSki-> a': "2026-12-16: 80/29 against the source's 72/0",
 'HASj S=jetSki-> b': "2026-12-16: 89/29 against the source's 72/0",
 'HASj S=JetSkis[playerId]. a': "2026-12-16: 63/20 against the source's 72/0",
 'HASj S=JetSkis[playerId]. b': "2026-12-16: 74/21 against the source's 72/0",
 'hASj S=jetSki-> a': "2026-12-16: 80/29 against the source's 72/0",
 'hASj S=jetSki-> b': "2026-12-16: 89/29 against the source's 72/0",
 'hASj S=JetSkis[playerId]. a': "2026-12-16: 63/20 against the source's 72/0",
 'hASj S=JetSkis[playerId]. b': "2026-12-16: 74/21 against the source's 72/0",
 'HAJS S=jetSki-> a': "2026-12-16: 123/17 against the source's 72/0",
 'HAJS S=JetSkis[playerId]. a': "2026-12-16: 108/27 against the source's 72/0",
 'hAJS S=jetSki-> a': "2026-12-16: 123/17 against the source's 72/0",
 'hAJS S=jetSki-> b': "2026-12-16: 123/17 against the source's 72/0",
 'hAJS S=JetSkis[playerId]. a': "2026-12-16: 108/27 against the source's 72/0",
 'hAJS S=JetSkis[playerId]. b': "2026-12-16: 108/27 against the source's 72/0",
 'HAjS S=jetSki-> a': "2026-12-16: 135/29 against the source's 72/0",
 'HAjS S=jetSki-> b': "2026-12-16: 144/29 against the source's 72/0",
 'HAjS S=JetSkis[playerId]. a': "2026-12-16: 118/20 against the source's 72/0",
 'HAjS S=JetSkis[playerId]. b': "2026-12-16: 129/21 against the source's 72/0",
 'hAjS S=jetSki-> a': "2026-12-16: 135/29 against the source's 72/0",
 'hAjS S=jetSki-> b': "2026-12-16: 144/29 against the source's 72/0",
 'hAjS S=JetSkis[playerId]. a': "2026-12-16: 118/20 against the source's 72/0",
 'hAjS S=JetSkis[playerId]. b': "2026-12-16: 129/21 against the source's 72/0",
 'HJSA S=jetSki-> a': "2026-12-16: 103/17 against the source's 72/0",
 'HJSA S=JetSkis[playerId]. a': "2026-12-16: 88/27 against the source's 72/0",
 'hJSA S=jetSki-> a': "2026-12-16: 103/17 against the source's 72/0",
 'hJSA S=jetSki-> b': "2026-12-16: 103/17 against the source's 72/0",
 'hJSA S=JetSkis[playerId]. a': "2026-12-16: 88/27 against the source's 72/0",
 'hJSA S=JetSkis[playerId]. b': "2026-12-16: 88/27 against the source's 72/0",
 'HjSA S=jetSki-> a': "2026-12-16: 115/29 against the source's 72/0",
 'HjSA S=jetSki-> b': "2026-12-16: 124/29 against the source's 72/0",
 'HjSA S=JetSkis[playerId]. a': "2026-12-16: 98/20 against the source's 72/0",
 'HjSA S=JetSkis[playerId]. b': "2026-12-16: 109/21 against the source's 72/0",
 'hjSA S=jetSki-> a': "2026-12-16: 115/29 against the source's 72/0",
 'hjSA S=jetSki-> b': "2026-12-16: 124/29 against the source's 72/0",
 'hjSA S=JetSkis[playerId]. a': "2026-12-16: 98/20 against the source's 72/0",
 'hjSA S=JetSkis[playerId]. b': "2026-12-16: 109/21 against the source's 72/0",
 'HJAS S=jetSki-> a': "2026-12-16: 123/17 against the source's 72/0",
 'HJAS S=JetSkis[playerId]. a': "2026-12-16: 108/27 against the source's 72/0",
 'hJAS S=jetSki-> a': "2026-12-16: 123/17 against the source's 72/0",
 'hJAS S=jetSki-> b': "2026-12-16: 123/17 against the source's 72/0",
 'hJAS S=JetSkis[playerId]. a': "2026-12-16: 108/27 against the source's 72/0",
 'hJAS S=JetSkis[playerId]. b': "2026-12-16: 108/27 against the source's 72/0",
 'HjAS S=jetSki-> a': "2026-12-16: 135/29 against the source's 72/0",
 'HjAS S=jetSki-> b': "2026-12-16: 144/29 against the source's 72/0",
 'HjAS S=JetSkis[playerId]. a': "2026-12-16: 118/20 against the source's 72/0",
 'HjAS S=JetSkis[playerId]. b': "2026-12-16: 129/21 against the source's 72/0",
 'hjAS S=jetSki-> a': "2026-12-16: 135/29 against the source's 72/0",
 'hjAS S=jetSki-> b': "2026-12-16: 144/29 against the source's 72/0",
 'hjAS S=JetSkis[playerId]. a': "2026-12-16: 118/20 against the source's 72/0",
 'hjAS S=JetSkis[playerId]. b': "2026-12-16: 129/21 against the source's 72/0",
 'ASHJ S=jetSki-> a': "2026-12-16: 205/17 against the source's 72/0",
 'ASHJ S=JetSkis[playerId]. a': "2026-12-16: 57/27 against the source's 72/0",
 'AShJ S=jetSki-> a': "2026-12-16: 205/17 against the source's 72/0",
 'AShJ S=jetSki-> b': "2026-12-16: 205/17 against the source's 72/0",
 'AShJ S=JetSkis[playerId]. a': "2026-12-16: 57/27 against the source's 72/0",
 'AShJ S=JetSkis[playerId]. b': "2026-12-16: 57/27 against the source's 72/0",
 'ASHj S=jetSki-> a': "2026-12-16: 229/29 against the source's 72/0",
 'ASHj S=jetSki-> b': "2026-12-16: 94/29 against the source's 72/0",
 'ASHj S=JetSkis[playerId]. a': "2026-12-16: 68/20 against the source's 72/0",
 'ASHj S=JetSkis[playerId]. b': "2026-12-16: 79/21 against the source's 72/0",
 'AShj S=jetSki-> a': "2026-12-16: 229/29 against the source's 72/0",
 'AShj S=jetSki-> b': "2026-12-16: 94/29 against the source's 72/0",
 'AShj S=JetSkis[playerId]. a': "2026-12-16: 68/20 against the source's 72/0",
 'AShj S=JetSkis[playerId]. b': "2026-12-16: 79/21 against the source's 72/0",
 'ASJH S=jetSki-> a': "2026-12-16: 205/17 against the source's 72/0",
 'ASJH S=JetSkis[playerId]. a': "2026-12-16: 194/27 against the source's 72/0",
 'ASJh S=jetSki-> a': "2026-12-16: 205/17 against the source's 72/0",
 'ASJh S=jetSki-> b': "2026-12-16: 205/17 against the source's 72/0",
 'ASJh S=JetSkis[playerId]. a': "2026-12-16: 194/27 against the source's 72/0",
 'ASJh S=JetSkis[playerId]. b': "2026-12-16: 194/27 against the source's 72/0",
 'ASjH S=jetSki-> a': "2026-12-16: 229/29 against the source's 72/0",
 'ASjH S=jetSki-> b': "2026-12-16: 269/29 against the source's 72/0",
 'ASjH S=JetSkis[playerId]. a': "2026-12-16: 206/20 against the source's 72/0",
 'ASjH S=JetSkis[playerId]. b': "2026-12-16: 217/21 against the source's 72/0",
 'ASjh S=jetSki-> a': "2026-12-16: 229/29 against the source's 72/0",
 'ASjh S=jetSki-> b': "2026-12-16: 269/29 against the source's 72/0",
 'ASjh S=JetSkis[playerId]. a': "2026-12-16: 206/20 against the source's 72/0",
 'ASjh S=JetSkis[playerId]. b': "2026-12-16: 217/21 against the source's 72/0",
 'AHSJ S=jetSki-> a': "2026-12-16: 68/17 against the source's 72/0",
 'AHSJ S=JetSkis[playerId]. a': "2026-12-16: 53/27 against the source's 72/0",
 'AhSJ S=jetSki-> a': "2026-12-16: 68/17 against the source's 72/0",
 'AhSJ S=jetSki-> b': "2026-12-16: 68/17 against the source's 72/0",
 'AhSJ S=JetSkis[playerId]. a': "2026-12-16: 53/27 against the source's 72/0",
 'AhSJ S=JetSkis[playerId]. b': "2026-12-16: 53/27 against the source's 72/0",
 'AHSj S=jetSki-> a': "2026-12-16: 80/29 against the source's 72/0",
 'AHSj S=jetSki-> b': "2026-12-16: 89/29 against the source's 72/0",
 'AHSj S=JetSkis[playerId]. a': "2026-12-16: 63/20 against the source's 72/0",
 'AHSj S=JetSkis[playerId]. b': "2026-12-16: 74/21 against the source's 72/0",
 'AhSj S=jetSki-> a': "2026-12-16: 80/29 against the source's 72/0",
 'AhSj S=jetSki-> b': "2026-12-16: 89/29 against the source's 72/0",
 'AhSj S=JetSkis[playerId]. a': "2026-12-16: 63/20 against the source's 72/0",
 'AhSj S=JetSkis[playerId]. b': "2026-12-16: 74/21 against the source's 72/0",
 'AHJS S=jetSki-> a': "2026-12-16: 123/17 against the source's 72/0",
 'AHJS S=JetSkis[playerId]. a': "2026-12-16: 108/27 against the source's 72/0",
 'AhJS S=jetSki-> a': "2026-12-16: 123/17 against the source's 72/0",
 'AhJS S=jetSki-> b': "2026-12-16: 123/17 against the source's 72/0",
 'AhJS S=JetSkis[playerId]. a': "2026-12-16: 108/27 against the source's 72/0",
 'AhJS S=JetSkis[playerId]. b': "2026-12-16: 108/27 against the source's 72/0",
 'AHjS S=jetSki-> a': "2026-12-16: 135/29 against the source's 72/0",
 'AHjS S=jetSki-> b': "2026-12-16: 144/29 against the source's 72/0",
 'AHjS S=JetSkis[playerId]. a': "2026-12-16: 118/20 against the source's 72/0",
 'AHjS S=JetSkis[playerId]. b': "2026-12-16: 129/21 against the source's 72/0",
 'AhjS S=jetSki-> a': "2026-12-16: 135/29 against the source's 72/0",
 'AhjS S=jetSki-> b': "2026-12-16: 144/29 against the source's 72/0",
 'AhjS S=JetSkis[playerId]. a': "2026-12-16: 118/20 against the source's 72/0",
 'AhjS S=JetSkis[playerId]. b': "2026-12-16: 129/21 against the source's 72/0",
 'AJSH S=jetSki-> a': "2026-12-16: 260/17 against the source's 72/0",
 'AJSH S=JetSkis[playerId]. a': "2026-12-16: 249/27 against the source's 72/0",
 'AJSh S=jetSki-> a': "2026-12-16: 260/17 against the source's 72/0",
 'AJSh S=jetSki-> b': "2026-12-16: 260/17 against the source's 72/0",
 'AJSh S=JetSkis[playerId]. a': "2026-12-16: 249/27 against the source's 72/0",
 'AJSh S=JetSkis[playerId]. b': "2026-12-16: 249/27 against the source's 72/0",
 'AjSH S=jetSki-> a': "2026-12-16: 284/29 against the source's 72/0",
 'AjSH S=jetSki-> b': "2026-12-16: 292/29 against the source's 72/0",
 'AjSH S=JetSkis[playerId]. a': "2026-12-16: 261/20 against the source's 72/0",
 'AjSH S=JetSkis[playerId]. b': "2026-12-16: 272/21 against the source's 72/0",
 'AjSh S=jetSki-> a': "2026-12-16: 284/29 against the source's 72/0",
 'AjSh S=jetSki-> b': "2026-12-16: 292/29 against the source's 72/0",
 'AjSh S=JetSkis[playerId]. a': "2026-12-16: 261/20 against the source's 72/0",
 'AjSh S=JetSkis[playerId]. b': "2026-12-16: 272/21 against the source's 72/0",
 'AJHS S=jetSki-> a': "2026-12-16: 260/17 against the source's 72/0",
 'AJHS S=JetSkis[playerId]. a': "2026-12-16: 112/27 against the source's 72/0",
 'AJhS S=jetSki-> a': "2026-12-16: 260/17 against the source's 72/0",
 'AJhS S=jetSki-> b': "2026-12-16: 260/17 against the source's 72/0",
 'AJhS S=JetSkis[playerId]. a': "2026-12-16: 112/27 against the source's 72/0",
 'AJhS S=JetSkis[playerId]. b': "2026-12-16: 112/27 against the source's 72/0",
 'AjHS S=jetSki-> a': "2026-12-16: 284/29 against the source's 72/0",
 'AjHS S=jetSki-> b': "2026-12-16: 149/29 against the source's 72/0",
 'AjHS S=JetSkis[playerId]. a': "2026-12-16: 123/20 against the source's 72/0",
 'AjHS S=JetSkis[playerId]. b': "2026-12-16: 134/21 against the source's 72/0",
 'AjhS S=jetSki-> a': "2026-12-16: 284/29 against the source's 72/0",
 'AjhS S=jetSki-> b': "2026-12-16: 149/29 against the source's 72/0",
 'AjhS S=JetSkis[playerId]. a': "2026-12-16: 123/20 against the source's 72/0",
 'AjhS S=JetSkis[playerId]. b': "2026-12-16: 134/21 against the source's 72/0",
 'JSHA S=jetSki-> a': "2026-12-16: 250/17 against the source's 72/0",
 'JSHA S=JetSkis[playerId]. a': "2026-12-16: 92/27 against the source's 72/0",
 'JShA S=jetSki-> a': "2026-12-16: 250/17 against the source's 72/0",
 'JShA S=jetSki-> b': "2026-12-16: 250/17 against the source's 72/0",
 'JShA S=JetSkis[playerId]. a': "2026-12-16: 92/27 against the source's 72/0",
 'JShA S=JetSkis[playerId]. b': "2026-12-16: 92/27 against the source's 72/0",
 'jSHA S=jetSki-> a': "2026-12-16: 274/29 against the source's 72/0",
 'jSHA S=jetSki-> b': "2026-12-16: 129/29 against the source's 72/0",
 'jSHA S=JetSkis[playerId]. a': "2026-12-16: 103/20 against the source's 72/0",
 'jSHA S=JetSkis[playerId]. b': "2026-12-16: 114/21 against the source's 72/0",
 'jShA S=jetSki-> a': "2026-12-16: 274/29 against the source's 72/0",
 'jShA S=jetSki-> b': "2026-12-16: 129/29 against the source's 72/0",
 'jShA S=JetSkis[playerId]. a': "2026-12-16: 103/20 against the source's 72/0",
 'jShA S=JetSkis[playerId]. b': "2026-12-16: 114/21 against the source's 72/0",
 'JSAH S=jetSki-> a': "2026-12-16: 250/17 against the source's 72/0",
 'JSAH S=JetSkis[playerId]. a': "2026-12-16: 239/27 against the source's 72/0",
 'JSAh S=jetSki-> a': "2026-12-16: 250/17 against the source's 72/0",
 'JSAh S=jetSki-> b': "2026-12-16: 250/17 against the source's 72/0",
 'JSAh S=JetSkis[playerId]. a': "2026-12-16: 239/27 against the source's 72/0",
 'JSAh S=JetSkis[playerId]. b': "2026-12-16: 239/27 against the source's 72/0",
 'jSAH S=jetSki-> a': "2026-12-16: 274/29 against the source's 72/0",
 'jSAH S=jetSki-> b': "2026-12-16: 282/29 against the source's 72/0",
 'jSAH S=JetSkis[playerId]. a': "2026-12-16: 251/20 against the source's 72/0",
 'jSAH S=JetSkis[playerId]. b': "2026-12-16: 262/21 against the source's 72/0",
 'jSAh S=jetSki-> a': "2026-12-16: 274/29 against the source's 72/0",
 'jSAh S=jetSki-> b': "2026-12-16: 282/29 against the source's 72/0",
 'jSAh S=JetSkis[playerId]. a': "2026-12-16: 251/20 against the source's 72/0",
 'jSAh S=JetSkis[playerId]. b': "2026-12-16: 262/21 against the source's 72/0",
 'JHSA S=jetSki-> a': "2026-12-16: 107/17 against the source's 72/0",
 'JHSA S=JetSkis[playerId]. a': "2026-12-16: 92/27 against the source's 72/0",
 'JhSA S=jetSki-> a': "2026-12-16: 107/17 against the source's 72/0",
 'JhSA S=jetSki-> b': "2026-12-16: 107/17 against the source's 72/0",
 'JhSA S=JetSkis[playerId]. a': "2026-12-16: 92/27 against the source's 72/0",
 'JhSA S=JetSkis[playerId]. b': "2026-12-16: 92/27 against the source's 72/0",
 'jHSA S=jetSki-> a': "2026-12-16: 120/29 against the source's 72/0",
 'jHSA S=jetSki-> b': "2026-12-16: 129/29 against the source's 72/0",
 'jHSA S=JetSkis[playerId]. a': "2026-12-16: 103/20 against the source's 72/0",
 'jHSA S=JetSkis[playerId]. b': "2026-12-16: 114/21 against the source's 72/0",
 'jhSA S=jetSki-> a': "2026-12-16: 120/29 against the source's 72/0",
 'jhSA S=jetSki-> b': "2026-12-16: 129/29 against the source's 72/0",
 'jhSA S=JetSkis[playerId]. a': "2026-12-16: 103/20 against the source's 72/0",
 'jhSA S=JetSkis[playerId]. b': "2026-12-16: 114/21 against the source's 72/0",
 'JHAS S=jetSki-> a': "2026-12-16: 127/17 against the source's 72/0",
 'JHAS S=JetSkis[playerId]. a': "2026-12-16: 112/27 against the source's 72/0",
 'JhAS S=jetSki-> a': "2026-12-16: 127/17 against the source's 72/0",
 'JhAS S=jetSki-> b': "2026-12-16: 127/17 against the source's 72/0",
 'JhAS S=JetSkis[playerId]. a': "2026-12-16: 112/27 against the source's 72/0",
 'JhAS S=JetSkis[playerId]. b': "2026-12-16: 112/27 against the source's 72/0",
 'jHAS S=jetSki-> a': "2026-12-16: 140/29 against the source's 72/0",
 'jHAS S=jetSki-> b': "2026-12-16: 149/29 against the source's 72/0",
 'jHAS S=JetSkis[playerId]. a': "2026-12-16: 123/20 against the source's 72/0",
 'jHAS S=JetSkis[playerId]. b': "2026-12-16: 134/21 against the source's 72/0",
 'jhAS S=jetSki-> a': "2026-12-16: 140/29 against the source's 72/0",
 'jhAS S=jetSki-> b': "2026-12-16: 149/29 against the source's 72/0",
 'jhAS S=JetSkis[playerId]. a': "2026-12-16: 123/20 against the source's 72/0",
 'jhAS S=JetSkis[playerId]. b': "2026-12-16: 134/21 against the source's 72/0",
 'JASH S=jetSki-> a': "2026-12-16: 260/17 against the source's 72/0",
 'JASH S=JetSkis[playerId]. a': "2026-12-16: 249/27 against the source's 72/0",
 'JASh S=jetSki-> a': "2026-12-16: 260/17 against the source's 72/0",
 'JASh S=jetSki-> b': "2026-12-16: 260/17 against the source's 72/0",
 'JASh S=JetSkis[playerId]. a': "2026-12-16: 249/27 against the source's 72/0",
 'JASh S=JetSkis[playerId]. b': "2026-12-16: 249/27 against the source's 72/0",
 'jASH S=jetSki-> a': "2026-12-16: 284/29 against the source's 72/0",
 'jASH S=jetSki-> b': "2026-12-16: 292/29 against the source's 72/0",
 'jASH S=JetSkis[playerId]. a': "2026-12-16: 261/20 against the source's 72/0",
 'jASH S=JetSkis[playerId]. b': "2026-12-16: 272/21 against the source's 72/0",
 'jASh S=jetSki-> a': "2026-12-16: 284/29 against the source's 72/0",
 'jASh S=jetSki-> b': "2026-12-16: 292/29 against the source's 72/0",
 'jASh S=JetSkis[playerId]. a': "2026-12-16: 261/20 against the source's 72/0",
 'jASh S=JetSkis[playerId]. b': "2026-12-16: 272/21 against the source's 72/0",
 'JAHS S=jetSki-> a': "2026-12-16: 260/17 against the source's 72/0",
 'JAHS S=JetSkis[playerId]. a': "2026-12-16: 112/27 against the source's 72/0",
 'JAhS S=jetSki-> a': "2026-12-16: 260/17 against the source's 72/0",
 'JAhS S=jetSki-> b': "2026-12-16: 260/17 against the source's 72/0",
 'JAhS S=JetSkis[playerId]. a': "2026-12-16: 112/27 against the source's 72/0",
 'JAhS S=JetSkis[playerId]. b': "2026-12-16: 112/27 against the source's 72/0",
 'jAHS S=jetSki-> a': "2026-12-16: 284/29 against the source's 72/0",
 'jAHS S=jetSki-> b': "2026-12-16: 149/29 against the source's 72/0",
 'jAHS S=JetSkis[playerId]. a': "2026-12-16: 123/20 against the source's 72/0",
 'jAHS S=JetSkis[playerId]. b': "2026-12-16: 134/21 against the source's 72/0",
 'jAhS S=jetSki-> a': "2026-12-16: 284/29 against the source's 72/0",
 'jAhS S=jetSki-> b': "2026-12-16: 149/29 against the source's 72/0",
 'jAhS S=JetSkis[playerId]. a': "2026-12-16: 123/20 against the source's 72/0",
 'jAhS S=JetSkis[playerId]. b': "2026-12-16: 134/21 against the source's 72/0"}
