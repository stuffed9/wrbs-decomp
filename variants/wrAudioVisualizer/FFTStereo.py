# Spellings tried on wrAudioVisualizer:FFTStereo, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'temp_in_if': [('    FFTComplex temp;\n', ''),
                ('        if (table[i]) {\n            temp',
                 '        if (table[i]) {\n            FFTComplex temp;\n\n            temp')],
 'temp_last': [('    FFTComplex temp;\n', ''), ('    s32 le;\n', '    s32 le;\n    FFTComplex temp;\n')],
 'temp_after_i': [('    FFTComplex temp;\n', ''), ('    int i;\n', '    int i;\n    FFTComplex temp;\n')],
 'inplace': [('                    FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);\n',
              '                    FFTComplex* a = &data[j][c];\n'
              '                    FFTComplex* b = &data[j + le][c];\n'
              '\n'
              '                    temp.re = w.re * b->re - w.im * b->im;\n'
              '                    temp.im = w.re * b->im + w.im * b->re;\n'
              '                    b->re = a->re - temp.re;\n'
              '                    b->im = a->im - temp.im;\n'
              '                    a->re += temp.re;\n'
              '                    a->im += temp.im;\n')],
 'inplace2': [('                    FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);\n',
               '                    temp.re = w.re * data[j + le][c].re - w.im * data[j + le][c].im;\n'
               '                    temp.im = w.re * data[j + le][c].im + w.im * data[j + le][c].re;\n'
               '                    data[j + le][c].re = data[j][c].re - temp.re;\n'
               '                    data[j + le][c].im = data[j][c].im - temp.im;\n'
               '                    data[j][c].re += temp.re;\n'
               '                    data[j][c].im += temp.im;\n')],
 'w_top_after': [('        FFTComplex step;\n        FFTComplex w;\n', ''),
                 ('    f32 toSinIdx = 4096.0f / (2.0f * Pi);\n',
                  '    f32 toSinIdx = 4096.0f / (2.0f * Pi);\n    FFTComplex step;\n    FFTComplex w;\n')],
 'w_top_before': [('        FFTComplex step;\n        FFTComplex w;\n', ''),
                  ('    f32 toSinIdx = 4096.0f / (2.0f * Pi);\n',
                   '    FFTComplex step;\n    FFTComplex w;\n    f32 toSinIdx = 4096.0f / (2.0f * Pi);\n')],
 'w_only_top': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex step;\n'),
                ('    f32 toSinIdx = 4096.0f / (2.0f * Pi);\n',
                 '    f32 toSinIdx = 4096.0f / (2.0f * Pi);\n    FFTComplex w;\n')],
 'w_only_top_before': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex step;\n'),
                       ('    f32 toSinIdx = 4096.0f / (2.0f * Pi);\n',
                        '    FFTComplex w;\n    f32 toSinIdx = 4096.0f / (2.0f * Pi);\n')],
 'w_first_top': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex step;\n'),
                 ('    FFTComplex temp;\n', '    FFTComplex w;\n    FFTComplex temp;\n')],
 'blocktemps': [('            temp = data[i][0];\n'
                 '            data[i][0] = data[table[i]][0];\n'
                 '            data[table[i]][0] = temp;\n'
                 '            temp = data[i][1];\n'
                 '            data[i][1] = data[table[i]][1];\n'
                 '            data[table[i]][1] = temp;\n',
                 '            {\n'
                 '                FFTComplex t = data[i][0];\n'
                 '                data[i][0] = data[table[i]][0];\n'
                 '                data[table[i]][0] = t;\n'
                 '            }\n'
                 '            {\n'
                 '                FFTComplex t = data[i][1];\n'
                 '                data[i][1] = data[table[i]][1];\n'
                 '                data[table[i]][1] = t;\n'
                 '            }\n'),
                ('    FFTComplex temp;\n', '')],
 'blocktemps_wtop': [('            temp = data[i][0];\n'
                      '            data[i][0] = data[table[i]][0];\n'
                      '            data[table[i]][0] = temp;\n'
                      '            temp = data[i][1];\n'
                      '            data[i][1] = data[table[i]][1];\n'
                      '            data[table[i]][1] = temp;\n',
                      '            {\n'
                      '                FFTComplex t = data[i][0];\n'
                      '                data[i][0] = data[table[i]][0];\n'
                      '                data[table[i]][0] = t;\n'
                      '            }\n'
                      '            {\n'
                      '                FFTComplex t = data[i][1];\n'
                      '                data[i][1] = data[table[i]][1];\n'
                      '                data[table[i]][1] = t;\n'
                      '            }\n'),
                     ('    FFTComplex temp;\n', ''),
                     ('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex step;\n'),
                     ('    f32 toSinIdx = 4096.0f / (2.0f * Pi);\n',
                      '    f32 toSinIdx = 4096.0f / (2.0f * Pi);\n    FFTComplex w;\n')],
 'mul_temp': [('            FFTComplexMul(&w, &step);\n',
               '            temp.re = w.re * step.re - w.im * step.im;\n'
               '            temp.im = w.re * step.im + w.im * step.re;\n'
               '            w = temp;\n')],
 'mul_temp2': [('            FFTComplexMul(&w, &step);\n',
                '            temp.im = w.re * step.im + w.im * step.re;\n'
                '            temp.re = w.re * step.re - w.im * step.im;\n'
                '            w = temp;\n')],
 'mul_temp3': [('            FFTComplexMul(&w, &step);\n',
                '            temp = w;\n'
                '            w.re = temp.re * step.re - temp.im * step.im;\n'
                '            w.im = temp.re * step.im + temp.im * step.re;\n')],
 'mul_temp4': [('            FFTComplexMul(&w, &step);\n',
                '            temp.re = w.re;\n'
                '            w.re = w.re * step.re - w.im * step.im;\n'
                '            w.im = temp.re * step.im + w.im * step.re;\n')],
 'swap_inline': [('            temp = data[i][0];\n'
                  '            data[i][0] = data[table[i]][0];\n'
                  '            data[table[i]][0] = temp;\n'
                  '            temp = data[i][1];\n'
                  '            data[i][1] = data[table[i]][1];\n'
                  '            data[table[i]][1] = temp;\n',
                  '            FFTSwap(&data[i][0], &data[table[i]][0]);\n'
                  '            FFTSwap(&data[i][1], &data[table[i]][1]);\n'),
                 ('    FFTComplex temp;\n', ''),
                 ('void FFTStereo(FFTStereoSample* data, s32* table, s32 n) {\n',
                  'static void FFTSwap(FFTComplex* a, FFTComplex* b) {\n'
                  '    FFTComplex t = *a;\n'
                  '    *a = *b;\n'
                  '    *b = t;\n'
                  '}\n'
                  '\n'
                  'void FFTStereo(FFTStereoSample* data, s32* table, s32 n) {\n')],
 'swap_inline_t': [('            temp = data[i][0];\n'
                    '            data[i][0] = data[table[i]][0];\n'
                    '            data[table[i]][0] = temp;\n'
                    '            temp = data[i][1];\n'
                    '            data[i][1] = data[table[i]][1];\n'
                    '            data[table[i]][1] = temp;\n',
                    '            FFTSwap(&data[i][0], &data[table[i]][0]);\n'
                    '            FFTSwap(&data[i][1], &data[table[i]][1]);\n'),
                   ('    FFTComplex temp;\n', ''),
                   ('void FFTStereo(FFTStereoSample* data, s32* table, s32 n) {\n',
                    'static void FFTSwap(FFTComplex* a, FFTComplex* b) {\n'
                    '    FFTComplex t;\n'
                    '    t = *a;\n'
                    '    *a = *b;\n'
                    '    *b = t;\n'
                    '}\n'
                    '\n'
                    'void FFTStereo(FFTStereoSample* data, s32* table, s32 n) {\n')]}

