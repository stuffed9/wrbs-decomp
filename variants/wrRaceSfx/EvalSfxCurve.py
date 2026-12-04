# Spellings tried on wrRaceSfx:EvalSfxCurve, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'inner decls': [('    s32 x0;\n    s32 x1;\n    s32 y0;\n    s32 y1;\n', ''),
                 ('        if (x < points[i + 1].x) {\n',
                  '        if (x < points[i + 1].x) {\n'
                  '            s32 x0;\n'
                  '            s32 x1;\n'
                  '            s32 y0;\n'
                  '            s32 y1;\n'
                  '\n')],
 'inner init': [('    s32 x0;\n    s32 x1;\n    s32 y0;\n    s32 y1;\n', ''),
                ('        if (x < points[i + 1].x) {\n',
                 '        if (x < points[i + 1].x) {\n'
                 '            s32 x0 = points[i].x;\n'
                 '            s32 x1 = points[i + 1].x;\n'
                 '            s32 y0 = points[i].yAndMode & 0x0FFFFFFF;\n'
                 '            s32 y1 = points[i + 1].yAndMode & 0x0FFFFFFF;\n'
                 '\n'),
                ('            x0 = points[i].x;\n'
                 '            x1 = points[i + 1].x;\n'
                 '            y0 = points[i].yAndMode & 0x0FFFFFFF;\n'
                 '            y1 = points[i + 1].yAndMode & 0x0FFFFFFF;\n',
                 '')],
 'inner init, x u32 param': [('    s32 x0;\n    s32 x1;\n    s32 y0;\n    s32 y1;\n', ''),
                             ('        if (x < points[i + 1].x) {\n',
                              '        if (x < points[i + 1].x) {\n'
                              '            s32 x0 = points[i].x;\n'
                              '            s32 x1 = points[i + 1].x;\n'
                              '            s32 y0 = points[i].yAndMode & 0x0FFFFFFF;\n'
                              '            s32 y1 = points[i + 1].yAndMode & 0x0FFFFFFF;\n'
                              '\n'),
                             ('            x0 = points[i].x;\n'
                              '            x1 = points[i + 1].x;\n'
                              '            y0 = points[i].yAndMode & 0x0FFFFFFF;\n'
                              '            y1 = points[i + 1].yAndMode & 0x0FFFFFFF;\n',
                              ''),
                             ('u32 EvalSfxCurve(SfxCurve* curve, s32 x) {',
                              'u32 EvalSfxCurve(SfxCurve* curve, u32 x) {')],
 'local x at 0': [('u32 EvalSfxCurve(SfxCurve* curve, s32 x) {\n', 'u32 EvalSfxCurve(SfxCurve* curve, s32 input) {\n'),
                  ('    u32 n = curve->numPoints;\n'
                   '    u32 i;\n'
                   '    SfxCurvePoint* points = curve->points;\n'
                   '    s32 x0;\n'
                   '    s32 x1;\n'
                   '    s32 y0;\n'
                   '    s32 y1;\n',
                   '    s32 x = input;\n'
                   '    u32 n = curve->numPoints;\n'
                   '    u32 i;\n'
                   '    SfxCurvePoint* points = curve->points;\n'
                   '    s32 x0;\n'
                   '    s32 x1;\n'
                   '    s32 y0;\n'
                   '    s32 y1;\n')],
 'local x at 1': [('u32 EvalSfxCurve(SfxCurve* curve, s32 x) {\n', 'u32 EvalSfxCurve(SfxCurve* curve, s32 input) {\n'),
                  ('    u32 n = curve->numPoints;\n'
                   '    u32 i;\n'
                   '    SfxCurvePoint* points = curve->points;\n'
                   '    s32 x0;\n'
                   '    s32 x1;\n'
                   '    s32 y0;\n'
                   '    s32 y1;\n',
                   '    u32 n = curve->numPoints;\n'
                   '    s32 x = input;\n'
                   '    u32 i;\n'
                   '    SfxCurvePoint* points = curve->points;\n'
                   '    s32 x0;\n'
                   '    s32 x1;\n'
                   '    s32 y0;\n'
                   '    s32 y1;\n')],
 'local x at 2': [('u32 EvalSfxCurve(SfxCurve* curve, s32 x) {\n', 'u32 EvalSfxCurve(SfxCurve* curve, s32 input) {\n'),
                  ('    u32 n = curve->numPoints;\n'
                   '    u32 i;\n'
                   '    SfxCurvePoint* points = curve->points;\n'
                   '    s32 x0;\n'
                   '    s32 x1;\n'
                   '    s32 y0;\n'
                   '    s32 y1;\n',
                   '    u32 n = curve->numPoints;\n'
                   '    u32 i;\n'
                   '    s32 x = input;\n'
                   '    SfxCurvePoint* points = curve->points;\n'
                   '    s32 x0;\n'
                   '    s32 x1;\n'
                   '    s32 y0;\n'
                   '    s32 y1;\n')],
 'local x at 3': [('u32 EvalSfxCurve(SfxCurve* curve, s32 x) {\n', 'u32 EvalSfxCurve(SfxCurve* curve, s32 input) {\n'),
                  ('    u32 n = curve->numPoints;\n'
                   '    u32 i;\n'
                   '    SfxCurvePoint* points = curve->points;\n'
                   '    s32 x0;\n'
                   '    s32 x1;\n'
                   '    s32 y0;\n'
                   '    s32 y1;\n',
                   '    u32 n = curve->numPoints;\n'
                   '    u32 i;\n'
                   '    SfxCurvePoint* points = curve->points;\n'
                   '    s32 x = input;\n'
                   '    s32 x0;\n'
                   '    s32 x1;\n'
                   '    s32 y0;\n'
                   '    s32 y1;\n')],
 'local x at 4': [('u32 EvalSfxCurve(SfxCurve* curve, s32 x) {\n', 'u32 EvalSfxCurve(SfxCurve* curve, s32 input) {\n'),
                  ('    u32 n = curve->numPoints;\n'
                   '    u32 i;\n'
                   '    SfxCurvePoint* points = curve->points;\n'
                   '    s32 x0;\n'
                   '    s32 x1;\n'
                   '    s32 y0;\n'
                   '    s32 y1;\n',
                   '    u32 n = curve->numPoints;\n'
                   '    u32 i;\n'
                   '    SfxCurvePoint* points = curve->points;\n'
                   '    s32 x0;\n'
                   '    s32 x = input;\n'
                   '    s32 x1;\n'
                   '    s32 y0;\n'
                   '    s32 y1;\n')],
 'local x at 5': [('u32 EvalSfxCurve(SfxCurve* curve, s32 x) {\n', 'u32 EvalSfxCurve(SfxCurve* curve, s32 input) {\n'),
                  ('    u32 n = curve->numPoints;\n'
                   '    u32 i;\n'
                   '    SfxCurvePoint* points = curve->points;\n'
                   '    s32 x0;\n'
                   '    s32 x1;\n'
                   '    s32 y0;\n'
                   '    s32 y1;\n',
                   '    u32 n = curve->numPoints;\n'
                   '    u32 i;\n'
                   '    SfxCurvePoint* points = curve->points;\n'
                   '    s32 x0;\n'
                   '    s32 x1;\n'
                   '    s32 x = input;\n'
                   '    s32 y0;\n'
                   '    s32 y1;\n')],
 'local x at 6': [('u32 EvalSfxCurve(SfxCurve* curve, s32 x) {\n', 'u32 EvalSfxCurve(SfxCurve* curve, s32 input) {\n'),
                  ('    u32 n = curve->numPoints;\n'
                   '    u32 i;\n'
                   '    SfxCurvePoint* points = curve->points;\n'
                   '    s32 x0;\n'
                   '    s32 x1;\n'
                   '    s32 y0;\n'
                   '    s32 y1;\n',
                   '    u32 n = curve->numPoints;\n'
                   '    u32 i;\n'
                   '    SfxCurvePoint* points = curve->points;\n'
                   '    s32 x0;\n'
                   '    s32 x1;\n'
                   '    s32 y0;\n'
                   '    s32 x = input;\n'
                   '    s32 y1;\n')],
 'local x at 7': [('u32 EvalSfxCurve(SfxCurve* curve, s32 x) {\n', 'u32 EvalSfxCurve(SfxCurve* curve, s32 input) {\n'),
                  ('    u32 n = curve->numPoints;\n'
                   '    u32 i;\n'
                   '    SfxCurvePoint* points = curve->points;\n'
                   '    s32 x0;\n'
                   '    s32 x1;\n'
                   '    s32 y0;\n'
                   '    s32 y1;\n',
                   '    u32 n = curve->numPoints;\n'
                   '    u32 i;\n'
                   '    SfxCurvePoint* points = curve->points;\n'
                   '    s32 x0;\n'
                   '    s32 x1;\n'
                   '    s32 y0;\n'
                   '    s32 y1;\n'
                   '    s32 x = input;\n')],
 'swap mul': [('                return y0 + (((y1 - y0) * SineTableQ16[(x << 10) / (x1 - x0)]) >> 16);\n',
               '                return y0 + ((SineTableQ16[(x << 10) / (x1 - x0)] * (y1 - y0)) >> 16);\n')],
 'x*1024': [('                return y0 + (((y1 - y0) * SineTableQ16[(x << 10) / (x1 - x0)]) >> 16);\n',
             '                return y0 + (((y1 - y0) * SineTableQ16[(x * 1024) / (x1 - x0)]) >> 16);\n')],
 'swap add': [('                return y0 + (((y1 - y0) * SineTableQ16[(x << 10) / (x1 - x0)]) >> 16);\n',
               '                return (((y1 - y0) * SineTableQ16[(x << 10) / (x1 - x0)]) >> 16) + y0;\n')],
 'ptr table': [('                return y0 + (((y1 - y0) * SineTableQ16[(x << 10) / (x1 - x0)]) >> 16);\n',
                '                return y0 + (((y1 - y0) * *(SineTableQ16 + (x << 10) / (x1 - x0))) >> 16);\n')],
 'both x*1024': [('                return y0 + (((y1 - y0) * SineTableQ16[(x << 10) / (x1 - x0)]) >> 16);\n',
                  '                return y0 + (((y1 - y0) * SineTableQ16[(x * 1024) / (x1 - x0)]) >> 16);\n'),
                 ('                return y1 - (((y1 - y0) * SineTableQ16[(x << 10) / (x1 - x0) + 1024]) >> 16);\n',
                  '                return y1 - (((y1 - y0) * SineTableQ16[(x * 1024) / (x1 - x0) + 1024]) >> 16);\n')],
 '/ 65536': [('                return y0 + (((y1 - y0) * SineTableQ16[(x << 10) / (x1 - x0)]) >> 16);\n',
              '                return y0 + ((y1 - y0) * SineTableQ16[(x << 10) / (x1 - x0)]) / 65536;\n')]}

