# Spellings tried on wrjetskidraw:UpdateJetSkiLodsAndViewMatrices, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'block mt': [('    f32 dist;\n    Mtx m;\n    Mtx t;\n    f32 waterY;\n', '    f32 dist;\n    f32 waterY;\n'),
              ('    if (NumHumanPlayers == 1 && PlayerWindowToRender == 0) {\n',
               '    if (NumHumanPlayers == 1 && PlayerWindowToRender == 0) {\n        Mtx m;\n        Mtx t;\n\n')],
 'block tm': [('    f32 dist;\n    Mtx m;\n    Mtx t;\n    f32 waterY;\n', '    f32 dist;\n    f32 waterY;\n'),
              ('    if (NumHumanPlayers == 1 && PlayerWindowToRender == 0) {\n',
               '    if (NumHumanPlayers == 1 && PlayerWindowToRender == 0) {\n        Mtx t;\n        Mtx m;\n\n')],
 'block all': [('    Vec eye;\n    Vec target;\n', ''),
               ('    f32 dist;\n    Mtx m;\n    Mtx t;\n    f32 waterY;\n', '    f32 dist;\n'),
               ('    if (NumHumanPlayers == 1 && PlayerWindowToRender == 0) {\n',
                '    if (NumHumanPlayers == 1 && PlayerWindowToRender == 0) {\n'
                '        f32 waterY;\n'
                '        Vec eye;\n'
                '        Vec target;\n'
                '        Mtx m;\n'
                '        Mtx t;\n'
                '\n')],
 'block all2': [('    Vec eye;\n    Vec target;\n', ''),
                ('    f32 dist;\n    Mtx m;\n    Mtx t;\n    f32 waterY;\n', '    f32 dist;\n'),
                ('    if (NumHumanPlayers == 1 && PlayerWindowToRender == 0) {\n',
                 '    if (NumHumanPlayers == 1 && PlayerWindowToRender == 0) {\n'
                 '        Vec eye;\n'
                 '        Vec target;\n'
                 '        Mtx m;\n'
                 '        Mtx t;\n'
                 '        f32 waterY;\n'
                 '\n')],
 'reflView is m': [('    Mtx reflView;\n', ''), ('C_MTXLookAt(reflView,', 'C_MTXLookAt(m,')],
 'reflView is t': [('    Mtx reflView;\n', ''), ('C_MTXLookAt(reflView,', 'C_MTXLookAt(t,')],
 'inline bodies': [('            dist = GetJetSkiDepthAndHidden(cam, &JetSkis[i], &hidden);\n',
                    '            isHidden = TRUE;\n'
                    '            outOfView = TRUE;\n'
                    '            dist = cam->camForward.x * (JetSkis[i].position.x - cam->camPos.x) +\n'
                    '                   cam->camForward.y * (JetSkis[i].position.y - cam->camPos.y) +\n'
                    '                   cam->camForward.z * (JetSkis[i].position.z - cam->camPos.z);\n'
                    '            if (!(dist < 0.0f) &&\n'
                    '                (VisibleCellGrid[PlayerWindowToRender][(s32)(32768.0f + (JetSkis[i].position.z - '
                    'CourseCenterZ)) >> 11] &\n'
                    '                 (1 << ((s32)(32768.0f + (JetSkis[i].position.x - CourseCenterXZ)) >> 11)))) {\n'
                    '                outOfView = FALSE;\n'
                    '            }\n'
                    '            if (!outOfView && !IsLineOccludedByCullWalls(cam, JetSkis[i].position.x, '
                    'JetSkis[i].position.z)) {\n'
                    '                isHidden = FALSE;\n'
                    '            }\n'
                    '            hidden = isHidden;\n'),
                   ('            dist = GetJetSkiDepthAndHiddenMulti(cam, &JetSkis[i], &hidden);\n',
                    '            isHidden = TRUE;\n'
                    '            outOfView = TRUE;\n'
                    '            dist = cam->camForward.x * (JetSkis[i].position.x - cam->camPos.x) +\n'
                    '                   cam->camForward.y * (JetSkis[i].position.y - cam->camPos.y) +\n'
                    '                   cam->camForward.z * (JetSkis[i].position.z - cam->camPos.z);\n'
                    '            if (!(dist < 0.0f) &&\n'
                    '                (VisibleCellGrid[PlayerWindowToRender][(s32)(32768.0f + (JetSkis[i].position.z - '
                    'CourseCenterZ)) >> 11] &\n'
                    '                 (1 << ((s32)(32768.0f + (JetSkis[i].position.x - CourseCenterXZ)) >> 11)))) {\n'
                    '                outOfView = FALSE;\n'
                    '            }\n'
                    '            if (!outOfView) {\n'
                    '                occluded = FALSE;\n'
                    '                if (12.0f + JetSkis[i].position.y < CullWallMaxCamYPerCourse[CourseId] &&\n'
                    '                    IsLineOccludedByCullWalls(cam, JetSkis[i].position.x, JetSkis[i].position.z)) '
                    '{\n'
                    '                    occluded = TRUE;\n'
                    '                }\n'
                    '                if (!occluded) {\n'
                    '                    isHidden = FALSE;\n'
                    '                }\n'
                    '            }\n'
                    '            hidden = isHidden;\n'),
                   ('    f32 dist;\n', '    f32 dist;\n    BOOL isHidden;\n    BOOL outOfView;\n    BOOL occluded;\n')],
 'inline bodies b': [('            dist = GetJetSkiDepthAndHidden(cam, &JetSkis[i], &hidden);\n',
                      '            isHidden = TRUE;\n'
                      '            outOfView = TRUE;\n'
                      '            dist = cam->camForward.x * (JetSkis[i].position.x - cam->camPos.x) +\n'
                      '                   cam->camForward.y * (JetSkis[i].position.y - cam->camPos.y) +\n'
                      '                   cam->camForward.z * (JetSkis[i].position.z - cam->camPos.z);\n'
                      '            if (!(dist < 0.0f) &&\n'
                      '                (VisibleCellGrid[PlayerWindowToRender][(s32)(32768.0f + (JetSkis[i].position.z '
                      '- CourseCenterZ)) >> 11] &\n'
                      '                 (1 << ((s32)(32768.0f + (JetSkis[i].position.x - CourseCenterXZ)) >> 11)))) {\n'
                      '                outOfView = FALSE;\n'
                      '            }\n'
                      '            if (!outOfView && !IsLineOccludedByCullWalls(cam, JetSkis[i].position.x, '
                      'JetSkis[i].position.z)) {\n'
                      '                isHidden = FALSE;\n'
                      '            }\n'
                      '            hidden = isHidden;\n'),
                     ('            dist = GetJetSkiDepthAndHiddenMulti(cam, &JetSkis[i], &hidden);\n',
                      '            isHidden = TRUE;\n'
                      '            outOfView = TRUE;\n'
                      '            dist = cam->camForward.x * (JetSkis[i].position.x - cam->camPos.x) +\n'
                      '                   cam->camForward.y * (JetSkis[i].position.y - cam->camPos.y) +\n'
                      '                   cam->camForward.z * (JetSkis[i].position.z - cam->camPos.z);\n'
                      '            if (!(dist < 0.0f) &&\n'
                      '                (VisibleCellGrid[PlayerWindowToRender][(s32)(32768.0f + (JetSkis[i].position.z '
                      '- CourseCenterZ)) >> 11] &\n'
                      '                 (1 << ((s32)(32768.0f + (JetSkis[i].position.x - CourseCenterXZ)) >> 11)))) {\n'
                      '                outOfView = FALSE;\n'
                      '            }\n'
                      '            if (!outOfView) {\n'
                      '                occluded = FALSE;\n'
                      '                if (12.0f + JetSkis[i].position.y < CullWallMaxCamYPerCourse[CourseId] &&\n'
                      '                    IsLineOccludedByCullWalls(cam, JetSkis[i].position.x, '
                      'JetSkis[i].position.z)) {\n'
                      '                    occluded = TRUE;\n'
                      '                }\n'
                      '                if (!occluded) {\n'
                      '                    isHidden = FALSE;\n'
                      '                }\n'
                      '            }\n'
                      '            hidden = isHidden;\n'),
                     ('    s32 base;\n',
                      '    s32 base;\n    BOOL isHidden;\n    BOOL outOfView;\n    BOOL occluded;\n')],
 'inline bodies c': [('            dist = GetJetSkiDepthAndHidden(cam, &JetSkis[i], &hidden);\n',
                      '            isHidden = TRUE;\n'
                      '            outOfView = TRUE;\n'
                      '            dist = cam->camForward.x * (JetSkis[i].position.x - cam->camPos.x) +\n'
                      '                   cam->camForward.y * (JetSkis[i].position.y - cam->camPos.y) +\n'
                      '                   cam->camForward.z * (JetSkis[i].position.z - cam->camPos.z);\n'
                      '            if (!(dist < 0.0f) &&\n'
                      '                (VisibleCellGrid[PlayerWindowToRender][(s32)(32768.0f + (JetSkis[i].position.z '
                      '- CourseCenterZ)) >> 11] &\n'
                      '                 (1 << ((s32)(32768.0f + (JetSkis[i].position.x - CourseCenterXZ)) >> 11)))) {\n'
                      '                outOfView = FALSE;\n'
                      '            }\n'
                      '            if (!outOfView && !IsLineOccludedByCullWalls(cam, JetSkis[i].position.x, '
                      'JetSkis[i].position.z)) {\n'
                      '                isHidden = FALSE;\n'
                      '            }\n'
                      '            hidden = isHidden;\n'),
                     ('            dist = GetJetSkiDepthAndHiddenMulti(cam, &JetSkis[i], &hidden);\n',
                      '            isHidden = TRUE;\n'
                      '            outOfView = TRUE;\n'
                      '            dist = cam->camForward.x * (JetSkis[i].position.x - cam->camPos.x) +\n'
                      '                   cam->camForward.y * (JetSkis[i].position.y - cam->camPos.y) +\n'
                      '                   cam->camForward.z * (JetSkis[i].position.z - cam->camPos.z);\n'
                      '            if (!(dist < 0.0f) &&\n'
                      '                (VisibleCellGrid[PlayerWindowToRender][(s32)(32768.0f + (JetSkis[i].position.z '
                      '- CourseCenterZ)) >> 11] &\n'
                      '                 (1 << ((s32)(32768.0f + (JetSkis[i].position.x - CourseCenterXZ)) >> 11)))) {\n'
                      '                outOfView = FALSE;\n'
                      '            }\n'
                      '            if (!outOfView) {\n'
                      '                occluded = FALSE;\n'
                      '                if (12.0f + JetSkis[i].position.y < CullWallMaxCamYPerCourse[CourseId] &&\n'
                      '                    IsLineOccludedByCullWalls(cam, JetSkis[i].position.x, '
                      'JetSkis[i].position.z)) {\n'
                      '                    occluded = TRUE;\n'
                      '                }\n'
                      '                if (!occluded) {\n'
                      '                    isHidden = FALSE;\n'
                      '                }\n'
                      '            }\n'
                      '            hidden = isHidden;\n'),
                     ('    f32 dist;\n',
                      '    BOOL isHidden;\n    BOOL outOfView;\n    BOOL occluded;\n    f32 dist;\n')],
 'm t eye target in block': [('    Mtx m;\n    Mtx t;\n', ''),
                             ('    Vec eye;\n    Vec target;\n', ''),
                             ('    if (NumHumanPlayers == 1 && PlayerWindowToRender == 0) {\n',
                              '    if (NumHumanPlayers == 1 && PlayerWindowToRender == 0) {\n'
                              '        Vec eye;\n'
                              '        Vec target;\n'
                              '        Mtx m;\n'
                              '        Mtx t;\n'
                              '\n')],
 'all refl in block rev': [('    Mtx m;\n    Mtx t;\n', ''),
                           ('    Vec eye;\n    Vec target;\n', ''),
                           ('    f32 waterY;\n', ''),
                           ('    if (NumHumanPlayers == 1 && PlayerWindowToRender == 0) {\n',
                            '    if (NumHumanPlayers == 1 && PlayerWindowToRender == 0) {\n'
                            '        Mtx t;\n'
                            '        Mtx m;\n'
                            '        Vec target;\n'
                            '        Vec eye;\n'
                            '        f32 waterY;\n'
                            '\n')]}

