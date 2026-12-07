# Spellings tried on waveBG:WaveBGUpdateLoadingScreen, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'void_x_mid': [('        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                 '        WaveBGRippleGrid[index].velocity = 0;\n',
                 '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                 '        (void)x;\n'
                 '        WaveBGRippleGrid[index].velocity = 0;\n')],
 'bare_x_mid': [('        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                 '        WaveBGRippleGrid[index].velocity = 0;\n',
                 '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                 '        x;\n'
                 '        WaveBGRippleGrid[index].velocity = 0;\n')],
 'void_xy_mid': [('        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                  '        WaveBGRippleGrid[index].velocity = 0;\n',
                  '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                  '        (void)x;\n'
                  '        (void)y;\n'
                  '        WaveBGRippleGrid[index].velocity = 0;\n')],
 'if0_report_mid': [('        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                     '        WaveBGRippleGrid[index].velocity = 0;\n',
                     '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                     '        if (0) {\n'
                     '            OSReport("%d %d\\n", x, y);\n'
                     '        }\n'
                     '        WaveBGRippleGrid[index].velocity = 0;\n')],
 'stub_xy_mid': [('        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                  '        WaveBGRippleGrid[index].velocity = 0;\n',
                  '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                  '        DebugRingPoint(x, y);\n'
                  '        WaveBGRippleGrid[index].velocity = 0;\n'),
                 ('void WaveBGUpdateLoadingScreen(void) {',
                  'static inline void DebugRingPoint(s32 a, s32 b) {}\nvoid WaveBGUpdateLoadingScreen(void) {')],
 'stub_x_mid': [('        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                 '        WaveBGRippleGrid[index].velocity = 0;\n',
                 '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                 '        DebugRingPoint1(x);\n'
                 '        WaveBGRippleGrid[index].velocity = 0;\n'),
                ('void WaveBGUpdateLoadingScreen(void) {',
                 'static inline void DebugRingPoint1(s32 a) {}\nvoid WaveBGUpdateLoadingScreen(void) {')],
 'stub_index_mid': [('        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                     '        WaveBGRippleGrid[index].velocity = 0;\n',
                     '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                     '        DebugRingPoint1(index);\n'
                     '        WaveBGRippleGrid[index].velocity = 0;\n'),
                    ('void WaveBGUpdateLoadingScreen(void) {',
                     'static inline void DebugRingPoint1(s32 a) {}\nvoid WaveBGUpdateLoadingScreen(void) {')],
 'while0_mid': [('        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                 '        WaveBGRippleGrid[index].velocity = 0;\n',
                 '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                 '        while (0) {\n'
                 '            x++;\n'
                 '        }\n'
                 '        WaveBGRippleGrid[index].velocity = 0;\n')],
 'cond_void_mid': [('        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                    '        WaveBGRippleGrid[index].velocity = 0;\n',
                    '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                    '        (x < 0) ? (void)0 : (void)0;\n'
                    '        WaveBGRippleGrid[index].velocity = 0;\n')],
 'void_x_before': [('        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                    '        WaveBGRippleGrid[index].velocity = 0;\n',
                    '        (void)x;\n'
                    '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                    '        WaveBGRippleGrid[index].velocity = 0;\n')],
 'bare_x_before': [('        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                    '        WaveBGRippleGrid[index].velocity = 0;\n',
                    '        x;\n'
                    '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                    '        WaveBGRippleGrid[index].velocity = 0;\n')],
 'void_xy_before': [('        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                     '        WaveBGRippleGrid[index].velocity = 0;\n',
                     '        (void)x;\n'
                     '        (void)y;\n'
                     '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                     '        WaveBGRippleGrid[index].velocity = 0;\n')],
 'if0_report_before': [('        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                        '        WaveBGRippleGrid[index].velocity = 0;\n',
                        '        if (0) {\n'
                        '            OSReport("%d %d\\n", x, y);\n'
                        '        }\n'
                        '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                        '        WaveBGRippleGrid[index].velocity = 0;\n')],
 'stub_xy_before': [('        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                     '        WaveBGRippleGrid[index].velocity = 0;\n',
                     '        DebugRingPoint(x, y);\n'
                     '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                     '        WaveBGRippleGrid[index].velocity = 0;\n'),
                    ('void WaveBGUpdateLoadingScreen(void) {',
                     'static inline void DebugRingPoint(s32 a, s32 b) {}\nvoid WaveBGUpdateLoadingScreen(void) {')],
 'stub_x_before': [('        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                    '        WaveBGRippleGrid[index].velocity = 0;\n',
                    '        DebugRingPoint1(x);\n'
                    '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                    '        WaveBGRippleGrid[index].velocity = 0;\n'),
                   ('void WaveBGUpdateLoadingScreen(void) {',
                    'static inline void DebugRingPoint1(s32 a) {}\nvoid WaveBGUpdateLoadingScreen(void) {')],
 'stub_index_before': [('        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                        '        WaveBGRippleGrid[index].velocity = 0;\n',
                        '        DebugRingPoint1(index);\n'
                        '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                        '        WaveBGRippleGrid[index].velocity = 0;\n'),
                       ('void WaveBGUpdateLoadingScreen(void) {',
                        'static inline void DebugRingPoint1(s32 a) {}\nvoid WaveBGUpdateLoadingScreen(void) {')],
 'while0_before': [('        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                    '        WaveBGRippleGrid[index].velocity = 0;\n',
                    '        while (0) {\n'
                    '            x++;\n'
                    '        }\n'
                    '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                    '        WaveBGRippleGrid[index].velocity = 0;\n')],
 'cond_void_before': [('        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                       '        WaveBGRippleGrid[index].velocity = 0;\n',
                       '        (x < 0) ? (void)0 : (void)0;\n'
                       '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                       '        WaveBGRippleGrid[index].velocity = 0;\n')],
 'void_x_after': [('        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                   '        WaveBGRippleGrid[index].velocity = 0;\n',
                   '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                   '        WaveBGRippleGrid[index].velocity = 0;\n'
                   '        (void)x;\n')],
 'bare_x_after': [('        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                   '        WaveBGRippleGrid[index].velocity = 0;\n',
                   '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                   '        WaveBGRippleGrid[index].velocity = 0;\n'
                   '        x;\n')],
 'void_xy_after': [('        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                    '        WaveBGRippleGrid[index].velocity = 0;\n',
                    '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                    '        WaveBGRippleGrid[index].velocity = 0;\n'
                    '        (void)x;\n'
                    '        (void)y;\n')],
 'if0_report_after': [('        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                       '        WaveBGRippleGrid[index].velocity = 0;\n',
                       '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                       '        WaveBGRippleGrid[index].velocity = 0;\n'
                       '        if (0) {\n'
                       '            OSReport("%d %d\\n", x, y);\n'
                       '        }\n')],
 'stub_xy_after': [('        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                    '        WaveBGRippleGrid[index].velocity = 0;\n',
                    '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                    '        WaveBGRippleGrid[index].velocity = 0;\n'
                    '        DebugRingPoint(x, y);\n'),
                   ('void WaveBGUpdateLoadingScreen(void) {',
                    'static inline void DebugRingPoint(s32 a, s32 b) {}\nvoid WaveBGUpdateLoadingScreen(void) {')],
 'stub_x_after': [('        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                   '        WaveBGRippleGrid[index].velocity = 0;\n',
                   '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                   '        WaveBGRippleGrid[index].velocity = 0;\n'
                   '        DebugRingPoint1(x);\n'),
                  ('void WaveBGUpdateLoadingScreen(void) {',
                   'static inline void DebugRingPoint1(s32 a) {}\nvoid WaveBGUpdateLoadingScreen(void) {')],
 'stub_index_after': [('        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                       '        WaveBGRippleGrid[index].velocity = 0;\n',
                       '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                       '        WaveBGRippleGrid[index].velocity = 0;\n'
                       '        DebugRingPoint1(index);\n'),
                      ('void WaveBGUpdateLoadingScreen(void) {',
                       'static inline void DebugRingPoint1(s32 a) {}\nvoid WaveBGUpdateLoadingScreen(void) {')],
 'while0_after': [('        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                   '        WaveBGRippleGrid[index].velocity = 0;\n',
                   '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                   '        WaveBGRippleGrid[index].velocity = 0;\n'
                   '        while (0) {\n'
                   '            x++;\n'
                   '        }\n')],
 'cond_void_after': [('        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                      '        WaveBGRippleGrid[index].velocity = 0;\n',
                      '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                      '        WaveBGRippleGrid[index].velocity = 0;\n'
                      '        (x < 0) ? (void)0 : (void)0;\n')],
 'dx_eq_x': [('        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
              '        WaveBGRippleGrid[index].velocity = 0;\n',
              '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
              '        WaveBGRippleGrid[index].velocity = 0;\n'
              '        dx = x;\n')],
 'dx_eq_x_mid': [('        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                  '        WaveBGRippleGrid[index].velocity = 0;\n',
                  '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                  '        dx = x;\n'
                  '        WaveBGRippleGrid[index].velocity = 0;\n')],
 'new_dead_local': [('        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                     '        WaveBGRippleGrid[index].velocity = 0;\n',
                     '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                     '        WaveBGRippleGrid[index].velocity = 0;\n'
                     '        lastX = x;\n'),
                    ('    WaveCell* cell;\n', '    WaveCell* cell;\n    s32 lastX;\n')],
 'dead_global_none_x_cmp': [('        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & '
                             '0xFFF];\n'
                             '        WaveBGRippleGrid[index].velocity = 0;\n',
                             '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & '
                             '0xFFF];\n'
                             '        WaveBGRippleGrid[index].velocity = 0;\n'
                             '        if (x) {\n'
                             '        }\n')],
 'empty_if_x_mid': [('        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                     '        WaveBGRippleGrid[index].velocity = 0;\n',
                     '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                     '        if (x) {\n'
                     '        }\n'
                     '        WaveBGRippleGrid[index].velocity = 0;\n')],
 'void_x_cast': [('        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                  '        WaveBGRippleGrid[index].velocity = 0;\n',
                  '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                  '        WaveBGRippleGrid[index].velocity = 0;\n'
                  '        (void)(x);\n')],
 'void_x_lt': [('        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                '        WaveBGRippleGrid[index].velocity = 0;\n',
                '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                '        WaveBGRippleGrid[index].velocity = 0;\n'
                '        (void)(x < RIPPLE_GRID_W);\n')],
 'void_x_plus_cx': [('        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                     '        WaveBGRippleGrid[index].velocity = 0;\n',
                     '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                     '        WaveBGRippleGrid[index].velocity = 0;\n'
                     '        (void)(centerX + x);\n')],
 'cxy_two': [('        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
              '        WaveBGRippleGrid[index].velocity = 0;\n',
              '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
              '        WaveBGRippleGrid[index].velocity = 0;\n'
              '        (void)(centerX + x);\n'
              '        (void)(centerY + y);\n')],
 'cxy_comma': [('        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                '        WaveBGRippleGrid[index].velocity = 0;\n',
                '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                '        WaveBGRippleGrid[index].velocity = 0;\n'
                '        (void)(centerX + x), (void)(centerY + y);\n')],
 'y_then_x': [('        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
               '        WaveBGRippleGrid[index].velocity = 0;\n',
               '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
               '        WaveBGRippleGrid[index].velocity = 0;\n'
               '        (void)y;\n'
               '        (void)x;\n')],
 'y_only': [('        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
             '        WaveBGRippleGrid[index].velocity = 0;\n',
             '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
             '        WaveBGRippleGrid[index].velocity = 0;\n'
             '        (void)y;\n')],
 'cy_only': [('        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
              '        WaveBGRippleGrid[index].velocity = 0;\n',
              '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
              '        WaveBGRippleGrid[index].velocity = 0;\n'
              '        (void)(centerY + y);\n')],
 'index_only': [('        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                 '        WaveBGRippleGrid[index].velocity = 0;\n',
                 '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                 '        WaveBGRippleGrid[index].velocity = 0;\n'
                 '        (void)index;\n')],
 'angle_only': [('        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                 '        WaveBGRippleGrid[index].velocity = 0;\n',
                 '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                 '        WaveBGRippleGrid[index].velocity = 0;\n'
                 '        (void)angle;\n')],
 'x_y_index': [('        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                '        WaveBGRippleGrid[index].velocity = 0;\n',
                '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                '        WaveBGRippleGrid[index].velocity = 0;\n'
                '        (void)x;\n'
                '        (void)index;\n')],
 'a': [('        index = centerX + ((centerY + y) << 7) + x;',
        '        index = centerX + (((centerY + y) << 7) + x);')],
 'b': [('        index = centerX + ((centerY + y) << 7) + x;',
        '        index = centerX + (x + ((centerY + y) << 7));')],
 'c': [('        index = centerX + ((centerY + y) << 7) + x;',
        '        index = (centerX + x) + ((centerY + y) << 7);')],
 'd': [('        index = centerX + ((centerY + y) << 7) + x;', '        index = ((centerY + y) << 7) + x + centerX;')],
 'e': [('        index = centerX + ((centerY + y) << 7) + x;',
        '        index = (centerY + y) * RIPPLE_GRID_W + x + centerX;')],
 'f': [('        index = centerX + ((centerY + y) << 7) + x;',
        '        index = centerX + (centerY + y) * RIPPLE_GRID_W + x;')],
 'g': [('        index = centerX + ((centerY + y) << 7) + x;',
        '        index = centerX + x + (centerY + y) * RIPPLE_GRID_W;')],
 'h': [('        index = centerX + ((centerY + y) << 7) + x;', '        index = x + centerX + ((y + centerY) << 7);')],
 'xy': [('        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
         '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);',
         '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
         '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);')],
 'noidx': [('        index = centerX + ((centerY + y) << 7) + x;', ''),
           ('WaveBGRippleGrid[index].height = 2048.0f',
            'WaveBGRippleGrid[centerX + ((centerY + y) << 7) + x].height = 2048.0f'),
           ('WaveBGRippleGrid[index].velocity = 0;',
            'WaveBGRippleGrid[centerX + ((centerY + y) << 7) + x].velocity = 0;')],
 'blk': [('    for (i = 0; i < 512; i++) {\n        angle = (i << 12) / 512;\n',
          '    for (i = 0; i < 512; i++) {\n        s32 rx;\n        s32 ry;\n\n        angle = (i << 12) / 512;\n'),
         ('        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
          '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
          '        index = centerX + ((centerY + y) << 7) + x;',
          '        rx = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
          '        ry = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
          '        index = centerX + ((centerY + ry) << 7) + rx;')],
 'blkidx': [('    for (i = 0; i < 512; i++) {\n        angle = (i << 12) / 512;\n',
             '    for (i = 0; i < 512; i++) {\n        s32 index;\n\n        angle = (i << 12) / 512;\n'),
            ('    s32 index;\n', '')],
 'angleinl': [('        angle = (i << 12) / 512;\n'
               '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
               '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);',
               '        x = (s32)(WaveBGBrushHalfWidth * SinTable[((i << 12) / 512) & 0xFFF]);\n'
               '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(((i << 12) / 512) + 0x400) & 0xFFF]);')],
 'heightfirst': [('        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];',
                  '        WaveBGRippleGrid[index].height = SinTable[WaveBGBrushRingPhase & 0xFFF] * 2048.0f;')],
 'angle_plus': [('        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                 '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n',
                 '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                 '        angle += 0x400;\n'
                 '        y = (s32)(WaveBGBrushHalfHeight * SinTable[angle & 0xFFF]);\n')],
 'x_in_place': [('        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n',
                 '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n        x += centerX;\n'),
                ('index = centerX + ((centerY + y) << 7) + x;', 'index = ((centerY + y) << 7) + x;')],
 'index_x_last': [('index = centerX + ((centerY + y) << 7) + x;',
                   'index = ((centerY + y) << 7) + x;\n        index += centerX;')],
 'row_then_cx_row_x': [('        index = centerX + ((centerY + y) << 7) + x;\n'
                        '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                        '        WaveBGRippleGrid[index].velocity = 0;\n',
                        '        index = (centerY + y) << 7;\n'
                        '        WaveBGRippleGrid[centerX + index + x].height = 2048.0f * '
                        'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                        '        WaveBGRippleGrid[centerX + index + x].velocity = 0;\n')],
 'row_then_row_x_cx': [('        index = centerX + ((centerY + y) << 7) + x;\n'
                        '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                        '        WaveBGRippleGrid[index].velocity = 0;\n',
                        '        index = (centerY + y) << 7;\n'
                        '        WaveBGRippleGrid[index + x + centerX].height = 2048.0f * '
                        'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                        '        WaveBGRippleGrid[index + x + centerX].velocity = 0;\n')],
 'row_then_cx_rowx': [('        index = centerX + ((centerY + y) << 7) + x;\n'
                       '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                       '        WaveBGRippleGrid[index].velocity = 0;\n',
                       '        index = (centerY + y) << 7;\n'
                       '        WaveBGRippleGrid[centerX + (index + x)].height = 2048.0f * '
                       'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                       '        WaveBGRippleGrid[centerX + (index + x)].velocity = 0;\n')],
 'cxrow_then_x': [('        index = centerX + ((centerY + y) << 7) + x;\n'
                   '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                   '        WaveBGRippleGrid[index].velocity = 0;\n',
                   '        index = centerX + ((centerY + y) << 7);\n'
                   '        WaveBGRippleGrid[index + x].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                   '        WaveBGRippleGrid[index + x].velocity = 0;\n')],
 'full_expr': [('        index = centerX + ((centerY + y) << 7) + x;\n'
                '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                '        WaveBGRippleGrid[index].velocity = 0;\n',
                '        WaveBGRippleGrid[centerX + ((centerY + y) << 7) + x].height = 2048.0f * '
                'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                '        WaveBGRippleGrid[centerX + ((centerY + y) << 7) + x].velocity = 0;\n')],
 'full_expr2': [('        index = centerX + ((centerY + y) << 7) + x;\n'
                 '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                 '        WaveBGRippleGrid[index].velocity = 0;\n',
                 '        WaveBGRippleGrid[((centerY + y) << 7) + x + centerX].height = 2048.0f * '
                 'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                 '        WaveBGRippleGrid[((centerY + y) << 7) + x + centerX].velocity = 0;\n')],
 'height_first': [('        angle = (i << 12) / 512;\n'
                   '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                   '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
                   '        index = centerX + ((centerY + y) << 7) + x;\n'
                   '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                   '        WaveBGRippleGrid[index].velocity = 0;\n',
                   '        angle = (i << 12) / 512;\n'
                   '        height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                   '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                   '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
                   '        index = centerX + ((centerY + y) << 7) + x;\n'
                   '        WaveBGRippleGrid[index].height = height;\n'
                   '        WaveBGRippleGrid[index].velocity = 0;\n')],
 'height_after_index': [('        angle = (i << 12) / 512;\n'
                         '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                         '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
                         '        index = centerX + ((centerY + y) << 7) + x;\n'
                         '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                         '        WaveBGRippleGrid[index].velocity = 0;\n',
                         '        angle = (i << 12) / 512;\n'
                         '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                         '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
                         '        index = centerX + ((centerY + y) << 7) + x;\n'
                         '        height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                         '        WaveBGRippleGrid[index].height = height;\n'
                         '        WaveBGRippleGrid[index].velocity = 0;\n')],
 'x_y_index_x2': [('        angle = (i << 12) / 512;\n'
                   '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                   '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
                   '        index = centerX + ((centerY + y) << 7) + x;\n'
                   '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                   '        WaveBGRippleGrid[index].velocity = 0;\n',
                   '        angle = (i << 12) / 512;\n'
                   '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                   '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
                   '        index = ((centerY + y) << 7) + x;\n'
                   '        WaveBGRippleGrid[centerX + index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & '
                   '0xFFF];\n'
                   '        WaveBGRippleGrid[centerX + index].velocity = 0;\n')],
 'cell_ptr': [('        angle = (i << 12) / 512;\n'
               '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
               '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
               '        index = centerX + ((centerY + y) << 7) + x;\n'
               '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
               '        WaveBGRippleGrid[index].velocity = 0;\n',
               '        angle = (i << 12) / 512;\n'
               '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
               '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
               '        cell = &WaveBGRippleGrid[centerX + ((centerY + y) << 7) + x];\n'
               '        cell->height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
               '        cell->velocity = 0;\n')],
 'x_int': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (int)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n')],
 'x_nocast': [('        angle = (i << 12) / 512;\n'
               '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
               '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
               '        index = centerX + ((centerY + y) << 7) + x;\n'
               '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
               '        WaveBGRippleGrid[index].velocity = 0;\n',
               '        angle = (i << 12) / 512;\n'
               '        x = (WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
               '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
               '        index = centerX + ((centerY + y) << 7) + x;\n'
               '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
               '        WaveBGRippleGrid[index].velocity = 0;\n')],
 'vel_first': [('        angle = (i << 12) / 512;\n'
                '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
                '        index = centerX + ((centerY + y) << 7) + x;\n'
                '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                '        WaveBGRippleGrid[index].velocity = 0;\n',
                '        angle = (i << 12) / 512;\n'
                '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
                '        index = centerX + ((centerY + y) << 7) + x;\n'
                '        WaveBGRippleGrid[index].velocity = 0;\n'
                '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n')],
 'height_mid': [('        angle = (i << 12) / 512;\n'
                 '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                 '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
                 '        index = centerX + ((centerY + y) << 7) + x;\n'
                 '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                 '        WaveBGRippleGrid[index].velocity = 0;\n',
                 '        angle = (i << 12) / 512;\n'
                 '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                 '        height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                 '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
                 '        index = centerX + ((centerY + y) << 7) + x;\n'
                 '        WaveBGRippleGrid[index].height = height;\n'
                 '        WaveBGRippleGrid[index].velocity = 0;\n')],
 'x_s16': [('    s32 x;\n', '    s16 x;\n')],
 'x_int (2)': [('    s32 x;\n', '    int x;\n')],
 'cell_idx': [('        angle = (i << 12) / 512;\n'
               '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
               '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
               '        index = centerX + ((centerY + y) << 7) + x;\n'
               '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
               '        WaveBGRippleGrid[index].velocity = 0;\n',
               '        angle = (i << 12) / 512;\n'
               '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
               '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
               '        index = centerX + ((centerY + y) << 7) + x;\n'
               '        cell = &WaveBGRippleGrid[index];\n'
               '        cell->height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
               '        cell->velocity = 0;\n')],
 'cell_plus': [('        angle = (i << 12) / 512;\n'
                '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
                '        index = centerX + ((centerY + y) << 7) + x;\n'
                '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                '        WaveBGRippleGrid[index].velocity = 0;\n',
                '        angle = (i << 12) / 512;\n'
                '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
                '        index = centerX + ((centerY + y) << 7) + x;\n'
                '        cell = WaveBGRippleGrid + index;\n'
                '        cell->height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                '        cell->velocity = 0;\n')],
 'x_y_first_angle2': [('        angle = (i << 12) / 512;\n'
                       '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                       '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
                       '        index = centerX + ((centerY + y) << 7) + x;\n'
                       '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                       '        WaveBGRippleGrid[index].velocity = 0;\n',
                       '        x = (s32)(WaveBGBrushHalfWidth * SinTable[((i << 12) / 512) & 0xFFF]);\n'
                       '        angle = (i << 12) / 512 + 0x400;\n'
                       '        y = (s32)(WaveBGBrushHalfHeight * SinTable[angle & 0xFFF]);\n'
                       '        index = centerX + ((centerY + y) << 7) + x;\n'
                       '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                       '        WaveBGRippleGrid[index].velocity = 0;\n')],
 'probe_vel_diff': [('        angle = (i << 12) / 512;\n'
                     '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                     '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
                     '        index = centerX + ((centerY + y) << 7) + x;\n'
                     '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                     '        WaveBGRippleGrid[index].velocity = 0;\n',
                     '        angle = (i << 12) / 512;\n'
                     '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                     '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
                     '        WaveBGRippleGrid[centerX + ((centerY + y) << 7) + x].height = 2048.0f * '
                     'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                     '        WaveBGRippleGrid[(centerX + x) + ((centerY + y) << 7)].velocity = 0;\n')],
 'probe_idx_x_x': [('        angle = (i << 12) / 512;\n'
                    '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                    '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
                    '        index = centerX + ((centerY + y) << 7) + x;\n'
                    '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                    '        WaveBGRippleGrid[index].velocity = 0;\n',
                    '        angle = (i << 12) / 512;\n'
                    '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                    '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
                    '        index = centerX + ((centerY + y) << 7) + x + x - x;\n'
                    '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                    '        WaveBGRippleGrid[index].velocity = 0;\n')],
 'probe_two_idx': [('        angle = (i << 12) / 512;\n'
                    '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                    '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
                    '        index = centerX + ((centerY + y) << 7) + x;\n'
                    '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                    '        WaveBGRippleGrid[index].velocity = 0;\n',
                    '        angle = (i << 12) / 512;\n'
                    '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                    '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
                    '        index = centerX + ((centerY + y) << 7) + x;\n'
                    '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                    '        index = centerX + ((centerY + y) << 7) + x;\n'
                    '        WaveBGRippleGrid[index].velocity = 0;\n')],
 'both_cxx_row': [('        angle = (i << 12) / 512;\n'
                   '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                   '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
                   '        index = centerX + ((centerY + y) << 7) + x;\n'
                   '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                   '        WaveBGRippleGrid[index].velocity = 0;\n',
                   '        angle = (i << 12) / 512;\n'
                   '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                   '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
                   '        WaveBGRippleGrid[(centerX + x) + ((centerY + y) << 7)].height = 2048.0f * '
                   'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                   '        WaveBGRippleGrid[(centerX + x) + ((centerY + y) << 7)].velocity = 0;\n')],
 'both_cx_x_row': [('        angle = (i << 12) / 512;\n'
                    '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                    '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
                    '        index = centerX + ((centerY + y) << 7) + x;\n'
                    '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                    '        WaveBGRippleGrid[index].velocity = 0;\n',
                    '        angle = (i << 12) / 512;\n'
                    '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                    '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
                    '        WaveBGRippleGrid[centerX + x + ((centerY + y) << 7)].height = 2048.0f * '
                    'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                    '        WaveBGRippleGrid[centerX + x + ((centerY + y) << 7)].velocity = 0;\n')],
 'both_row_cxx': [('        angle = (i << 12) / 512;\n'
                   '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                   '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
                   '        index = centerX + ((centerY + y) << 7) + x;\n'
                   '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                   '        WaveBGRippleGrid[index].velocity = 0;\n',
                   '        angle = (i << 12) / 512;\n'
                   '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                   '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
                   '        WaveBGRippleGrid[((centerY + y) << 7) + centerX + x].height = 2048.0f * '
                   'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                   '        WaveBGRippleGrid[((centerY + y) << 7) + centerX + x].velocity = 0;\n')],
 'both_row_pcxx': [('        angle = (i << 12) / 512;\n'
                    '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                    '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
                    '        index = centerX + ((centerY + y) << 7) + x;\n'
                    '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                    '        WaveBGRippleGrid[index].velocity = 0;\n',
                    '        angle = (i << 12) / 512;\n'
                    '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                    '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
                    '        WaveBGRippleGrid[((centerY + y) << 7) + (centerX + x)].height = 2048.0f * '
                    'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                    '        WaveBGRippleGrid[((centerY + y) << 7) + (centerX + x)].velocity = 0;\n')],
 'both_x_cx_row': [('        angle = (i << 12) / 512;\n'
                    '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                    '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
                    '        index = centerX + ((centerY + y) << 7) + x;\n'
                    '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                    '        WaveBGRippleGrid[index].velocity = 0;\n',
                    '        angle = (i << 12) / 512;\n'
                    '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                    '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
                    '        WaveBGRippleGrid[x + centerX + ((centerY + y) << 7)].height = 2048.0f * '
                    'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                    '        WaveBGRippleGrid[x + centerX + ((centerY + y) << 7)].velocity = 0;\n')],
 'idx_cx_x_row': [('        angle = (i << 12) / 512;\n'
                   '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                   '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
                   '        index = centerX + ((centerY + y) << 7) + x;\n'
                   '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                   '        WaveBGRippleGrid[index].velocity = 0;\n',
                   '        angle = (i << 12) / 512;\n'
                   '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                   '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
                   '        index = centerX + x + ((centerY + y) << 7);\n'
                   '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                   '        WaveBGRippleGrid[index].velocity = 0;\n')],
 'idx_row_cx_x': [('        angle = (i << 12) / 512;\n'
                   '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                   '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
                   '        index = centerX + ((centerY + y) << 7) + x;\n'
                   '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                   '        WaveBGRippleGrid[index].velocity = 0;\n',
                   '        angle = (i << 12) / 512;\n'
                   '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                   '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
                   '        index = ((centerY + y) << 7) + centerX + x;\n'
                   '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                   '        WaveBGRippleGrid[index].velocity = 0;\n')],
 'idx_row_pcxx': [('        angle = (i << 12) / 512;\n'
                   '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                   '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
                   '        index = centerX + ((centerY + y) << 7) + x;\n'
                   '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                   '        WaveBGRippleGrid[index].velocity = 0;\n',
                   '        angle = (i << 12) / 512;\n'
                   '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                   '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
                   '        index = ((centerY + y) << 7) + (centerX + x);\n'
                   '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                   '        WaveBGRippleGrid[index].velocity = 0;\n')],
 'idx_x_cx_row': [('        angle = (i << 12) / 512;\n'
                   '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                   '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
                   '        index = centerX + ((centerY + y) << 7) + x;\n'
                   '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                   '        WaveBGRippleGrid[index].velocity = 0;\n',
                   '        angle = (i << 12) / 512;\n'
                   '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                   '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
                   '        index = x + centerX + ((centerY + y) << 7);\n'
                   '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                   '        WaveBGRippleGrid[index].velocity = 0;\n')],
 'idx_row_mul_cxx': [('        angle = (i << 12) / 512;\n'
                      '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                      '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
                      '        index = centerX + ((centerY + y) << 7) + x;\n'
                      '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                      '        WaveBGRippleGrid[index].velocity = 0;\n',
                      '        angle = (i << 12) / 512;\n'
                      '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                      '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
                      '        index = (centerY + y) * RIPPLE_GRID_W + centerX + x;\n'
                      '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
                      '        WaveBGRippleGrid[index].velocity = 0;\n')],
 'f1_f2': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[centerX + ((centerY + y) << 7) + x].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[centerX + x + ((centerY + y) << 7)].velocity = 0;\n')],
 'f1_f3': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[centerX + ((centerY + y) << 7) + x].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[((centerY + y) << 7) + centerX + x].velocity = 0;\n')],
 'f1_f4': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[centerX + ((centerY + y) << 7) + x].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[((centerY + y) << 7) + (centerX + x)].velocity = 0;\n')],
 'f1_f6': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[centerX + ((centerY + y) << 7) + x].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[x + centerX + ((centerY + y) << 7)].velocity = 0;\n')],
 'f1_f7': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[centerX + ((centerY + y) << 7) + x].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[centerX + (((centerY + y) << 7) + x)].velocity = 0;\n')],
 'f1_f8': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[centerX + ((centerY + y) << 7) + x].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[((centerY + y) << 7) + x + centerX].velocity = 0;\n')],
 'f2_f1': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[centerX + x + ((centerY + y) << 7)].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[centerX + ((centerY + y) << 7) + x].velocity = 0;\n')],
 'f2_f3': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[centerX + x + ((centerY + y) << 7)].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[((centerY + y) << 7) + centerX + x].velocity = 0;\n')],
 'f2_f4': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[centerX + x + ((centerY + y) << 7)].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[((centerY + y) << 7) + (centerX + x)].velocity = 0;\n')],
 'f2_f5': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[centerX + x + ((centerY + y) << 7)].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[(centerX + x) + ((centerY + y) << 7)].velocity = 0;\n')],
 'f2_f6': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[centerX + x + ((centerY + y) << 7)].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[x + centerX + ((centerY + y) << 7)].velocity = 0;\n')],
 'f2_f7': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[centerX + x + ((centerY + y) << 7)].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[centerX + (((centerY + y) << 7) + x)].velocity = 0;\n')],
 'f2_f8': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[centerX + x + ((centerY + y) << 7)].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[((centerY + y) << 7) + x + centerX].velocity = 0;\n')],
 'f3_f1': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[((centerY + y) << 7) + centerX + x].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[centerX + ((centerY + y) << 7) + x].velocity = 0;\n')],
 'f3_f2': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[((centerY + y) << 7) + centerX + x].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[centerX + x + ((centerY + y) << 7)].velocity = 0;\n')],
 'f3_f4': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[((centerY + y) << 7) + centerX + x].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[((centerY + y) << 7) + (centerX + x)].velocity = 0;\n')],
 'f3_f5': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[((centerY + y) << 7) + centerX + x].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[(centerX + x) + ((centerY + y) << 7)].velocity = 0;\n')],
 'f3_f6': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[((centerY + y) << 7) + centerX + x].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[x + centerX + ((centerY + y) << 7)].velocity = 0;\n')],
 'f3_f7': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[((centerY + y) << 7) + centerX + x].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[centerX + (((centerY + y) << 7) + x)].velocity = 0;\n')],
 'f3_f8': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[((centerY + y) << 7) + centerX + x].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[((centerY + y) << 7) + x + centerX].velocity = 0;\n')],
 'f4_f1': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[((centerY + y) << 7) + (centerX + x)].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[centerX + ((centerY + y) << 7) + x].velocity = 0;\n')],
 'f4_f2': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[((centerY + y) << 7) + (centerX + x)].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[centerX + x + ((centerY + y) << 7)].velocity = 0;\n')],
 'f4_f3': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[((centerY + y) << 7) + (centerX + x)].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[((centerY + y) << 7) + centerX + x].velocity = 0;\n')],
 'f4_f5': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[((centerY + y) << 7) + (centerX + x)].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[(centerX + x) + ((centerY + y) << 7)].velocity = 0;\n')],
 'f4_f6': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[((centerY + y) << 7) + (centerX + x)].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[x + centerX + ((centerY + y) << 7)].velocity = 0;\n')],
 'f4_f7': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[((centerY + y) << 7) + (centerX + x)].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[centerX + (((centerY + y) << 7) + x)].velocity = 0;\n')],
 'f4_f8': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[((centerY + y) << 7) + (centerX + x)].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[((centerY + y) << 7) + x + centerX].velocity = 0;\n')],
 'f5_f1': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[(centerX + x) + ((centerY + y) << 7)].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[centerX + ((centerY + y) << 7) + x].velocity = 0;\n')],
 'f5_f2': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[(centerX + x) + ((centerY + y) << 7)].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[centerX + x + ((centerY + y) << 7)].velocity = 0;\n')],
 'f5_f3': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[(centerX + x) + ((centerY + y) << 7)].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[((centerY + y) << 7) + centerX + x].velocity = 0;\n')],
 'f5_f4': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[(centerX + x) + ((centerY + y) << 7)].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[((centerY + y) << 7) + (centerX + x)].velocity = 0;\n')],
 'f5_f6': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[(centerX + x) + ((centerY + y) << 7)].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[x + centerX + ((centerY + y) << 7)].velocity = 0;\n')],
 'f5_f7': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[(centerX + x) + ((centerY + y) << 7)].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[centerX + (((centerY + y) << 7) + x)].velocity = 0;\n')],
 'f5_f8': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[(centerX + x) + ((centerY + y) << 7)].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[((centerY + y) << 7) + x + centerX].velocity = 0;\n')],
 'f6_f1': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[x + centerX + ((centerY + y) << 7)].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[centerX + ((centerY + y) << 7) + x].velocity = 0;\n')],
 'f6_f2': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[x + centerX + ((centerY + y) << 7)].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[centerX + x + ((centerY + y) << 7)].velocity = 0;\n')],
 'f6_f3': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[x + centerX + ((centerY + y) << 7)].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[((centerY + y) << 7) + centerX + x].velocity = 0;\n')],
 'f6_f4': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[x + centerX + ((centerY + y) << 7)].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[((centerY + y) << 7) + (centerX + x)].velocity = 0;\n')],
 'f6_f5': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[x + centerX + ((centerY + y) << 7)].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[(centerX + x) + ((centerY + y) << 7)].velocity = 0;\n')],
 'f6_f7': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[x + centerX + ((centerY + y) << 7)].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[centerX + (((centerY + y) << 7) + x)].velocity = 0;\n')],
 'f6_f8': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[x + centerX + ((centerY + y) << 7)].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[((centerY + y) << 7) + x + centerX].velocity = 0;\n')],
 'f7_f1': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[centerX + (((centerY + y) << 7) + x)].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[centerX + ((centerY + y) << 7) + x].velocity = 0;\n')],
 'f7_f2': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[centerX + (((centerY + y) << 7) + x)].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[centerX + x + ((centerY + y) << 7)].velocity = 0;\n')],
 'f7_f3': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[centerX + (((centerY + y) << 7) + x)].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[((centerY + y) << 7) + centerX + x].velocity = 0;\n')],
 'f7_f4': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[centerX + (((centerY + y) << 7) + x)].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[((centerY + y) << 7) + (centerX + x)].velocity = 0;\n')],
 'f7_f5': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[centerX + (((centerY + y) << 7) + x)].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[(centerX + x) + ((centerY + y) << 7)].velocity = 0;\n')],
 'f7_f6': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[centerX + (((centerY + y) << 7) + x)].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[x + centerX + ((centerY + y) << 7)].velocity = 0;\n')],
 'f7_f7': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[centerX + (((centerY + y) << 7) + x)].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[centerX + (((centerY + y) << 7) + x)].velocity = 0;\n')],
 'f7_f8': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[centerX + (((centerY + y) << 7) + x)].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[((centerY + y) << 7) + x + centerX].velocity = 0;\n')],
 'f8_f1': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[((centerY + y) << 7) + x + centerX].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[centerX + ((centerY + y) << 7) + x].velocity = 0;\n')],
 'f8_f2': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[((centerY + y) << 7) + x + centerX].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[centerX + x + ((centerY + y) << 7)].velocity = 0;\n')],
 'f8_f3': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[((centerY + y) << 7) + x + centerX].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[((centerY + y) << 7) + centerX + x].velocity = 0;\n')],
 'f8_f4': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[((centerY + y) << 7) + x + centerX].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[((centerY + y) << 7) + (centerX + x)].velocity = 0;\n')],
 'f8_f5': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[((centerY + y) << 7) + x + centerX].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[(centerX + x) + ((centerY + y) << 7)].velocity = 0;\n')],
 'f8_f6': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[((centerY + y) << 7) + x + centerX].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[x + centerX + ((centerY + y) << 7)].velocity = 0;\n')],
 'f8_f7': [('        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        index = centerX + ((centerY + y) << 7) + x;\n'
            '        WaveBGRippleGrid[index].height = 2048.0f * SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[index].velocity = 0;\n',
            '        angle = (i << 12) / 512;\n'
            '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
            '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'
            '        WaveBGRippleGrid[((centerY + y) << 7) + x + centerX].height = 2048.0f * '
            'SinTable[WaveBGBrushRingPhase & 0xFFF];\n'
            '        WaveBGRippleGrid[centerX + (((centerY + y) << 7) + x)].velocity = 0;\n')],
 'no_index_decl': [('    s32 index;\n', '')],
 'dy_tern': [('    if (PadStatus[0].stickY < 0) {\n'
              '        dy = -1;\n'
              '    } else if (PadStatus[0].stickY > 0) {\n'
              '        dy = 1;\n'
              '    } else {\n'
              '        dy = 0;\n'
              '    }\n',
              '    dy = PadStatus[0].stickY < 0 ? -1 : PadStatus[0].stickY > 0 ? 1 : 0;\n')],
 'dx_tern': [('    if (PadStatus[0].stickX < 0) {\n'
              '        dx = -1;\n'
              '    } else if (PadStatus[0].stickX > 0) {\n'
              '        dx = 1;\n'
              '    } else {\n'
              '        dx = 0;\n'
              '    }\n',
              '    dx = PadStatus[0].stickX < 0 ? -1 : PadStatus[0].stickX > 0 ? 1 : 0;\n')],
 'dxdy_tern': [('    if (PadStatus[0].stickX < 0) {\n'
                '        dx = -1;\n'
                '    } else if (PadStatus[0].stickX > 0) {\n'
                '        dx = 1;\n'
                '    } else {\n'
                '        dx = 0;\n'
                '    }\n',
                '    dx = PadStatus[0].stickX < 0 ? -1 : PadStatus[0].stickX > 0 ? 1 : 0;\n'),
               ('    if (PadStatus[0].stickY < 0) {\n'
                '        dy = -1;\n'
                '    } else if (PadStatus[0].stickY > 0) {\n'
                '        dy = 1;\n'
                '    } else {\n'
                '        dy = 0;\n'
                '    }\n',
                '    dy = PadStatus[0].stickY < 0 ? -1 : PadStatus[0].stickY > 0 ? 1 : 0;\n')],
 'ring_split': [('    WaveBGBrushRingPhase = (WaveBGBrushRingPhase + 0x80) & 0xFFF;\n',
                 '    WaveBGBrushRingPhase += 0x80;\n    WaveBGBrushRingPhase &= 0xFFF;\n')],
 'xmin_swap': [('(WaveBGBrushHalfWidth + 1) + MAX_ZERO(WaveBGBrushXOrProgScanChoice - (WaveBGBrushHalfWidth + 1))',
                'MAX_ZERO(WaveBGBrushXOrProgScanChoice - (WaveBGBrushHalfWidth + 1)) + (WaveBGBrushHalfWidth + 1)')],
 'ymin_swap': [('(WaveBGBrushHalfHeight + 1) + MAX_ZERO(WaveBGBrushY - (WaveBGBrushHalfHeight + 1))',
                'MAX_ZERO(WaveBGBrushY - (WaveBGBrushHalfHeight + 1)) + (WaveBGBrushHalfHeight + 1)')],
 'x center': [('        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n',
               '        x = centerX + (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'),
              ('        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n',
               '        y = centerY + (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n'),
              ('        index = centerX + ((centerY + y) << 7) + x;\n', '        index = (y << 7) + x;\n')],
 'f (2)': [('        index = centerX + ((centerY + y) << 7) + x;\n',
            '        index = (centerY + y << 7) + (centerX + x);\n')],
 'g (2)': [('        index = centerX + ((centerY + y) << 7) + x;\n',
            '        index = centerX + ((y + centerY) << 7) + x;\n')],
 'x+=,y+=': [('        index = centerX + ((centerY + y) << 7) + x;\n',
              '        x += centerX;\n        y += centerY;\n        index = (y << 7) + x;\n')],
 'y+=': [('        index = centerX + ((centerY + y) << 7) + x;\n',
          '        y += centerY;\n        index = centerX + (y << 7) + x;\n')],
 'x+=': [('        index = centerX + ((centerY + y) << 7) + x;\n',
          '        x += centerX;\n        index = ((centerY + y) << 7) + x;\n')],
 'x+= late': [('        index = centerX + ((centerY + y) << 7) + x;\n',
               '        x += centerX + ((centerY + y) << 7);\n'),
              ('WaveBGRippleGrid[index].height', 'WaveBGRippleGrid[x].height'),
              ('WaveBGRippleGrid[index].velocity', 'WaveBGRippleGrid[x].velocity')],
 'ni5': [('        index = centerX + ((centerY + y) << 7) + x;\n', ''),
         ('WaveBGRippleGrid[index].height', 'WaveBGRippleGrid[x + ((centerY + y) << 7) + centerX].height'),
         ('WaveBGRippleGrid[index].velocity', 'WaveBGRippleGrid[x + ((centerY + y) << 7) + centerX].velocity')],
 'i3': [('        index = centerX + ((centerY + y) << 7) + x;\n',
         '        index = x + ((centerY + y) << 7) + centerX;\n')],
 'i5': [('        index = centerX + ((centerY + y) << 7) + x;\n',
         '        index = (x + ((centerY + y) << 7)) + centerX;\n')],
 'init direct': [('                height = 512.0f * (amp * SinTable[angle & 0xFFF]);\n'
                  '                cell->height = height;\n',
                  '                cell->height = 512.0f * (amp * SinTable[angle & 0xFFF]);\n')],
 'init direct + dip block': [('                height = 512.0f * (amp * SinTable[angle & 0xFFF]);\n'
                              '                cell->height = height;\n',
                              '                cell->height = 512.0f * (amp * SinTable[angle & 0xFFF]);\n'),
                             ('    s16 height;\n    WaveCell* cell;\n', '    WaveCell* cell;\n'),
                             ('            if (fx + fy > 1.0f) {\n'
                              '                continue;\n'
                              '            }\n'
                              '            dome',
                              '            if (fx + fy > 1.0f) {\n'
                              '                continue;\n'
                              '            }\n'
                              '            dome')],
 'height first': [('    s16 height;\n    WaveCell* cell;\n', '    WaveCell* cell;\n'),
                  ('void WaveBGUpdateLoadingScreen(void) {\n',
                   'void WaveBGUpdateLoadingScreen(void) {\n    s16 height;\n')],
 'init direct, height first': [('                height = 512.0f * (amp * SinTable[angle & 0xFFF]);\n'
                                '                cell->height = height;\n',
                                '                cell->height = 512.0f * (amp * SinTable[angle & 0xFFF]);\n'),
                               ('    s16 height;\n    WaveCell* cell;\n', '    WaveCell* cell;\n'),
                               ('void WaveBGUpdateLoadingScreen(void) {\n',
                                'void WaveBGUpdateLoadingScreen(void) {\n    s16 height;\n')],
 'idx+cx': [('        index = centerX + ((centerY + y) << 7) + x;\n', '        index = ((centerY + y) << 7) + x;\n'),
            ('WaveBGRippleGrid[index].height', 'WaveBGRippleGrid[index + centerX].height'),
            ('WaveBGRippleGrid[index].velocity', 'WaveBGRippleGrid[index + centerX].velocity')],
 'x+=, cx last': [('        index = centerX + ((centerY + y) << 7) + x;\n',
                   '        x += (centerY + y) << 7;\n        index = centerX + x;\n')],
 'swap': [('    WaveBGBrushXOrProgScanChoice =\n'
           '        (WaveBGBrushHalfWidth + 1) + MAX_ZERO(WaveBGBrushXOrProgScanChoice - (WaveBGBrushHalfWidth + '
           '1));\n',
           '    WaveBGBrushXOrProgScanChoice = MAX_ZERO(WaveBGBrushXOrProgScanChoice - (WaveBGBrushHalfWidth + 1)) + '
           '(WaveBGBrushHalfWidth + 1);\n'),
          ('    WaveBGBrushY = (WaveBGBrushHalfHeight + 1) + MAX_ZERO(WaveBGBrushY - (WaveBGBrushHalfHeight + 1));\n',
           '    WaveBGBrushY = MAX_ZERO(WaveBGBrushY - (WaveBGBrushHalfHeight + 1)) + (WaveBGBrushHalfHeight + 1);\n')],
 'noparen': [('    WaveBGBrushXOrProgScanChoice =\n'
              '        (WaveBGBrushHalfWidth + 1) + MAX_ZERO(WaveBGBrushXOrProgScanChoice - (WaveBGBrushHalfWidth + '
              '1));\n',
              '    WaveBGBrushXOrProgScanChoice = WaveBGBrushHalfWidth + 1 + MAX_ZERO(WaveBGBrushXOrProgScanChoice - '
              '(WaveBGBrushHalfWidth + 1));\n'),
             ('    WaveBGBrushY = (WaveBGBrushHalfHeight + 1) + MAX_ZERO(WaveBGBrushY - (WaveBGBrushHalfHeight + '
              '1));\n',
              '    WaveBGBrushY = WaveBGBrushHalfHeight + 1 + MAX_ZERO(WaveBGBrushY - (WaveBGBrushHalfHeight + '
              '1));\n')],
 'split1': [('    WaveBGBrushXOrProgScanChoice =\n'
             '        (WaveBGBrushHalfWidth + 1) + MAX_ZERO(WaveBGBrushXOrProgScanChoice - (WaveBGBrushHalfWidth + '
             '1));\n',
             '    WaveBGBrushXOrProgScanChoice = WaveBGBrushHalfWidth + MAX_ZERO(WaveBGBrushXOrProgScanChoice - '
             'WaveBGBrushHalfWidth - 1) + 1;\n'),
            ('    WaveBGBrushY = (WaveBGBrushHalfHeight + 1) + MAX_ZERO(WaveBGBrushY - (WaveBGBrushHalfHeight + 1));\n',
             '    WaveBGBrushY = WaveBGBrushHalfHeight + MAX_ZERO(WaveBGBrushY - WaveBGBrushHalfHeight - 1) + 1;\n')],
 'minus1': [('    WaveBGBrushXOrProgScanChoice =\n'
             '        (WaveBGBrushHalfWidth + 1) + MAX_ZERO(WaveBGBrushXOrProgScanChoice - (WaveBGBrushHalfWidth + '
             '1));\n',
             '    WaveBGBrushXOrProgScanChoice = (WaveBGBrushHalfWidth + 1) + MAX_ZERO(WaveBGBrushXOrProgScanChoice - '
             'WaveBGBrushHalfWidth - 1);\n'),
            ('    WaveBGBrushY = (WaveBGBrushHalfHeight + 1) + MAX_ZERO(WaveBGBrushY - (WaveBGBrushHalfHeight + 1));\n',
             '    WaveBGBrushY = (WaveBGBrushHalfHeight + 1) + MAX_ZERO(WaveBGBrushY - WaveBGBrushHalfHeight - 1);\n')],
 'minus1 x': [('    WaveBGBrushXOrProgScanChoice =\n'
               '        (WaveBGBrushHalfWidth + 1) + MAX_ZERO(WaveBGBrushXOrProgScanChoice - (WaveBGBrushHalfWidth + '
               '1));\n',
               '    WaveBGBrushXOrProgScanChoice = (WaveBGBrushHalfWidth + 1) + MAX_ZERO(WaveBGBrushXOrProgScanChoice '
               '- WaveBGBrushHalfWidth - 1);\n')],
 'ang_div_i8': [('        angle = (i << 12) / 512;\n'
                 '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                 '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n',
                 '        angle = i * 8;\n'
                 '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                 '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n')],
 'ang_mul': [('        angle = (i << 12) / 512;\n'
              '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
              '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n',
              '        angle = (i * 4096) / 512;\n'
              '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
              '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n')],
 'dy_neg': [('    if (PadStatus[0].stickY < 0) {\n'
             '        dy = -1;\n'
             '    } else if (PadStatus[0].stickY > 0) {\n'
             '        dy = 1;\n'
             '    } else {\n'
             '        dy = 0;\n'
             '    }\n'
             '    WaveBGBrushY -= dy;\n',
             '    if (PadStatus[0].stickY < 0) {\n'
             '        dy = 1;\n'
             '    } else if (PadStatus[0].stickY > 0) {\n'
             '        dy = -1;\n'
             '    } else {\n'
             '        dy = 0;\n'
             '    }\n'
             '    WaveBGBrushY += dy;\n')],
 'dy_late': [('    if (PadStatus[0].stickY < 0) {\n'
              '        dy = -1;\n'
              '    } else if (PadStatus[0].stickY > 0) {\n'
              '        dy = 1;\n'
              '    } else {\n'
              '        dy = 0;\n'
              '    }\n'
              '    WaveBGBrushY -= dy;\n',
              '    if (PadStatus[0].stickY < 0) {\n'
              '        dy = -1;\n'
              '    } else if (PadStatus[0].stickY > 0) {\n'
              '        dy = 1;\n'
              '    } else {\n'
              '        dy = 0;\n'
              '    }\n'),
             ('    WaveBGBrushRingPhase = (WaveBGBrushRingPhase + 0x80) & 0xFFF;\n',
              '    WaveBGBrushRingPhase = (WaveBGBrushRingPhase + 0x80) & 0xFFF;\n    WaveBGBrushY -= dy;\n')],
 'phase_after_clamp': [('    WaveBGBrushRingPhase = (WaveBGBrushRingPhase + 0x80) & 0xFFF;\n', ''),
                       ('    WaveBGBrushY = (WaveBGBrushHalfHeight + 1) + MAX_ZERO(WaveBGBrushY - '
                        '(WaveBGBrushHalfHeight + 1));\n'
                        '    WaveBGBrushY = (RIPPLE_GRID_H - 2 - WaveBGBrushHalfHeight) -\n'
                        '                   MAX_ZERO((RIPPLE_GRID_H - 2 - WaveBGBrushHalfHeight) - WaveBGBrushY);\n',
                        '    WaveBGBrushY = (WaveBGBrushHalfHeight + 1) + MAX_ZERO(WaveBGBrushY - '
                        '(WaveBGBrushHalfHeight + 1));\n'
                        '    WaveBGBrushY = (RIPPLE_GRID_H - 2 - WaveBGBrushHalfHeight) -\n'
                        '                   MAX_ZERO((RIPPLE_GRID_H - 2 - WaveBGBrushHalfHeight) - WaveBGBrushY);\n'
                        '    WaveBGBrushRingPhase = (WaveBGBrushRingPhase + 0x80) & 0xFFF;\n')],
 'phase_first': [('    WaveBGBrushRingPhase = (WaveBGBrushRingPhase + 0x80) & 0xFFF;\n', ''),
                 ('    if (PadStatus[0].stickX < 0) {\n',
                  '    WaveBGBrushRingPhase = (WaveBGBrushRingPhase + 0x80) & 0xFFF;\n'
                  '    if (PadStatus[0].stickX < 0) {\n')],
 'phase_after_ring_center': [('    WaveBGBrushRingPhase = (WaveBGBrushRingPhase + 0x80) & 0xFFF;\n', ''),
                             ('    centerY = WaveBGBrushY;\n',
                              '    centerY = WaveBGBrushY;\n'
                              '    WaveBGBrushRingPhase = (WaveBGBrushRingPhase + 0x80) & 0xFFF;\n')],
 'phase_local': [('    WaveBGBrushRingPhase = (WaveBGBrushRingPhase + 0x80) & 0xFFF;\n',
                  '    angle = WaveBGBrushRingPhase + 0x80;\n    WaveBGBrushRingPhase = angle & 0xFFF;\n')],
 'phase_local_early': [('    WaveBGBrushRingPhase = (WaveBGBrushRingPhase + 0x80) & 0xFFF;\n',
                        '    WaveBGBrushRingPhase = angle & 0xFFF;\n'),
                       ('    WaveBGBrushY -= dy;\n',
                        '    WaveBGBrushY -= dy;\n    angle = WaveBGBrushRingPhase + 0x80;\n')],
 'phase_mod': [('    WaveBGBrushRingPhase = (WaveBGBrushRingPhase + 0x80) & 0xFFF;\n',
                '    WaveBGBrushRingPhase = (WaveBGBrushRingPhase + 0x80) % 0x1000;\n')],
 'phase_ring_and': [('    WaveBGBrushRingPhase = (WaveBGBrushRingPhase + 0x80) & 0xFFF;\n',
                     '    WaveBGBrushRingPhase += 0x80;\n'),
                    ('SinTable[WaveBGBrushRingPhase & 0xFFF]', 'SinTable[WaveBGBrushRingPhase & 0xFFF]')],
 'phase_nested': [('    WaveBGBrushRingPhase = (WaveBGBrushRingPhase + 0x80) & 0xFFF;\n',
                   '    WaveBGBrushRingPhase = (WaveBGBrushRingPhase += 0x80) & 0xFFF;\n')],
 'init0': [('    if (PadStatus[0].stickY < 0) {\n'
            '        dy = -1;\n'
            '    } else if (PadStatus[0].stickY > 0) {\n'
            '        dy = 1;\n'
            '    } else {\n'
            '        dy = 0;\n'
            '    }\n',
            '    dy = 0;\n'
            '    if (PadStatus[0].stickY < 0) {\n'
            '        dy = -1;\n'
            '    } else if (PadStatus[0].stickY > 0) {\n'
            '        dy = 1;\n'
            '    }\n')],
 'one_var': [('    if (PadStatus[0].stickY < 0) {\n'
              '        dy = -1;\n'
              '    } else if (PadStatus[0].stickY > 0) {\n'
              '        dy = 1;\n'
              '    } else {\n'
              '        dy = 0;\n'
              '    }\n',
              '    if (PadStatus[0].stickY < 0) {\n'
              '        dx = -1;\n'
              '    } else if (PadStatus[0].stickY > 0) {\n'
              '        dx = 1;\n'
              '    } else {\n'
              '        dx = 0;\n'
              '    }\n'),
             ('    WaveBGBrushY -= dy;\n', '    WaveBGBrushY -= dx;\n')],
 'init0_both': [('    if (PadStatus[0].stickX < 0) {\n'
                 '        dx = -1;\n'
                 '    } else if (PadStatus[0].stickX > 0) {\n'
                 '        dx = 1;\n'
                 '    } else {\n'
                 '        dx = 0;\n'
                 '    }\n',
                 '    dx = 0;\n'
                 '    if (PadStatus[0].stickX < 0) {\n'
                 '        dx = -1;\n'
                 '    } else if (PadStatus[0].stickX > 0) {\n'
                 '        dx = 1;\n'
                 '    }\n'),
                ('    if (PadStatus[0].stickY < 0) {\n'
                 '        dy = -1;\n'
                 '    } else if (PadStatus[0].stickY > 0) {\n'
                 '        dy = 1;\n'
                 '    } else {\n'
                 '        dy = 0;\n'
                 '    }\n',
                 '    dy = 0;\n'
                 '    if (PadStatus[0].stickY < 0) {\n'
                 '        dy = -1;\n'
                 '    } else if (PadStatus[0].stickY > 0) {\n'
                 '        dy = 1;\n'
                 '    }\n')],
 'y_update_in_branches': [('    if (PadStatus[0].stickY < 0) {\n'
                           '        dy = -1;\n'
                           '    } else if (PadStatus[0].stickY > 0) {\n'
                           '        dy = 1;\n'
                           '    } else {\n'
                           '        dy = 0;\n'
                           '    }\n',
                           '    if (PadStatus[0].stickY < 0) {\n'
                           '        dy = -1;\n'
                           '        WaveBGBrushY -= dy;\n'
                           '    } else if (PadStatus[0].stickY > 0) {\n'
                           '        dy = 1;\n'
                           '        WaveBGBrushY -= dy;\n'
                           '    } else {\n'
                           '        dy = 0;\n'
                           '        WaveBGBrushY -= dy;\n'
                           '    }\n')],
 'probe_before1': [('    if (PadStatus[0].stickY < 0) {\n'
                    '        dy = -1;\n'
                    '    } else if (PadStatus[0].stickY > 0) {\n'
                    '        dy = 1;\n'
                    '    } else {\n'
                    '        dy = 0;\n'
                    '    }\n',
                    '    if (PadStatus[0].stickY < 0) {\n'
                    '        dy = -1;\n'
                    '    } else if (PadStatus[0].stickY > 0) {\n'
                    '        DEBUG_PRINT("%d", dy / 2);\n'
                    '        dy = 1;\n'
                    '    } else {\n'
                    '        dy = 0;\n'
                    '    }\n')],
 'probe_before0': [('    if (PadStatus[0].stickY < 0) {\n'
                    '        dy = -1;\n'
                    '    } else if (PadStatus[0].stickY > 0) {\n'
                    '        dy = 1;\n'
                    '    } else {\n'
                    '        dy = 0;\n'
                    '    }\n',
                    '    if (PadStatus[0].stickY < 0) {\n'
                    '        dy = -1;\n'
                    '    } else if (PadStatus[0].stickY > 0) {\n'
                    '        dy = 1;\n'
                    '    } else {\n'
                    '        DEBUG_PRINT("%d", dy / 2);\n'
                    '        dy = 0;\n'
                    '    }\n')],
 'ternY_ternX_ringinl': [('    if (PadStatus[0].stickY < 0) {\n'
                          '        dy = -1;\n'
                          '    } else if (PadStatus[0].stickY > 0) {\n'
                          '        dy = 1;\n'
                          '    } else {\n'
                          '        dy = 0;\n'
                          '    }\n'
                          '    WaveBGBrushY -= dy;\n',
                          '    WaveBGBrushY -= PadStatus[0].stickY < 0 ? -1 : PadStatus[0].stickY > 0 ? 1 : 0;\n'),
                         ('    if (PadStatus[0].stickX < 0) {\n'
                          '        dx = -1;\n'
                          '    } else if (PadStatus[0].stickX > 0) {\n'
                          '        dx = 1;\n'
                          '    } else {\n'
                          '        dx = 0;\n'
                          '    }\n'
                          '    WaveBGBrushXOrProgScanChoice += dx;\n',
                          '    WaveBGBrushXOrProgScanChoice += PadStatus[0].stickX < 0 ? -1 : PadStatus[0].stickX > 0 '
                          '? 1 : 0;\n'),
                         ('        angle = (i << 12) / 512;\n'
                          '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                          '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n',
                          '        x = (s32)(WaveBGBrushHalfWidth * SinTable[((i << 12) / 512) & 0xFFF]);\n'
                          '        y = (s32)(WaveBGBrushHalfHeight * SinTable[((i << 12) / 512 + 0x400) & 0xFFF]);\n')],
 'ternY_ternX_ring': [('    if (PadStatus[0].stickY < 0) {\n'
                       '        dy = -1;\n'
                       '    } else if (PadStatus[0].stickY > 0) {\n'
                       '        dy = 1;\n'
                       '    } else {\n'
                       '        dy = 0;\n'
                       '    }\n'
                       '    WaveBGBrushY -= dy;\n',
                       '    WaveBGBrushY -= PadStatus[0].stickY < 0 ? -1 : PadStatus[0].stickY > 0 ? 1 : 0;\n'),
                      ('    if (PadStatus[0].stickX < 0) {\n'
                       '        dx = -1;\n'
                       '    } else if (PadStatus[0].stickX > 0) {\n'
                       '        dx = 1;\n'
                       '    } else {\n'
                       '        dx = 0;\n'
                       '    }\n'
                       '    WaveBGBrushXOrProgScanChoice += dx;\n',
                       '    WaveBGBrushXOrProgScanChoice += PadStatus[0].stickX < 0 ? -1 : PadStatus[0].stickX > 0 ? 1 '
                       ': 0;\n')],
 'ternY_signX_ringinl': [('    if (PadStatus[0].stickY < 0) {\n'
                          '        dy = -1;\n'
                          '    } else if (PadStatus[0].stickY > 0) {\n'
                          '        dy = 1;\n'
                          '    } else {\n'
                          '        dy = 0;\n'
                          '    }\n'
                          '    WaveBGBrushY -= dy;\n',
                          '    WaveBGBrushY -= PadStatus[0].stickY < 0 ? -1 : PadStatus[0].stickY > 0 ? 1 : 0;\n'),
                         ('    if (PadStatus[0].stickX < 0) {\n'
                          '        dx = -1;\n'
                          '    } else if (PadStatus[0].stickX > 0) {\n'
                          '        dx = 1;\n'
                          '    } else {\n'
                          '        dx = 0;\n'
                          '    }\n'
                          '    WaveBGBrushXOrProgScanChoice += dx;\n',
                          '    WaveBGBrushXOrProgScanChoice += SIGN(PadStatus[0].stickX);\n'),
                         ('        angle = (i << 12) / 512;\n'
                          '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                          '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n',
                          '        x = (s32)(WaveBGBrushHalfWidth * SinTable[((i << 12) / 512) & 0xFFF]);\n'
                          '        y = (s32)(WaveBGBrushHalfHeight * SinTable[((i << 12) / 512 + 0x400) & 0xFFF]);\n'),
                         ('void WaveBGUpdateLoadingScreen(void) {',
                          '#define SIGN(v) ((v) < 0 ? -1 : (v) > 0 ? 1 : 0)\nvoid WaveBGUpdateLoadingScreen(void) {')],
 'ternY_signX_ring': [('    if (PadStatus[0].stickY < 0) {\n'
                       '        dy = -1;\n'
                       '    } else if (PadStatus[0].stickY > 0) {\n'
                       '        dy = 1;\n'
                       '    } else {\n'
                       '        dy = 0;\n'
                       '    }\n'
                       '    WaveBGBrushY -= dy;\n',
                       '    WaveBGBrushY -= PadStatus[0].stickY < 0 ? -1 : PadStatus[0].stickY > 0 ? 1 : 0;\n'),
                      ('    if (PadStatus[0].stickX < 0) {\n'
                       '        dx = -1;\n'
                       '    } else if (PadStatus[0].stickX > 0) {\n'
                       '        dx = 1;\n'
                       '    } else {\n'
                       '        dx = 0;\n'
                       '    }\n'
                       '    WaveBGBrushXOrProgScanChoice += dx;\n',
                       '    WaveBGBrushXOrProgScanChoice += SIGN(PadStatus[0].stickX);\n'),
                      ('void WaveBGUpdateLoadingScreen(void) {',
                       '#define SIGN(v) ((v) < 0 ? -1 : (v) > 0 ? 1 : 0)\nvoid WaveBGUpdateLoadingScreen(void) {')],
 'ternY_x_ringinl': [('    if (PadStatus[0].stickY < 0) {\n'
                      '        dy = -1;\n'
                      '    } else if (PadStatus[0].stickY > 0) {\n'
                      '        dy = 1;\n'
                      '    } else {\n'
                      '        dy = 0;\n'
                      '    }\n'
                      '    WaveBGBrushY -= dy;\n',
                      '    WaveBGBrushY -= PadStatus[0].stickY < 0 ? -1 : PadStatus[0].stickY > 0 ? 1 : 0;\n'),
                     ('        angle = (i << 12) / 512;\n'
                      '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                      '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n',
                      '        x = (s32)(WaveBGBrushHalfWidth * SinTable[((i << 12) / 512) & 0xFFF]);\n'
                      '        y = (s32)(WaveBGBrushHalfHeight * SinTable[((i << 12) / 512 + 0x400) & 0xFFF]);\n')],
 'ternY_x_ring': [('    if (PadStatus[0].stickY < 0) {\n'
                   '        dy = -1;\n'
                   '    } else if (PadStatus[0].stickY > 0) {\n'
                   '        dy = 1;\n'
                   '    } else {\n'
                   '        dy = 0;\n'
                   '    }\n'
                   '    WaveBGBrushY -= dy;\n',
                   '    WaveBGBrushY -= PadStatus[0].stickY < 0 ? -1 : PadStatus[0].stickY > 0 ? 1 : 0;\n')],
 'ternY2_ternX_ringinl': [('    if (PadStatus[0].stickY < 0) {\n'
                           '        dy = -1;\n'
                           '    } else if (PadStatus[0].stickY > 0) {\n'
                           '        dy = 1;\n'
                           '    } else {\n'
                           '        dy = 0;\n'
                           '    }\n'
                           '    WaveBGBrushY -= dy;\n',
                           '    dy = PadStatus[0].stickY < 0 ? -1 : PadStatus[0].stickY > 0 ? 1 : 0;\n'
                           '    WaveBGBrushY -= dy;\n'),
                          ('    if (PadStatus[0].stickX < 0) {\n'
                           '        dx = -1;\n'
                           '    } else if (PadStatus[0].stickX > 0) {\n'
                           '        dx = 1;\n'
                           '    } else {\n'
                           '        dx = 0;\n'
                           '    }\n'
                           '    WaveBGBrushXOrProgScanChoice += dx;\n',
                           '    WaveBGBrushXOrProgScanChoice += PadStatus[0].stickX < 0 ? -1 : PadStatus[0].stickX > 0 '
                           '? 1 : 0;\n'),
                          ('        angle = (i << 12) / 512;\n'
                           '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                           '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n',
                           '        x = (s32)(WaveBGBrushHalfWidth * SinTable[((i << 12) / 512) & 0xFFF]);\n'
                           '        y = (s32)(WaveBGBrushHalfHeight * SinTable[((i << 12) / 512 + 0x400) & '
                           '0xFFF]);\n')],
 'ternY2_ternX_ring': [('    if (PadStatus[0].stickY < 0) {\n'
                        '        dy = -1;\n'
                        '    } else if (PadStatus[0].stickY > 0) {\n'
                        '        dy = 1;\n'
                        '    } else {\n'
                        '        dy = 0;\n'
                        '    }\n'
                        '    WaveBGBrushY -= dy;\n',
                        '    dy = PadStatus[0].stickY < 0 ? -1 : PadStatus[0].stickY > 0 ? 1 : 0;\n'
                        '    WaveBGBrushY -= dy;\n'),
                       ('    if (PadStatus[0].stickX < 0) {\n'
                        '        dx = -1;\n'
                        '    } else if (PadStatus[0].stickX > 0) {\n'
                        '        dx = 1;\n'
                        '    } else {\n'
                        '        dx = 0;\n'
                        '    }\n'
                        '    WaveBGBrushXOrProgScanChoice += dx;\n',
                        '    WaveBGBrushXOrProgScanChoice += PadStatus[0].stickX < 0 ? -1 : PadStatus[0].stickX > 0 ? '
                        '1 : 0;\n')],
 'ternY2_signX_ringinl': [('    if (PadStatus[0].stickY < 0) {\n'
                           '        dy = -1;\n'
                           '    } else if (PadStatus[0].stickY > 0) {\n'
                           '        dy = 1;\n'
                           '    } else {\n'
                           '        dy = 0;\n'
                           '    }\n'
                           '    WaveBGBrushY -= dy;\n',
                           '    dy = PadStatus[0].stickY < 0 ? -1 : PadStatus[0].stickY > 0 ? 1 : 0;\n'
                           '    WaveBGBrushY -= dy;\n'),
                          ('    if (PadStatus[0].stickX < 0) {\n'
                           '        dx = -1;\n'
                           '    } else if (PadStatus[0].stickX > 0) {\n'
                           '        dx = 1;\n'
                           '    } else {\n'
                           '        dx = 0;\n'
                           '    }\n'
                           '    WaveBGBrushXOrProgScanChoice += dx;\n',
                           '    WaveBGBrushXOrProgScanChoice += SIGN(PadStatus[0].stickX);\n'),
                          ('        angle = (i << 12) / 512;\n'
                           '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                           '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n',
                           '        x = (s32)(WaveBGBrushHalfWidth * SinTable[((i << 12) / 512) & 0xFFF]);\n'
                           '        y = (s32)(WaveBGBrushHalfHeight * SinTable[((i << 12) / 512 + 0x400) & 0xFFF]);\n'),
                          ('void WaveBGUpdateLoadingScreen(void) {',
                           '#define SIGN(v) ((v) < 0 ? -1 : (v) > 0 ? 1 : 0)\nvoid WaveBGUpdateLoadingScreen(void) {')],
 'ternY2_signX_ring': [('    if (PadStatus[0].stickY < 0) {\n'
                        '        dy = -1;\n'
                        '    } else if (PadStatus[0].stickY > 0) {\n'
                        '        dy = 1;\n'
                        '    } else {\n'
                        '        dy = 0;\n'
                        '    }\n'
                        '    WaveBGBrushY -= dy;\n',
                        '    dy = PadStatus[0].stickY < 0 ? -1 : PadStatus[0].stickY > 0 ? 1 : 0;\n'
                        '    WaveBGBrushY -= dy;\n'),
                       ('    if (PadStatus[0].stickX < 0) {\n'
                        '        dx = -1;\n'
                        '    } else if (PadStatus[0].stickX > 0) {\n'
                        '        dx = 1;\n'
                        '    } else {\n'
                        '        dx = 0;\n'
                        '    }\n'
                        '    WaveBGBrushXOrProgScanChoice += dx;\n',
                        '    WaveBGBrushXOrProgScanChoice += SIGN(PadStatus[0].stickX);\n'),
                       ('void WaveBGUpdateLoadingScreen(void) {',
                        '#define SIGN(v) ((v) < 0 ? -1 : (v) > 0 ? 1 : 0)\nvoid WaveBGUpdateLoadingScreen(void) {')],
 'ternY2_x_ringinl': [('    if (PadStatus[0].stickY < 0) {\n'
                       '        dy = -1;\n'
                       '    } else if (PadStatus[0].stickY > 0) {\n'
                       '        dy = 1;\n'
                       '    } else {\n'
                       '        dy = 0;\n'
                       '    }\n'
                       '    WaveBGBrushY -= dy;\n',
                       '    dy = PadStatus[0].stickY < 0 ? -1 : PadStatus[0].stickY > 0 ? 1 : 0;\n'
                       '    WaveBGBrushY -= dy;\n'),
                      ('        angle = (i << 12) / 512;\n'
                       '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                       '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n',
                       '        x = (s32)(WaveBGBrushHalfWidth * SinTable[((i << 12) / 512) & 0xFFF]);\n'
                       '        y = (s32)(WaveBGBrushHalfHeight * SinTable[((i << 12) / 512 + 0x400) & 0xFFF]);\n')],
 'signY_ternX_ringinl': [('    if (PadStatus[0].stickY < 0) {\n'
                          '        dy = -1;\n'
                          '    } else if (PadStatus[0].stickY > 0) {\n'
                          '        dy = 1;\n'
                          '    } else {\n'
                          '        dy = 0;\n'
                          '    }\n'
                          '    WaveBGBrushY -= dy;\n',
                          '    WaveBGBrushY -= SIGN(PadStatus[0].stickY);\n'),
                         ('void WaveBGUpdateLoadingScreen(void) {',
                          '#define SIGN(v) ((v) < 0 ? -1 : (v) > 0 ? 1 : 0)\nvoid WaveBGUpdateLoadingScreen(void) {'),
                         ('    if (PadStatus[0].stickX < 0) {\n'
                          '        dx = -1;\n'
                          '    } else if (PadStatus[0].stickX > 0) {\n'
                          '        dx = 1;\n'
                          '    } else {\n'
                          '        dx = 0;\n'
                          '    }\n'
                          '    WaveBGBrushXOrProgScanChoice += dx;\n',
                          '    WaveBGBrushXOrProgScanChoice += PadStatus[0].stickX < 0 ? -1 : PadStatus[0].stickX > 0 '
                          '? 1 : 0;\n'),
                         ('        angle = (i << 12) / 512;\n'
                          '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                          '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n',
                          '        x = (s32)(WaveBGBrushHalfWidth * SinTable[((i << 12) / 512) & 0xFFF]);\n'
                          '        y = (s32)(WaveBGBrushHalfHeight * SinTable[((i << 12) / 512 + 0x400) & 0xFFF]);\n')],
 'signY_ternX_ring': [('    if (PadStatus[0].stickY < 0) {\n'
                       '        dy = -1;\n'
                       '    } else if (PadStatus[0].stickY > 0) {\n'
                       '        dy = 1;\n'
                       '    } else {\n'
                       '        dy = 0;\n'
                       '    }\n'
                       '    WaveBGBrushY -= dy;\n',
                       '    WaveBGBrushY -= SIGN(PadStatus[0].stickY);\n'),
                      ('void WaveBGUpdateLoadingScreen(void) {',
                       '#define SIGN(v) ((v) < 0 ? -1 : (v) > 0 ? 1 : 0)\nvoid WaveBGUpdateLoadingScreen(void) {'),
                      ('    if (PadStatus[0].stickX < 0) {\n'
                       '        dx = -1;\n'
                       '    } else if (PadStatus[0].stickX > 0) {\n'
                       '        dx = 1;\n'
                       '    } else {\n'
                       '        dx = 0;\n'
                       '    }\n'
                       '    WaveBGBrushXOrProgScanChoice += dx;\n',
                       '    WaveBGBrushXOrProgScanChoice += PadStatus[0].stickX < 0 ? -1 : PadStatus[0].stickX > 0 ? 1 '
                       ': 0;\n')],
 'signY_signX_ringinl': [('    if (PadStatus[0].stickY < 0) {\n'
                          '        dy = -1;\n'
                          '    } else if (PadStatus[0].stickY > 0) {\n'
                          '        dy = 1;\n'
                          '    } else {\n'
                          '        dy = 0;\n'
                          '    }\n'
                          '    WaveBGBrushY -= dy;\n',
                          '    WaveBGBrushY -= SIGN(PadStatus[0].stickY);\n'),
                         ('void WaveBGUpdateLoadingScreen(void) {',
                          '#define SIGN(v) ((v) < 0 ? -1 : (v) > 0 ? 1 : 0)\nvoid WaveBGUpdateLoadingScreen(void) {'),
                         ('    if (PadStatus[0].stickX < 0) {\n'
                          '        dx = -1;\n'
                          '    } else if (PadStatus[0].stickX > 0) {\n'
                          '        dx = 1;\n'
                          '    } else {\n'
                          '        dx = 0;\n'
                          '    }\n'
                          '    WaveBGBrushXOrProgScanChoice += dx;\n',
                          '    WaveBGBrushXOrProgScanChoice += SIGN(PadStatus[0].stickX);\n'),
                         ('        angle = (i << 12) / 512;\n'
                          '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                          '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n',
                          '        x = (s32)(WaveBGBrushHalfWidth * SinTable[((i << 12) / 512) & 0xFFF]);\n'
                          '        y = (s32)(WaveBGBrushHalfHeight * SinTable[((i << 12) / 512 + 0x400) & 0xFFF]);\n')],
 'signY_signX_ring': [('    if (PadStatus[0].stickY < 0) {\n'
                       '        dy = -1;\n'
                       '    } else if (PadStatus[0].stickY > 0) {\n'
                       '        dy = 1;\n'
                       '    } else {\n'
                       '        dy = 0;\n'
                       '    }\n'
                       '    WaveBGBrushY -= dy;\n',
                       '    WaveBGBrushY -= SIGN(PadStatus[0].stickY);\n'),
                      ('void WaveBGUpdateLoadingScreen(void) {',
                       '#define SIGN(v) ((v) < 0 ? -1 : (v) > 0 ? 1 : 0)\nvoid WaveBGUpdateLoadingScreen(void) {'),
                      ('    if (PadStatus[0].stickX < 0) {\n'
                       '        dx = -1;\n'
                       '    } else if (PadStatus[0].stickX > 0) {\n'
                       '        dx = 1;\n'
                       '    } else {\n'
                       '        dx = 0;\n'
                       '    }\n'
                       '    WaveBGBrushXOrProgScanChoice += dx;\n',
                       '    WaveBGBrushXOrProgScanChoice += SIGN(PadStatus[0].stickX);\n')],
 'signY_x_ringinl': [('    if (PadStatus[0].stickY < 0) {\n'
                      '        dy = -1;\n'
                      '    } else if (PadStatus[0].stickY > 0) {\n'
                      '        dy = 1;\n'
                      '    } else {\n'
                      '        dy = 0;\n'
                      '    }\n'
                      '    WaveBGBrushY -= dy;\n',
                      '    WaveBGBrushY -= SIGN(PadStatus[0].stickY);\n'),
                     ('void WaveBGUpdateLoadingScreen(void) {',
                      '#define SIGN(v) ((v) < 0 ? -1 : (v) > 0 ? 1 : 0)\nvoid WaveBGUpdateLoadingScreen(void) {'),
                     ('        angle = (i << 12) / 512;\n'
                      '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                      '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n',
                      '        x = (s32)(WaveBGBrushHalfWidth * SinTable[((i << 12) / 512) & 0xFFF]);\n'
                      '        y = (s32)(WaveBGBrushHalfHeight * SinTable[((i << 12) / 512 + 0x400) & 0xFFF]);\n')],
 'signY_x_ring': [('    if (PadStatus[0].stickY < 0) {\n'
                   '        dy = -1;\n'
                   '    } else if (PadStatus[0].stickY > 0) {\n'
                   '        dy = 1;\n'
                   '    } else {\n'
                   '        dy = 0;\n'
                   '    }\n'
                   '    WaveBGBrushY -= dy;\n',
                   '    WaveBGBrushY -= SIGN(PadStatus[0].stickY);\n'),
                  ('void WaveBGUpdateLoadingScreen(void) {',
                   '#define SIGN(v) ((v) < 0 ? -1 : (v) > 0 ? 1 : 0)\nvoid WaveBGUpdateLoadingScreen(void) {')],
 'y_ternX_ringinl': [('    if (PadStatus[0].stickX < 0) {\n'
                      '        dx = -1;\n'
                      '    } else if (PadStatus[0].stickX > 0) {\n'
                      '        dx = 1;\n'
                      '    } else {\n'
                      '        dx = 0;\n'
                      '    }\n'
                      '    WaveBGBrushXOrProgScanChoice += dx;\n',
                      '    WaveBGBrushXOrProgScanChoice += PadStatus[0].stickX < 0 ? -1 : PadStatus[0].stickX > 0 ? 1 '
                      ': 0;\n'),
                     ('        angle = (i << 12) / 512;\n'
                      '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                      '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n',
                      '        x = (s32)(WaveBGBrushHalfWidth * SinTable[((i << 12) / 512) & 0xFFF]);\n'
                      '        y = (s32)(WaveBGBrushHalfHeight * SinTable[((i << 12) / 512 + 0x400) & 0xFFF]);\n')],
 'y_ternX_ring': [('    if (PadStatus[0].stickX < 0) {\n'
                   '        dx = -1;\n'
                   '    } else if (PadStatus[0].stickX > 0) {\n'
                   '        dx = 1;\n'
                   '    } else {\n'
                   '        dx = 0;\n'
                   '    }\n'
                   '    WaveBGBrushXOrProgScanChoice += dx;\n',
                   '    WaveBGBrushXOrProgScanChoice += PadStatus[0].stickX < 0 ? -1 : PadStatus[0].stickX > 0 ? 1 : '
                   '0;\n')],
 'y_signX_ringinl': [('    if (PadStatus[0].stickX < 0) {\n'
                      '        dx = -1;\n'
                      '    } else if (PadStatus[0].stickX > 0) {\n'
                      '        dx = 1;\n'
                      '    } else {\n'
                      '        dx = 0;\n'
                      '    }\n'
                      '    WaveBGBrushXOrProgScanChoice += dx;\n',
                      '    WaveBGBrushXOrProgScanChoice += SIGN(PadStatus[0].stickX);\n'),
                     ('        angle = (i << 12) / 512;\n'
                      '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                      '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n',
                      '        x = (s32)(WaveBGBrushHalfWidth * SinTable[((i << 12) / 512) & 0xFFF]);\n'
                      '        y = (s32)(WaveBGBrushHalfHeight * SinTable[((i << 12) / 512 + 0x400) & 0xFFF]);\n'),
                     ('void WaveBGUpdateLoadingScreen(void) {',
                      '#define SIGN(v) ((v) < 0 ? -1 : (v) > 0 ? 1 : 0)\nvoid WaveBGUpdateLoadingScreen(void) {')],
 'y_signX_ring': [('    if (PadStatus[0].stickX < 0) {\n'
                   '        dx = -1;\n'
                   '    } else if (PadStatus[0].stickX > 0) {\n'
                   '        dx = 1;\n'
                   '    } else {\n'
                   '        dx = 0;\n'
                   '    }\n'
                   '    WaveBGBrushXOrProgScanChoice += dx;\n',
                   '    WaveBGBrushXOrProgScanChoice += SIGN(PadStatus[0].stickX);\n'),
                  ('void WaveBGUpdateLoadingScreen(void) {',
                   '#define SIGN(v) ((v) < 0 ? -1 : (v) > 0 ? 1 : 0)\nvoid WaveBGUpdateLoadingScreen(void) {')],
 'y_x_ringinl': [('        angle = (i << 12) / 512;\n'
                  '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                  '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n',
                  '        x = (s32)(WaveBGBrushHalfWidth * SinTable[((i << 12) / 512) & 0xFFF]);\n'
                  '        y = (s32)(WaveBGBrushHalfHeight * SinTable[((i << 12) / 512 + 0x400) & 0xFFF]);\n')],
 'decl_dy0': [('    s32 dy;\n', '    s32 dy = 0;\n')],
 'decl_dxdy0': [('    s32 dy;\n', '    s32 dy = 0;\n'), ('    s32 dx;\n', '    s32 dx = 0;\n')],
 'top_dy0': [('    if (WaveBGFirstFrame != 0) {\n        cell',
              '    dy = 0;\n    if (WaveBGFirstFrame != 0) {\n        cell')],
 'dy0_before_dx': [('    if (PadStatus[0].stickX < 0) {\n', '    dy = 0;\n    if (PadStatus[0].stickX < 0) {\n')],
 'dxdy0_before_dx': [('    if (PadStatus[0].stickX < 0) {\n',
                      '    dx = dy = 0;\n    if (PadStatus[0].stickX < 0) {\n')],
 'maxzero other': [('    WaveBGBrushXOrProgScanChoice =\n        (WaveBGBrushHalfWidth + 1)',
                    '#undef MAX_ZERO\n'
                    '#define MAX_ZERO(x) ((x) & ~((x) >> 31))\n'
                    '    WaveBGBrushXOrProgScanChoice =\n'
                    '        (WaveBGBrushHalfWidth + 1)'),
                   ('    // A spinning ring around the brush.\n',
                    '#undef MAX_ZERO\n'
                    '#define MAX_ZERO(x) (~((x) >> 31) & (x))\n'
                    '    // A spinning ring around the brush.\n')],
 'clamp sum swapped': [('        (WaveBGBrushHalfWidth + 1) + MAX_ZERO(WaveBGBrushXOrProgScanChoice - '
                        '(WaveBGBrushHalfWidth + 1));',
                        '        MAX_ZERO(WaveBGBrushXOrProgScanChoice - (WaveBGBrushHalfWidth + 1)) + '
                        '(WaveBGBrushHalfWidth + 1);'),
                       ('    WaveBGBrushY = (WaveBGBrushHalfHeight + 1) + MAX_ZERO(WaveBGBrushY - '
                        '(WaveBGBrushHalfHeight + 1));',
                        '    WaveBGBrushY = MAX_ZERO(WaveBGBrushY - (WaveBGBrushHalfHeight + 1)) + '
                        '(WaveBGBrushHalfHeight + 1);')],
 'clamp minus parens': [('(RIPPLE_GRID_W - 2 - WaveBGBrushHalfWidth) -\n'
                         '                                   MAX_ZERO((RIPPLE_GRID_W - 2 - WaveBGBrushHalfWidth) - '
                         'WaveBGBrushXOrProgScanChoice)',
                         '(RIPPLE_GRID_W - 2 - WaveBGBrushHalfWidth) -\n'
                         '                                   MAX_ZERO(RIPPLE_GRID_W - 2 - WaveBGBrushHalfWidth - '
                         'WaveBGBrushXOrProgScanChoice)'),
                        ('MAX_ZERO((RIPPLE_GRID_H - 2 - WaveBGBrushHalfHeight) - WaveBGBrushY)',
                         'MAX_ZERO(RIPPLE_GRID_H - 2 - WaveBGBrushHalfHeight - WaveBGBrushY)')],
 'clamp minus hw first': [('(RIPPLE_GRID_W - 2 - WaveBGBrushHalfWidth) -\n'
                           '                                   MAX_ZERO((RIPPLE_GRID_W - 2 - WaveBGBrushHalfWidth) - '
                           'WaveBGBrushXOrProgScanChoice)',
                           '(RIPPLE_GRID_W - 2 - WaveBGBrushHalfWidth) -\n'
                           '                                   MAX_ZERO(RIPPLE_GRID_W - 2 - (WaveBGBrushHalfWidth + '
                           'WaveBGBrushXOrProgScanChoice))'),
                          ('MAX_ZERO((RIPPLE_GRID_H - 2 - WaveBGBrushHalfHeight) - WaveBGBrushY)',
                           'MAX_ZERO(RIPPLE_GRID_H - 2 - (WaveBGBrushHalfHeight + WaveBGBrushY))')],
 'plus1 inside': [('        (WaveBGBrushHalfWidth + 1) + MAX_ZERO(WaveBGBrushXOrProgScanChoice - (WaveBGBrushHalfWidth '
                   '+ 1));',
                   '        WaveBGBrushHalfWidth + 1 + MAX_ZERO(WaveBGBrushXOrProgScanChoice - WaveBGBrushHalfWidth - '
                   '1);'),
                  ('    WaveBGBrushY = (WaveBGBrushHalfHeight + 1) + MAX_ZERO(WaveBGBrushY - (WaveBGBrushHalfHeight + '
                   '1));',
                   '    WaveBGBrushY = WaveBGBrushHalfHeight + 1 + MAX_ZERO(WaveBGBrushY - WaveBGBrushHalfHeight - '
                   '1);')],
 'dy=dy angle=dy': [('        dy = -1;\n'
                     '    } else if (PadStatus[0].stickY > 0) {\n'
                     '        dy = 1;\n'
                     '    } else {\n'
                     '        dy = 0;\n'
                     '    }\n'
                     '    WaveBGBrushY -= dy;\n',
                     '        dy = -1;\n'
                     '    } else if (PadStatus[0].stickY > 0) {\n'
                     '        dy = 1;\n'
                     '    } else {\n'
                     '        dy = 0;\n'
                     '    }\n'
                     '    WaveBGBrushY -= dy;\n'),
                    ('        angle = (i << 12) / 512;\n'
                     '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                     '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n',
                     '        dy = (i << 12) / 512;\n'
                     '        x = (s32)(WaveBGBrushHalfWidth * SinTable[dy & 0xFFF]);\n'
                     '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(dy + 0x400) & 0xFFF]);\n')],
 'dy=dy angle=dx': [('        dy = -1;\n'
                     '    } else if (PadStatus[0].stickY > 0) {\n'
                     '        dy = 1;\n'
                     '    } else {\n'
                     '        dy = 0;\n'
                     '    }\n'
                     '    WaveBGBrushY -= dy;\n',
                     '        dy = -1;\n'
                     '    } else if (PadStatus[0].stickY > 0) {\n'
                     '        dy = 1;\n'
                     '    } else {\n'
                     '        dy = 0;\n'
                     '    }\n'
                     '    WaveBGBrushY -= dy;\n'),
                    ('        angle = (i << 12) / 512;\n'
                     '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                     '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n',
                     '        dx = (i << 12) / 512;\n'
                     '        x = (s32)(WaveBGBrushHalfWidth * SinTable[dx & 0xFFF]);\n'
                     '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(dx + 0x400) & 0xFFF]);\n')],
 'dy=dy angle=interval': [('        dy = -1;\n'
                           '    } else if (PadStatus[0].stickY > 0) {\n'
                           '        dy = 1;\n'
                           '    } else {\n'
                           '        dy = 0;\n'
                           '    }\n'
                           '    WaveBGBrushY -= dy;\n',
                           '        dy = -1;\n'
                           '    } else if (PadStatus[0].stickY > 0) {\n'
                           '        dy = 1;\n'
                           '    } else {\n'
                           '        dy = 0;\n'
                           '    }\n'
                           '    WaveBGBrushY -= dy;\n'),
                          ('        angle = (i << 12) / 512;\n'
                           '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                           '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n',
                           '        interval = (i << 12) / 512;\n'
                           '        x = (s32)(WaveBGBrushHalfWidth * SinTable[interval & 0xFFF]);\n'
                           '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(interval + 0x400) & 0xFFF]);\n')],
 'dy=dy angle=index': [('        dy = -1;\n'
                        '    } else if (PadStatus[0].stickY > 0) {\n'
                        '        dy = 1;\n'
                        '    } else {\n'
                        '        dy = 0;\n'
                        '    }\n'
                        '    WaveBGBrushY -= dy;\n',
                        '        dy = -1;\n'
                        '    } else if (PadStatus[0].stickY > 0) {\n'
                        '        dy = 1;\n'
                        '    } else {\n'
                        '        dy = 0;\n'
                        '    }\n'
                        '    WaveBGBrushY -= dy;\n'),
                       ('        angle = (i << 12) / 512;\n'
                        '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                        '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n',
                        '        index = (i << 12) / 512;\n'
                        '        x = (s32)(WaveBGBrushHalfWidth * SinTable[index & 0xFFF]);\n'
                        '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(index + 0x400) & 0xFFF]);\n')],
 'dy=dx angle=dy': [('        dy = -1;\n'
                     '    } else if (PadStatus[0].stickY > 0) {\n'
                     '        dy = 1;\n'
                     '    } else {\n'
                     '        dy = 0;\n'
                     '    }\n'
                     '    WaveBGBrushY -= dy;\n',
                     '        dx = -1;\n'
                     '    } else if (PadStatus[0].stickY > 0) {\n'
                     '        dx = 1;\n'
                     '    } else {\n'
                     '        dx = 0;\n'
                     '    }\n'
                     '    WaveBGBrushY -= dx;\n'),
                    ('        angle = (i << 12) / 512;\n'
                     '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                     '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n',
                     '        dy = (i << 12) / 512;\n'
                     '        x = (s32)(WaveBGBrushHalfWidth * SinTable[dy & 0xFFF]);\n'
                     '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(dy + 0x400) & 0xFFF]);\n')],
 'dy=dx angle=dx': [('        dy = -1;\n'
                     '    } else if (PadStatus[0].stickY > 0) {\n'
                     '        dy = 1;\n'
                     '    } else {\n'
                     '        dy = 0;\n'
                     '    }\n'
                     '    WaveBGBrushY -= dy;\n',
                     '        dx = -1;\n'
                     '    } else if (PadStatus[0].stickY > 0) {\n'
                     '        dx = 1;\n'
                     '    } else {\n'
                     '        dx = 0;\n'
                     '    }\n'
                     '    WaveBGBrushY -= dx;\n'),
                    ('        angle = (i << 12) / 512;\n'
                     '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                     '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n',
                     '        dx = (i << 12) / 512;\n'
                     '        x = (s32)(WaveBGBrushHalfWidth * SinTable[dx & 0xFFF]);\n'
                     '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(dx + 0x400) & 0xFFF]);\n')],
 'dy=dx angle=interval': [('        dy = -1;\n'
                           '    } else if (PadStatus[0].stickY > 0) {\n'
                           '        dy = 1;\n'
                           '    } else {\n'
                           '        dy = 0;\n'
                           '    }\n'
                           '    WaveBGBrushY -= dy;\n',
                           '        dx = -1;\n'
                           '    } else if (PadStatus[0].stickY > 0) {\n'
                           '        dx = 1;\n'
                           '    } else {\n'
                           '        dx = 0;\n'
                           '    }\n'
                           '    WaveBGBrushY -= dx;\n'),
                          ('        angle = (i << 12) / 512;\n'
                           '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                           '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n',
                           '        interval = (i << 12) / 512;\n'
                           '        x = (s32)(WaveBGBrushHalfWidth * SinTable[interval & 0xFFF]);\n'
                           '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(interval + 0x400) & 0xFFF]);\n')],
 'dy=dx angle=index': [('        dy = -1;\n'
                        '    } else if (PadStatus[0].stickY > 0) {\n'
                        '        dy = 1;\n'
                        '    } else {\n'
                        '        dy = 0;\n'
                        '    }\n'
                        '    WaveBGBrushY -= dy;\n',
                        '        dx = -1;\n'
                        '    } else if (PadStatus[0].stickY > 0) {\n'
                        '        dx = 1;\n'
                        '    } else {\n'
                        '        dx = 0;\n'
                        '    }\n'
                        '    WaveBGBrushY -= dx;\n'),
                       ('        angle = (i << 12) / 512;\n'
                        '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                        '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n',
                        '        index = (i << 12) / 512;\n'
                        '        x = (s32)(WaveBGBrushHalfWidth * SinTable[index & 0xFFF]);\n'
                        '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(index + 0x400) & 0xFFF]);\n')],
 'dy=interval angle=angle': [('        dy = -1;\n'
                              '    } else if (PadStatus[0].stickY > 0) {\n'
                              '        dy = 1;\n'
                              '    } else {\n'
                              '        dy = 0;\n'
                              '    }\n'
                              '    WaveBGBrushY -= dy;\n',
                              '        interval = -1;\n'
                              '    } else if (PadStatus[0].stickY > 0) {\n'
                              '        interval = 1;\n'
                              '    } else {\n'
                              '        interval = 0;\n'
                              '    }\n'
                              '    WaveBGBrushY -= interval;\n'),
                             ('        angle = (i << 12) / 512;\n'
                              '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                              '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n',
                              '        angle = (i << 12) / 512;\n'
                              '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                              '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n')],
 'dy=interval angle=dy': [('        dy = -1;\n'
                           '    } else if (PadStatus[0].stickY > 0) {\n'
                           '        dy = 1;\n'
                           '    } else {\n'
                           '        dy = 0;\n'
                           '    }\n'
                           '    WaveBGBrushY -= dy;\n',
                           '        interval = -1;\n'
                           '    } else if (PadStatus[0].stickY > 0) {\n'
                           '        interval = 1;\n'
                           '    } else {\n'
                           '        interval = 0;\n'
                           '    }\n'
                           '    WaveBGBrushY -= interval;\n'),
                          ('        angle = (i << 12) / 512;\n'
                           '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                           '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n',
                           '        dy = (i << 12) / 512;\n'
                           '        x = (s32)(WaveBGBrushHalfWidth * SinTable[dy & 0xFFF]);\n'
                           '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(dy + 0x400) & 0xFFF]);\n')],
 'dy=interval angle=dx': [('        dy = -1;\n'
                           '    } else if (PadStatus[0].stickY > 0) {\n'
                           '        dy = 1;\n'
                           '    } else {\n'
                           '        dy = 0;\n'
                           '    }\n'
                           '    WaveBGBrushY -= dy;\n',
                           '        interval = -1;\n'
                           '    } else if (PadStatus[0].stickY > 0) {\n'
                           '        interval = 1;\n'
                           '    } else {\n'
                           '        interval = 0;\n'
                           '    }\n'
                           '    WaveBGBrushY -= interval;\n'),
                          ('        angle = (i << 12) / 512;\n'
                           '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                           '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n',
                           '        dx = (i << 12) / 512;\n'
                           '        x = (s32)(WaveBGBrushHalfWidth * SinTable[dx & 0xFFF]);\n'
                           '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(dx + 0x400) & 0xFFF]);\n')],
 'dy=interval angle=interval': [('        dy = -1;\n'
                                 '    } else if (PadStatus[0].stickY > 0) {\n'
                                 '        dy = 1;\n'
                                 '    } else {\n'
                                 '        dy = 0;\n'
                                 '    }\n'
                                 '    WaveBGBrushY -= dy;\n',
                                 '        interval = -1;\n'
                                 '    } else if (PadStatus[0].stickY > 0) {\n'
                                 '        interval = 1;\n'
                                 '    } else {\n'
                                 '        interval = 0;\n'
                                 '    }\n'
                                 '    WaveBGBrushY -= interval;\n'),
                                ('        angle = (i << 12) / 512;\n'
                                 '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                                 '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n',
                                 '        interval = (i << 12) / 512;\n'
                                 '        x = (s32)(WaveBGBrushHalfWidth * SinTable[interval & 0xFFF]);\n'
                                 '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(interval + 0x400) & 0xFFF]);\n')],
 'dy=interval angle=index': [('        dy = -1;\n'
                              '    } else if (PadStatus[0].stickY > 0) {\n'
                              '        dy = 1;\n'
                              '    } else {\n'
                              '        dy = 0;\n'
                              '    }\n'
                              '    WaveBGBrushY -= dy;\n',
                              '        interval = -1;\n'
                              '    } else if (PadStatus[0].stickY > 0) {\n'
                              '        interval = 1;\n'
                              '    } else {\n'
                              '        interval = 0;\n'
                              '    }\n'
                              '    WaveBGBrushY -= interval;\n'),
                             ('        angle = (i << 12) / 512;\n'
                              '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                              '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n',
                              '        index = (i << 12) / 512;\n'
                              '        x = (s32)(WaveBGBrushHalfWidth * SinTable[index & 0xFFF]);\n'
                              '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(index + 0x400) & 0xFFF]);\n')],
 'dy=index angle=angle': [('        dy = -1;\n'
                           '    } else if (PadStatus[0].stickY > 0) {\n'
                           '        dy = 1;\n'
                           '    } else {\n'
                           '        dy = 0;\n'
                           '    }\n'
                           '    WaveBGBrushY -= dy;\n',
                           '        index = -1;\n'
                           '    } else if (PadStatus[0].stickY > 0) {\n'
                           '        index = 1;\n'
                           '    } else {\n'
                           '        index = 0;\n'
                           '    }\n'
                           '    WaveBGBrushY -= index;\n'),
                          ('        angle = (i << 12) / 512;\n'
                           '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                           '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n',
                           '        angle = (i << 12) / 512;\n'
                           '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                           '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n')],
 'dy=index angle=dy': [('        dy = -1;\n'
                        '    } else if (PadStatus[0].stickY > 0) {\n'
                        '        dy = 1;\n'
                        '    } else {\n'
                        '        dy = 0;\n'
                        '    }\n'
                        '    WaveBGBrushY -= dy;\n',
                        '        index = -1;\n'
                        '    } else if (PadStatus[0].stickY > 0) {\n'
                        '        index = 1;\n'
                        '    } else {\n'
                        '        index = 0;\n'
                        '    }\n'
                        '    WaveBGBrushY -= index;\n'),
                       ('        angle = (i << 12) / 512;\n'
                        '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                        '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n',
                        '        dy = (i << 12) / 512;\n'
                        '        x = (s32)(WaveBGBrushHalfWidth * SinTable[dy & 0xFFF]);\n'
                        '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(dy + 0x400) & 0xFFF]);\n')],
 'dy=index angle=dx': [('        dy = -1;\n'
                        '    } else if (PadStatus[0].stickY > 0) {\n'
                        '        dy = 1;\n'
                        '    } else {\n'
                        '        dy = 0;\n'
                        '    }\n'
                        '    WaveBGBrushY -= dy;\n',
                        '        index = -1;\n'
                        '    } else if (PadStatus[0].stickY > 0) {\n'
                        '        index = 1;\n'
                        '    } else {\n'
                        '        index = 0;\n'
                        '    }\n'
                        '    WaveBGBrushY -= index;\n'),
                       ('        angle = (i << 12) / 512;\n'
                        '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                        '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n',
                        '        dx = (i << 12) / 512;\n'
                        '        x = (s32)(WaveBGBrushHalfWidth * SinTable[dx & 0xFFF]);\n'
                        '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(dx + 0x400) & 0xFFF]);\n')],
 'dy=index angle=interval': [('        dy = -1;\n'
                              '    } else if (PadStatus[0].stickY > 0) {\n'
                              '        dy = 1;\n'
                              '    } else {\n'
                              '        dy = 0;\n'
                              '    }\n'
                              '    WaveBGBrushY -= dy;\n',
                              '        index = -1;\n'
                              '    } else if (PadStatus[0].stickY > 0) {\n'
                              '        index = 1;\n'
                              '    } else {\n'
                              '        index = 0;\n'
                              '    }\n'
                              '    WaveBGBrushY -= index;\n'),
                             ('        angle = (i << 12) / 512;\n'
                              '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                              '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n',
                              '        interval = (i << 12) / 512;\n'
                              '        x = (s32)(WaveBGBrushHalfWidth * SinTable[interval & 0xFFF]);\n'
                              '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(interval + 0x400) & 0xFFF]);\n')],
 'dy=index angle=index': [('        dy = -1;\n'
                           '    } else if (PadStatus[0].stickY > 0) {\n'
                           '        dy = 1;\n'
                           '    } else {\n'
                           '        dy = 0;\n'
                           '    }\n'
                           '    WaveBGBrushY -= dy;\n',
                           '        index = -1;\n'
                           '    } else if (PadStatus[0].stickY > 0) {\n'
                           '        index = 1;\n'
                           '    } else {\n'
                           '        index = 0;\n'
                           '    }\n'
                           '    WaveBGBrushY -= index;\n'),
                          ('        angle = (i << 12) / 512;\n'
                           '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                           '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n',
                           '        index = (i << 12) / 512;\n'
                           '        x = (s32)(WaveBGBrushHalfWidth * SinTable[index & 0xFFF]);\n'
                           '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(index + 0x400) & 0xFFF]);\n')],
 'dy=angle angle=angle': [('        dy = -1;\n'
                           '    } else if (PadStatus[0].stickY > 0) {\n'
                           '        dy = 1;\n'
                           '    } else {\n'
                           '        dy = 0;\n'
                           '    }\n'
                           '    WaveBGBrushY -= dy;\n',
                           '        angle = -1;\n'
                           '    } else if (PadStatus[0].stickY > 0) {\n'
                           '        angle = 1;\n'
                           '    } else {\n'
                           '        angle = 0;\n'
                           '    }\n'
                           '    WaveBGBrushY -= angle;\n'),
                          ('        angle = (i << 12) / 512;\n'
                           '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                           '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n',
                           '        angle = (i << 12) / 512;\n'
                           '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                           '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n')],
 'dy=angle angle=dy': [('        dy = -1;\n'
                        '    } else if (PadStatus[0].stickY > 0) {\n'
                        '        dy = 1;\n'
                        '    } else {\n'
                        '        dy = 0;\n'
                        '    }\n'
                        '    WaveBGBrushY -= dy;\n',
                        '        angle = -1;\n'
                        '    } else if (PadStatus[0].stickY > 0) {\n'
                        '        angle = 1;\n'
                        '    } else {\n'
                        '        angle = 0;\n'
                        '    }\n'
                        '    WaveBGBrushY -= angle;\n'),
                       ('        angle = (i << 12) / 512;\n'
                        '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                        '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n',
                        '        dy = (i << 12) / 512;\n'
                        '        x = (s32)(WaveBGBrushHalfWidth * SinTable[dy & 0xFFF]);\n'
                        '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(dy + 0x400) & 0xFFF]);\n')],
 'dy=angle angle=dx': [('        dy = -1;\n'
                        '    } else if (PadStatus[0].stickY > 0) {\n'
                        '        dy = 1;\n'
                        '    } else {\n'
                        '        dy = 0;\n'
                        '    }\n'
                        '    WaveBGBrushY -= dy;\n',
                        '        angle = -1;\n'
                        '    } else if (PadStatus[0].stickY > 0) {\n'
                        '        angle = 1;\n'
                        '    } else {\n'
                        '        angle = 0;\n'
                        '    }\n'
                        '    WaveBGBrushY -= angle;\n'),
                       ('        angle = (i << 12) / 512;\n'
                        '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                        '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n',
                        '        dx = (i << 12) / 512;\n'
                        '        x = (s32)(WaveBGBrushHalfWidth * SinTable[dx & 0xFFF]);\n'
                        '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(dx + 0x400) & 0xFFF]);\n')],
 'dy=angle angle=interval': [('        dy = -1;\n'
                              '    } else if (PadStatus[0].stickY > 0) {\n'
                              '        dy = 1;\n'
                              '    } else {\n'
                              '        dy = 0;\n'
                              '    }\n'
                              '    WaveBGBrushY -= dy;\n',
                              '        angle = -1;\n'
                              '    } else if (PadStatus[0].stickY > 0) {\n'
                              '        angle = 1;\n'
                              '    } else {\n'
                              '        angle = 0;\n'
                              '    }\n'
                              '    WaveBGBrushY -= angle;\n'),
                             ('        angle = (i << 12) / 512;\n'
                              '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                              '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n',
                              '        interval = (i << 12) / 512;\n'
                              '        x = (s32)(WaveBGBrushHalfWidth * SinTable[interval & 0xFFF]);\n'
                              '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(interval + 0x400) & 0xFFF]);\n')],
 'dy=angle angle=index': [('        dy = -1;\n'
                           '    } else if (PadStatus[0].stickY > 0) {\n'
                           '        dy = 1;\n'
                           '    } else {\n'
                           '        dy = 0;\n'
                           '    }\n'
                           '    WaveBGBrushY -= dy;\n',
                           '        angle = -1;\n'
                           '    } else if (PadStatus[0].stickY > 0) {\n'
                           '        angle = 1;\n'
                           '    } else {\n'
                           '        angle = 0;\n'
                           '    }\n'
                           '    WaveBGBrushY -= angle;\n'),
                          ('        angle = (i << 12) / 512;\n'
                           '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                           '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n',
                           '        index = (i << 12) / 512;\n'
                           '        x = (s32)(WaveBGBrushHalfWidth * SinTable[index & 0xFFF]);\n'
                           '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(index + 0x400) & 0xFFF]);\n')],
 'dy=y angle=angle': [('        dy = -1;\n'
                       '    } else if (PadStatus[0].stickY > 0) {\n'
                       '        dy = 1;\n'
                       '    } else {\n'
                       '        dy = 0;\n'
                       '    }\n'
                       '    WaveBGBrushY -= dy;\n',
                       '        y = -1;\n'
                       '    } else if (PadStatus[0].stickY > 0) {\n'
                       '        y = 1;\n'
                       '    } else {\n'
                       '        y = 0;\n'
                       '    }\n'
                       '    WaveBGBrushY -= y;\n'),
                      ('        angle = (i << 12) / 512;\n'
                       '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                       '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n',
                       '        angle = (i << 12) / 512;\n'
                       '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                       '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n')],
 'dy=y angle=dy': [('        dy = -1;\n'
                    '    } else if (PadStatus[0].stickY > 0) {\n'
                    '        dy = 1;\n'
                    '    } else {\n'
                    '        dy = 0;\n'
                    '    }\n'
                    '    WaveBGBrushY -= dy;\n',
                    '        y = -1;\n'
                    '    } else if (PadStatus[0].stickY > 0) {\n'
                    '        y = 1;\n'
                    '    } else {\n'
                    '        y = 0;\n'
                    '    }\n'
                    '    WaveBGBrushY -= y;\n'),
                   ('        angle = (i << 12) / 512;\n'
                    '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                    '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n',
                    '        dy = (i << 12) / 512;\n'
                    '        x = (s32)(WaveBGBrushHalfWidth * SinTable[dy & 0xFFF]);\n'
                    '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(dy + 0x400) & 0xFFF]);\n')],
 'dy=y angle=dx': [('        dy = -1;\n'
                    '    } else if (PadStatus[0].stickY > 0) {\n'
                    '        dy = 1;\n'
                    '    } else {\n'
                    '        dy = 0;\n'
                    '    }\n'
                    '    WaveBGBrushY -= dy;\n',
                    '        y = -1;\n'
                    '    } else if (PadStatus[0].stickY > 0) {\n'
                    '        y = 1;\n'
                    '    } else {\n'
                    '        y = 0;\n'
                    '    }\n'
                    '    WaveBGBrushY -= y;\n'),
                   ('        angle = (i << 12) / 512;\n'
                    '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                    '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n',
                    '        dx = (i << 12) / 512;\n'
                    '        x = (s32)(WaveBGBrushHalfWidth * SinTable[dx & 0xFFF]);\n'
                    '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(dx + 0x400) & 0xFFF]);\n')],
 'dy=y angle=interval': [('        dy = -1;\n'
                          '    } else if (PadStatus[0].stickY > 0) {\n'
                          '        dy = 1;\n'
                          '    } else {\n'
                          '        dy = 0;\n'
                          '    }\n'
                          '    WaveBGBrushY -= dy;\n',
                          '        y = -1;\n'
                          '    } else if (PadStatus[0].stickY > 0) {\n'
                          '        y = 1;\n'
                          '    } else {\n'
                          '        y = 0;\n'
                          '    }\n'
                          '    WaveBGBrushY -= y;\n'),
                         ('        angle = (i << 12) / 512;\n'
                          '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                          '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n',
                          '        interval = (i << 12) / 512;\n'
                          '        x = (s32)(WaveBGBrushHalfWidth * SinTable[interval & 0xFFF]);\n'
                          '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(interval + 0x400) & 0xFFF]);\n')],
 'dy=y angle=index': [('        dy = -1;\n'
                       '    } else if (PadStatus[0].stickY > 0) {\n'
                       '        dy = 1;\n'
                       '    } else {\n'
                       '        dy = 0;\n'
                       '    }\n'
                       '    WaveBGBrushY -= dy;\n',
                       '        y = -1;\n'
                       '    } else if (PadStatus[0].stickY > 0) {\n'
                       '        y = 1;\n'
                       '    } else {\n'
                       '        y = 0;\n'
                       '    }\n'
                       '    WaveBGBrushY -= y;\n'),
                      ('        angle = (i << 12) / 512;\n'
                       '        x = (s32)(WaveBGBrushHalfWidth * SinTable[angle & 0xFFF]);\n'
                       '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(angle + 0x400) & 0xFFF]);\n',
                       '        index = (i << 12) / 512;\n'
                       '        x = (s32)(WaveBGBrushHalfWidth * SinTable[index & 0xFFF]);\n'
                       '        y = (s32)(WaveBGBrushHalfHeight * SinTable[(index + 0x400) & 0xFFF]);\n')]}

TRIED = {'void_x_mid': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'bare_x_mid': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'void_xy_mid': "2026-12-04: 121/44 against the source's 44/0; seeded from an earlier agent's scratch file",
 'if0_report_mid': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'stub_xy_mid': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'stub_x_mid': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'stub_index_mid': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'while0_mid': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'cond_void_mid': "2026-12-04: 144/60 against the source's 44/0; seeded from an earlier agent's scratch file",
 'void_x_before': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'bare_x_before': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'void_xy_before': "2026-12-04: 121/44 against the source's 44/0; seeded from an earlier agent's scratch file",
 'if0_report_before': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'stub_xy_before': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'stub_x_before': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'stub_index_before': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'while0_before': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'cond_void_before': "2026-12-04: 185/60 against the source's 44/0; seeded from an earlier agent's scratch file",
 'void_x_after': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'bare_x_after': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'void_xy_after': "2026-12-04: 121/44 against the source's 44/0; seeded from an earlier agent's scratch file",
 'if0_report_after': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'stub_xy_after': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'stub_x_after': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'stub_index_after': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'while0_after': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'cond_void_after': "2026-12-04: 103/37 against the source's 44/0; seeded from an earlier agent's scratch file",
 'dx_eq_x': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'dx_eq_x_mid': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'new_dead_local': "2026-12-04: 109/64 against the source's 44/0; seeded from an earlier agent's scratch file",
 'dead_global_none_x_cmp': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'empty_if_x_mid': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'void_x_cast': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'void_x_lt': "2026-12-04: 139/69 against the source's 44/0; seeded from an earlier agent's scratch file",
 'void_x_plus_cx': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'cxy_two': "2026-12-04: 134/44 against the source's 44/0; seeded from an earlier agent's scratch file",
 'cxy_comma': "2026-12-04: 134/44 against the source's 44/0; seeded from an earlier agent's scratch file",
 'y_then_x': "2026-12-04: 121/44 against the source's 44/0; seeded from an earlier agent's scratch file",
 'y_only': "2026-12-04: 121/44 against the source's 44/0; seeded from an earlier agent's scratch file",
 'cy_only': "2026-12-04: 134/44 against the source's 44/0; seeded from an earlier agent's scratch file",
 'index_only': "2026-12-04: 134/44 against the source's 44/0; seeded from an earlier agent's scratch file",
 'angle_only': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'x_y_index': "2026-12-04: 134/44 against the source's 44/0; seeded from an earlier agent's scratch file",
 'a': "2026-12-04: 158/114 against the source's 44/0; seeded from an earlier agent's scratch file",
 'b': "2026-12-04: 158/114 against the source's 44/0; seeded from an earlier agent's scratch file",
 'c': "2026-12-04: 46/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'd': "2026-12-04: 158/114 against the source's 44/0; seeded from an earlier agent's scratch file",
 'e': "2026-12-04: 158/114 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'g': "2026-12-04: 46/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'h': "2026-12-04: 106/114 against the source's 44/0; seeded from an earlier agent's scratch file",
 'xy': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'noidx': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'blk': "2026-12-04: 153/72 against the source's 44/0; seeded from an earlier agent's scratch file",
 'blkidx': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'angleinl': "2026-12-04: 101/64 against the source's 44/0; seeded from an earlier agent's scratch file",
 'heightfirst': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'angle_plus': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'x_in_place': "2026-12-04: 84/39 against the source's 44/0; seeded from an earlier agent's scratch file",
 'index_x_last': "2026-12-04: 134/44 against the source's 44/0; seeded from an earlier agent's scratch file",
 'row_then_cx_row_x': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'row_then_row_x_cx': "2026-12-04: 99/34 against the source's 44/0; seeded from an earlier agent's scratch file",
 'row_then_cx_rowx': "2026-12-04: 99/34 against the source's 44/0; seeded from an earlier agent's scratch file",
 'cxrow_then_x': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'full_expr': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'full_expr2': "2026-12-04: 158/114 against the source's 44/0; seeded from an earlier agent's scratch file",
 'height_first': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'height_after_index': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'x_y_index_x2': "2026-12-04: 158/114 against the source's 44/0; seeded from an earlier agent's scratch file",
 'cell_ptr': "2026-12-04: 177/108 against the source's 44/0; seeded from an earlier agent's scratch file",
 'x_int': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'x_nocast': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'vel_first': "2026-12-04: 137/122 against the source's 44/0; seeded from an earlier agent's scratch file",
 'height_mid': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'x_s16': "2026-12-04: 355/241 against the source's 44/0; seeded from an earlier agent's scratch file",
 'x_int (2)': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'cell_idx': "2026-12-04: 177/108 against the source's 44/0; seeded from an earlier agent's scratch file",
 'cell_plus': "2026-12-04: 177/108 against the source's 44/0; seeded from an earlier agent's scratch file",
 'x_y_first_angle2': "2026-12-04: 101/64 against the source's 44/0; seeded from an earlier agent's scratch file",
 'probe_vel_diff': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'probe_idx_x_x': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'probe_two_idx': "2026-12-04: 121/44 against the source's 44/0; seeded from an earlier agent's scratch file",
 'both_cxx_row': "2026-12-04: 46/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'both_cx_x_row': "2026-12-04: 46/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'both_row_cxx': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'both_row_pcxx': "2026-12-04: 46/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'both_x_cx_row': "2026-12-04: 157/114 against the source's 44/0; seeded from an earlier agent's scratch file",
 'idx_cx_x_row': "2026-12-04: 46/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'idx_row_cx_x': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'idx_row_pcxx': "2026-12-04: 46/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'idx_x_cx_row': "2026-12-04: 157/114 against the source's 44/0; seeded from an earlier agent's scratch file",
 'idx_row_mul_cxx': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f1_f2': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f1_f3': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f1_f4': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f1_f6': "2026-12-04: 186/56 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f1_f7': "2026-12-04: 186/56 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f1_f8': "2026-12-04: 186/56 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f2_f1': "2026-12-04: 46/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f2_f3': "2026-12-04: 46/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f2_f4': "2026-12-04: 84/39 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f2_f5': "2026-12-04: 46/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f2_f6': "2026-12-04: 190/56 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f2_f7': "2026-12-04: 190/56 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f2_f8': "2026-12-04: 190/56 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f3_f1': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f3_f2': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f3_f4': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f3_f5': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f3_f6': "2026-12-04: 186/56 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f3_f7': "2026-12-04: 186/56 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f3_f8': "2026-12-04: 186/56 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f4_f1': "2026-12-04: 46/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f4_f2': "2026-12-04: 82/35 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f4_f3': "2026-12-04: 46/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f4_f5': "2026-12-04: 82/35 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f4_f6': "2026-12-04: 190/56 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f4_f7': "2026-12-04: 190/56 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f4_f8': "2026-12-04: 190/56 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f5_f1': "2026-12-04: 46/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f5_f2': "2026-12-04: 46/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f5_f3': "2026-12-04: 46/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f5_f4': "2026-12-04: 84/39 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f5_f6': "2026-12-04: 190/56 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f5_f7': "2026-12-04: 190/56 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f5_f8': "2026-12-04: 190/56 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f6_f1': "2026-12-04: 167/81 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f6_f2': "2026-12-04: 157/76 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f6_f3': "2026-12-04: 167/81 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f6_f4': "2026-12-04: 157/76 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f6_f5': "2026-12-04: 157/76 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f6_f7': "2026-12-04: 157/114 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f6_f8': "2026-12-04: 157/114 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f7_f1': "2026-12-04: 167/81 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f7_f2': "2026-12-04: 157/76 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f7_f3': "2026-12-04: 167/81 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f7_f4': "2026-12-04: 157/76 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f7_f5': "2026-12-04: 157/76 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f7_f6': "2026-12-04: 158/114 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f7_f7': "2026-12-04: 158/114 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f7_f8': "2026-12-04: 158/114 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f8_f1': "2026-12-04: 167/81 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f8_f2': "2026-12-04: 157/76 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f8_f3': "2026-12-04: 167/81 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f8_f4': "2026-12-04: 157/76 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f8_f5': "2026-12-04: 157/76 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f8_f6': "2026-12-04: 158/114 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f8_f7': "2026-12-04: 158/114 against the source's 44/0; seeded from an earlier agent's scratch file",
 'no_index_decl': "2026-12-04: did not compile against the source's 44/0; seeded from an earlier agent's scratch file",
 'dy_tern': "2026-12-04: 85/67 against the source's 44/0; seeded from an earlier agent's scratch file",
 'dx_tern': "2026-12-04: 109/64 against the source's 44/0; seeded from an earlier agent's scratch file",
 'dxdy_tern': "2026-12-04: 85/67 against the source's 44/0; seeded from an earlier agent's scratch file",
 'ring_split': "2026-12-04: 30/5 against the source's 44/0; seeded from an earlier agent's scratch file",
 'xmin_swap': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'ymin_swap': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'x center': "2026-12-04: 94/39 against the source's 44/0; seeded from an earlier agent's scratch file",
 'f (2)': "2026-12-04: 46/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'g (2)': "2026-12-04: 46/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'x+=,y+=': "2026-12-04: 130/48 against the source's 44/0; seeded from an earlier agent's scratch file",
 'y+=': "2026-12-04: 123/44 against the source's 44/0; seeded from an earlier agent's scratch file",
 'x+=': "2026-12-04: 84/39 against the source's 44/0; seeded from an earlier agent's scratch file",
 'x+= late': "2026-12-04: 134/44 against the source's 44/0; seeded from an earlier agent's scratch file",
 'ni5': "2026-12-04: 158/114 against the source's 44/0; seeded from an earlier agent's scratch file",
 'i3': "2026-12-04: 158/114 against the source's 44/0; seeded from an earlier agent's scratch file",
 'i5': "2026-12-04: 158/114 against the source's 44/0; seeded from an earlier agent's scratch file",
 'init direct': "2026-12-04: 451/287 against the source's 44/0; seeded from an earlier agent's scratch file",
 'init direct + dip block': "2026-12-04: did not compile against the source's 44/0; seeded from an earlier agent's "
                            'scratch file',
 'height first': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'init direct, height first': "2026-12-04: 451/287 against the source's 44/0; seeded from an earlier agent's scratch "
                              'file',
 'idx+cx': "2026-12-04: 158/114 against the source's 44/0; seeded from an earlier agent's scratch file",
 'x+=, cx last': "2026-12-04: 125/44 against the source's 44/0; seeded from an earlier agent's scratch file",
 'swap': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'noparen': "2026-12-04: 44/0 against the source's 44/0; seeded from an earlier agent's scratch file",
 'split1': "2026-12-04: 68/45 against the source's 44/0; seeded from an earlier agent's scratch file",
 'minus1': "2026-12-04: 77/50 against the source's 44/0; seeded from an earlier agent's scratch file",
 'minus1 x': "2026-12-04: 64/14 against the source's 44/0; seeded from an earlier agent's scratch file",
 'ang_div_i8': "2026-12-04: 143/101 against the source's 44/0",
 'ang_mul': "2026-12-04: 44/0 against the source's 44/0",
 'dy_neg': "2026-12-04: 44/3 against the source's 44/0",
 'dy_late': "2026-12-04: 44/0 against the source's 44/0",
 'phase_after_clamp': "2026-12-04: 49/6 against the source's 44/0",
 'phase_first': "2026-12-04: 53/24 against the source's 44/0",
 'phase_after_ring_center': "2026-12-04: 49/6 against the source's 44/0",
 'phase_local': "2026-12-04: 44/0 against the source's 44/0",
 'phase_local_early': "2026-12-04: 44/0 against the source's 44/0",
 'phase_mod': "2026-12-04: 60/38 against the source's 44/0",
 'phase_ring_and': "2026-12-04: 48/19 against the source's 44/0",
 'phase_nested': "2026-12-04: 45/1 against the source's 44/0; fakematch",
 'init0': "2026-12-07: 62/19 against the source's 44/0",
 'one_var': "2026-12-07: 109/64 against the source's 44/0",
 'init0_both': "2026-12-07: 75/39 against the source's 44/0",
 'y_update_in_branches': "2026-12-07: 50/6 against the source's 44/0",
 'probe_before1': "2026-12-07: 28/3 against the source's 44/0; fakematch",
 'probe_before0': "2026-12-07: 28/3 against the source's 44/0; fakematch",
 'ternY_ternX_ringinl': "2026-12-07: 67/59 against the source's 44/0",
 'ternY_ternX_ring': "2026-12-07: 85/67 against the source's 44/0",
 'ternY_signX_ringinl': "2026-12-07: 67/59 against the source's 44/0",
 'ternY_signX_ring': "2026-12-07: 85/67 against the source's 44/0",
 'ternY_x_ringinl': "2026-12-07: 77/67 against the source's 44/0",
 'ternY_x_ring': "2026-12-07: 85/67 against the source's 44/0",
 'ternY2_ternX_ringinl': "2026-12-07: 67/59 against the source's 44/0",
 'ternY2_ternX_ring': "2026-12-07: 85/67 against the source's 44/0",
 'ternY2_signX_ringinl': "2026-12-07: 67/59 against the source's 44/0",
 'ternY2_signX_ring': "2026-12-07: 85/67 against the source's 44/0",
 'ternY2_x_ringinl': "2026-12-07: 77/67 against the source's 44/0",
 'signY_ternX_ringinl': "2026-12-07: 67/59 against the source's 44/0",
 'signY_ternX_ring': "2026-12-07: 85/67 against the source's 44/0",
 'signY_signX_ringinl': "2026-12-07: 67/59 against the source's 44/0",
 'signY_signX_ring': "2026-12-07: 85/67 against the source's 44/0",
 'signY_x_ringinl': "2026-12-07: 77/67 against the source's 44/0",
 'signY_x_ring': "2026-12-07: 85/67 against the source's 44/0",
 'y_ternX_ringinl': "2026-12-07: 101/64 against the source's 44/0",
 'y_ternX_ring': "2026-12-07: 109/64 against the source's 44/0",
 'y_signX_ringinl': "2026-12-07: 101/64 against the source's 44/0",
 'y_signX_ring': "2026-12-07: 109/64 against the source's 44/0",
 'y_x_ringinl': "2026-12-07: 101/64 against the source's 44/0",
 'decl_dy0': "2026-12-07: 44/0 against the source's 44/0",
 'decl_dxdy0': "2026-12-07: 44/0 against the source's 44/0",
 'top_dy0': "2026-12-07: 44/0 against the source's 44/0",
 'dy0_before_dx': "2026-12-07: 44/0 against the source's 44/0",
 'dxdy0_before_dx': "2026-12-07: 44/0 against the source's 44/0",
 'maxzero other': "2026-12-07: 44/0 against the source's 44/0",
 'clamp sum swapped': "2026-12-07: 44/0 against the source's 44/0",
 'clamp minus parens': "2026-12-07: 44/0 against the source's 44/0",
 'clamp minus hw first': "2026-12-07: 62/33 against the source's 44/0",
 'plus1 inside': "2026-12-07: 77/50 against the source's 44/0",
 'dy=dy angle=dy': "2026-12-07: 109/64 against the source's 44/0; fakematch",
 'dy=dy angle=dx': "2026-12-07: 109/64 against the source's 44/0; fakematch",
 'dy=dy angle=interval': "2026-12-07: 109/64 against the source's 44/0; fakematch",
 'dy=dy angle=index': "2026-12-07: 134/44 against the source's 44/0; fakematch",
 'dy=dx angle=dy': "2026-12-07: 109/64 against the source's 44/0; fakematch",
 'dy=dx angle=dx': "2026-12-07: 109/64 against the source's 44/0; fakematch",
 'dy=dx angle=interval': "2026-12-07: 109/64 against the source's 44/0; fakematch",
 'dy=dx angle=index': "2026-12-07: 210/94 against the source's 44/0; fakematch",
 'dy=interval angle=angle': "2026-12-07: 109/64 against the source's 44/0; fakematch",
 'dy=interval angle=dy': "2026-12-07: 109/64 against the source's 44/0; fakematch",
 'dy=interval angle=dx': "2026-12-07: 109/64 against the source's 44/0; fakematch",
 'dy=interval angle=interval': "2026-12-07: 109/64 against the source's 44/0; fakematch",
 'dy=interval angle=index': "2026-12-07: 210/94 against the source's 44/0; fakematch",
 'dy=index angle=angle': "2026-12-07: 44/0 against the source's 44/0; fakematch",
 'dy=index angle=dy': "2026-12-07: 44/0 against the source's 44/0; fakematch",
 'dy=index angle=dx': "2026-12-07: 109/64 against the source's 44/0; fakematch",
 'dy=index angle=interval': "2026-12-07: 109/64 against the source's 44/0; fakematch",
 'dy=index angle=index': "2026-12-07: 210/94 against the source's 44/0; fakematch",
 'dy=angle angle=angle': "2026-12-07: 109/64 against the source's 44/0; fakematch",
 'dy=angle angle=dy': "2026-12-07: 44/0 against the source's 44/0; fakematch",
 'dy=angle angle=dx': "2026-12-07: 109/64 against the source's 44/0; fakematch",
 'dy=angle angle=interval': "2026-12-07: 109/64 against the source's 44/0; fakematch",
 'dy=angle angle=index': "2026-12-07: 134/44 against the source's 44/0; fakematch",
 'dy=y angle=angle': "2026-12-07: 109/64 against the source's 44/0; fakematch",
 'dy=y angle=dy': "2026-12-07: 109/64 against the source's 44/0; fakematch",
 'dy=y angle=dx': "2026-12-07: 109/64 against the source's 44/0; fakematch",
 'dy=y angle=interval': "2026-12-07: 109/64 against the source's 44/0; fakematch",
 'dy=y angle=index': "2026-12-07: 210/94 against the source's 44/0; fakematch"}