TRIED = {'temp_in_if': "2026-12-04: 66/4 against the source's 66/4; seeded from an earlier agent's scratch file",
 'temp_last': "2026-12-04: 66/4 against the source's 66/4; seeded from an earlier agent's scratch file",
 'temp_after_i': "2026-12-04: 66/4 against the source's 66/4; seeded from an earlier agent's scratch file",
 'inplace': "2026-12-04: 103/37 against the source's 66/4; seeded from an earlier agent's scratch file",
 'inplace2': "2026-12-04: 95/37 against the source's 66/4; seeded from an earlier agent's scratch file",
 'w_top_after': "2026-12-04: 66/4 against the source's 66/4; seeded from an earlier agent's scratch file",
 'w_top_before': "2026-12-04: 66/4 against the source's 66/4; seeded from an earlier agent's scratch file",
 'w_only_top': "2026-12-04: 66/4 against the source's 66/4; seeded from an earlier agent's scratch file",
 'w_only_top_before': "2026-12-04: 66/4 against the source's 66/4; seeded from an earlier agent's scratch file",
 'w_first_top': "2026-12-04: 66/4 against the source's 66/4; seeded from an earlier agent's scratch file",
 'blocktemps': "2026-12-04: 70/8 against the source's 66/4; seeded from an earlier agent's scratch file",
 'blocktemps_wtop': "2026-12-04: 70/8 against the source's 66/4; seeded from an earlier agent's scratch file",
 'mul_temp': "2026-12-04: 103/53 against the source's 66/4; seeded from an earlier agent's scratch file",
 'mul_temp2': "2026-12-04: 103/53 against the source's 66/4; seeded from an earlier agent's scratch file",
 'mul_temp3': "2026-12-04: 100/49 against the source's 66/4; seeded from an earlier agent's scratch file",
 'mul_temp4': "2026-12-04: 87/31 against the source's 66/4; seeded from an earlier agent's scratch file",
 'swap_inline': "2026-12-04: 99/19 against the source's 66/4; seeded from an earlier agent's scratch file",
 'swap_inline_t': "2026-12-04: 99/19 against the source's 66/4; seeded from an earlier agent's scratch file"}