TRIED = {'block mt': "2026-12-04: 5/5 against the source's 5/5; seeded from an earlier agent's scratch file",
 'block tm': "2026-12-04: 5/5 against the source's 5/5; seeded from an earlier agent's scratch file",
 'block all': "2026-12-04: 22/22 against the source's 5/5; seeded from an earlier agent's scratch file",
 'block all2': "2026-12-04: 22/22 against the source's 5/5; seeded from an earlier agent's scratch file",
 'reflView is m': "2026-12-04: 68/74 against the source's 5/5; seeded from an earlier agent's scratch file",
 'reflView is t': "2026-12-04: 68/74 against the source's 5/5; seeded from an earlier agent's scratch file",
 'inline bodies': "2026-12-04: 111/77 against the source's 5/5; seeded from an earlier agent's scratch file",
 'inline bodies b': "2026-12-04: 119/77 against the source's 5/5; seeded from an earlier agent's scratch file",
 'inline bodies c': "2026-12-04: 111/77 against the source's 5/5; seeded from an earlier agent's scratch file",
 'm t eye target in block': "2026-12-04: 22/22 against the source's 5/5; seeded from an earlier agent's scratch file",
 'all refl in block rev': "2026-12-04: 16/16 against the source's 5/5; seeded from an earlier agent's scratch file"}
