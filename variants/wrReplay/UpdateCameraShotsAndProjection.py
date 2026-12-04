# Spellings tried on wrReplay:UpdateCameraShotsAndProjection, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'fov in else': [('            if (!CurrentShots[PlayerWindowToRender].fov) {\n'
                  '                CurrentShots[PlayerWindowToRender].fov = 30.0f;\n'
                  '            }\n',
                  ''),
                 ('            } else {\n                MTXPerspective(',
                  '            } else {\n'
                  '                if (!CurrentShots[PlayerWindowToRender].fov) {\n'
                  '                    CurrentShots[PlayerWindowToRender].fov = 30.0f;\n'
                  '                }\n'
                  '                MTXPerspective(')],
 'ternary fov': [('            if (!CurrentShots[PlayerWindowToRender].fov) {\n'
                  '                CurrentShots[PlayerWindowToRender].fov = 30.0f;\n'
                  '            }\n',
                  '            CurrentShots[PlayerWindowToRender].fov = CurrentShots[PlayerWindowToRender].fov ? '
                  'CurrentShots[PlayerWindowToRender].fov : 30.0f;\n')],
 'fov == 0 no braces': [('            if (!CurrentShots[PlayerWindowToRender].fov) {\n'
                         '                CurrentShots[PlayerWindowToRender].fov = 30.0f;\n'
                         '            }\n',
                         '            if (CurrentShots[PlayerWindowToRender].fov == 0.0f)\n'
                         '                CurrentShots[PlayerWindowToRender].fov = 30.0f;\n')],
 'fov <= 0': [('            if (!CurrentShots[PlayerWindowToRender].fov) {\n'
               '                CurrentShots[PlayerWindowToRender].fov = 30.0f;\n'
               '            }\n',
               '            if (CurrentShots[PlayerWindowToRender].fov <= 0.0f) {\n'
               '                CurrentShots[PlayerWindowToRender].fov = 30.0f;\n'
               '            }\n')],
 'if block': [('        if (EndOfRacePhase != 3 && EndOfRacePhase != 4 && !IntroCameraActive && NextGameState != 10 && '
               'NextGameState != 9 &&\n'
               '            PlayerCamOverrideMaybe[PlayerWindowToRender] == -1) {\n'
               '            continue;\n'
               '        }\n'
               '        {\n',
               '        if (EndOfRacePhase == 3 || EndOfRacePhase == 4 || IntroCameraActive || NextGameState == 10 || '
               'NextGameState == 9 ||\n'
               '            PlayerCamOverrideMaybe[PlayerWindowToRender] != -1) {\n')],
 'shot local fov': [('            if (!CurrentShots[PlayerWindowToRender].fov) {\n'
                     '                CurrentShots[PlayerWindowToRender].fov = 30.0f;\n'
                     '            }\n',
                     '            shot = &CurrentShots[PlayerWindowToRender];\n'
                     '            if (!shot->fov) {\n'
                     '                shot->fov = 30.0f;\n'
                     '            }\n'),
                    ('    int numWindows;\n', '    int numWindows;\n    CameraShot* shot;\n')],
 'shot local first': [('            if (!CurrentShots[PlayerWindowToRender].fov) {\n'
                       '                CurrentShots[PlayerWindowToRender].fov = 30.0f;\n'
                       '            }\n',
                       '            shot = &CurrentShots[PlayerWindowToRender];\n'
                       '            if (!shot->fov) {\n'
                       '                shot->fov = 30.0f;\n'
                       '            }\n'),
                      ('    f32 len;\n', '    CameraShot* shot;\n    f32 len;\n')],
 'fov == 0': [('            if (!CurrentShots[PlayerWindowToRender].fov) {\n'
               '                CurrentShots[PlayerWindowToRender].fov = 30.0f;\n'
               '            }\n',
               '            if (CurrentShots[PlayerWindowToRender].fov == 0.0f) {\n'
               '                CurrentShots[PlayerWindowToRender].fov = 30.0f;\n'
               '            }\n')],
 'int idx fov (diag)': [('            if (!CurrentShots[PlayerWindowToRender].fov) {\n'
                         '                CurrentShots[PlayerWindowToRender].fov = 30.0f;\n'
                         '            }\n',
                         '            if (!CurrentShots[(int)PlayerWindowToRender].fov) {\n'
                         '                CurrentShots[(int)PlayerWindowToRender].fov = 30.0f;\n'
                         '            }\n')],
 'int idx fov test only (diag)': [('            if (!CurrentShots[PlayerWindowToRender].fov) {\n'
                                   '                CurrentShots[PlayerWindowToRender].fov = 30.0f;\n'
                                   '            }\n',
                                   '            if (!CurrentShots[(int)PlayerWindowToRender].fov) {\n'
                                   '                CurrentShots[PlayerWindowToRender].fov = 30.0f;\n'
                                   '            }\n')],
 'vp': [('    int i;\n', '    int i;\n    WindowViewport* vp;\n'),
        ('            if (IntroCameraActive && NextGameState == 5 && IntroCamProjOffsetActive) {\n',
         '            vp = &CurWindowViewports[PlayerWindowToRender];\n'
         '            if (IntroCameraActive && NextGameState == 5 && IntroCamProjOffsetActive) {\n'),
        ('CurWindowViewports[PlayerWindowToRender].width / CurWindowViewports[PlayerWindowToRender].height,\n'
         '                                            10.0f',
         'vp->width / vp->height,\n                                            10.0f'),
        ('CurWindowViewports[PlayerWindowToRender].width / CurWindowViewports[PlayerWindowToRender].height, 10.0f, '
         '16138.0f);',
         'vp->width / vp->height, 10.0f, 16138.0f);')],
 'aspect': [('    int i;\n', '    int i;\n    f32 aspect;\n'),
            ('            if (IntroCameraActive && NextGameState == 5 && IntroCamProjOffsetActive) {\n',
             '            aspect = CurWindowViewports[PlayerWindowToRender].width / '
             'CurWindowViewports[PlayerWindowToRender].height;\n'
             '            if (IntroCameraActive && NextGameState == 5 && IntroCamProjOffsetActive) {\n'),
            ('CurWindowViewports[PlayerWindowToRender].width / CurWindowViewports[PlayerWindowToRender].height,\n'
             '                                            10.0f',
             'aspect,\n                                            10.0f'),
            ('CurWindowViewports[PlayerWindowToRender].width / CurWindowViewports[PlayerWindowToRender].height, 10.0f, '
             '16138.0f);',
             'aspect, 10.0f, 16138.0f);')],
 'aspect_first': [('    f32 len;\n', '    f32 aspect;\n    f32 len;\n'),
                  ('            if (IntroCameraActive && NextGameState == 5 && IntroCamProjOffsetActive) {\n',
                   '            aspect = CurWindowViewports[PlayerWindowToRender].width / '
                   'CurWindowViewports[PlayerWindowToRender].height;\n'
                   '            if (IntroCameraActive && NextGameState == 5 && IntroCamProjOffsetActive) {\n'),
                  ('CurWindowViewports[PlayerWindowToRender].width / CurWindowViewports[PlayerWindowToRender].height,\n'
                   '                                            10.0f',
                   'aspect,\n                                            10.0f'),
                  ('CurWindowViewports[PlayerWindowToRender].width / CurWindowViewports[PlayerWindowToRender].height, '
                   '10.0f, 16138.0f);',
                   'aspect, 10.0f, 16138.0f);')],
 'vp_first': [('    f32 len;\n', '    WindowViewport* vp;\n    f32 len;\n'),
              ('            if (IntroCameraActive && NextGameState == 5 && IntroCamProjOffsetActive) {\n',
               '            vp = &CurWindowViewports[PlayerWindowToRender];\n'
               '            if (IntroCameraActive && NextGameState == 5 && IntroCamProjOffsetActive) {\n'),
              ('CurWindowViewports[PlayerWindowToRender].width / CurWindowViewports[PlayerWindowToRender].height,\n'
               '                                            10.0f',
               'vp->width / vp->height,\n                                            10.0f'),
              ('CurWindowViewports[PlayerWindowToRender].width / CurWindowViewports[PlayerWindowToRender].height, '
               '10.0f, 16138.0f);',
               'vp->width / vp->height, 10.0f, 16138.0f);')],
 'aspect_int': [('void UpdateCameraShotsAndProjection(void) {',
                 'static inline f32 GetWindowAspect(int window) {\n'
                 '    return CurWindowViewports[window].width / CurWindowViewports[window].height;\n'
                 '}\n'
                 '\n'
                 'void UpdateCameraShotsAndProjection(void) {'),
                ('CurWindowViewports[PlayerWindowToRender].width / CurWindowViewports[PlayerWindowToRender].height,\n'
                 '                                            10.0f',
                 'GetWindowAspect(PlayerWindowToRender),\n                                            10.0f'),
                ('CurWindowViewports[PlayerWindowToRender].width / CurWindowViewports[PlayerWindowToRender].height, '
                 '10.0f, 16138.0f);',
                 'GetWindowAspect(PlayerWindowToRender), 10.0f, 16138.0f);')],
 'aspect_s32': [('void UpdateCameraShotsAndProjection(void) {',
                 'static inline f32 GetWindowAspect(s32 window) {\n'
                 '    return CurWindowViewports[window].width / CurWindowViewports[window].height;\n'
                 '}\n'
                 '\n'
                 'void UpdateCameraShotsAndProjection(void) {'),
                ('CurWindowViewports[PlayerWindowToRender].width / CurWindowViewports[PlayerWindowToRender].height,\n'
                 '                                            10.0f',
                 'GetWindowAspect(PlayerWindowToRender),\n                                            10.0f'),
                ('CurWindowViewports[PlayerWindowToRender].width / CurWindowViewports[PlayerWindowToRender].height, '
                 '10.0f, 16138.0f);',
                 'GetWindowAspect(PlayerWindowToRender), 10.0f, 16138.0f);')],
 'aspect_s16': [('void UpdateCameraShotsAndProjection(void) {',
                 'static inline f32 GetWindowAspect(s16 window) {\n'
                 '    return CurWindowViewports[window].width / CurWindowViewports[window].height;\n'
                 '}\n'
                 '\n'
                 'void UpdateCameraShotsAndProjection(void) {'),
                ('CurWindowViewports[PlayerWindowToRender].width / CurWindowViewports[PlayerWindowToRender].height,\n'
                 '                                            10.0f',
                 'GetWindowAspect(PlayerWindowToRender),\n                                            10.0f'),
                ('CurWindowViewports[PlayerWindowToRender].width / CurWindowViewports[PlayerWindowToRender].height, '
                 '10.0f, 16138.0f);',
                 'GetWindowAspect(PlayerWindowToRender), 10.0f, 16138.0f);')],
 'aspect_vp': [('void UpdateCameraShotsAndProjection(void) {',
                'static inline f32 GetViewportAspect(WindowViewport* vp) {\n'
                '    return vp->width / vp->height;\n'
                '}\n'
                '\n'
                'void UpdateCameraShotsAndProjection(void) {'),
               ('CurWindowViewports[PlayerWindowToRender].width / CurWindowViewports[PlayerWindowToRender].height,\n'
                '                                            10.0f',
                'GetViewportAspect(&CurWindowViewports[PlayerWindowToRender]),\n'
                '                                            10.0f'),
               ('CurWindowViewports[PlayerWindowToRender].width / CurWindowViewports[PlayerWindowToRender].height, '
                '10.0f, 16138.0f);',
                'GetViewportAspect(&CurWindowViewports[PlayerWindowToRender]), 10.0f, 16138.0f);')],
 'vp_int': [('void UpdateCameraShotsAndProjection(void) {',
             'static inline WindowViewport* GetWindowViewport(int window) {\n'
             '    return &CurWindowViewports[window];\n'
             '}\n'
             '\n'
             'void UpdateCameraShotsAndProjection(void) {'),
            ('CurWindowViewports[PlayerWindowToRender].width / CurWindowViewports[PlayerWindowToRender].height,\n'
             '                                            10.0f',
             'GetWindowViewport(PlayerWindowToRender)->width / GetWindowViewport(PlayerWindowToRender)->height,\n'
             '                                            10.0f'),
            ('CurWindowViewports[PlayerWindowToRender].width / CurWindowViewports[PlayerWindowToRender].height, 10.0f, '
             '16138.0f);',
             'GetWindowViewport(PlayerWindowToRender)->width / GetWindowViewport(PlayerWindowToRender)->height, 10.0f, '
             '16138.0f);')],
 'window_int_block': [('        {\n            if (CurrentShots[PlayerWindowToRender].segDurationSecs0 == 0.0f) {',
                       '        {\n'
                       '            int window;\n'
                       '\n'
                       '            if (CurrentShots[PlayerWindowToRender].segDurationSecs0 == 0.0f) {'),
                      ('            if (IntroCameraActive && NextGameState == 5 && IntroCamProjOffsetActive) {\n'
                       '                Camera_MTXPerspectiveOffset',
                       '            window = PlayerWindowToRender;\n'
                       '            if (IntroCameraActive && NextGameState == 5 && IntroCamProjOffsetActive) {\n'
                       '                Camera_MTXPerspectiveOffset'),
                      ('CurWindowViewports[PlayerWindowToRender].width / '
                       'CurWindowViewports[PlayerWindowToRender].height,\n'
                       '                                            10.0f',
                       'CurWindowViewports[window].width / CurWindowViewports[window].height,\n'
                       '                                            10.0f'),
                      ('CurWindowViewports[PlayerWindowToRender].width / '
                       'CurWindowViewports[PlayerWindowToRender].height, 10.0f, 16138.0f);',
                       'CurWindowViewports[window].width / CurWindowViewports[window].height, 10.0f, 16138.0f);')],
 'window_int_init_block': [('        {\n            if (CurrentShots[PlayerWindowToRender].segDurationSecs0 == 0.0f) {',
                            '        {\n'
                            '            int window = PlayerWindowToRender;\n'
                            '\n'
                            '            if (CurrentShots[PlayerWindowToRender].segDurationSecs0 == 0.0f) {'),
                           ('CurWindowViewports[PlayerWindowToRender].width / '
                            'CurWindowViewports[PlayerWindowToRender].height,\n'
                            '                                            10.0f',
                            'CurWindowViewports[window].width / CurWindowViewports[window].height,\n'
                            '                                            10.0f'),
                           ('CurWindowViewports[PlayerWindowToRender].width / '
                            'CurWindowViewports[PlayerWindowToRender].height, 10.0f, 16138.0f);',
                            'CurWindowViewports[window].width / CurWindowViewports[window].height, 10.0f, 16138.0f);')],
 'window_s32_block': [('        {\n            if (CurrentShots[PlayerWindowToRender].segDurationSecs0 == 0.0f) {',
                       '        {\n'
                       '            s32 window;\n'
                       '\n'
                       '            if (CurrentShots[PlayerWindowToRender].segDurationSecs0 == 0.0f) {'),
                      ('            if (IntroCameraActive && NextGameState == 5 && IntroCamProjOffsetActive) {\n'
                       '                Camera_MTXPerspectiveOffset',
                       '            window = PlayerWindowToRender;\n'
                       '            if (IntroCameraActive && NextGameState == 5 && IntroCamProjOffsetActive) {\n'
                       '                Camera_MTXPerspectiveOffset'),
                      ('CurWindowViewports[PlayerWindowToRender].width / '
                       'CurWindowViewports[PlayerWindowToRender].height,\n'
                       '                                            10.0f',
                       'CurWindowViewports[window].width / CurWindowViewports[window].height,\n'
                       '                                            10.0f'),
                      ('CurWindowViewports[PlayerWindowToRender].width / '
                       'CurWindowViewports[PlayerWindowToRender].height, 10.0f, 16138.0f);',
                       'CurWindowViewports[window].width / CurWindowViewports[window].height, 10.0f, 16138.0f);')],
 'window_s32_init_block': [('        {\n            if (CurrentShots[PlayerWindowToRender].segDurationSecs0 == 0.0f) {',
                            '        {\n'
                            '            s32 window = PlayerWindowToRender;\n'
                            '\n'
                            '            if (CurrentShots[PlayerWindowToRender].segDurationSecs0 == 0.0f) {'),
                           ('CurWindowViewports[PlayerWindowToRender].width / '
                            'CurWindowViewports[PlayerWindowToRender].height,\n'
                            '                                            10.0f',
                            'CurWindowViewports[window].width / CurWindowViewports[window].height,\n'
                            '                                            10.0f'),
                           ('CurWindowViewports[PlayerWindowToRender].width / '
                            'CurWindowViewports[PlayerWindowToRender].height, 10.0f, 16138.0f);',
                            'CurWindowViewports[window].width / CurWindowViewports[window].height, 10.0f, 16138.0f);')],
 'window_s16_block': [('        {\n            if (CurrentShots[PlayerWindowToRender].segDurationSecs0 == 0.0f) {',
                       '        {\n'
                       '            s16 window;\n'
                       '\n'
                       '            if (CurrentShots[PlayerWindowToRender].segDurationSecs0 == 0.0f) {'),
                      ('            if (IntroCameraActive && NextGameState == 5 && IntroCamProjOffsetActive) {\n'
                       '                Camera_MTXPerspectiveOffset',
                       '            window = PlayerWindowToRender;\n'
                       '            if (IntroCameraActive && NextGameState == 5 && IntroCamProjOffsetActive) {\n'
                       '                Camera_MTXPerspectiveOffset'),
                      ('CurWindowViewports[PlayerWindowToRender].width / '
                       'CurWindowViewports[PlayerWindowToRender].height,\n'
                       '                                            10.0f',
                       'CurWindowViewports[window].width / CurWindowViewports[window].height,\n'
                       '                                            10.0f'),
                      ('CurWindowViewports[PlayerWindowToRender].width / '
                       'CurWindowViewports[PlayerWindowToRender].height, 10.0f, 16138.0f);',
                       'CurWindowViewports[window].width / CurWindowViewports[window].height, 10.0f, 16138.0f);')],
 'window_s16_init_block': [('        {\n            if (CurrentShots[PlayerWindowToRender].segDurationSecs0 == 0.0f) {',
                            '        {\n'
                            '            s16 window = PlayerWindowToRender;\n'
                            '\n'
                            '            if (CurrentShots[PlayerWindowToRender].segDurationSecs0 == 0.0f) {'),
                           ('CurWindowViewports[PlayerWindowToRender].width / '
                            'CurWindowViewports[PlayerWindowToRender].height,\n'
                            '                                            10.0f',
                            'CurWindowViewports[window].width / CurWindowViewports[window].height,\n'
                            '                                            10.0f'),
                           ('CurWindowViewports[PlayerWindowToRender].width / '
                            'CurWindowViewports[PlayerWindowToRender].height, 10.0f, 16138.0f);',
                            'CurWindowViewports[window].width / CurWindowViewports[window].height, 10.0f, 16138.0f);')]}

