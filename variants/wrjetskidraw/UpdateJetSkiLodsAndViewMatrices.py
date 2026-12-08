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
                            '\n')],
 'helper tmi': [('    Mtx m;\n    Mtx t;\n    f32 waterY;\n', '    f32 waterY;\n'),
                ('void UpdateJetSkiLodsAndViewMatrices(void) {\n',
                 'static inline void UpdatePlayer1ReflectionMtxs(Vec* eye, Vec* target, f32 waterY) {\n'
                 '    Mtx t;\n'
                 '    Mtx m;\n'
                 '    s32 i;\n'
                 '\n'
                 '    C_MTXLookAt(m, eye, &JetSkiReflectionCamUp, target);\n'
                 '    MTXTrans(t, 0.0f, -waterY, 0.0f);\n'
                 '    PSMTXConcat(m, t, m);\n'
                 '    for (i = 0; i < 20; i++) {\n'
                 '        PSMTXConcat(m, sJetSkiViewPosMtx[0][i], Player1JetSkiReflectionPartMtxs[i]);\n'
                 '    }\n'
                 '}\n'
                 '\n'
                 'void UpdateJetSkiLodsAndViewMatrices(void) {\n'),
                ('        C_MTXLookAt(m, &eye, &JetSkiReflectionCamUp, &target);\n'
                 '        MTXTrans(t, 0.0f, -waterY, 0.0f);\n'
                 '        PSMTXConcat(m, t, m);\n'
                 '        for (i = 0; i < 20; i++) {\n'
                 '            PSMTXConcat(m, sJetSkiViewPosMtx[0][i], Player1JetSkiReflectionPartMtxs[i]);\n'
                 '        }\n',
                 '        UpdatePlayer1ReflectionMtxs(&eye, &target, waterY);\n')],
 'helper itm': [('    Mtx m;\n    Mtx t;\n    f32 waterY;\n', '    f32 waterY;\n'),
                ('void UpdateJetSkiLodsAndViewMatrices(void) {\n',
                 'static inline void UpdatePlayer1ReflectionMtxs(Vec* eye, Vec* target, f32 waterY) {\n'
                 '    s32 i;\n'
                 '    Mtx t;\n'
                 '    Mtx m;\n'
                 '\n'
                 '    C_MTXLookAt(m, eye, &JetSkiReflectionCamUp, target);\n'
                 '    MTXTrans(t, 0.0f, -waterY, 0.0f);\n'
                 '    PSMTXConcat(m, t, m);\n'
                 '    for (i = 0; i < 20; i++) {\n'
                 '        PSMTXConcat(m, sJetSkiViewPosMtx[0][i], Player1JetSkiReflectionPartMtxs[i]);\n'
                 '    }\n'
                 '}\n'
                 '\n'
                 'void UpdateJetSkiLodsAndViewMatrices(void) {\n'),
                ('        C_MTXLookAt(m, &eye, &JetSkiReflectionCamUp, &target);\n'
                 '        MTXTrans(t, 0.0f, -waterY, 0.0f);\n'
                 '        PSMTXConcat(m, t, m);\n'
                 '        for (i = 0; i < 20; i++) {\n'
                 '            PSMTXConcat(m, sJetSkiViewPosMtx[0][i], Player1JetSkiReflectionPartMtxs[i]);\n'
                 '        }\n',
                 '        UpdatePlayer1ReflectionMtxs(&eye, &target, waterY);\n')],
 'helper mti': [('    Mtx m;\n    Mtx t;\n    f32 waterY;\n', '    f32 waterY;\n'),
                ('void UpdateJetSkiLodsAndViewMatrices(void) {\n',
                 'static inline void UpdatePlayer1ReflectionMtxs(Vec* eye, Vec* target, f32 waterY) {\n'
                 '    Mtx m;\n'
                 '    Mtx t;\n'
                 '    s32 i;\n'
                 '\n'
                 '    C_MTXLookAt(m, eye, &JetSkiReflectionCamUp, target);\n'
                 '    MTXTrans(t, 0.0f, -waterY, 0.0f);\n'
                 '    PSMTXConcat(m, t, m);\n'
                 '    for (i = 0; i < 20; i++) {\n'
                 '        PSMTXConcat(m, sJetSkiViewPosMtx[0][i], Player1JetSkiReflectionPartMtxs[i]);\n'
                 '    }\n'
                 '}\n'
                 '\n'
                 'void UpdateJetSkiLodsAndViewMatrices(void) {\n'),
                ('        C_MTXLookAt(m, &eye, &JetSkiReflectionCamUp, &target);\n'
                 '        MTXTrans(t, 0.0f, -waterY, 0.0f);\n'
                 '        PSMTXConcat(m, t, m);\n'
                 '        for (i = 0; i < 20; i++) {\n'
                 '            PSMTXConcat(m, sJetSkiViewPosMtx[0][i], Player1JetSkiReflectionPartMtxs[i]);\n'
                 '        }\n',
                 '        UpdatePlayer1ReflectionMtxs(&eye, &target, waterY);\n')],
 'param i passed i': [('    Mtx m;\n    Mtx t;\n    f32 waterY;\n', '    f32 waterY;\n'),
                      ('void UpdateJetSkiLodsAndViewMatrices(void) {\n',
                       'static inline void UpdatePlayer1ReflectionMtxs(Vec* eye, Vec* target, f32 waterY, s32 i) {\n'
                       '    Mtx t;\n'
                       '    Mtx m;\n'
                       '\n'
                       '    C_MTXLookAt(m, eye, &JetSkiReflectionCamUp, target);\n'
                       '    MTXTrans(t, 0.0f, -waterY, 0.0f);\n'
                       '    PSMTXConcat(m, t, m);\n'
                       '    for (i = 0; i < 20; i++) {\n'
                       '        PSMTXConcat(m, sJetSkiViewPosMtx[0][i], Player1JetSkiReflectionPartMtxs[i]);\n'
                       '    }\n'
                       '}\n'
                       '\n'
                       'void UpdateJetSkiLodsAndViewMatrices(void) {\n'),
                      ('        C_MTXLookAt(m, &eye, &JetSkiReflectionCamUp, &target);\n'
                       '        MTXTrans(t, 0.0f, -waterY, 0.0f);\n'
                       '        PSMTXConcat(m, t, m);\n'
                       '        for (i = 0; i < 20; i++) {\n'
                       '            PSMTXConcat(m, sJetSkiViewPosMtx[0][i], Player1JetSkiReflectionPartMtxs[i]);\n'
                       '        }\n',
                       '        UpdatePlayer1ReflectionMtxs(&eye, &target, waterY, i);\n')],
 'param i passed 0': [('    Mtx m;\n    Mtx t;\n    f32 waterY;\n', '    f32 waterY;\n'),
                      ('void UpdateJetSkiLodsAndViewMatrices(void) {\n',
                       'static inline void UpdatePlayer1ReflectionMtxs(Vec* eye, Vec* target, f32 waterY, s32 i) {\n'
                       '    Mtx t;\n'
                       '    Mtx m;\n'
                       '\n'
                       '    C_MTXLookAt(m, eye, &JetSkiReflectionCamUp, target);\n'
                       '    MTXTrans(t, 0.0f, -waterY, 0.0f);\n'
                       '    PSMTXConcat(m, t, m);\n'
                       '    for (i = 0; i < 20; i++) {\n'
                       '        PSMTXConcat(m, sJetSkiViewPosMtx[0][i], Player1JetSkiReflectionPartMtxs[i]);\n'
                       '    }\n'
                       '}\n'
                       '\n'
                       'void UpdateJetSkiLodsAndViewMatrices(void) {\n'),
                      ('        C_MTXLookAt(m, &eye, &JetSkiReflectionCamUp, &target);\n'
                       '        MTXTrans(t, 0.0f, -waterY, 0.0f);\n'
                       '        PSMTXConcat(m, t, m);\n'
                       '        for (i = 0; i < 20; i++) {\n'
                       '            PSMTXConcat(m, sJetSkiViewPosMtx[0][i], Player1JetSkiReflectionPartMtxs[i]);\n'
                       '        }\n',
                       '        UpdatePlayer1ReflectionMtxs(&eye, &target, waterY, 0);\n')],
 'param i first passed i': [('    Mtx m;\n    Mtx t;\n    f32 waterY;\n', '    f32 waterY;\n'),
                            ('void UpdateJetSkiLodsAndViewMatrices(void) {\n',
                             'static inline void UpdatePlayer1ReflectionMtxs(s32 i, Vec* eye, Vec* target, f32 waterY) '
                             '{\n'
                             '    Mtx t;\n'
                             '    Mtx m;\n'
                             '\n'
                             '    C_MTXLookAt(m, eye, &JetSkiReflectionCamUp, target);\n'
                             '    MTXTrans(t, 0.0f, -waterY, 0.0f);\n'
                             '    PSMTXConcat(m, t, m);\n'
                             '    for (i = 0; i < 20; i++) {\n'
                             '        PSMTXConcat(m, sJetSkiViewPosMtx[0][i], Player1JetSkiReflectionPartMtxs[i]);\n'
                             '    }\n'
                             '}\n'
                             '\n'
                             'void UpdateJetSkiLodsAndViewMatrices(void) {\n'),
                            ('        C_MTXLookAt(m, &eye, &JetSkiReflectionCamUp, &target);\n'
                             '        MTXTrans(t, 0.0f, -waterY, 0.0f);\n'
                             '        PSMTXConcat(m, t, m);\n'
                             '        for (i = 0; i < 20; i++) {\n'
                             '            PSMTXConcat(m, sJetSkiViewPosMtx[0][i], '
                             'Player1JetSkiReflectionPartMtxs[i]);\n'
                             '        }\n',
                             '        UpdatePlayer1ReflectionMtxs(i, &eye, &target, waterY);\n')],
 'helper two loops': [('    Mtx m;\n    Mtx t;\n    f32 waterY;\n', '    f32 waterY;\n'),
                      ('void UpdateJetSkiLodsAndViewMatrices(void) {\n',
                       'static inline void UpdatePlayer1ReflectionMtxs(Vec* eye, Vec* target, f32 waterY) {\n'
                       '    Mtx t;\n'
                       '    Mtx m;\n'
                       '    s32 i;\n'
                       '\n'
                       '    C_MTXLookAt(m, eye, &JetSkiReflectionCamUp, target);\n'
                       '    MTXTrans(t, 0.0f, -waterY, 0.0f);\n'
                       '    PSMTXConcat(m, t, m);\n'
                       '    for (i = 0; i < 1; i++) {}\n'
                       '    for (i = 0; i < 20; i++) {\n'
                       '        PSMTXConcat(m, sJetSkiViewPosMtx[0][i], Player1JetSkiReflectionPartMtxs[i]);\n'
                       '    }\n'
                       '}\n'
                       '\n'
                       'void UpdateJetSkiLodsAndViewMatrices(void) {\n'),
                      ('        C_MTXLookAt(m, &eye, &JetSkiReflectionCamUp, &target);\n'
                       '        MTXTrans(t, 0.0f, -waterY, 0.0f);\n'
                       '        PSMTXConcat(m, t, m);\n'
                       '        for (i = 0; i < 20; i++) {\n'
                       '            PSMTXConcat(m, sJetSkiViewPosMtx[0][i], Player1JetSkiReflectionPartMtxs[i]);\n'
                       '        }\n',
                       '        UpdatePlayer1ReflectionMtxs(&eye, &target, waterY);\n')],
 'helper tmi, int counter': [('    Mtx m;\n    Mtx t;\n    f32 waterY;\n', '    f32 waterY;\n'),
                             ('void UpdateJetSkiLodsAndViewMatrices(void) {\n',
                              'static inline void UpdatePlayer1ReflectionMtxs(Vec* eye, Vec* target, f32 waterY) {\n'
                              '    Mtx t;\n'
                              '    Mtx m;\n'
                              '    s32 i;\n'
                              '\n'
                              '    C_MTXLookAt(m, eye, &JetSkiReflectionCamUp, target);\n'
                              '    MTXTrans(t, 0.0f, -waterY, 0.0f);\n'
                              '    PSMTXConcat(m, t, m);\n'
                              '    for (i = 0; i < 20; i++) {\n'
                              '        PSMTXConcat(m, sJetSkiViewPosMtx[0][i], Player1JetSkiReflectionPartMtxs[i]);\n'
                              '    }\n'
                              '}\n'
                              '\n'
                              'void UpdateJetSkiLodsAndViewMatrices(void) {\n'),
                             ('        C_MTXLookAt(m, &eye, &JetSkiReflectionCamUp, &target);\n'
                              '        MTXTrans(t, 0.0f, -waterY, 0.0f);\n'
                              '        PSMTXConcat(m, t, m);\n'
                              '        for (i = 0; i < 20; i++) {\n'
                              '            PSMTXConcat(m, sJetSkiViewPosMtx[0][i], '
                              'Player1JetSkiReflectionPartMtxs[i]);\n'
                              '        }\n',
                              '        UpdatePlayer1ReflectionMtxs(&eye, &target, waterY);\n'),
                             ('    Mtx m;\n    s32 i;\n\n    C_MTXLookAt(m, eye,',
                              '    Mtx m;\n    int i;\n\n    C_MTXLookAt(m, eye,')],
 'helper tmi, u32 counter': [('    Mtx m;\n    Mtx t;\n    f32 waterY;\n', '    f32 waterY;\n'),
                             ('void UpdateJetSkiLodsAndViewMatrices(void) {\n',
                              'static inline void UpdatePlayer1ReflectionMtxs(Vec* eye, Vec* target, f32 waterY) {\n'
                              '    Mtx t;\n'
                              '    Mtx m;\n'
                              '    s32 i;\n'
                              '\n'
                              '    C_MTXLookAt(m, eye, &JetSkiReflectionCamUp, target);\n'
                              '    MTXTrans(t, 0.0f, -waterY, 0.0f);\n'
                              '    PSMTXConcat(m, t, m);\n'
                              '    for (i = 0; i < 20; i++) {\n'
                              '        PSMTXConcat(m, sJetSkiViewPosMtx[0][i], Player1JetSkiReflectionPartMtxs[i]);\n'
                              '    }\n'
                              '}\n'
                              '\n'
                              'void UpdateJetSkiLodsAndViewMatrices(void) {\n'),
                             ('        C_MTXLookAt(m, &eye, &JetSkiReflectionCamUp, &target);\n'
                              '        MTXTrans(t, 0.0f, -waterY, 0.0f);\n'
                              '        PSMTXConcat(m, t, m);\n'
                              '        for (i = 0; i < 20; i++) {\n'
                              '            PSMTXConcat(m, sJetSkiViewPosMtx[0][i], '
                              'Player1JetSkiReflectionPartMtxs[i]);\n'
                              '        }\n',
                              '        UpdatePlayer1ReflectionMtxs(&eye, &target, waterY);\n'),
                             ('    Mtx m;\n    s32 i;\n\n    C_MTXLookAt(m, eye,',
                              '    Mtx m;\n    u32 i;\n\n    C_MTXLookAt(m, eye,')],
 'helper tmi, while loop': [('    Mtx m;\n    Mtx t;\n    f32 waterY;\n', '    f32 waterY;\n'),
                            ('void UpdateJetSkiLodsAndViewMatrices(void) {\n',
                             'static inline void UpdatePlayer1ReflectionMtxs(Vec* eye, Vec* target, f32 waterY) {\n'
                             '    Mtx t;\n'
                             '    Mtx m;\n'
                             '    s32 i;\n'
                             '\n'
                             '    C_MTXLookAt(m, eye, &JetSkiReflectionCamUp, target);\n'
                             '    MTXTrans(t, 0.0f, -waterY, 0.0f);\n'
                             '    PSMTXConcat(m, t, m);\n'
                             '    for (i = 0; i < 20; i++) {\n'
                             '        PSMTXConcat(m, sJetSkiViewPosMtx[0][i], Player1JetSkiReflectionPartMtxs[i]);\n'
                             '    }\n'
                             '}\n'
                             '\n'
                             'void UpdateJetSkiLodsAndViewMatrices(void) {\n'),
                            ('        C_MTXLookAt(m, &eye, &JetSkiReflectionCamUp, &target);\n'
                             '        MTXTrans(t, 0.0f, -waterY, 0.0f);\n'
                             '        PSMTXConcat(m, t, m);\n'
                             '        for (i = 0; i < 20; i++) {\n'
                             '            PSMTXConcat(m, sJetSkiViewPosMtx[0][i], '
                             'Player1JetSkiReflectionPartMtxs[i]);\n'
                             '        }\n',
                             '        UpdatePlayer1ReflectionMtxs(&eye, &target, waterY);\n'),
                            ('    for (i = 0; i < 20; i++) {\n'
                             '        PSMTXConcat(m, sJetSkiViewPosMtx[0][i], Player1JetSkiReflectionPartMtxs[i]);\n'
                             '    }\n'
                             '}',
                             '    i = 0;\n'
                             '    do {\n'
                             '        PSMTXConcat(m, sJetSkiViewPosMtx[0][i], Player1JetSkiReflectionPartMtxs[i]);\n'
                             '        i++;\n'
                             '    } while (i < 20);\n'
                             '}')],
 'helper tmi, pointer dst': [('    Mtx m;\n    Mtx t;\n    f32 waterY;\n', '    f32 waterY;\n'),
                             ('void UpdateJetSkiLodsAndViewMatrices(void) {\n',
                              'static inline void UpdatePlayer1ReflectionMtxs(Vec* eye, Vec* target, f32 waterY) {\n'
                              '    Mtx t;\n'
                              '    Mtx m;\n'
                              '    s32 i;\n'
                              '\n'
                              '    C_MTXLookAt(m, eye, &JetSkiReflectionCamUp, target);\n'
                              '    MTXTrans(t, 0.0f, -waterY, 0.0f);\n'
                              '    PSMTXConcat(m, t, m);\n'
                              '    for (i = 0; i < 20; i++) {\n'
                              '        PSMTXConcat(m, sJetSkiViewPosMtx[0][i], Player1JetSkiReflectionPartMtxs[i]);\n'
                              '    }\n'
                              '}\n'
                              '\n'
                              'void UpdateJetSkiLodsAndViewMatrices(void) {\n'),
                             ('        C_MTXLookAt(m, &eye, &JetSkiReflectionCamUp, &target);\n'
                              '        MTXTrans(t, 0.0f, -waterY, 0.0f);\n'
                              '        PSMTXConcat(m, t, m);\n'
                              '        for (i = 0; i < 20; i++) {\n'
                              '            PSMTXConcat(m, sJetSkiViewPosMtx[0][i], '
                              'Player1JetSkiReflectionPartMtxs[i]);\n'
                              '        }\n',
                              '        UpdatePlayer1ReflectionMtxs(&eye, &target, waterY);\n'),
                             ('    for (i = 0; i < 20; i++) {\n'
                              '        PSMTXConcat(m, sJetSkiViewPosMtx[0][i], Player1JetSkiReflectionPartMtxs[i]);\n'
                              '    }\n'
                              '}',
                              '    for (i = 0; i < 20; i++) {\n'
                              '        PSMTXConcat(m, sJetSkiViewPosMtx[0][i], *dst++);\n'
                              '    }\n'
                              '}'),
                             ('    Mtx m;\n    s32 i;\n\n    C_MTXLookAt(m, eye,',
                              '    Mtx m;\n'
                              '    s32 i;\n'
                              '    Mtx* dst = Player1JetSkiReflectionPartMtxs;\n'
                              '\n'
                              '    C_MTXLookAt(m, eye,')]}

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
 'all refl in block rev': "2026-12-04: 16/16 against the source's 5/5; seeded from an earlier agent's scratch file",
 'helper tmi': "2026-12-05: 11/0 against the source's 5/5",
 'helper itm': "2026-12-05: 11/0 against the source's 5/5",
 'helper mti': "2026-12-05: 16/7 against the source's 5/5",
 'param i passed i': "2026-12-05: 11/0 against the source's 5/5",
 'param i passed 0': "2026-12-05: 11/0 against the source's 5/5",
 'param i first passed i': "2026-12-05: 11/0 against the source's 5/5",
 'helper two loops': "2026-12-05: 103/83 against the source's 5/5",
 'helper tmi, int counter': "2026-12-08: 11/0 against the source's 5/5",
 'helper tmi, u32 counter': "2026-12-08: 11/1 against the source's 5/5",
 'helper tmi, while loop': "2026-12-08: 11/0 against the source's 5/5",
 'helper tmi, pointer dst': "2026-12-08: 25/15 against the source's 5/5"}
