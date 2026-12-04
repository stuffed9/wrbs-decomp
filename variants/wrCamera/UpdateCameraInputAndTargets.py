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
                  'CamYFollowCurves[Cameras[i].camProximity][CourseId].low;\n')]}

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
 'low no cast': "2026-12-04: 45/19 against the source's 33/17; seeded from an earlier agent's scratch file"}