TRIED = {'fov in else': "2026-12-04: 77/33 against the source's 12/0; seeded from an earlier agent's scratch file",
 'ternary fov': "2026-12-04: 101/6 against the source's 12/0; seeded from an earlier agent's scratch file",
 'fov == 0 no braces': "2026-12-04: 13/0 against the source's 12/0; seeded from an earlier agent's scratch file",
 'fov <= 0': "2026-12-04: 14/2 against the source's 12/0; seeded from an earlier agent's scratch file",
 'if block': "2026-12-04: 21/9 against the source's 12/0; seeded from an earlier agent's scratch file",
 'shot local fov': "2026-12-04: 44/26 against the source's 12/0; seeded from an earlier agent's scratch file",
 'shot local first': "2026-12-04: 44/26 against the source's 12/0; seeded from an earlier agent's scratch file",
 'fov == 0': "2026-12-04: 13/0 against the source's 12/0; seeded from an earlier agent's scratch file",
 'int idx fov (diag)': "2026-12-04: 44/20 against the source's 12/0; seeded from an earlier agent's scratch file",
 'int idx fov test only (diag)': "2026-12-04: 44/21 against the source's 12/0; seeded from an earlier agent's scratch "
                                 'file',
 'vp': "2026-12-04: 26/21 against the source's 12/0; seeded from an earlier agent's scratch file",
 'aspect': "2026-12-04: 29/20 against the source's 12/0; seeded from an earlier agent's scratch file",
 'aspect_first': "2026-12-04: 29/20 against the source's 12/0; seeded from an earlier agent's scratch file",
 'vp_first': "2026-12-04: 26/21 against the source's 12/0; seeded from an earlier agent's scratch file",
 'aspect_int': "2026-12-04: 41/25 against the source's 12/0; seeded from an earlier agent's scratch file",
 'aspect_s32': "2026-12-04: 41/25 against the source's 12/0; seeded from an earlier agent's scratch file",
 'aspect_s16': "2026-12-04: 41/21 against the source's 12/0; seeded from an earlier agent's scratch file",
 'aspect_vp': "2026-12-04: 41/21 against the source's 12/0; seeded from an earlier agent's scratch file",
 'vp_int': "2026-12-04: 41/33 against the source's 12/0; seeded from an earlier agent's scratch file",
 'window_int_block': "2026-12-04: 12/0 against the source's 12/0",
 'window_int_init_block': "2026-12-04: 80/2 against the source's 12/0",
 'window_s32_block': "2026-12-04: 12/0 against the source's 12/0",
 'window_s32_init_block': "2026-12-04: 80/2 against the source's 12/0",
 'window_s16_block': "2026-12-04: 12/0 against the source's 12/0",
 'window_s16_init_block': "2026-12-04: 80/2 against the source's 12/0"}
