# Spellings tried on wrCamera:UpdateCameraInputAndTargets, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'test_nocast': [('if (CameraControllers[i].follow.followTarget[1] < '
                  'CamYFollowCurves[(s16)Cameras[i].camProximity][CourseId].minY) {',
                  'if (CameraControllers[i].follow.followTarget[1] < '
                  'CamYFollowCurves[Cameras[i].camProximity][CourseId].minY) {'),
                 ('CameraControllers[i].follow.yFollowFactor = '
                  'CamYFollowCurves[(s16)Cameras[i].camProximity][CourseId].low;',
                  'CameraControllers[i].follow.yFollowFactor = '
                  'CamYFollowCurves[Cameras[i].camProximity][CourseId].low;')],
 'curve_u16': [('CameraYFollowCurve* curve = &CamYFollowCurves[(s16)Cameras[i].camProximity][CourseId];',
                'CameraYFollowCurve* curve = &CamYFollowCurves[(s16)Cameras[i].camProximity][(u16)CourseId];')],
 'test_u8idx': [('if (CameraControllers[i].follow.followTarget[1] < '
                 'CamYFollowCurves[(s16)Cameras[i].camProximity][CourseId].minY) {',
                 'if (CameraControllers[i].follow.followTarget[1] < '
                 'CamYFollowCurves[(u8)Cameras[i].camProximity][CourseId].minY) {')],
 'row pointer local': [('        s16 canControl;\n', '        s16 canControl;\n        CameraYFollowCurve* row;\n'),
                       ('        if (CameraControllers[i].follow.followTarget[1] < '
                        'CamYFollowCurves[(s16)Cameras[i].camProximity][CourseId].minY) {\n',
                        '        row = CamYFollowCurves[(s16)Cameras[i].camProximity];\n'
                        '        if (CameraControllers[i].follow.followTarget[1] < row[CourseId].minY) {\n'),
                       ('CamYFollowCurves[(s16)Cameras[i].camProximity][CourseId].low;\n', 'row[CourseId].low;\n'),
                       ('CameraYFollowCurve* curve = &CamYFollowCurves[(s16)Cameras[i].camProximity][CourseId];\n',
                        'CameraYFollowCurve* curve = &row[CourseId];\n')],
 'course local': [('        s16 canControl;\n', '        s16 canControl;\n        s16 course;\n'),
                  ('        if (CameraControllers[i].follow.followTarget[1] < '
                   'CamYFollowCurves[(s16)Cameras[i].camProximity][CourseId].minY) {\n',
                   '        course = CourseId;\n'
                   '        if (CameraControllers[i].follow.followTarget[1] < '
                   'CamYFollowCurves[(s16)Cameras[i].camProximity][course].minY) {\n'),
                  ('CamYFollowCurves[(s16)Cameras[i].camProximity][CourseId].low;\n',
                   'CamYFollowCurves[(s16)Cameras[i].camProximity][course].low;\n'),
                  ('CameraYFollowCurve* curve = &CamYFollowCurves[(s16)Cameras[i].camProximity][CourseId];\n',
                   'CameraYFollowCurve* curve = &CamYFollowCurves[(s16)Cameras[i].camProximity][course];\n')],
 'row + CourseId': [('CamYFollowCurves[(s16)Cameras[i].camProximity][CourseId].minY) {\n',
                     '(CamYFollowCurves[(s16)Cameras[i].camProximity] + CourseId)->minY) {\n'),
                    ('CamYFollowCurves[(s16)Cameras[i].camProximity][CourseId].low;\n',
                     '(CamYFollowCurves[(s16)Cameras[i].camProximity] + CourseId)->low;\n')],
 'arrow on address': [('CamYFollowCurves[(s16)Cameras[i].camProximity][CourseId].minY) {\n',
                       '(&CamYFollowCurves[(s16)Cameras[i].camProximity][CourseId])->minY) {\n'),
                      ('CamYFollowCurves[(s16)Cameras[i].camProximity][CourseId].low;\n',
                       '(&CamYFollowCurves[(s16)Cameras[i].camProximity][CourseId])->low;\n')],
 'low via ptr arith': [('        if (CameraControllers[i].follow.followTarget[1] < '
                        'CamYFollowCurves[(s16)Cameras[i].camProximity][CourseId].minY) {\n'
                        '            CameraControllers[i].follow.yFollowFactor = '
                        'CamYFollowCurves[(s16)Cameras[i].camProximity][CourseId].low;\n',
                        '        if (CameraControllers[i].follow.followTarget[1] < '
                        'CamYFollowCurves[(s16)Cameras[i].camProximity][CourseId].minY) {\n'
                        '            CameraControllers[i].follow.yFollowFactor = '
                        '(CamYFollowCurves[(s16)Cameras[i].camProximity] + CourseId)->low;\n')],
 'curve no cast': [('            CameraYFollowCurve* curve = '
                    '&CamYFollowCurves[(s16)Cameras[i].camProximity][CourseId];\n',
                    '            CameraYFollowCurve* curve = &CamYFollowCurves[Cameras[i].camProximity][CourseId];\n')],
 'test no cast': [('        if (CameraControllers[i].follow.followTarget[1] < '
                   'CamYFollowCurves[(s16)Cameras[i].camProximity][CourseId].minY) {\n'
                   '            CameraControllers[i].follow.yFollowFactor = '
                   'CamYFollowCurves[(s16)Cameras[i].camProximity][CourseId].low;\n',
                   '        if (CameraControllers[i].follow.followTarget[1] < '
                   'CamYFollowCurves[Cameras[i].camProximity][CourseId].minY) {\n'
                   '            CameraControllers[i].follow.yFollowFactor = '
                   'CamYFollowCurves[(s16)Cameras[i].camProximity][CourseId].low;\n')],
 'low no cast': [('        if (CameraControllers[i].follow.followTarget[1] < '
                  'CamYFollowCurves[(s16)Cameras[i].camProximity][CourseId].minY) {\n'
                  '            CameraControllers[i].follow.yFollowFactor = '
                  'CamYFollowCurves[(s16)Cameras[i].camProximity][CourseId].low;\n',
                  '        if (CameraControllers[i].follow.followTarget[1] < '
                  'CamYFollowCurves[(s16)Cameras[i].camProximity][CourseId].minY) {\n'
                  '            CameraControllers[i].follow.yFollowFactor = '
                  'CamYFollowCurves[Cameras[i].camProximity][CourseId].low;\n')],
 'curve_local_arms': [('        } else if (CameraControllers[i].follow.followTarget[1] > '
                       'CamYFollowCurves[proximity][CourseId].maxY) {\n'
                       '            CameraControllers[i].follow.yFollowFactor = '
                       'CamYFollowCurves[proximity][CourseId].high;\n'
                       '        } else {\n'
                       '            CameraControllers[i].follow.yFollowFactor =\n'
                       '                CamYFollowCurves[proximity][CourseId].low\n'
                       '                + (CameraControllers[i].follow.followTarget[1] - '
                       'CamYFollowCurves[proximity][CourseId].minY)\n'
                       '                      / (CamYFollowCurves[proximity][CourseId].maxY - '
                       'CamYFollowCurves[proximity][CourseId].minY)\n'
                       '                      * (CamYFollowCurves[proximity][CourseId].high - '
                       'CamYFollowCurves[proximity][CourseId].low);\n'
                       '        }\n',
                       '        } else {\n'
                       '            CameraYFollowCurve* curve = &CamYFollowCurves[proximity][CourseId];\n'
                       '\n'
                       '            if (CameraControllers[i].follow.followTarget[1] > curve->maxY) {\n'
                       '                CameraControllers[i].follow.yFollowFactor = curve->high;\n'
                       '            } else {\n'
                       '                CameraControllers[i].follow.yFollowFactor =\n'
                       '                    curve->low\n'
                       '                    + (CameraControllers[i].follow.followTarget[1] - curve->minY) / '
                       '(curve->maxY - curve->minY)\n'
                       '                          * (curve->high - curve->low);\n'
                       '            }\n'
                       '        }\n')],
 't_local': [('        } else if (CameraControllers[i].follow.followTarget[1] > '
              'CamYFollowCurves[proximity][CourseId].maxY) {\n'
              '            CameraControllers[i].follow.yFollowFactor = CamYFollowCurves[proximity][CourseId].high;\n'
              '        } else {\n'
              '            CameraControllers[i].follow.yFollowFactor =\n'
              '                CamYFollowCurves[proximity][CourseId].low\n'
              '                + (CameraControllers[i].follow.followTarget[1] - '
              'CamYFollowCurves[proximity][CourseId].minY)\n'
              '                      / (CamYFollowCurves[proximity][CourseId].maxY - '
              'CamYFollowCurves[proximity][CourseId].minY)\n'
              '                      * (CamYFollowCurves[proximity][CourseId].high - '
              'CamYFollowCurves[proximity][CourseId].low);\n'
              '        }\n',
              '        } else if (CameraControllers[i].follow.followTarget[1] > '
              'CamYFollowCurves[proximity][CourseId].maxY) {\n'
              '            CameraControllers[i].follow.yFollowFactor = CamYFollowCurves[proximity][CourseId].high;\n'
              '        } else {\n'
              '            f32 t = (CameraControllers[i].follow.followTarget[1] - '
              'CamYFollowCurves[proximity][CourseId].minY) / (CamYFollowCurves[proximity][CourseId].maxY - '
              'CamYFollowCurves[proximity][CourseId].minY);\n'
              '\n'
              '            CameraControllers[i].follow.yFollowFactor = CamYFollowCurves[proximity][CourseId].low + t * '
              '(CamYFollowCurves[proximity][CourseId].high - CamYFollowCurves[proximity][CourseId].low);\n'
              '        }\n')],
 'pad_20': [('    PAD_STACK(0x24);\n', '    PAD_STACK(0x20);\n')],
 'pad_28': [('    PAD_STACK(0x24);\n', '    PAD_STACK(0x28);\n')],
 'turbo_ternary': [('        if (JetSkis[PlayerWindowToRender].turboFramesLeft != 0) {\n'
                    '            boostIdx += 4;\n'
                    '        }\n',
                    '        boostIdx += JetSkis[PlayerWindowToRender].turboFramesLeft != 0 ? 4 : 0;\n')],
 'turbo_before_call': [('        UpdateRacerCatchingUpWarning(i);\n'
                        '\n'
                        '        if (JetSkis[PlayerWindowToRender].turboFramesLeft != 0) {\n'
                        '            boostIdx += 4;\n'
                        '        }\n',
                        '        if (JetSkis[PlayerWindowToRender].turboFramesLeft != 0) {\n'
                        '            boostIdx += 4;\n'
                        '        }\n'
                        '        UpdateRacerCatchingUpWarning(i);\n')],
 'skis_local': [('    s16 tables = NumHumanPlayers - 1;\n    PAD_STACK(0x24);\n',
                 '    s16 tables = NumHumanPlayers - 1;\n    JetSki* skis = JetSkis;\n    PAD_STACK(0x24);\n'),
                ('        if (JetSkis[PlayerWindowToRender].turboFramesLeft != 0) {\n',
                 '        if (skis[PlayerWindowToRender].turboFramesLeft != 0) {\n')],
 'skis_ski_stmt_pad20': [('    s16 tables = NumHumanPlayers - 1;\n    PAD_STACK(0x24);\n',
                          '    s16 tables = NumHumanPlayers - 1;\n    JetSki* skis = JetSkis;\n    PAD_STACK(0x24);\n'),
                         ('        s16 canControl;\n', '        s16 canControl;\n        JetSki* ski;\n'),
                         ('PAD_STACK(0x24)', 'PAD_STACK(0x20)'),
                         ('        if (JetSkis[PlayerWindowToRender].turboFramesLeft != 0) {\n',
                          '        ski = &skis[PlayerWindowToRender];\n        if (ski->turboFramesLeft != 0) {\n')],
 'turbo_else': [('        if (JetSkis[PlayerWindowToRender].turboFramesLeft != 0) {\n'
                 '            boostIdx += 4;\n'
                 '        }\n',
                 '        if (JetSkis[PlayerWindowToRender].turboFramesLeft != 0) {\n'
                 '            boostIdx = proximity + 4;\n'
                 '        } else {\n'
                 '            boostIdx = proximity;\n'
                 '        }\n'),
                ('boostIdx = Cameras[i].camProximity = proximity;', 'Cameras[i].camProximity = proximity;')],
 'skis_ski_in_test': [('    s16 tables = NumHumanPlayers - 1;\n    PAD_STACK(0x24);\n',
                       '    s16 tables = NumHumanPlayers - 1;\n    JetSki* skis = JetSkis;\n    PAD_STACK(0x24);\n'),
                      ('        s16 canControl;\n', '        s16 canControl;\n        JetSki* ski;\n'),
                      ('        if (JetSkis[PlayerWindowToRender].turboFramesLeft != 0) {\n',
                       '        if ((ski = &skis[PlayerWindowToRender])->turboFramesLeft != 0) {\n')],
 'skis_ski_pluseq': [('    s16 tables = NumHumanPlayers - 1;\n    PAD_STACK(0x24);\n',
                      '    s16 tables = NumHumanPlayers - 1;\n    JetSki* skis = JetSkis;\n    PAD_STACK(0x24);\n'),
                     ('        s16 canControl;\n', '        s16 canControl;\n        JetSki* ski;\n'),
                     ('        if (JetSkis[PlayerWindowToRender].turboFramesLeft != 0) {\n',
                      '        ski = skis;\n'
                      '        ski += PlayerWindowToRender;\n'
                      '        if (ski->turboFramesLeft != 0) {\n')],
 'loop_ski_pluseq_noouter': [('        s16 canControl;\n', '        s16 canControl;\n        JetSki* ski;\n'),
                             ('        if (JetSkis[PlayerWindowToRender].turboFramesLeft != 0) {\n',
                              '        ski = JetSkis;\n'
                              '        ski += PlayerWindowToRender;\n'
                              '        if (ski->turboFramesLeft != 0) {\n')],
 'helper_ptr_skis': [('void UpdateCameraInputAndTargets(void) {',
                      'static inline s32 HasTurbo(JetSki* ski) {\n'
                      '    return ski->turboFramesLeft != 0;\n'
                      '}\n'
                      '\n'
                      'void UpdateCameraInputAndTargets(void) {'),
                     ('if (skis[PlayerWindowToRender].turboFramesLeft != 0) {',
                      'if (HasTurbo(&skis[PlayerWindowToRender])) {')],
 'helper_ptr_plain': [('    JetSki* skis = JetSkis;\n', ''),
                      ('void UpdateCameraInputAndTargets(void) {',
                       'static inline s32 HasTurbo(JetSki* ski) {\n'
                       '    return ski->turboFramesLeft != 0;\n'
                       '}\n'
                       '\n'
                       'void UpdateCameraInputAndTargets(void) {'),
                      ('if (skis[PlayerWindowToRender].turboFramesLeft != 0) {',
                       'if (HasTurbo(&JetSkis[PlayerWindowToRender])) {')],
 'helper_idx': [('    JetSki* skis = JetSkis;\n', ''),
                ('void UpdateCameraInputAndTargets(void) {',
                 'static inline s32 HasTurbo(s16 player) {\n'
                 '    return JetSkis[player].turboFramesLeft != 0;\n'
                 '}\n'
                 '\n'
                 'void UpdateCameraInputAndTargets(void) {'),
                ('if (skis[PlayerWindowToRender].turboFramesLeft != 0) {', 'if (HasTurbo(PlayerWindowToRender)) {')],
 'skis_plus': [('if (skis[PlayerWindowToRender].turboFramesLeft != 0) {',
                'if ((skis + PlayerWindowToRender)->turboFramesLeft != 0) {')],
 'skis_first_elem': [('    JetSki* skis = JetSkis;\n', '    JetSki* skis = &JetSkis[0];\n')],
 'unused_skis': [('if (skis[PlayerWindowToRender].turboFramesLeft != 0) {',
                  'if (JetSkis[PlayerWindowToRender].turboFramesLeft != 0) {')],
 'outer_ski_assign': [('    JetSki* skis = JetSkis;\n', '    JetSki* skis = JetSkis;\n    JetSki* ski;\n'),
                      ('        if (skis[PlayerWindowToRender].turboFramesLeft != 0) {\n',
                       '        ski = &skis[PlayerWindowToRender];\n        if (ski->turboFramesLeft != 0) {\n')]}