TRIED = {'inner decls': "2026-12-04: 13/0 against the source's 13/0; seeded from an earlier agent's scratch file",
 'inner init': "2026-12-04: 13/0 against the source's 13/0; seeded from an earlier agent's scratch file",
 'inner init, x u32 param': "2026-12-04: 16/3 against the source's 13/0; seeded from an earlier agent's scratch file",
 'local x at 0': "2026-12-04: 40/0 against the source's 13/0; seeded from an earlier agent's scratch file",
 'local x at 1': "2026-12-04: 40/0 against the source's 13/0; seeded from an earlier agent's scratch file",
 'local x at 2': "2026-12-04: 40/0 against the source's 13/0; seeded from an earlier agent's scratch file",
 'local x at 3': "2026-12-04: 40/0 against the source's 13/0; seeded from an earlier agent's scratch file",
 'local x at 4': "2026-12-04: 40/0 against the source's 13/0; seeded from an earlier agent's scratch file",
 'local x at 5': "2026-12-04: 40/0 against the source's 13/0; seeded from an earlier agent's scratch file",
 'local x at 6': "2026-12-04: 13/0 against the source's 13/0; seeded from an earlier agent's scratch file",
 'local x at 7': "2026-12-04: 13/0 against the source's 13/0; seeded from an earlier agent's scratch file",
 'swap mul': "2026-12-04: 13/0 against the source's 13/0; seeded from an earlier agent's scratch file",
 'x*1024': "2026-12-04: 13/0 against the source's 13/0; seeded from an earlier agent's scratch file",
 'swap add': "2026-12-04: 13/0 against the source's 13/0; seeded from an earlier agent's scratch file",
 'ptr table': "2026-12-04: 13/0 against the source's 13/0; seeded from an earlier agent's scratch file",
 'both x*1024': "2026-12-04: 13/0 against the source's 13/0; seeded from an earlier agent's scratch file",
 '/ 65536': "2026-12-04: 14/1 against the source's 13/0; seeded from an earlier agent's scratch file"}