TRIED = {'test_nocast': "2026-12-04: 77/50 against the source's 33/17; seeded from an earlier agent's scratch file",
 'curve_u16': "2026-12-04: 60/45 against the source's 33/17; seeded from an earlier agent's scratch file",
 'test_u8idx': "2026-12-04: 79/52 against the source's 33/17; seeded from an earlier agent's scratch file",
 'row pointer local': "2026-12-04: 58/45 against the source's 33/17; seeded from an earlier agent's scratch file",
 'course local': "2026-12-04: 59/45 against the source's 33/17; seeded from an earlier agent's scratch file",
 'row + CourseId': "2026-12-04: 33/17 against the source's 33/17; seeded from an earlier agent's scratch file",
 'arrow on address': "2026-12-04: 33/17 against the source's 33/17; seeded from an earlier agent's scratch file",
 'low via ptr arith': "2026-12-04: 33/17 against the source's 33/17; seeded from an earlier agent's scratch file",
 'curve no cast': "2026-12-04: 75/47 against the source's 33/17; seeded from an earlier agent's scratch file",
 'test no cast': "2026-12-04: 79/52 against the source's 33/17; seeded from an earlier agent's scratch file",
 'low no cast': "2026-12-04: 45/19 against the source's 33/17; seeded from an earlier agent's scratch file",
 'curve_local_arms': "2026-12-05: 23/12 against the source's 12/12",
 't_local': "2026-12-05: 20/19 against the source's 12/12",
 'pad_20': "2026-12-05: 41/40 against the source's 12/12",
 'pad_28': "2026-12-05: 20/19 against the source's 12/12",
 'turbo_ternary': "2026-12-06: 153/78 against the source's 12/12",
 'turbo_before_call': "2026-12-06: 19/19 against the source's 12/12",
 'skis_local': "2026-12-07: 3/3 against the source's 12/12",
 'skis_ski_stmt_pad20': "2026-12-07: 3/3 against the source's 12/12",
 'turbo_else': "2026-12-07: 134/74 against the source's 12/12",
 'skis_ski_in_test': "2026-12-07: 0/0 against the source's 12/12; fakematch",
 'skis_ski_pluseq': "2026-12-07: 0/0 against the source's 12/12; fakematch",
 'loop_ski_pluseq_noouter': "2026-12-07: 12/12 against the source's 12/12; fakematch",
 'helper_ptr_skis': "2026-12-07: 19/19 against the source's 3/3",
 'helper_ptr_plain': "2026-12-07: 20/19 against the source's 3/3",
 'helper_idx': "2026-12-07: 20/19 against the source's 3/3",
 'skis_plus': "2026-12-07: 3/3 against the source's 3/3",
 'skis_first_elem': "2026-12-07: 3/3 against the source's 3/3",
 'unused_skis': "2026-12-07: 20/19 against the source's 3/3",
 'outer_ski_assign': "2026-12-07: 19/19 against the source's 3/3"}
