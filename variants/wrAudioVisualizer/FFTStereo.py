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
                    'void FFTStereo(FFTStereoSample* data, s32* table, s32 n) {\n')],
 'mul_re_temp': [('    f32 im = a->re * b->im + a->im * b->re;\n'
                  '    a->re = a->re * b->re - a->im * b->im;\n'
                  '    a->im = im;',
                  '    f32 re = a->re * b->re - a->im * b->im;\n'
                  '    a->im = a->re * b->im + a->im * b->re;\n'
                  '    a->re = re;')],
 'mul_struct_temp': [('    f32 im = a->re * b->im + a->im * b->re;\n'
                      '    a->re = a->re * b->re - a->im * b->im;\n'
                      '    a->im = im;',
                      '    FFTComplex t;\n'
                      '    t.re = a->re * b->re - a->im * b->im;\n'
                      '    t.im = a->re * b->im + a->im * b->re;\n'
                      '    *a = t;')],
 'mul_struct_temp_im_first': [('    f32 im = a->re * b->im + a->im * b->re;\n'
                               '    a->re = a->re * b->re - a->im * b->im;\n'
                               '    a->im = im;',
                               '    FFTComplex t;\n'
                               '    t.im = a->re * b->im + a->im * b->re;\n'
                               '    t.re = a->re * b->re - a->im * b->im;\n'
                               '    *a = t;')],
 'mul_both_locals': [('    f32 im = a->re * b->im + a->im * b->re;\n'
                      '    a->re = a->re * b->re - a->im * b->im;\n'
                      '    a->im = im;',
                      '    f32 re = a->re * b->re - a->im * b->im;\n'
                      '    f32 im = a->re * b->im + a->im * b->re;\n'
                      '    a->re = re;\n'
                      '    a->im = im;')],
 'temp_as_w': [('        FFTComplex w;\n', ''),
               ('        w.re = 1.0f;\n        w.im = 0.0f;', '        temp.re = 1.0f;\n        temp.im = 0.0f;'),
               ('&data[j + le][c], w.re, w.im);', '&data[j + le][c], temp.re, temp.im);'),
               ('FFTComplexMul(&w, &step);', 'FFTComplexMul(&temp, &step);')],
 'temp_as_step': [('        FFTComplex step;\n', ''),
                  ('step.re = SinTable', 'temp.re = SinTable'),
                  ('step.im = -SinTable', 'temp.im = -SinTable'),
                  ('FFTComplexMul(&w, &step);', 'FFTComplexMul(&w, &temp);')],
 'angle_reuse': [('            FFTComplexMul(&w, &step);',
                  '            angle = w.re * step.im + w.im * step.re;\n'
                  '            w.re = w.re * step.re - w.im * step.im;\n'
                  '            w.im = angle;')],
 'angle_reuse_re': [('            FFTComplexMul(&w, &step);',
                     '            angle = w.re * step.re - w.im * step.im;\n'
                     '            w.im = w.re * step.im + w.im * step.re;\n'
                     '            w.re = angle;')],
 'bf_by_value': [('static void FFTButterfly(FFTComplex* a, FFTComplex* b, f32 wRe, f32 wIm) {\n'
                  '    FFTComplex t;\n'
                  '    t.re = wRe * b->re - wIm * b->im;\n'
                  '    t.im = wRe * b->im + wIm * b->re;',
                  'static void FFTButterfly(FFTComplex* a, FFTComplex* b, FFTComplex w) {\n'
                  '    FFTComplex t;\n'
                  '    t.re = w.re * b->re - w.im * b->im;\n'
                  '    t.im = w.re * b->im + w.im * b->re;'),
                 ('&data[j + le][c], w.re, w.im);', '&data[j + le][c], w);')],
 'bf_by_ptr': [('static void FFTButterfly(FFTComplex* a, FFTComplex* b, f32 wRe, f32 wIm) {\n'
                '    FFTComplex t;\n'
                '    t.re = wRe * b->re - wIm * b->im;\n'
                '    t.im = wRe * b->im + wIm * b->re;',
                'static void FFTButterfly(FFTComplex* a, FFTComplex* b, FFTComplex* w) {\n'
                '    FFTComplex t;\n'
                '    t.re = w->re * b->re - w->im * b->im;\n'
                '    t.im = w->re * b->im + w->im * b->re;'),
               ('&data[j + le][c], w.re, w.im);', '&data[j + le][c], &w);')],
 'after m loop: w': [('#include <wr/wrSound.h>\n', '#include <wr/wrSound.h>\n#include <wr/debugprint.h>\n'),
                     ('            FFTComplexMul(&w, &step);\n        }\n',
                      '            FFTComplexMul(&w, &step);\n'
                      '        }\n'
                      '        DEBUG_PRINT("w %f %f\\n", w.re, w.im);\n')],
 'after mul: w': [('#include <wr/wrSound.h>\n', '#include <wr/wrSound.h>\n#include <wr/debugprint.h>\n'),
                  ('            FFTComplexMul(&w, &step);\n',
                   '            FFTComplexMul(&w, &step);\n            DEBUG_PRINT("w %f %f\\n", w.re, w.im);\n')],
 'after w init: w': [('#include <wr/wrSound.h>\n', '#include <wr/wrSound.h>\n#include <wr/debugprint.h>\n'),
                     ('        w.re = 1.0f;\n        w.im = 0.0f;\n',
                      '        w.re = 1.0f;\n        w.im = 0.0f;\n        DEBUG_PRINT("w %f %f\\n", w.re, w.im);\n')],
 'before mul: w': [('#include <wr/wrSound.h>\n', '#include <wr/wrSound.h>\n#include <wr/debugprint.h>\n'),
                   ('            FFTComplexMul(&w, &step);\n',
                    '            DEBUG_PRINT("w %f %f\\n", w.re, w.im);\n            FFTComplexMul(&w, &step);\n')],
 'after m loop: w.re': [('#include <wr/wrSound.h>\n', '#include <wr/wrSound.h>\n#include <wr/debugprint.h>\n'),
                        ('            FFTComplexMul(&w, &step);\n        }\n',
                         '            FFTComplexMul(&w, &step);\n        }\n        DEBUG_PRINT("w %f\\n", w.re);\n')],
 'after mul: w.re': [('#include <wr/wrSound.h>\n', '#include <wr/wrSound.h>\n#include <wr/debugprint.h>\n'),
                     ('            FFTComplexMul(&w, &step);\n',
                      '            FFTComplexMul(&w, &step);\n            DEBUG_PRINT("w %f\\n", w.re);\n')],
 'after w init: w.re': [('#include <wr/wrSound.h>\n', '#include <wr/wrSound.h>\n#include <wr/debugprint.h>\n'),
                        ('        w.re = 1.0f;\n        w.im = 0.0f;\n',
                         '        w.re = 1.0f;\n        w.im = 0.0f;\n        DEBUG_PRINT("w %f\\n", w.re);\n')],
 'before mul: w.re': [('#include <wr/wrSound.h>\n', '#include <wr/wrSound.h>\n#include <wr/debugprint.h>\n'),
                      ('            FFTComplexMul(&w, &step);\n',
                       '            DEBUG_PRINT("w %f\\n", w.re);\n            FFTComplexMul(&w, &step);\n')],
 'after m loop: w.im': [('#include <wr/wrSound.h>\n', '#include <wr/wrSound.h>\n#include <wr/debugprint.h>\n'),
                        ('            FFTComplexMul(&w, &step);\n        }\n',
                         '            FFTComplexMul(&w, &step);\n        }\n        DEBUG_PRINT("w %f\\n", w.im);\n')],
 'after mul: w.im': [('#include <wr/wrSound.h>\n', '#include <wr/wrSound.h>\n#include <wr/debugprint.h>\n'),
                     ('            FFTComplexMul(&w, &step);\n',
                      '            FFTComplexMul(&w, &step);\n            DEBUG_PRINT("w %f\\n", w.im);\n')],
 'after w init: w.im': [('#include <wr/wrSound.h>\n', '#include <wr/wrSound.h>\n#include <wr/debugprint.h>\n'),
                        ('        w.re = 1.0f;\n        w.im = 0.0f;\n',
                         '        w.re = 1.0f;\n        w.im = 0.0f;\n        DEBUG_PRINT("w %f\\n", w.im);\n')],
 'before mul: w.im': [('#include <wr/wrSound.h>\n', '#include <wr/wrSound.h>\n#include <wr/debugprint.h>\n'),
                      ('            FFTComplexMul(&w, &step);\n',
                       '            DEBUG_PRINT("w %f\\n", w.im);\n            FFTComplexMul(&w, &step);\n')],
 'after m loop: step': [('#include <wr/wrSound.h>\n', '#include <wr/wrSound.h>\n#include <wr/debugprint.h>\n'),
                        ('            FFTComplexMul(&w, &step);\n        }\n',
                         '            FFTComplexMul(&w, &step);\n'
                         '        }\n'
                         '        DEBUG_PRINT("step %f %f\\n", step.re, step.im);\n')],
 'after mul: step': [('#include <wr/wrSound.h>\n', '#include <wr/wrSound.h>\n#include <wr/debugprint.h>\n'),
                     ('            FFTComplexMul(&w, &step);\n',
                      '            FFTComplexMul(&w, &step);\n'
                      '            DEBUG_PRINT("step %f %f\\n", step.re, step.im);\n')],
 'after w init: step': [('#include <wr/wrSound.h>\n', '#include <wr/wrSound.h>\n#include <wr/debugprint.h>\n'),
                        ('        w.re = 1.0f;\n        w.im = 0.0f;\n',
                         '        w.re = 1.0f;\n'
                         '        w.im = 0.0f;\n'
                         '        DEBUG_PRINT("step %f %f\\n", step.re, step.im);\n')],
 'before mul: step': [('#include <wr/wrSound.h>\n', '#include <wr/wrSound.h>\n#include <wr/debugprint.h>\n'),
                      ('            FFTComplexMul(&w, &step);\n',
                       '            DEBUG_PRINT("step %f %f\\n", step.re, step.im);\n'
                       '            FFTComplexMul(&w, &step);\n')],
 'after m loop: angle': [('#include <wr/wrSound.h>\n', '#include <wr/wrSound.h>\n#include <wr/debugprint.h>\n'),
                         ('            FFTComplexMul(&w, &step);\n        }\n',
                          '            FFTComplexMul(&w, &step);\n'
                          '        }\n'
                          '        DEBUG_PRINT("angle %f\\n", angle);\n')],
 'after mul: angle': [('#include <wr/wrSound.h>\n', '#include <wr/wrSound.h>\n#include <wr/debugprint.h>\n'),
                      ('            FFTComplexMul(&w, &step);\n',
                       '            FFTComplexMul(&w, &step);\n            DEBUG_PRINT("angle %f\\n", angle);\n')],
 'after w init: angle': [('#include <wr/wrSound.h>\n', '#include <wr/wrSound.h>\n#include <wr/debugprint.h>\n'),
                         ('        w.re = 1.0f;\n        w.im = 0.0f;\n',
                          '        w.re = 1.0f;\n        w.im = 0.0f;\n        DEBUG_PRINT("angle %f\\n", angle);\n')],
 'before mul: angle': [('#include <wr/wrSound.h>\n', '#include <wr/wrSound.h>\n#include <wr/debugprint.h>\n'),
                       ('            FFTComplexMul(&w, &step);\n',
                        '            DEBUG_PRINT("angle %f\\n", angle);\n            FFTComplexMul(&w, &step);\n')],
 'after m loop: le': [('#include <wr/wrSound.h>\n', '#include <wr/wrSound.h>\n#include <wr/debugprint.h>\n'),
                      ('            FFTComplexMul(&w, &step);\n        }\n',
                       '            FFTComplexMul(&w, &step);\n        }\n        DEBUG_PRINT("le %d\\n", le);\n')],
 'after mul: le': [('#include <wr/wrSound.h>\n', '#include <wr/wrSound.h>\n#include <wr/debugprint.h>\n'),
                   ('            FFTComplexMul(&w, &step);\n',
                    '            FFTComplexMul(&w, &step);\n            DEBUG_PRINT("le %d\\n", le);\n')],
 'after w init: le': [('#include <wr/wrSound.h>\n', '#include <wr/wrSound.h>\n#include <wr/debugprint.h>\n'),
                      ('        w.re = 1.0f;\n        w.im = 0.0f;\n',
                       '        w.re = 1.0f;\n        w.im = 0.0f;\n        DEBUG_PRINT("le %d\\n", le);\n')],
 'before mul: le': [('#include <wr/wrSound.h>\n', '#include <wr/wrSound.h>\n#include <wr/debugprint.h>\n'),
                    ('            FFTComplexMul(&w, &step);\n',
                     '            DEBUG_PRINT("le %d\\n", le);\n            FFTComplexMul(&w, &step);\n')],
 'after m loop: toSinIdx': [('#include <wr/wrSound.h>\n', '#include <wr/wrSound.h>\n#include <wr/debugprint.h>\n'),
                            ('            FFTComplexMul(&w, &step);\n        }\n',
                             '            FFTComplexMul(&w, &step);\n'
                             '        }\n'
                             '        DEBUG_PRINT("%f\\n", toSinIdx);\n')],
 'after mul: toSinIdx': [('#include <wr/wrSound.h>\n', '#include <wr/wrSound.h>\n#include <wr/debugprint.h>\n'),
                         ('            FFTComplexMul(&w, &step);\n',
                          '            FFTComplexMul(&w, &step);\n            DEBUG_PRINT("%f\\n", toSinIdx);\n')],
 'after w init: toSinIdx': [('#include <wr/wrSound.h>\n', '#include <wr/wrSound.h>\n#include <wr/debugprint.h>\n'),
                            ('        w.re = 1.0f;\n        w.im = 0.0f;\n',
                             '        w.re = 1.0f;\n        w.im = 0.0f;\n        DEBUG_PRINT("%f\\n", toSinIdx);\n')],
 'before mul: toSinIdx': [('#include <wr/wrSound.h>\n', '#include <wr/wrSound.h>\n#include <wr/debugprint.h>\n'),
                          ('            FFTComplexMul(&w, &step);\n',
                           '            DEBUG_PRINT("%f\\n", toSinIdx);\n            FFTComplexMul(&w, &step);\n')],
 'after m loop: angle toSinIdx': [('#include <wr/wrSound.h>\n',
                                   '#include <wr/wrSound.h>\n#include <wr/debugprint.h>\n'),
                                  ('            FFTComplexMul(&w, &step);\n        }\n',
                                   '            FFTComplexMul(&w, &step);\n'
                                   '        }\n'
                                   '        DEBUG_PRINT("%f\\n", angle * toSinIdx);\n')],
 'after mul: angle toSinIdx': [('#include <wr/wrSound.h>\n', '#include <wr/wrSound.h>\n#include <wr/debugprint.h>\n'),
                               ('            FFTComplexMul(&w, &step);\n',
                                '            FFTComplexMul(&w, &step);\n'
                                '            DEBUG_PRINT("%f\\n", angle * toSinIdx);\n')],
 'after w init: angle toSinIdx': [('#include <wr/wrSound.h>\n',
                                   '#include <wr/wrSound.h>\n#include <wr/debugprint.h>\n'),
                                  ('        w.re = 1.0f;\n        w.im = 0.0f;\n',
                                   '        w.re = 1.0f;\n'
                                   '        w.im = 0.0f;\n'
                                   '        DEBUG_PRINT("%f\\n", angle * toSinIdx);\n')],
 'before mul: angle toSinIdx': [('#include <wr/wrSound.h>\n', '#include <wr/wrSound.h>\n#include <wr/debugprint.h>\n'),
                                ('            FFTComplexMul(&w, &step);\n',
                                 '            DEBUG_PRINT("%f\\n", angle * toSinIdx);\n'
                                 '            FFTComplexMul(&w, &step);\n')],
 'after m loop: sinidx': [('#include <wr/wrSound.h>\n', '#include <wr/wrSound.h>\n#include <wr/debugprint.h>\n'),
                          ('            FFTComplexMul(&w, &step);\n        }\n',
                           '            FFTComplexMul(&w, &step);\n'
                           '        }\n'
                           '        DEBUG_PRINT("%d\\n", (s32)(angle * toSinIdx));\n')],
 'after mul: sinidx': [('#include <wr/wrSound.h>\n', '#include <wr/wrSound.h>\n#include <wr/debugprint.h>\n'),
                       ('            FFTComplexMul(&w, &step);\n',
                        '            FFTComplexMul(&w, &step);\n'
                        '            DEBUG_PRINT("%d\\n", (s32)(angle * toSinIdx));\n')],
 'after w init: sinidx': [('#include <wr/wrSound.h>\n', '#include <wr/wrSound.h>\n#include <wr/debugprint.h>\n'),
                          ('        w.re = 1.0f;\n        w.im = 0.0f;\n',
                           '        w.re = 1.0f;\n'
                           '        w.im = 0.0f;\n'
                           '        DEBUG_PRINT("%d\\n", (s32)(angle * toSinIdx));\n')],
 'before mul: sinidx': [('#include <wr/wrSound.h>\n', '#include <wr/wrSound.h>\n#include <wr/debugprint.h>\n'),
                        ('            FFTComplexMul(&w, &step);\n',
                         '            DEBUG_PRINT("%d\\n", (s32)(angle * toSinIdx));\n'
                         '            FFTComplexMul(&w, &step);\n')],
 'after m loop: data0': [('#include <wr/wrSound.h>\n', '#include <wr/wrSound.h>\n#include <wr/debugprint.h>\n'),
                         ('            FFTComplexMul(&w, &step);\n        }\n',
                          '            FFTComplexMul(&w, &step);\n'
                          '        }\n'
                          '        DEBUG_PRINT("%f\\n", data[0][0].re);\n')],
 'after mul: data0': [('#include <wr/wrSound.h>\n', '#include <wr/wrSound.h>\n#include <wr/debugprint.h>\n'),
                      ('            FFTComplexMul(&w, &step);\n',
                       '            FFTComplexMul(&w, &step);\n            DEBUG_PRINT("%f\\n", data[0][0].re);\n')],
 'after w init: data0': [('#include <wr/wrSound.h>\n', '#include <wr/wrSound.h>\n#include <wr/debugprint.h>\n'),
                         ('        w.re = 1.0f;\n        w.im = 0.0f;\n',
                          '        w.re = 1.0f;\n'
                          '        w.im = 0.0f;\n'
                          '        DEBUG_PRINT("%f\\n", data[0][0].re);\n')],
 'before mul: data0': [('#include <wr/wrSound.h>\n', '#include <wr/wrSound.h>\n#include <wr/debugprint.h>\n'),
                       ('            FFTComplexMul(&w, &step);\n',
                        '            DEBUG_PRINT("%f\\n", data[0][0].re);\n            FFTComplexMul(&w, &step);\n')],
 '0123 ws': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex w;\n        FFTComplex step;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n')],
 '0132 sw': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex step;\n        FFTComplex w;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.im = 0.0f;\n'
              '        w.re = 1.0f;\n')],
 '0132 ws': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex w;\n        FFTComplex step;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.im = 0.0f;\n'
              '        w.re = 1.0f;\n')],
 '0213 sw': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex step;\n        FFTComplex w;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.im = 0.0f;\n')],
 '0213 ws': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex w;\n        FFTComplex step;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.im = 0.0f;\n')],
 '0231 sw': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex step;\n        FFTComplex w;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n')],
 '0231 ws': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex w;\n        FFTComplex step;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n')],
 '0312 sw': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex step;\n        FFTComplex w;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        w.im = 0.0f;\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n')],
 '0312 ws': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex w;\n        FFTComplex step;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        w.im = 0.0f;\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n')],
 '0321 sw': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex step;\n        FFTComplex w;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        w.im = 0.0f;\n'
              '        w.re = 1.0f;\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n')],
 '0321 ws': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex w;\n        FFTComplex step;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        w.im = 0.0f;\n'
              '        w.re = 1.0f;\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n')],
 '1023 sw': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex step;\n        FFTComplex w;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n')],
 '1023 ws': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex w;\n        FFTComplex step;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n')],
 '1032 sw': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex step;\n        FFTComplex w;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        w.im = 0.0f;\n'
              '        w.re = 1.0f;\n')],
 '1032 ws': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex w;\n        FFTComplex step;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        w.im = 0.0f;\n'
              '        w.re = 1.0f;\n')],
 '1203 sw': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex step;\n        FFTComplex w;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        w.im = 0.0f;\n')],
 '1203 ws': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex w;\n        FFTComplex step;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        w.im = 0.0f;\n')],
 '1230 sw': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex step;\n        FFTComplex w;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n'
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n')],
 '1230 ws': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex w;\n        FFTComplex step;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n'
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n')],
 '1302 sw': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex step;\n        FFTComplex w;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.im = 0.0f;\n'
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        w.re = 1.0f;\n')],
 '1302 ws': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex w;\n        FFTComplex step;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.im = 0.0f;\n'
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        w.re = 1.0f;\n')],
 '1320 sw': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex step;\n        FFTComplex w;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.im = 0.0f;\n'
              '        w.re = 1.0f;\n'
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n')],
 '1320 ws': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex w;\n        FFTComplex step;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.im = 0.0f;\n'
              '        w.re = 1.0f;\n'
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n')],
 '2013 sw': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex step;\n        FFTComplex w;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        w.re = 1.0f;\n'
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.im = 0.0f;\n')],
 '2013 ws': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex w;\n        FFTComplex step;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        w.re = 1.0f;\n'
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.im = 0.0f;\n')],
 '2031 sw': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex step;\n        FFTComplex w;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        w.re = 1.0f;\n'
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        w.im = 0.0f;\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n')],
 '2031 ws': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex w;\n        FFTComplex step;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        w.re = 1.0f;\n'
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        w.im = 0.0f;\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n')],
 '2103 sw': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex step;\n        FFTComplex w;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        w.re = 1.0f;\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        w.im = 0.0f;\n')],
 '2103 ws': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex w;\n        FFTComplex step;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        w.re = 1.0f;\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        w.im = 0.0f;\n')],
 '2130 sw': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex step;\n        FFTComplex w;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        w.re = 1.0f;\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.im = 0.0f;\n'
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n')],
 '2130 ws': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex w;\n        FFTComplex step;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        w.re = 1.0f;\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.im = 0.0f;\n'
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n')],
 '2301 sw': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex step;\n        FFTComplex w;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n'
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n')],
 '2301 ws': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex w;\n        FFTComplex step;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n'
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n')],
 '2310 sw': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex step;\n        FFTComplex w;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n')],
 '2310 ws': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex w;\n        FFTComplex step;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n')],
 '3012 sw': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex step;\n        FFTComplex w;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        w.im = 0.0f;\n'
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n')],
 '3012 ws': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex w;\n        FFTComplex step;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        w.im = 0.0f;\n'
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n')],
 '3021 sw': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex step;\n        FFTComplex w;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        w.im = 0.0f;\n'
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n')],
 '3021 ws': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex w;\n        FFTComplex step;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        w.im = 0.0f;\n'
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n')],
 '3102 sw': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex step;\n        FFTComplex w;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        w.im = 0.0f;\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        w.re = 1.0f;\n')],
 '3102 ws': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex w;\n        FFTComplex step;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        w.im = 0.0f;\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        w.re = 1.0f;\n')],
 '3120 sw': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex step;\n        FFTComplex w;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        w.im = 0.0f;\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n')],
 '3120 ws': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex w;\n        FFTComplex step;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        w.im = 0.0f;\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n')],
 '3201 sw': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex step;\n        FFTComplex w;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        w.im = 0.0f;\n'
              '        w.re = 1.0f;\n'
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n')],
 '3201 ws': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex w;\n        FFTComplex step;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        w.im = 0.0f;\n'
              '        w.re = 1.0f;\n'
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n')],
 '3210 sw': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex step;\n        FFTComplex w;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        w.im = 0.0f;\n'
              '        w.re = 1.0f;\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n')],
 '3210 ws': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex w;\n        FFTComplex step;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        w.im = 0.0f;\n'
              '        w.re = 1.0f;\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n')],
 'copy': [('    f32 im = a->re * b->im + a->im * b->re;\n    a->re = a->re * b->re - a->im * b->im;\n    a->im = im;\n',
           '    FFTComplex t = *a;\n'
           '\n'
           '    a->re = t.re * b->re - t.im * b->im;\n'
           '    a->im = t.re * b->im + t.im * b->re;\n')],
 'copy 2013': [('    f32 im = a->re * b->im + a->im * b->re;\n'
                '    a->re = a->re * b->re - a->im * b->im;\n'
                '    a->im = im;\n',
                '    FFTComplex t = *a;\n'
                '\n'
                '    a->re = t.re * b->re - t.im * b->im;\n'
                '    a->im = t.re * b->im + t.im * b->re;\n'),
               ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                '        w.re = 1.0f;\n'
                '        w.im = 0.0f;\n',
                '        w.re = 1.0f;\n'
                '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                '        w.im = 0.0f;\n')],
 'copy_imfirst': [('    f32 im = a->re * b->im + a->im * b->re;\n'
                   '    a->re = a->re * b->re - a->im * b->im;\n'
                   '    a->im = im;\n',
                   '    FFTComplex t = *a;\n'
                   '\n'
                   '    a->im = t.re * b->im + t.im * b->re;\n'
                   '    a->re = t.re * b->re - t.im * b->im;\n')],
 'copy_imfirst 2013': [('    f32 im = a->re * b->im + a->im * b->re;\n'
                        '    a->re = a->re * b->re - a->im * b->im;\n'
                        '    a->im = im;\n',
                        '    FFTComplex t = *a;\n'
                        '\n'
                        '    a->im = t.re * b->im + t.im * b->re;\n'
                        '    a->re = t.re * b->re - t.im * b->im;\n'),
                       ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                        '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                        '        w.re = 1.0f;\n'
                        '        w.im = 0.0f;\n',
                        '        w.re = 1.0f;\n'
                        '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                        '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                        '        w.im = 0.0f;\n')],
 're_local': [('    f32 im = a->re * b->im + a->im * b->re;\n'
               '    a->re = a->re * b->re - a->im * b->im;\n'
               '    a->im = im;\n',
               '    f32 re = a->re;\n'
               '\n'
               '    a->re = re * b->re - a->im * b->im;\n'
               '    a->im = re * b->im + a->im * b->re;\n')],
 're_local 2013': [('    f32 im = a->re * b->im + a->im * b->re;\n'
                    '    a->re = a->re * b->re - a->im * b->im;\n'
                    '    a->im = im;\n',
                    '    f32 re = a->re;\n'
                    '\n'
                    '    a->re = re * b->re - a->im * b->im;\n'
                    '    a->im = re * b->im + a->im * b->re;\n'),
                   ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                    '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                    '        w.re = 1.0f;\n'
                    '        w.im = 0.0f;\n',
                    '        w.re = 1.0f;\n'
                    '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                    '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                    '        w.im = 0.0f;\n')],
 'two_locals': [('    f32 im = a->re * b->im + a->im * b->re;\n'
                 '    a->re = a->re * b->re - a->im * b->im;\n'
                 '    a->im = im;\n',
                 '    f32 re = a->re;\n'
                 '    f32 im = a->im;\n'
                 '\n'
                 '    a->re = re * b->re - im * b->im;\n'
                 '    a->im = re * b->im + im * b->re;\n')],
 'two_locals 2013': [('    f32 im = a->re * b->im + a->im * b->re;\n'
                      '    a->re = a->re * b->re - a->im * b->im;\n'
                      '    a->im = im;\n',
                      '    f32 re = a->re;\n'
                      '    f32 im = a->im;\n'
                      '\n'
                      '    a->re = re * b->re - im * b->im;\n'
                      '    a->im = re * b->im + im * b->re;\n'),
                     ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                      '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                      '        w.re = 1.0f;\n'
                      '        w.im = 0.0f;\n',
                      '        w.re = 1.0f;\n'
                      '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                      '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                      '        w.im = 0.0f;\n')],
 'two_locals_im': [('    f32 im = a->re * b->im + a->im * b->re;\n'
                    '    a->re = a->re * b->re - a->im * b->im;\n'
                    '    a->im = im;\n',
                    '    f32 re = a->re;\n'
                    '    f32 im = a->im;\n'
                    '\n'
                    '    a->im = re * b->im + im * b->re;\n'
                    '    a->re = re * b->re - im * b->im;\n')],
 'two_locals_im 2013': [('    f32 im = a->re * b->im + a->im * b->re;\n'
                         '    a->re = a->re * b->re - a->im * b->im;\n'
                         '    a->im = im;\n',
                         '    f32 re = a->re;\n'
                         '    f32 im = a->im;\n'
                         '\n'
                         '    a->im = re * b->im + im * b->re;\n'
                         '    a->re = re * b->re - im * b->im;\n'),
                        ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                         '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                         '        w.re = 1.0f;\n'
                         '        w.im = 0.0f;\n',
                         '        w.re = 1.0f;\n'
                         '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                         '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                         '        w.im = 0.0f;\n')],
 't_struct': [('    f32 im = a->re * b->im + a->im * b->re;\n'
               '    a->re = a->re * b->re - a->im * b->im;\n'
               '    a->im = im;\n',
               '    FFTComplex t;\n'
               '\n'
               '    t.im = a->re * b->im + a->im * b->re;\n'
               '    t.re = a->re * b->re - a->im * b->im;\n'
               '    *a = t;\n')],
 't_struct 2013': [('    f32 im = a->re * b->im + a->im * b->re;\n'
                    '    a->re = a->re * b->re - a->im * b->im;\n'
                    '    a->im = im;\n',
                    '    FFTComplex t;\n'
                    '\n'
                    '    t.im = a->re * b->im + a->im * b->re;\n'
                    '    t.re = a->re * b->re - a->im * b->im;\n'
                    '    *a = t;\n'),
                   ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                    '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                    '        w.re = 1.0f;\n'
                    '        w.im = 0.0f;\n',
                    '        w.re = 1.0f;\n'
                    '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                    '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                    '        w.im = 0.0f;\n')],
 't_members': [('    f32 im = a->re * b->im + a->im * b->re;\n'
                '    a->re = a->re * b->re - a->im * b->im;\n'
                '    a->im = im;\n',
                '    FFTComplex t;\n'
                '\n'
                '    t.im = a->re * b->im + a->im * b->re;\n'
                '    t.re = a->re * b->re - a->im * b->im;\n'
                '    a->re = t.re;\n'
                '    a->im = t.im;\n')],
 't_members 2013': [('    f32 im = a->re * b->im + a->im * b->re;\n'
                     '    a->re = a->re * b->re - a->im * b->im;\n'
                     '    a->im = im;\n',
                     '    FFTComplex t;\n'
                     '\n'
                     '    t.im = a->re * b->im + a->im * b->re;\n'
                     '    t.re = a->re * b->re - a->im * b->im;\n'
                     '    a->re = t.re;\n'
                     '    a->im = t.im;\n'),
                    ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                     '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                     '        w.re = 1.0f;\n'
                     '        w.im = 0.0f;\n',
                     '        w.re = 1.0f;\n'
                     '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                     '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                     '        w.im = 0.0f;\n')],
 'ptr locals': [('static void FFTButterfly(FFTComplex* a, FFTComplex* b, f32 wRe, f32 wIm) {\n    FFTComplex t;\n',
                 'static void FFTButterfly(FFTComplex* a, FFTComplex* b, FFTComplex* w) {\n'
                 '    f32 wRe = w->re;\n'
                 '    f32 wIm = w->im;\n'
                 '    FFTComplex t;\n'),
                ('FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);',
                 'FFTButterfly(&data[j][c], &data[j + le][c], &w);')],
 'ptr locals 2013': [('static void FFTButterfly(FFTComplex* a, FFTComplex* b, f32 wRe, f32 wIm) {\n    FFTComplex t;\n',
                      'static void FFTButterfly(FFTComplex* a, FFTComplex* b, FFTComplex* w) {\n'
                      '    f32 wRe = w->re;\n'
                      '    f32 wIm = w->im;\n'
                      '    FFTComplex t;\n'),
                     ('FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);',
                      'FFTButterfly(&data[j][c], &data[j + le][c], &w);'),
                     ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                      '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                      '        w.re = 1.0f;\n'
                      '        w.im = 0.0f;\n',
                      '        w.re = 1.0f;\n'
                      '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                      '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                      '        w.im = 0.0f;\n')],
 'ptr locals2': [('static void FFTButterfly(FFTComplex* a, FFTComplex* b, f32 wRe, f32 wIm) {\n    FFTComplex t;\n',
                  'static void FFTButterfly(FFTComplex* a, FFTComplex* b, FFTComplex* w) {\n'
                  '    FFTComplex t;\n'
                  '    f32 wRe = w->re;\n'
                  '    f32 wIm = w->im;\n'),
                 ('FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);',
                  'FFTButterfly(&data[j][c], &data[j + le][c], &w);')],
 'ptr locals2 2013': [('static void FFTButterfly(FFTComplex* a, FFTComplex* b, f32 wRe, f32 wIm) {\n'
                       '    FFTComplex t;\n',
                       'static void FFTButterfly(FFTComplex* a, FFTComplex* b, FFTComplex* w) {\n'
                       '    FFTComplex t;\n'
                       '    f32 wRe = w->re;\n'
                       '    f32 wIm = w->im;\n'),
                      ('FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);',
                       'FFTButterfly(&data[j][c], &data[j + le][c], &w);'),
                      ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                       '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                       '        w.re = 1.0f;\n'
                       '        w.im = 0.0f;\n',
                       '        w.re = 1.0f;\n'
                       '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                       '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                       '        w.im = 0.0f;\n')],
 'ptr locals3': [('static void FFTButterfly(FFTComplex* a, FFTComplex* b, f32 wRe, f32 wIm) {\n    FFTComplex t;\n',
                  'static void FFTButterfly(FFTComplex* a, FFTComplex* b, FFTComplex* w) {\n'
                  '    f32 wIm = w->im;\n'
                  '    f32 wRe = w->re;\n'
                  '    FFTComplex t;\n'),
                 ('FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);',
                  'FFTButterfly(&data[j][c], &data[j + le][c], &w);')],
 'ptr locals3 2013': [('static void FFTButterfly(FFTComplex* a, FFTComplex* b, f32 wRe, f32 wIm) {\n'
                       '    FFTComplex t;\n',
                       'static void FFTButterfly(FFTComplex* a, FFTComplex* b, FFTComplex* w) {\n'
                       '    f32 wIm = w->im;\n'
                       '    f32 wRe = w->re;\n'
                       '    FFTComplex t;\n'),
                      ('FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);',
                       'FFTButterfly(&data[j][c], &data[j + le][c], &w);'),
                      ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                       '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                       '        w.re = 1.0f;\n'
                       '        w.im = 0.0f;\n',
                       '        w.re = 1.0f;\n'
                       '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                       '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                       '        w.im = 0.0f;\n')],
 'swapped params': [('static void FFTButterfly(FFTComplex* a, FFTComplex* b, f32 wRe, f32 wIm) {\n    FFTComplex t;\n',
                     'static void FFTButterfly(FFTComplex* a, FFTComplex* b, f32 wIm, f32 wRe) {\n    FFTComplex t;\n'),
                    ('FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);',
                     'FFTButterfly(&data[j][c], &data[j + le][c], w.im, w.re);')],
 'swapped params 2013': [('static void FFTButterfly(FFTComplex* a, FFTComplex* b, f32 wRe, f32 wIm) {\n'
                          '    FFTComplex t;\n',
                          'static void FFTButterfly(FFTComplex* a, FFTComplex* b, f32 wIm, f32 wRe) {\n'
                          '    FFTComplex t;\n'),
                         ('FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);',
                          'FFTButterfly(&data[j][c], &data[j + le][c], w.im, w.re);'),
                         ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                          '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                          '        w.re = 1.0f;\n'
                          '        w.im = 0.0f;\n',
                          '        w.re = 1.0f;\n'
                          '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                          '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                          '        w.im = 0.0f;\n')],
 'incr': [('        for (m = 0; m < le; m++) {\n'
           '            for (j = m; j < n; j += le * 2) {\n'
           '                for (c = 0; c < 2; c++) {\n'
           '                    FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);\n'
           '                }\n'
           '            }\n'
           '            FFTComplexMul(&w, &step);\n'
           '        }\n',
           '        for (m = 0; m < le; m++, FFTComplexMul(&w, &step)) {\n'
           '            for (j = m; j < n; j += le * 2) {\n'
           '                for (c = 0; c < 2; c++) {\n'
           '                    FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);\n'
           '                }\n'
           '            }\n'
           '        }\n')],
 'incr 2013': [('        for (m = 0; m < le; m++) {\n'
                '            for (j = m; j < n; j += le * 2) {\n'
                '                for (c = 0; c < 2; c++) {\n'
                '                    FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);\n'
                '                }\n'
                '            }\n'
                '            FFTComplexMul(&w, &step);\n'
                '        }\n',
                '        for (m = 0; m < le; m++, FFTComplexMul(&w, &step)) {\n'
                '            for (j = m; j < n; j += le * 2) {\n'
                '                for (c = 0; c < 2; c++) {\n'
                '                    FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);\n'
                '                }\n'
                '            }\n'
                '        }\n'),
               ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                '        w.re = 1.0f;\n'
                '        w.im = 0.0f;\n',
                '        w.re = 1.0f;\n'
                '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                '        w.im = 0.0f;\n')],
 'c outer': [('        for (m = 0; m < le; m++) {\n'
              '            for (j = m; j < n; j += le * 2) {\n'
              '                for (c = 0; c < 2; c++) {\n'
              '                    FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);\n'
              '                }\n'
              '            }\n'
              '            FFTComplexMul(&w, &step);\n'
              '        }\n',
              '        for (m = 0; m < le; m++) {\n'
              '            for (j = m; j < n; j += le * 2) {\n'
              '                FFTButterfly(&data[j][0], &data[j + le][0], w.re, w.im);\n'
              '                FFTButterfly(&data[j][1], &data[j + le][1], w.re, w.im);\n'
              '            }\n'
              '            FFTComplexMul(&w, &step);\n'
              '        }\n')],
 'c outer 2013': [('        for (m = 0; m < le; m++) {\n'
                   '            for (j = m; j < n; j += le * 2) {\n'
                   '                for (c = 0; c < 2; c++) {\n'
                   '                    FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);\n'
                   '                }\n'
                   '            }\n'
                   '            FFTComplexMul(&w, &step);\n'
                   '        }\n',
                   '        for (m = 0; m < le; m++) {\n'
                   '            for (j = m; j < n; j += le * 2) {\n'
                   '                FFTButterfly(&data[j][0], &data[j + le][0], w.re, w.im);\n'
                   '                FFTButterfly(&data[j][1], &data[j + le][1], w.re, w.im);\n'
                   '            }\n'
                   '            FFTComplexMul(&w, &step);\n'
                   '        }\n'),
                  ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                   '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                   '        w.re = 1.0f;\n'
                   '        w.im = 0.0f;\n',
                   '        w.re = 1.0f;\n'
                   '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                   '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                   '        w.im = 0.0f;\n')],
 'byval bfcur 0123': [('static void FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                       '    f32 im = a->re * b->im + a->im * b->re;\n'
                       '    a->re = a->re * b->re - a->im * b->im;\n'
                       '    a->im = im;\n'
                       '}\n',
                       'static FFTComplex FFTComplexMul(FFTComplex a, FFTComplex b) {\n'
                       '    FFTComplex r;\n'
                       '    r.re = a.re * b.re - a.im * b.im;\n'
                       '    r.im = a.re * b.im + a.im * b.re;\n'
                       '    return r;\n'
                       '}\n'),
                      ('            FFTComplexMul(&w, &step);\n', '            w = FFTComplexMul(w, step);\n')],
 'byval bfcur 2013': [('static void FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                       '    f32 im = a->re * b->im + a->im * b->re;\n'
                       '    a->re = a->re * b->re - a->im * b->im;\n'
                       '    a->im = im;\n'
                       '}\n',
                       'static FFTComplex FFTComplexMul(FFTComplex a, FFTComplex b) {\n'
                       '    FFTComplex r;\n'
                       '    r.re = a.re * b.re - a.im * b.im;\n'
                       '    r.im = a.re * b.im + a.im * b.re;\n'
                       '    return r;\n'
                       '}\n'),
                      ('            FFTComplexMul(&w, &step);\n', '            w = FFTComplexMul(w, step);\n'),
                      ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                       '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                       '        w.re = 1.0f;\n'
                       '        w.im = 0.0f;\n',
                       '        w.re = 1.0f;\n'
                       '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                       '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                       '        w.im = 0.0f;\n')],
 'byval bfcur ww': [('static void FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                     '    f32 im = a->re * b->im + a->im * b->re;\n'
                     '    a->re = a->re * b->re - a->im * b->im;\n'
                     '    a->im = im;\n'
                     '}\n',
                     'static FFTComplex FFTComplexMul(FFTComplex a, FFTComplex b) {\n'
                     '    FFTComplex r;\n'
                     '    r.re = a.re * b.re - a.im * b.im;\n'
                     '    r.im = a.re * b.im + a.im * b.re;\n'
                     '    return r;\n'
                     '}\n'),
                    ('            FFTComplexMul(&w, &step);\n', '            w = FFTComplexMul(w, step);\n'),
                    ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                     '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                     '        w.re = 1.0f;\n'
                     '        w.im = 0.0f;\n',
                     '        w.re = 1.0f;\n'
                     '        w.im = 0.0f;\n'
                     '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                     '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n')],
 'byval bfptr 0123': [('static void FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                       '    f32 im = a->re * b->im + a->im * b->re;\n'
                       '    a->re = a->re * b->re - a->im * b->im;\n'
                       '    a->im = im;\n'
                       '}\n',
                       'static FFTComplex FFTComplexMul(FFTComplex a, FFTComplex b) {\n'
                       '    FFTComplex r;\n'
                       '    r.re = a.re * b.re - a.im * b.im;\n'
                       '    r.im = a.re * b.im + a.im * b.re;\n'
                       '    return r;\n'
                       '}\n'),
                      ('            FFTComplexMul(&w, &step);\n', '            w = FFTComplexMul(w, step);\n'),
                      ('static void FFTButterfly(FFTComplex* a, FFTComplex* b, f32 wRe, f32 wIm) {\n'
                       '    FFTComplex t;\n'
                       '    t.re = wRe * b->re - wIm * b->im;\n'
                       '    t.im = wRe * b->im + wIm * b->re;',
                       'static void FFTButterfly(FFTComplex* a, FFTComplex* b, FFTComplex* w) {\n'
                       '    FFTComplex t;\n'
                       '    t.re = w->re * b->re - w->im * b->im;\n'
                       '    t.im = w->re * b->im + w->im * b->re;'),
                      ('FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);',
                       'FFTButterfly(&data[j][c], &data[j + le][c], &w);')],
 'byval bfptr 2013': [('static void FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                       '    f32 im = a->re * b->im + a->im * b->re;\n'
                       '    a->re = a->re * b->re - a->im * b->im;\n'
                       '    a->im = im;\n'
                       '}\n',
                       'static FFTComplex FFTComplexMul(FFTComplex a, FFTComplex b) {\n'
                       '    FFTComplex r;\n'
                       '    r.re = a.re * b.re - a.im * b.im;\n'
                       '    r.im = a.re * b.im + a.im * b.re;\n'
                       '    return r;\n'
                       '}\n'),
                      ('            FFTComplexMul(&w, &step);\n', '            w = FFTComplexMul(w, step);\n'),
                      ('static void FFTButterfly(FFTComplex* a, FFTComplex* b, f32 wRe, f32 wIm) {\n'
                       '    FFTComplex t;\n'
                       '    t.re = wRe * b->re - wIm * b->im;\n'
                       '    t.im = wRe * b->im + wIm * b->re;',
                       'static void FFTButterfly(FFTComplex* a, FFTComplex* b, FFTComplex* w) {\n'
                       '    FFTComplex t;\n'
                       '    t.re = w->re * b->re - w->im * b->im;\n'
                       '    t.im = w->re * b->im + w->im * b->re;'),
                      ('FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);',
                       'FFTButterfly(&data[j][c], &data[j + le][c], &w);'),
                      ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                       '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                       '        w.re = 1.0f;\n'
                       '        w.im = 0.0f;\n',
                       '        w.re = 1.0f;\n'
                       '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                       '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                       '        w.im = 0.0f;\n')],
 'byval bfptr ww': [('static void FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                     '    f32 im = a->re * b->im + a->im * b->re;\n'
                     '    a->re = a->re * b->re - a->im * b->im;\n'
                     '    a->im = im;\n'
                     '}\n',
                     'static FFTComplex FFTComplexMul(FFTComplex a, FFTComplex b) {\n'
                     '    FFTComplex r;\n'
                     '    r.re = a.re * b.re - a.im * b.im;\n'
                     '    r.im = a.re * b.im + a.im * b.re;\n'
                     '    return r;\n'
                     '}\n'),
                    ('            FFTComplexMul(&w, &step);\n', '            w = FFTComplexMul(w, step);\n'),
                    ('static void FFTButterfly(FFTComplex* a, FFTComplex* b, f32 wRe, f32 wIm) {\n'
                     '    FFTComplex t;\n'
                     '    t.re = wRe * b->re - wIm * b->im;\n'
                     '    t.im = wRe * b->im + wIm * b->re;',
                     'static void FFTButterfly(FFTComplex* a, FFTComplex* b, FFTComplex* w) {\n'
                     '    FFTComplex t;\n'
                     '    t.re = w->re * b->re - w->im * b->im;\n'
                     '    t.im = w->re * b->im + w->im * b->re;'),
                    ('FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);',
                     'FFTButterfly(&data[j][c], &data[j + le][c], &w);'),
                    ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                     '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                     '        w.re = 1.0f;\n'
                     '        w.im = 0.0f;\n',
                     '        w.re = 1.0f;\n'
                     '        w.im = 0.0f;\n'
                     '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                     '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n')],
 'byval bfval 0123': [('static void FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                       '    f32 im = a->re * b->im + a->im * b->re;\n'
                       '    a->re = a->re * b->re - a->im * b->im;\n'
                       '    a->im = im;\n'
                       '}\n',
                       'static FFTComplex FFTComplexMul(FFTComplex a, FFTComplex b) {\n'
                       '    FFTComplex r;\n'
                       '    r.re = a.re * b.re - a.im * b.im;\n'
                       '    r.im = a.re * b.im + a.im * b.re;\n'
                       '    return r;\n'
                       '}\n'),
                      ('            FFTComplexMul(&w, &step);\n', '            w = FFTComplexMul(w, step);\n'),
                      ('static void FFTButterfly(FFTComplex* a, FFTComplex* b, f32 wRe, f32 wIm) {\n'
                       '    FFTComplex t;\n'
                       '    t.re = wRe * b->re - wIm * b->im;\n'
                       '    t.im = wRe * b->im + wIm * b->re;',
                       'static void FFTButterfly(FFTComplex* a, FFTComplex* b, FFTComplex w) {\n'
                       '    FFTComplex t;\n'
                       '    t.re = w.re * b->re - w.im * b->im;\n'
                       '    t.im = w.re * b->im + w.im * b->re;'),
                      ('FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);',
                       'FFTButterfly(&data[j][c], &data[j + le][c], w);')],
 'byval bfval 2013': [('static void FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                       '    f32 im = a->re * b->im + a->im * b->re;\n'
                       '    a->re = a->re * b->re - a->im * b->im;\n'
                       '    a->im = im;\n'
                       '}\n',
                       'static FFTComplex FFTComplexMul(FFTComplex a, FFTComplex b) {\n'
                       '    FFTComplex r;\n'
                       '    r.re = a.re * b.re - a.im * b.im;\n'
                       '    r.im = a.re * b.im + a.im * b.re;\n'
                       '    return r;\n'
                       '}\n'),
                      ('            FFTComplexMul(&w, &step);\n', '            w = FFTComplexMul(w, step);\n'),
                      ('static void FFTButterfly(FFTComplex* a, FFTComplex* b, f32 wRe, f32 wIm) {\n'
                       '    FFTComplex t;\n'
                       '    t.re = wRe * b->re - wIm * b->im;\n'
                       '    t.im = wRe * b->im + wIm * b->re;',
                       'static void FFTButterfly(FFTComplex* a, FFTComplex* b, FFTComplex w) {\n'
                       '    FFTComplex t;\n'
                       '    t.re = w.re * b->re - w.im * b->im;\n'
                       '    t.im = w.re * b->im + w.im * b->re;'),
                      ('FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);',
                       'FFTButterfly(&data[j][c], &data[j + le][c], w);'),
                      ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                       '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                       '        w.re = 1.0f;\n'
                       '        w.im = 0.0f;\n',
                       '        w.re = 1.0f;\n'
                       '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                       '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                       '        w.im = 0.0f;\n')],
 'byval bfval ww': [('static void FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                     '    f32 im = a->re * b->im + a->im * b->re;\n'
                     '    a->re = a->re * b->re - a->im * b->im;\n'
                     '    a->im = im;\n'
                     '}\n',
                     'static FFTComplex FFTComplexMul(FFTComplex a, FFTComplex b) {\n'
                     '    FFTComplex r;\n'
                     '    r.re = a.re * b.re - a.im * b.im;\n'
                     '    r.im = a.re * b.im + a.im * b.re;\n'
                     '    return r;\n'
                     '}\n'),
                    ('            FFTComplexMul(&w, &step);\n', '            w = FFTComplexMul(w, step);\n'),
                    ('static void FFTButterfly(FFTComplex* a, FFTComplex* b, f32 wRe, f32 wIm) {\n'
                     '    FFTComplex t;\n'
                     '    t.re = wRe * b->re - wIm * b->im;\n'
                     '    t.im = wRe * b->im + wIm * b->re;',
                     'static void FFTButterfly(FFTComplex* a, FFTComplex* b, FFTComplex w) {\n'
                     '    FFTComplex t;\n'
                     '    t.re = w.re * b->re - w.im * b->im;\n'
                     '    t.im = w.re * b->im + w.im * b->re;'),
                    ('FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);',
                     'FFTButterfly(&data[j][c], &data[j + le][c], w);'),
                    ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                     '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                     '        w.re = 1.0f;\n'
                     '        w.im = 0.0f;\n',
                     '        w.re = 1.0f;\n'
                     '        w.im = 0.0f;\n'
                     '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                     '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n')],
 'byval_imfirst bfcur 0123': [('static void FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                               '    f32 im = a->re * b->im + a->im * b->re;\n'
                               '    a->re = a->re * b->re - a->im * b->im;\n'
                               '    a->im = im;\n'
                               '}\n',
                               'static FFTComplex FFTComplexMul(FFTComplex a, FFTComplex b) {\n'
                               '    FFTComplex r;\n'
                               '    r.im = a.re * b.im + a.im * b.re;\n'
                               '    r.re = a.re * b.re - a.im * b.im;\n'
                               '    return r;\n'
                               '}\n'),
                              ('            FFTComplexMul(&w, &step);\n', '            w = FFTComplexMul(w, step);\n')],
 'byval_imfirst bfcur 2013': [('static void FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                               '    f32 im = a->re * b->im + a->im * b->re;\n'
                               '    a->re = a->re * b->re - a->im * b->im;\n'
                               '    a->im = im;\n'
                               '}\n',
                               'static FFTComplex FFTComplexMul(FFTComplex a, FFTComplex b) {\n'
                               '    FFTComplex r;\n'
                               '    r.im = a.re * b.im + a.im * b.re;\n'
                               '    r.re = a.re * b.re - a.im * b.im;\n'
                               '    return r;\n'
                               '}\n'),
                              ('            FFTComplexMul(&w, &step);\n', '            w = FFTComplexMul(w, step);\n'),
                              ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                               '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                               '        w.re = 1.0f;\n'
                               '        w.im = 0.0f;\n',
                               '        w.re = 1.0f;\n'
                               '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                               '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                               '        w.im = 0.0f;\n')],
 'byval_imfirst bfcur ww': [('static void FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                             '    f32 im = a->re * b->im + a->im * b->re;\n'
                             '    a->re = a->re * b->re - a->im * b->im;\n'
                             '    a->im = im;\n'
                             '}\n',
                             'static FFTComplex FFTComplexMul(FFTComplex a, FFTComplex b) {\n'
                             '    FFTComplex r;\n'
                             '    r.im = a.re * b.im + a.im * b.re;\n'
                             '    r.re = a.re * b.re - a.im * b.im;\n'
                             '    return r;\n'
                             '}\n'),
                            ('            FFTComplexMul(&w, &step);\n', '            w = FFTComplexMul(w, step);\n'),
                            ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                             '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                             '        w.re = 1.0f;\n'
                             '        w.im = 0.0f;\n',
                             '        w.re = 1.0f;\n'
                             '        w.im = 0.0f;\n'
                             '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                             '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n')],
 'byval_imfirst bfptr 0123': [('static void FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                               '    f32 im = a->re * b->im + a->im * b->re;\n'
                               '    a->re = a->re * b->re - a->im * b->im;\n'
                               '    a->im = im;\n'
                               '}\n',
                               'static FFTComplex FFTComplexMul(FFTComplex a, FFTComplex b) {\n'
                               '    FFTComplex r;\n'
                               '    r.im = a.re * b.im + a.im * b.re;\n'
                               '    r.re = a.re * b.re - a.im * b.im;\n'
                               '    return r;\n'
                               '}\n'),
                              ('            FFTComplexMul(&w, &step);\n', '            w = FFTComplexMul(w, step);\n'),
                              ('static void FFTButterfly(FFTComplex* a, FFTComplex* b, f32 wRe, f32 wIm) {\n'
                               '    FFTComplex t;\n'
                               '    t.re = wRe * b->re - wIm * b->im;\n'
                               '    t.im = wRe * b->im + wIm * b->re;',
                               'static void FFTButterfly(FFTComplex* a, FFTComplex* b, FFTComplex* w) {\n'
                               '    FFTComplex t;\n'
                               '    t.re = w->re * b->re - w->im * b->im;\n'
                               '    t.im = w->re * b->im + w->im * b->re;'),
                              ('FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);',
                               'FFTButterfly(&data[j][c], &data[j + le][c], &w);')],
 'byval_imfirst bfptr 2013': [('static void FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                               '    f32 im = a->re * b->im + a->im * b->re;\n'
                               '    a->re = a->re * b->re - a->im * b->im;\n'
                               '    a->im = im;\n'
                               '}\n',
                               'static FFTComplex FFTComplexMul(FFTComplex a, FFTComplex b) {\n'
                               '    FFTComplex r;\n'
                               '    r.im = a.re * b.im + a.im * b.re;\n'
                               '    r.re = a.re * b.re - a.im * b.im;\n'
                               '    return r;\n'
                               '}\n'),
                              ('            FFTComplexMul(&w, &step);\n', '            w = FFTComplexMul(w, step);\n'),
                              ('static void FFTButterfly(FFTComplex* a, FFTComplex* b, f32 wRe, f32 wIm) {\n'
                               '    FFTComplex t;\n'
                               '    t.re = wRe * b->re - wIm * b->im;\n'
                               '    t.im = wRe * b->im + wIm * b->re;',
                               'static void FFTButterfly(FFTComplex* a, FFTComplex* b, FFTComplex* w) {\n'
                               '    FFTComplex t;\n'
                               '    t.re = w->re * b->re - w->im * b->im;\n'
                               '    t.im = w->re * b->im + w->im * b->re;'),
                              ('FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);',
                               'FFTButterfly(&data[j][c], &data[j + le][c], &w);'),
                              ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                               '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                               '        w.re = 1.0f;\n'
                               '        w.im = 0.0f;\n',
                               '        w.re = 1.0f;\n'
                               '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                               '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                               '        w.im = 0.0f;\n')],
 'byval_imfirst bfptr ww': [('static void FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                             '    f32 im = a->re * b->im + a->im * b->re;\n'
                             '    a->re = a->re * b->re - a->im * b->im;\n'
                             '    a->im = im;\n'
                             '}\n',
                             'static FFTComplex FFTComplexMul(FFTComplex a, FFTComplex b) {\n'
                             '    FFTComplex r;\n'
                             '    r.im = a.re * b.im + a.im * b.re;\n'
                             '    r.re = a.re * b.re - a.im * b.im;\n'
                             '    return r;\n'
                             '}\n'),
                            ('            FFTComplexMul(&w, &step);\n', '            w = FFTComplexMul(w, step);\n'),
                            ('static void FFTButterfly(FFTComplex* a, FFTComplex* b, f32 wRe, f32 wIm) {\n'
                             '    FFTComplex t;\n'
                             '    t.re = wRe * b->re - wIm * b->im;\n'
                             '    t.im = wRe * b->im + wIm * b->re;',
                             'static void FFTButterfly(FFTComplex* a, FFTComplex* b, FFTComplex* w) {\n'
                             '    FFTComplex t;\n'
                             '    t.re = w->re * b->re - w->im * b->im;\n'
                             '    t.im = w->re * b->im + w->im * b->re;'),
                            ('FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);',
                             'FFTButterfly(&data[j][c], &data[j + le][c], &w);'),
                            ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                             '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                             '        w.re = 1.0f;\n'
                             '        w.im = 0.0f;\n',
                             '        w.re = 1.0f;\n'
                             '        w.im = 0.0f;\n'
                             '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                             '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n')],
 'byval_imfirst bfval 0123': [('static void FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                               '    f32 im = a->re * b->im + a->im * b->re;\n'
                               '    a->re = a->re * b->re - a->im * b->im;\n'
                               '    a->im = im;\n'
                               '}\n',
                               'static FFTComplex FFTComplexMul(FFTComplex a, FFTComplex b) {\n'
                               '    FFTComplex r;\n'
                               '    r.im = a.re * b.im + a.im * b.re;\n'
                               '    r.re = a.re * b.re - a.im * b.im;\n'
                               '    return r;\n'
                               '}\n'),
                              ('            FFTComplexMul(&w, &step);\n', '            w = FFTComplexMul(w, step);\n'),
                              ('static void FFTButterfly(FFTComplex* a, FFTComplex* b, f32 wRe, f32 wIm) {\n'
                               '    FFTComplex t;\n'
                               '    t.re = wRe * b->re - wIm * b->im;\n'
                               '    t.im = wRe * b->im + wIm * b->re;',
                               'static void FFTButterfly(FFTComplex* a, FFTComplex* b, FFTComplex w) {\n'
                               '    FFTComplex t;\n'
                               '    t.re = w.re * b->re - w.im * b->im;\n'
                               '    t.im = w.re * b->im + w.im * b->re;'),
                              ('FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);',
                               'FFTButterfly(&data[j][c], &data[j + le][c], w);')],
 'byval_imfirst bfval 2013': [('static void FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                               '    f32 im = a->re * b->im + a->im * b->re;\n'
                               '    a->re = a->re * b->re - a->im * b->im;\n'
                               '    a->im = im;\n'
                               '}\n',
                               'static FFTComplex FFTComplexMul(FFTComplex a, FFTComplex b) {\n'
                               '    FFTComplex r;\n'
                               '    r.im = a.re * b.im + a.im * b.re;\n'
                               '    r.re = a.re * b.re - a.im * b.im;\n'
                               '    return r;\n'
                               '}\n'),
                              ('            FFTComplexMul(&w, &step);\n', '            w = FFTComplexMul(w, step);\n'),
                              ('static void FFTButterfly(FFTComplex* a, FFTComplex* b, f32 wRe, f32 wIm) {\n'
                               '    FFTComplex t;\n'
                               '    t.re = wRe * b->re - wIm * b->im;\n'
                               '    t.im = wRe * b->im + wIm * b->re;',
                               'static void FFTButterfly(FFTComplex* a, FFTComplex* b, FFTComplex w) {\n'
                               '    FFTComplex t;\n'
                               '    t.re = w.re * b->re - w.im * b->im;\n'
                               '    t.im = w.re * b->im + w.im * b->re;'),
                              ('FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);',
                               'FFTButterfly(&data[j][c], &data[j + le][c], w);'),
                              ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                               '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                               '        w.re = 1.0f;\n'
                               '        w.im = 0.0f;\n',
                               '        w.re = 1.0f;\n'
                               '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                               '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                               '        w.im = 0.0f;\n')],
 'byval_imfirst bfval ww': [('static void FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                             '    f32 im = a->re * b->im + a->im * b->re;\n'
                             '    a->re = a->re * b->re - a->im * b->im;\n'
                             '    a->im = im;\n'
                             '}\n',
                             'static FFTComplex FFTComplexMul(FFTComplex a, FFTComplex b) {\n'
                             '    FFTComplex r;\n'
                             '    r.im = a.re * b.im + a.im * b.re;\n'
                             '    r.re = a.re * b.re - a.im * b.im;\n'
                             '    return r;\n'
                             '}\n'),
                            ('            FFTComplexMul(&w, &step);\n', '            w = FFTComplexMul(w, step);\n'),
                            ('static void FFTButterfly(FFTComplex* a, FFTComplex* b, f32 wRe, f32 wIm) {\n'
                             '    FFTComplex t;\n'
                             '    t.re = wRe * b->re - wIm * b->im;\n'
                             '    t.im = wRe * b->im + wIm * b->re;',
                             'static void FFTButterfly(FFTComplex* a, FFTComplex* b, FFTComplex w) {\n'
                             '    FFTComplex t;\n'
                             '    t.re = w.re * b->re - w.im * b->im;\n'
                             '    t.im = w.re * b->im + w.im * b->re;'),
                            ('FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);',
                             'FFTButterfly(&data[j][c], &data[j + le][c], w);'),
                            ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                             '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                             '        w.re = 1.0f;\n'
                             '        w.im = 0.0f;\n',
                             '        w.re = 1.0f;\n'
                             '        w.im = 0.0f;\n'
                             '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                             '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n')],
 'ptr_ret bfcur 0123': [('static void FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                         '    f32 im = a->re * b->im + a->im * b->re;\n'
                         '    a->re = a->re * b->re - a->im * b->im;\n'
                         '    a->im = im;\n'
                         '}\n',
                         'static FFTComplex FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                         '    FFTComplex r;\n'
                         '    r.re = a->re * b->re - a->im * b->im;\n'
                         '    r.im = a->re * b->im + a->im * b->re;\n'
                         '    return r;\n'
                         '}\n'),
                        ('            FFTComplexMul(&w, &step);\n', '            w = FFTComplexMul(&w, &step);\n')],
 'ptr_ret bfcur 2013': [('static void FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                         '    f32 im = a->re * b->im + a->im * b->re;\n'
                         '    a->re = a->re * b->re - a->im * b->im;\n'
                         '    a->im = im;\n'
                         '}\n',
                         'static FFTComplex FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                         '    FFTComplex r;\n'
                         '    r.re = a->re * b->re - a->im * b->im;\n'
                         '    r.im = a->re * b->im + a->im * b->re;\n'
                         '    return r;\n'
                         '}\n'),
                        ('            FFTComplexMul(&w, &step);\n', '            w = FFTComplexMul(&w, &step);\n'),
                        ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                         '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                         '        w.re = 1.0f;\n'
                         '        w.im = 0.0f;\n',
                         '        w.re = 1.0f;\n'
                         '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                         '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                         '        w.im = 0.0f;\n')],
 'ptr_ret bfcur ww': [('static void FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                       '    f32 im = a->re * b->im + a->im * b->re;\n'
                       '    a->re = a->re * b->re - a->im * b->im;\n'
                       '    a->im = im;\n'
                       '}\n',
                       'static FFTComplex FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                       '    FFTComplex r;\n'
                       '    r.re = a->re * b->re - a->im * b->im;\n'
                       '    r.im = a->re * b->im + a->im * b->re;\n'
                       '    return r;\n'
                       '}\n'),
                      ('            FFTComplexMul(&w, &step);\n', '            w = FFTComplexMul(&w, &step);\n'),
                      ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                       '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                       '        w.re = 1.0f;\n'
                       '        w.im = 0.0f;\n',
                       '        w.re = 1.0f;\n'
                       '        w.im = 0.0f;\n'
                       '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                       '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n')],
 'ptr_ret bfptr 0123': [('static void FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                         '    f32 im = a->re * b->im + a->im * b->re;\n'
                         '    a->re = a->re * b->re - a->im * b->im;\n'
                         '    a->im = im;\n'
                         '}\n',
                         'static FFTComplex FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                         '    FFTComplex r;\n'
                         '    r.re = a->re * b->re - a->im * b->im;\n'
                         '    r.im = a->re * b->im + a->im * b->re;\n'
                         '    return r;\n'
                         '}\n'),
                        ('            FFTComplexMul(&w, &step);\n', '            w = FFTComplexMul(&w, &step);\n'),
                        ('static void FFTButterfly(FFTComplex* a, FFTComplex* b, f32 wRe, f32 wIm) {\n'
                         '    FFTComplex t;\n'
                         '    t.re = wRe * b->re - wIm * b->im;\n'
                         '    t.im = wRe * b->im + wIm * b->re;',
                         'static void FFTButterfly(FFTComplex* a, FFTComplex* b, FFTComplex* w) {\n'
                         '    FFTComplex t;\n'
                         '    t.re = w->re * b->re - w->im * b->im;\n'
                         '    t.im = w->re * b->im + w->im * b->re;'),
                        ('FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);',
                         'FFTButterfly(&data[j][c], &data[j + le][c], &w);')],
 'ptr_ret bfptr 2013': [('static void FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                         '    f32 im = a->re * b->im + a->im * b->re;\n'
                         '    a->re = a->re * b->re - a->im * b->im;\n'
                         '    a->im = im;\n'
                         '}\n',
                         'static FFTComplex FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                         '    FFTComplex r;\n'
                         '    r.re = a->re * b->re - a->im * b->im;\n'
                         '    r.im = a->re * b->im + a->im * b->re;\n'
                         '    return r;\n'
                         '}\n'),
                        ('            FFTComplexMul(&w, &step);\n', '            w = FFTComplexMul(&w, &step);\n'),
                        ('static void FFTButterfly(FFTComplex* a, FFTComplex* b, f32 wRe, f32 wIm) {\n'
                         '    FFTComplex t;\n'
                         '    t.re = wRe * b->re - wIm * b->im;\n'
                         '    t.im = wRe * b->im + wIm * b->re;',
                         'static void FFTButterfly(FFTComplex* a, FFTComplex* b, FFTComplex* w) {\n'
                         '    FFTComplex t;\n'
                         '    t.re = w->re * b->re - w->im * b->im;\n'
                         '    t.im = w->re * b->im + w->im * b->re;'),
                        ('FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);',
                         'FFTButterfly(&data[j][c], &data[j + le][c], &w);'),
                        ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                         '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                         '        w.re = 1.0f;\n'
                         '        w.im = 0.0f;\n',
                         '        w.re = 1.0f;\n'
                         '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                         '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                         '        w.im = 0.0f;\n')],
 'ptr_ret bfptr ww': [('static void FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                       '    f32 im = a->re * b->im + a->im * b->re;\n'
                       '    a->re = a->re * b->re - a->im * b->im;\n'
                       '    a->im = im;\n'
                       '}\n',
                       'static FFTComplex FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                       '    FFTComplex r;\n'
                       '    r.re = a->re * b->re - a->im * b->im;\n'
                       '    r.im = a->re * b->im + a->im * b->re;\n'
                       '    return r;\n'
                       '}\n'),
                      ('            FFTComplexMul(&w, &step);\n', '            w = FFTComplexMul(&w, &step);\n'),
                      ('static void FFTButterfly(FFTComplex* a, FFTComplex* b, f32 wRe, f32 wIm) {\n'
                       '    FFTComplex t;\n'
                       '    t.re = wRe * b->re - wIm * b->im;\n'
                       '    t.im = wRe * b->im + wIm * b->re;',
                       'static void FFTButterfly(FFTComplex* a, FFTComplex* b, FFTComplex* w) {\n'
                       '    FFTComplex t;\n'
                       '    t.re = w->re * b->re - w->im * b->im;\n'
                       '    t.im = w->re * b->im + w->im * b->re;'),
                      ('FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);',
                       'FFTButterfly(&data[j][c], &data[j + le][c], &w);'),
                      ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                       '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                       '        w.re = 1.0f;\n'
                       '        w.im = 0.0f;\n',
                       '        w.re = 1.0f;\n'
                       '        w.im = 0.0f;\n'
                       '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                       '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n')],
 'ptr_ret bfval 0123': [('static void FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                         '    f32 im = a->re * b->im + a->im * b->re;\n'
                         '    a->re = a->re * b->re - a->im * b->im;\n'
                         '    a->im = im;\n'
                         '}\n',
                         'static FFTComplex FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                         '    FFTComplex r;\n'
                         '    r.re = a->re * b->re - a->im * b->im;\n'
                         '    r.im = a->re * b->im + a->im * b->re;\n'
                         '    return r;\n'
                         '}\n'),
                        ('            FFTComplexMul(&w, &step);\n', '            w = FFTComplexMul(&w, &step);\n'),
                        ('static void FFTButterfly(FFTComplex* a, FFTComplex* b, f32 wRe, f32 wIm) {\n'
                         '    FFTComplex t;\n'
                         '    t.re = wRe * b->re - wIm * b->im;\n'
                         '    t.im = wRe * b->im + wIm * b->re;',
                         'static void FFTButterfly(FFTComplex* a, FFTComplex* b, FFTComplex w) {\n'
                         '    FFTComplex t;\n'
                         '    t.re = w.re * b->re - w.im * b->im;\n'
                         '    t.im = w.re * b->im + w.im * b->re;'),
                        ('FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);',
                         'FFTButterfly(&data[j][c], &data[j + le][c], w);')],
 'ptr_ret bfval 2013': [('static void FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                         '    f32 im = a->re * b->im + a->im * b->re;\n'
                         '    a->re = a->re * b->re - a->im * b->im;\n'
                         '    a->im = im;\n'
                         '}\n',
                         'static FFTComplex FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                         '    FFTComplex r;\n'
                         '    r.re = a->re * b->re - a->im * b->im;\n'
                         '    r.im = a->re * b->im + a->im * b->re;\n'
                         '    return r;\n'
                         '}\n'),
                        ('            FFTComplexMul(&w, &step);\n', '            w = FFTComplexMul(&w, &step);\n'),
                        ('static void FFTButterfly(FFTComplex* a, FFTComplex* b, f32 wRe, f32 wIm) {\n'
                         '    FFTComplex t;\n'
                         '    t.re = wRe * b->re - wIm * b->im;\n'
                         '    t.im = wRe * b->im + wIm * b->re;',
                         'static void FFTButterfly(FFTComplex* a, FFTComplex* b, FFTComplex w) {\n'
                         '    FFTComplex t;\n'
                         '    t.re = w.re * b->re - w.im * b->im;\n'
                         '    t.im = w.re * b->im + w.im * b->re;'),
                        ('FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);',
                         'FFTButterfly(&data[j][c], &data[j + le][c], w);'),
                        ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                         '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                         '        w.re = 1.0f;\n'
                         '        w.im = 0.0f;\n',
                         '        w.re = 1.0f;\n'
                         '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                         '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                         '        w.im = 0.0f;\n')],
 'ptr_ret bfval ww': [('static void FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                       '    f32 im = a->re * b->im + a->im * b->re;\n'
                       '    a->re = a->re * b->re - a->im * b->im;\n'
                       '    a->im = im;\n'
                       '}\n',
                       'static FFTComplex FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                       '    FFTComplex r;\n'
                       '    r.re = a->re * b->re - a->im * b->im;\n'
                       '    r.im = a->re * b->im + a->im * b->re;\n'
                       '    return r;\n'
                       '}\n'),
                      ('            FFTComplexMul(&w, &step);\n', '            w = FFTComplexMul(&w, &step);\n'),
                      ('static void FFTButterfly(FFTComplex* a, FFTComplex* b, f32 wRe, f32 wIm) {\n'
                       '    FFTComplex t;\n'
                       '    t.re = wRe * b->re - wIm * b->im;\n'
                       '    t.im = wRe * b->im + wIm * b->re;',
                       'static void FFTButterfly(FFTComplex* a, FFTComplex* b, FFTComplex w) {\n'
                       '    FFTComplex t;\n'
                       '    t.re = w.re * b->re - w.im * b->im;\n'
                       '    t.im = w.re * b->im + w.im * b->re;'),
                      ('FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);',
                       'FFTButterfly(&data[j][c], &data[j + le][c], w);'),
                      ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                       '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                       '        w.re = 1.0f;\n'
                       '        w.im = 0.0f;\n',
                       '        w.re = 1.0f;\n'
                       '        w.im = 0.0f;\n'
                       '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                       '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n')],
 'out3 bfcur 0123': [('static void FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                      '    f32 im = a->re * b->im + a->im * b->re;\n'
                      '    a->re = a->re * b->re - a->im * b->im;\n'
                      '    a->im = im;\n'
                      '}\n',
                      'static void FFTComplexMul(FFTComplex* out, FFTComplex* a, FFTComplex* b) {\n'
                      '    FFTComplex r;\n'
                      '    r.re = a->re * b->re - a->im * b->im;\n'
                      '    r.im = a->re * b->im + a->im * b->re;\n'
                      '    *out = r;\n'
                      '}\n'),
                     ('            FFTComplexMul(&w, &step);\n', '            FFTComplexMul(&w, &w, &step);\n')],
 'out3 bfcur 2013': [('static void FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                      '    f32 im = a->re * b->im + a->im * b->re;\n'
                      '    a->re = a->re * b->re - a->im * b->im;\n'
                      '    a->im = im;\n'
                      '}\n',
                      'static void FFTComplexMul(FFTComplex* out, FFTComplex* a, FFTComplex* b) {\n'
                      '    FFTComplex r;\n'
                      '    r.re = a->re * b->re - a->im * b->im;\n'
                      '    r.im = a->re * b->im + a->im * b->re;\n'
                      '    *out = r;\n'
                      '}\n'),
                     ('            FFTComplexMul(&w, &step);\n', '            FFTComplexMul(&w, &w, &step);\n'),
                     ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                      '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                      '        w.re = 1.0f;\n'
                      '        w.im = 0.0f;\n',
                      '        w.re = 1.0f;\n'
                      '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                      '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                      '        w.im = 0.0f;\n')],
 'out3 bfcur ww': [('static void FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                    '    f32 im = a->re * b->im + a->im * b->re;\n'
                    '    a->re = a->re * b->re - a->im * b->im;\n'
                    '    a->im = im;\n'
                    '}\n',
                    'static void FFTComplexMul(FFTComplex* out, FFTComplex* a, FFTComplex* b) {\n'
                    '    FFTComplex r;\n'
                    '    r.re = a->re * b->re - a->im * b->im;\n'
                    '    r.im = a->re * b->im + a->im * b->re;\n'
                    '    *out = r;\n'
                    '}\n'),
                   ('            FFTComplexMul(&w, &step);\n', '            FFTComplexMul(&w, &w, &step);\n'),
                   ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                    '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                    '        w.re = 1.0f;\n'
                    '        w.im = 0.0f;\n',
                    '        w.re = 1.0f;\n'
                    '        w.im = 0.0f;\n'
                    '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                    '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n')],
 'out3 bfptr 0123': [('static void FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                      '    f32 im = a->re * b->im + a->im * b->re;\n'
                      '    a->re = a->re * b->re - a->im * b->im;\n'
                      '    a->im = im;\n'
                      '}\n',
                      'static void FFTComplexMul(FFTComplex* out, FFTComplex* a, FFTComplex* b) {\n'
                      '    FFTComplex r;\n'
                      '    r.re = a->re * b->re - a->im * b->im;\n'
                      '    r.im = a->re * b->im + a->im * b->re;\n'
                      '    *out = r;\n'
                      '}\n'),
                     ('            FFTComplexMul(&w, &step);\n', '            FFTComplexMul(&w, &w, &step);\n'),
                     ('static void FFTButterfly(FFTComplex* a, FFTComplex* b, f32 wRe, f32 wIm) {\n'
                      '    FFTComplex t;\n'
                      '    t.re = wRe * b->re - wIm * b->im;\n'
                      '    t.im = wRe * b->im + wIm * b->re;',
                      'static void FFTButterfly(FFTComplex* a, FFTComplex* b, FFTComplex* w) {\n'
                      '    FFTComplex t;\n'
                      '    t.re = w->re * b->re - w->im * b->im;\n'
                      '    t.im = w->re * b->im + w->im * b->re;'),
                     ('FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);',
                      'FFTButterfly(&data[j][c], &data[j + le][c], &w);')],
 'out3 bfptr 2013': [('static void FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                      '    f32 im = a->re * b->im + a->im * b->re;\n'
                      '    a->re = a->re * b->re - a->im * b->im;\n'
                      '    a->im = im;\n'
                      '}\n',
                      'static void FFTComplexMul(FFTComplex* out, FFTComplex* a, FFTComplex* b) {\n'
                      '    FFTComplex r;\n'
                      '    r.re = a->re * b->re - a->im * b->im;\n'
                      '    r.im = a->re * b->im + a->im * b->re;\n'
                      '    *out = r;\n'
                      '}\n'),
                     ('            FFTComplexMul(&w, &step);\n', '            FFTComplexMul(&w, &w, &step);\n'),
                     ('static void FFTButterfly(FFTComplex* a, FFTComplex* b, f32 wRe, f32 wIm) {\n'
                      '    FFTComplex t;\n'
                      '    t.re = wRe * b->re - wIm * b->im;\n'
                      '    t.im = wRe * b->im + wIm * b->re;',
                      'static void FFTButterfly(FFTComplex* a, FFTComplex* b, FFTComplex* w) {\n'
                      '    FFTComplex t;\n'
                      '    t.re = w->re * b->re - w->im * b->im;\n'
                      '    t.im = w->re * b->im + w->im * b->re;'),
                     ('FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);',
                      'FFTButterfly(&data[j][c], &data[j + le][c], &w);'),
                     ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                      '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                      '        w.re = 1.0f;\n'
                      '        w.im = 0.0f;\n',
                      '        w.re = 1.0f;\n'
                      '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                      '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                      '        w.im = 0.0f;\n')],
 'out3 bfptr ww': [('static void FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                    '    f32 im = a->re * b->im + a->im * b->re;\n'
                    '    a->re = a->re * b->re - a->im * b->im;\n'
                    '    a->im = im;\n'
                    '}\n',
                    'static void FFTComplexMul(FFTComplex* out, FFTComplex* a, FFTComplex* b) {\n'
                    '    FFTComplex r;\n'
                    '    r.re = a->re * b->re - a->im * b->im;\n'
                    '    r.im = a->re * b->im + a->im * b->re;\n'
                    '    *out = r;\n'
                    '}\n'),
                   ('            FFTComplexMul(&w, &step);\n', '            FFTComplexMul(&w, &w, &step);\n'),
                   ('static void FFTButterfly(FFTComplex* a, FFTComplex* b, f32 wRe, f32 wIm) {\n'
                    '    FFTComplex t;\n'
                    '    t.re = wRe * b->re - wIm * b->im;\n'
                    '    t.im = wRe * b->im + wIm * b->re;',
                    'static void FFTButterfly(FFTComplex* a, FFTComplex* b, FFTComplex* w) {\n'
                    '    FFTComplex t;\n'
                    '    t.re = w->re * b->re - w->im * b->im;\n'
                    '    t.im = w->re * b->im + w->im * b->re;'),
                   ('FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);',
                    'FFTButterfly(&data[j][c], &data[j + le][c], &w);'),
                   ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                    '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                    '        w.re = 1.0f;\n'
                    '        w.im = 0.0f;\n',
                    '        w.re = 1.0f;\n'
                    '        w.im = 0.0f;\n'
                    '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                    '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n')],
 'out3 bfval 0123': [('static void FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                      '    f32 im = a->re * b->im + a->im * b->re;\n'
                      '    a->re = a->re * b->re - a->im * b->im;\n'
                      '    a->im = im;\n'
                      '}\n',
                      'static void FFTComplexMul(FFTComplex* out, FFTComplex* a, FFTComplex* b) {\n'
                      '    FFTComplex r;\n'
                      '    r.re = a->re * b->re - a->im * b->im;\n'
                      '    r.im = a->re * b->im + a->im * b->re;\n'
                      '    *out = r;\n'
                      '}\n'),
                     ('            FFTComplexMul(&w, &step);\n', '            FFTComplexMul(&w, &w, &step);\n'),
                     ('static void FFTButterfly(FFTComplex* a, FFTComplex* b, f32 wRe, f32 wIm) {\n'
                      '    FFTComplex t;\n'
                      '    t.re = wRe * b->re - wIm * b->im;\n'
                      '    t.im = wRe * b->im + wIm * b->re;',
                      'static void FFTButterfly(FFTComplex* a, FFTComplex* b, FFTComplex w) {\n'
                      '    FFTComplex t;\n'
                      '    t.re = w.re * b->re - w.im * b->im;\n'
                      '    t.im = w.re * b->im + w.im * b->re;'),
                     ('FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);',
                      'FFTButterfly(&data[j][c], &data[j + le][c], w);')],
 'out3 bfval 2013': [('static void FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                      '    f32 im = a->re * b->im + a->im * b->re;\n'
                      '    a->re = a->re * b->re - a->im * b->im;\n'
                      '    a->im = im;\n'
                      '}\n',
                      'static void FFTComplexMul(FFTComplex* out, FFTComplex* a, FFTComplex* b) {\n'
                      '    FFTComplex r;\n'
                      '    r.re = a->re * b->re - a->im * b->im;\n'
                      '    r.im = a->re * b->im + a->im * b->re;\n'
                      '    *out = r;\n'
                      '}\n'),
                     ('            FFTComplexMul(&w, &step);\n', '            FFTComplexMul(&w, &w, &step);\n'),
                     ('static void FFTButterfly(FFTComplex* a, FFTComplex* b, f32 wRe, f32 wIm) {\n'
                      '    FFTComplex t;\n'
                      '    t.re = wRe * b->re - wIm * b->im;\n'
                      '    t.im = wRe * b->im + wIm * b->re;',
                      'static void FFTButterfly(FFTComplex* a, FFTComplex* b, FFTComplex w) {\n'
                      '    FFTComplex t;\n'
                      '    t.re = w.re * b->re - w.im * b->im;\n'
                      '    t.im = w.re * b->im + w.im * b->re;'),
                     ('FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);',
                      'FFTButterfly(&data[j][c], &data[j + le][c], w);'),
                     ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                      '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                      '        w.re = 1.0f;\n'
                      '        w.im = 0.0f;\n',
                      '        w.re = 1.0f;\n'
                      '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                      '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                      '        w.im = 0.0f;\n')],
 'out3 bfval ww': [('static void FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                    '    f32 im = a->re * b->im + a->im * b->re;\n'
                    '    a->re = a->re * b->re - a->im * b->im;\n'
                    '    a->im = im;\n'
                    '}\n',
                    'static void FFTComplexMul(FFTComplex* out, FFTComplex* a, FFTComplex* b) {\n'
                    '    FFTComplex r;\n'
                    '    r.re = a->re * b->re - a->im * b->im;\n'
                    '    r.im = a->re * b->im + a->im * b->re;\n'
                    '    *out = r;\n'
                    '}\n'),
                   ('            FFTComplexMul(&w, &step);\n', '            FFTComplexMul(&w, &w, &step);\n'),
                   ('static void FFTButterfly(FFTComplex* a, FFTComplex* b, f32 wRe, f32 wIm) {\n'
                    '    FFTComplex t;\n'
                    '    t.re = wRe * b->re - wIm * b->im;\n'
                    '    t.im = wRe * b->im + wIm * b->re;',
                    'static void FFTButterfly(FFTComplex* a, FFTComplex* b, FFTComplex w) {\n'
                    '    FFTComplex t;\n'
                    '    t.re = w.re * b->re - w.im * b->im;\n'
                    '    t.im = w.re * b->im + w.im * b->re;'),
                   ('FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);',
                    'FFTButterfly(&data[j][c], &data[j + le][c], w);'),
                   ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                    '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                    '        w.re = 1.0f;\n'
                    '        w.im = 0.0f;\n',
                    '        w.re = 1.0f;\n'
                    '        w.im = 0.0f;\n'
                    '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                    '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n')],
 'out3_im bfcur 0123': [('static void FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                         '    f32 im = a->re * b->im + a->im * b->re;\n'
                         '    a->re = a->re * b->re - a->im * b->im;\n'
                         '    a->im = im;\n'
                         '}\n',
                         'static void FFTComplexMul(FFTComplex* out, FFTComplex* a, FFTComplex* b) {\n'
                         '    f32 im = a->re * b->im + a->im * b->re;\n'
                         '    out->re = a->re * b->re - a->im * b->im;\n'
                         '    out->im = im;\n'
                         '}\n'),
                        ('            FFTComplexMul(&w, &step);\n', '            FFTComplexMul(&w, &w, &step);\n')],
 'out3_im bfcur 2013': [('static void FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                         '    f32 im = a->re * b->im + a->im * b->re;\n'
                         '    a->re = a->re * b->re - a->im * b->im;\n'
                         '    a->im = im;\n'
                         '}\n',
                         'static void FFTComplexMul(FFTComplex* out, FFTComplex* a, FFTComplex* b) {\n'
                         '    f32 im = a->re * b->im + a->im * b->re;\n'
                         '    out->re = a->re * b->re - a->im * b->im;\n'
                         '    out->im = im;\n'
                         '}\n'),
                        ('            FFTComplexMul(&w, &step);\n', '            FFTComplexMul(&w, &w, &step);\n'),
                        ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                         '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                         '        w.re = 1.0f;\n'
                         '        w.im = 0.0f;\n',
                         '        w.re = 1.0f;\n'
                         '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                         '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                         '        w.im = 0.0f;\n')],
 'out3_im bfcur ww': [('static void FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                       '    f32 im = a->re * b->im + a->im * b->re;\n'
                       '    a->re = a->re * b->re - a->im * b->im;\n'
                       '    a->im = im;\n'
                       '}\n',
                       'static void FFTComplexMul(FFTComplex* out, FFTComplex* a, FFTComplex* b) {\n'
                       '    f32 im = a->re * b->im + a->im * b->re;\n'
                       '    out->re = a->re * b->re - a->im * b->im;\n'
                       '    out->im = im;\n'
                       '}\n'),
                      ('            FFTComplexMul(&w, &step);\n', '            FFTComplexMul(&w, &w, &step);\n'),
                      ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                       '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                       '        w.re = 1.0f;\n'
                       '        w.im = 0.0f;\n',
                       '        w.re = 1.0f;\n'
                       '        w.im = 0.0f;\n'
                       '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                       '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n')],
 'out3_im bfptr 0123': [('static void FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                         '    f32 im = a->re * b->im + a->im * b->re;\n'
                         '    a->re = a->re * b->re - a->im * b->im;\n'
                         '    a->im = im;\n'
                         '}\n',
                         'static void FFTComplexMul(FFTComplex* out, FFTComplex* a, FFTComplex* b) {\n'
                         '    f32 im = a->re * b->im + a->im * b->re;\n'
                         '    out->re = a->re * b->re - a->im * b->im;\n'
                         '    out->im = im;\n'
                         '}\n'),
                        ('            FFTComplexMul(&w, &step);\n', '            FFTComplexMul(&w, &w, &step);\n'),
                        ('static void FFTButterfly(FFTComplex* a, FFTComplex* b, f32 wRe, f32 wIm) {\n'
                         '    FFTComplex t;\n'
                         '    t.re = wRe * b->re - wIm * b->im;\n'
                         '    t.im = wRe * b->im + wIm * b->re;',
                         'static void FFTButterfly(FFTComplex* a, FFTComplex* b, FFTComplex* w) {\n'
                         '    FFTComplex t;\n'
                         '    t.re = w->re * b->re - w->im * b->im;\n'
                         '    t.im = w->re * b->im + w->im * b->re;'),
                        ('FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);',
                         'FFTButterfly(&data[j][c], &data[j + le][c], &w);')],
 'out3_im bfptr 2013': [('static void FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                         '    f32 im = a->re * b->im + a->im * b->re;\n'
                         '    a->re = a->re * b->re - a->im * b->im;\n'
                         '    a->im = im;\n'
                         '}\n',
                         'static void FFTComplexMul(FFTComplex* out, FFTComplex* a, FFTComplex* b) {\n'
                         '    f32 im = a->re * b->im + a->im * b->re;\n'
                         '    out->re = a->re * b->re - a->im * b->im;\n'
                         '    out->im = im;\n'
                         '}\n'),
                        ('            FFTComplexMul(&w, &step);\n', '            FFTComplexMul(&w, &w, &step);\n'),
                        ('static void FFTButterfly(FFTComplex* a, FFTComplex* b, f32 wRe, f32 wIm) {\n'
                         '    FFTComplex t;\n'
                         '    t.re = wRe * b->re - wIm * b->im;\n'
                         '    t.im = wRe * b->im + wIm * b->re;',
                         'static void FFTButterfly(FFTComplex* a, FFTComplex* b, FFTComplex* w) {\n'
                         '    FFTComplex t;\n'
                         '    t.re = w->re * b->re - w->im * b->im;\n'
                         '    t.im = w->re * b->im + w->im * b->re;'),
                        ('FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);',
                         'FFTButterfly(&data[j][c], &data[j + le][c], &w);'),
                        ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                         '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                         '        w.re = 1.0f;\n'
                         '        w.im = 0.0f;\n',
                         '        w.re = 1.0f;\n'
                         '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                         '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                         '        w.im = 0.0f;\n')],
 'out3_im bfptr ww': [('static void FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                       '    f32 im = a->re * b->im + a->im * b->re;\n'
                       '    a->re = a->re * b->re - a->im * b->im;\n'
                       '    a->im = im;\n'
                       '}\n',
                       'static void FFTComplexMul(FFTComplex* out, FFTComplex* a, FFTComplex* b) {\n'
                       '    f32 im = a->re * b->im + a->im * b->re;\n'
                       '    out->re = a->re * b->re - a->im * b->im;\n'
                       '    out->im = im;\n'
                       '}\n'),
                      ('            FFTComplexMul(&w, &step);\n', '            FFTComplexMul(&w, &w, &step);\n'),
                      ('static void FFTButterfly(FFTComplex* a, FFTComplex* b, f32 wRe, f32 wIm) {\n'
                       '    FFTComplex t;\n'
                       '    t.re = wRe * b->re - wIm * b->im;\n'
                       '    t.im = wRe * b->im + wIm * b->re;',
                       'static void FFTButterfly(FFTComplex* a, FFTComplex* b, FFTComplex* w) {\n'
                       '    FFTComplex t;\n'
                       '    t.re = w->re * b->re - w->im * b->im;\n'
                       '    t.im = w->re * b->im + w->im * b->re;'),
                      ('FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);',
                       'FFTButterfly(&data[j][c], &data[j + le][c], &w);'),
                      ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                       '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                       '        w.re = 1.0f;\n'
                       '        w.im = 0.0f;\n',
                       '        w.re = 1.0f;\n'
                       '        w.im = 0.0f;\n'
                       '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                       '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n')],
 'out3_im bfval 0123': [('static void FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                         '    f32 im = a->re * b->im + a->im * b->re;\n'
                         '    a->re = a->re * b->re - a->im * b->im;\n'
                         '    a->im = im;\n'
                         '}\n',
                         'static void FFTComplexMul(FFTComplex* out, FFTComplex* a, FFTComplex* b) {\n'
                         '    f32 im = a->re * b->im + a->im * b->re;\n'
                         '    out->re = a->re * b->re - a->im * b->im;\n'
                         '    out->im = im;\n'
                         '}\n'),
                        ('            FFTComplexMul(&w, &step);\n', '            FFTComplexMul(&w, &w, &step);\n'),
                        ('static void FFTButterfly(FFTComplex* a, FFTComplex* b, f32 wRe, f32 wIm) {\n'
                         '    FFTComplex t;\n'
                         '    t.re = wRe * b->re - wIm * b->im;\n'
                         '    t.im = wRe * b->im + wIm * b->re;',
                         'static void FFTButterfly(FFTComplex* a, FFTComplex* b, FFTComplex w) {\n'
                         '    FFTComplex t;\n'
                         '    t.re = w.re * b->re - w.im * b->im;\n'
                         '    t.im = w.re * b->im + w.im * b->re;'),
                        ('FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);',
                         'FFTButterfly(&data[j][c], &data[j + le][c], w);')],
 'out3_im bfval 2013': [('static void FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                         '    f32 im = a->re * b->im + a->im * b->re;\n'
                         '    a->re = a->re * b->re - a->im * b->im;\n'
                         '    a->im = im;\n'
                         '}\n',
                         'static void FFTComplexMul(FFTComplex* out, FFTComplex* a, FFTComplex* b) {\n'
                         '    f32 im = a->re * b->im + a->im * b->re;\n'
                         '    out->re = a->re * b->re - a->im * b->im;\n'
                         '    out->im = im;\n'
                         '}\n'),
                        ('            FFTComplexMul(&w, &step);\n', '            FFTComplexMul(&w, &w, &step);\n'),
                        ('static void FFTButterfly(FFTComplex* a, FFTComplex* b, f32 wRe, f32 wIm) {\n'
                         '    FFTComplex t;\n'
                         '    t.re = wRe * b->re - wIm * b->im;\n'
                         '    t.im = wRe * b->im + wIm * b->re;',
                         'static void FFTButterfly(FFTComplex* a, FFTComplex* b, FFTComplex w) {\n'
                         '    FFTComplex t;\n'
                         '    t.re = w.re * b->re - w.im * b->im;\n'
                         '    t.im = w.re * b->im + w.im * b->re;'),
                        ('FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);',
                         'FFTButterfly(&data[j][c], &data[j + le][c], w);'),
                        ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                         '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                         '        w.re = 1.0f;\n'
                         '        w.im = 0.0f;\n',
                         '        w.re = 1.0f;\n'
                         '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                         '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                         '        w.im = 0.0f;\n')],
 'out3_im bfval ww': [('static void FFTComplexMul(FFTComplex* a, FFTComplex* b) {\n'
                       '    f32 im = a->re * b->im + a->im * b->re;\n'
                       '    a->re = a->re * b->re - a->im * b->im;\n'
                       '    a->im = im;\n'
                       '}\n',
                       'static void FFTComplexMul(FFTComplex* out, FFTComplex* a, FFTComplex* b) {\n'
                       '    f32 im = a->re * b->im + a->im * b->re;\n'
                       '    out->re = a->re * b->re - a->im * b->im;\n'
                       '    out->im = im;\n'
                       '}\n'),
                      ('            FFTComplexMul(&w, &step);\n', '            FFTComplexMul(&w, &w, &step);\n'),
                      ('static void FFTButterfly(FFTComplex* a, FFTComplex* b, f32 wRe, f32 wIm) {\n'
                       '    FFTComplex t;\n'
                       '    t.re = wRe * b->re - wIm * b->im;\n'
                       '    t.im = wRe * b->im + wIm * b->re;',
                       'static void FFTButterfly(FFTComplex* a, FFTComplex* b, FFTComplex w) {\n'
                       '    FFTComplex t;\n'
                       '    t.re = w.re * b->re - w.im * b->im;\n'
                       '    t.im = w.re * b->im + w.im * b->re;'),
                      ('FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);',
                       'FFTButterfly(&data[j][c], &data[j + le][c], w);'),
                      ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                       '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                       '        w.re = 1.0f;\n'
                       '        w.im = 0.0f;\n',
                       '        w.re = 1.0f;\n'
                       '        w.im = 0.0f;\n'
                       '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                       '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n')],
 'cur bfptr 2013': [('static void FFTButterfly(FFTComplex* a, FFTComplex* b, f32 wRe, f32 wIm) {\n'
                     '    FFTComplex t;\n'
                     '    t.re = wRe * b->re - wIm * b->im;\n'
                     '    t.im = wRe * b->im + wIm * b->re;',
                     'static void FFTButterfly(FFTComplex* a, FFTComplex* b, FFTComplex* w) {\n'
                     '    FFTComplex t;\n'
                     '    t.re = w->re * b->re - w->im * b->im;\n'
                     '    t.im = w->re * b->im + w->im * b->re;'),
                    ('FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);',
                     'FFTButterfly(&data[j][c], &data[j + le][c], &w);'),
                    ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                     '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                     '        w.re = 1.0f;\n'
                     '        w.im = 0.0f;\n',
                     '        w.re = 1.0f;\n'
                     '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                     '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                     '        w.im = 0.0f;\n')],
 'cur bfptr ww': [('static void FFTButterfly(FFTComplex* a, FFTComplex* b, f32 wRe, f32 wIm) {\n'
                   '    FFTComplex t;\n'
                   '    t.re = wRe * b->re - wIm * b->im;\n'
                   '    t.im = wRe * b->im + wIm * b->re;',
                   'static void FFTButterfly(FFTComplex* a, FFTComplex* b, FFTComplex* w) {\n'
                   '    FFTComplex t;\n'
                   '    t.re = w->re * b->re - w->im * b->im;\n'
                   '    t.im = w->re * b->im + w->im * b->re;'),
                  ('FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);',
                   'FFTButterfly(&data[j][c], &data[j + le][c], &w);'),
                  ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                   '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                   '        w.re = 1.0f;\n'
                   '        w.im = 0.0f;\n',
                   '        w.re = 1.0f;\n'
                   '        w.im = 0.0f;\n'
                   '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                   '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n')],
 'cur bfval 2013': [('static void FFTButterfly(FFTComplex* a, FFTComplex* b, f32 wRe, f32 wIm) {\n'
                     '    FFTComplex t;\n'
                     '    t.re = wRe * b->re - wIm * b->im;\n'
                     '    t.im = wRe * b->im + wIm * b->re;',
                     'static void FFTButterfly(FFTComplex* a, FFTComplex* b, FFTComplex w) {\n'
                     '    FFTComplex t;\n'
                     '    t.re = w.re * b->re - w.im * b->im;\n'
                     '    t.im = w.re * b->im + w.im * b->re;'),
                    ('FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);',
                     'FFTButterfly(&data[j][c], &data[j + le][c], w);'),
                    ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                     '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                     '        w.re = 1.0f;\n'
                     '        w.im = 0.0f;\n',
                     '        w.re = 1.0f;\n'
                     '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                     '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                     '        w.im = 0.0f;\n')],
 'cur bfval ww': [('static void FFTButterfly(FFTComplex* a, FFTComplex* b, f32 wRe, f32 wIm) {\n'
                   '    FFTComplex t;\n'
                   '    t.re = wRe * b->re - wIm * b->im;\n'
                   '    t.im = wRe * b->im + wIm * b->re;',
                   'static void FFTButterfly(FFTComplex* a, FFTComplex* b, FFTComplex w) {\n'
                   '    FFTComplex t;\n'
                   '    t.re = w.re * b->re - w.im * b->im;\n'
                   '    t.im = w.re * b->im + w.im * b->re;'),
                  ('FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);',
                   'FFTButterfly(&data[j][c], &data[j + le][c], w);'),
                  ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                   '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                   '        w.re = 1.0f;\n'
                   '        w.im = 0.0f;\n',
                   '        w.re = 1.0f;\n'
                   '        w.im = 0.0f;\n'
                   '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                   '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n')],
 '4prod': [('    f32 im = a->re * b->im + a->im * b->re;\n'
            '    a->re = a->re * b->re - a->im * b->im;\n'
            '    a->im = im;\n',
            '    f32 rr = a->re * b->re;\n'
            '    f32 ii = a->im * b->im;\n'
            '    f32 ri = a->re * b->im;\n'
            '    f32 ir = a->im * b->re;\n'
            '\n'
            '    a->re = rr - ii;\n'
            '    a->im = ri + ir;\n')],
 '4prod 2013': [('    f32 im = a->re * b->im + a->im * b->re;\n'
                 '    a->re = a->re * b->re - a->im * b->im;\n'
                 '    a->im = im;\n',
                 '    f32 rr = a->re * b->re;\n'
                 '    f32 ii = a->im * b->im;\n'
                 '    f32 ri = a->re * b->im;\n'
                 '    f32 ir = a->im * b->re;\n'
                 '\n'
                 '    a->re = rr - ii;\n'
                 '    a->im = ri + ir;\n'),
                ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                 '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                 '        w.re = 1.0f;\n'
                 '        w.im = 0.0f;\n',
                 '        w.re = 1.0f;\n'
                 '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                 '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                 '        w.im = 0.0f;\n')],
 '4prod_im': [('    f32 im = a->re * b->im + a->im * b->re;\n'
               '    a->re = a->re * b->re - a->im * b->im;\n'
               '    a->im = im;\n',
               '    f32 ri = a->re * b->im;\n'
               '    f32 ir = a->im * b->re;\n'
               '    f32 rr = a->re * b->re;\n'
               '    f32 ii = a->im * b->im;\n'
               '\n'
               '    a->im = ri + ir;\n'
               '    a->re = rr - ii;\n')],
 '4prod_im 2013': [('    f32 im = a->re * b->im + a->im * b->re;\n'
                    '    a->re = a->re * b->re - a->im * b->im;\n'
                    '    a->im = im;\n',
                    '    f32 ri = a->re * b->im;\n'
                    '    f32 ir = a->im * b->re;\n'
                    '    f32 rr = a->re * b->re;\n'
                    '    f32 ii = a->im * b->im;\n'
                    '\n'
                    '    a->im = ri + ir;\n'
                    '    a->re = rr - ii;\n'),
                   ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                    '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                    '        w.re = 1.0f;\n'
                    '        w.im = 0.0f;\n',
                    '        w.re = 1.0f;\n'
                    '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                    '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                    '        w.im = 0.0f;\n')],
 '4prod_im2': [('    f32 im = a->re * b->im + a->im * b->re;\n'
                '    a->re = a->re * b->re - a->im * b->im;\n'
                '    a->im = im;\n',
                '    f32 ri = a->re * b->im;\n'
                '    f32 ir = a->im * b->re;\n'
                '    f32 rr = a->re * b->re;\n'
                '    f32 ii = a->im * b->im;\n'
                '\n'
                '    a->re = rr - ii;\n'
                '    a->im = ri + ir;\n')],
 '4prod_im2 2013': [('    f32 im = a->re * b->im + a->im * b->re;\n'
                     '    a->re = a->re * b->re - a->im * b->im;\n'
                     '    a->im = im;\n',
                     '    f32 ri = a->re * b->im;\n'
                     '    f32 ir = a->im * b->re;\n'
                     '    f32 rr = a->re * b->re;\n'
                     '    f32 ii = a->im * b->im;\n'
                     '\n'
                     '    a->re = rr - ii;\n'
                     '    a->im = ri + ir;\n'),
                    ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                     '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                     '        w.re = 1.0f;\n'
                     '        w.im = 0.0f;\n',
                     '        w.re = 1.0f;\n'
                     '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                     '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                     '        w.im = 0.0f;\n')],
 'ab': [('    f32 im = a->re * b->im + a->im * b->re;\n    a->re = a->re * b->re - a->im * b->im;\n    a->im = im;\n',
         '    f32 ar = a->re;\n'
         '    f32 ai = a->im;\n'
         '    f32 br = b->re;\n'
         '    f32 bi = b->im;\n'
         '\n'
         '    a->re = ar * br - ai * bi;\n'
         '    a->im = ar * bi + ai * br;\n')],
 'ab 2013': [('    f32 im = a->re * b->im + a->im * b->re;\n'
              '    a->re = a->re * b->re - a->im * b->im;\n'
              '    a->im = im;\n',
              '    f32 ar = a->re;\n'
              '    f32 ai = a->im;\n'
              '    f32 br = b->re;\n'
              '    f32 bi = b->im;\n'
              '\n'
              '    a->re = ar * br - ai * bi;\n'
              '    a->im = ar * bi + ai * br;\n'),
             ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.re = 1.0f;\n'
              '        w.im = 0.0f;\n',
              '        w.re = 1.0f;\n'
              '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
              '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
              '        w.im = 0.0f;\n')],
 'ab_im': [('    f32 im = a->re * b->im + a->im * b->re;\n'
            '    a->re = a->re * b->re - a->im * b->im;\n'
            '    a->im = im;\n',
            '    f32 ar = a->re;\n'
            '    f32 ai = a->im;\n'
            '    f32 br = b->re;\n'
            '    f32 bi = b->im;\n'
            '\n'
            '    a->im = ar * bi + ai * br;\n'
            '    a->re = ar * br - ai * bi;\n')],
 'ab_im 2013': [('    f32 im = a->re * b->im + a->im * b->re;\n'
                 '    a->re = a->re * b->re - a->im * b->im;\n'
                 '    a->im = im;\n',
                 '    f32 ar = a->re;\n'
                 '    f32 ai = a->im;\n'
                 '    f32 br = b->re;\n'
                 '    f32 bi = b->im;\n'
                 '\n'
                 '    a->im = ar * bi + ai * br;\n'
                 '    a->re = ar * br - ai * bi;\n'),
                ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                 '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                 '        w.re = 1.0f;\n'
                 '        w.im = 0.0f;\n',
                 '        w.re = 1.0f;\n'
                 '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                 '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                 '        w.im = 0.0f;\n')],
 're_im': [('    f32 im = a->re * b->im + a->im * b->re;\n'
            '    a->re = a->re * b->re - a->im * b->im;\n'
            '    a->im = im;\n',
            '    f32 re = a->re * b->re - a->im * b->im;\n'
            '    f32 im = a->re * b->im + a->im * b->re;\n'
            '\n'
            '    a->re = re;\n'
            '    a->im = im;\n')],
 're_im 2013': [('    f32 im = a->re * b->im + a->im * b->re;\n'
                 '    a->re = a->re * b->re - a->im * b->im;\n'
                 '    a->im = im;\n',
                 '    f32 re = a->re * b->re - a->im * b->im;\n'
                 '    f32 im = a->re * b->im + a->im * b->re;\n'
                 '\n'
                 '    a->re = re;\n'
                 '    a->im = im;\n'),
                ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                 '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                 '        w.re = 1.0f;\n'
                 '        w.im = 0.0f;\n',
                 '        w.re = 1.0f;\n'
                 '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                 '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                 '        w.im = 0.0f;\n')],
 'im_re': [('    f32 im = a->re * b->im + a->im * b->re;\n'
            '    a->re = a->re * b->re - a->im * b->im;\n'
            '    a->im = im;\n',
            '    f32 im = a->re * b->im + a->im * b->re;\n'
            '    f32 re = a->re * b->re - a->im * b->im;\n'
            '\n'
            '    a->re = re;\n'
            '    a->im = im;\n')],
 'im_re 2013': [('    f32 im = a->re * b->im + a->im * b->re;\n'
                 '    a->re = a->re * b->re - a->im * b->im;\n'
                 '    a->im = im;\n',
                 '    f32 im = a->re * b->im + a->im * b->re;\n'
                 '    f32 re = a->re * b->re - a->im * b->im;\n'
                 '\n'
                 '    a->re = re;\n'
                 '    a->im = im;\n'),
                ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                 '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                 '        w.re = 1.0f;\n'
                 '        w.im = 0.0f;\n',
                 '        w.re = 1.0f;\n'
                 '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                 '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                 '        w.im = 0.0f;\n')],
 'im_re2': [('    f32 im = a->re * b->im + a->im * b->re;\n'
             '    a->re = a->re * b->re - a->im * b->im;\n'
             '    a->im = im;\n',
             '    f32 im = a->re * b->im + a->im * b->re;\n'
             '    f32 re = a->re * b->re - a->im * b->im;\n'
             '\n'
             '    a->im = im;\n'
             '    a->re = re;\n')],
 'im_re2 2013': [('    f32 im = a->re * b->im + a->im * b->re;\n'
                  '    a->re = a->re * b->re - a->im * b->im;\n'
                  '    a->im = im;\n',
                  '    f32 im = a->re * b->im + a->im * b->re;\n'
                  '    f32 re = a->re * b->re - a->im * b->im;\n'
                  '\n'
                  '    a->im = im;\n'
                  '    a->re = re;\n'),
                 ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                  '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                  '        w.re = 1.0f;\n'
                  '        w.im = 0.0f;\n',
                  '        w.re = 1.0f;\n'
                  '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                  '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                  '        w.im = 0.0f;\n')],
 'w top init': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex step;\n'),
                ('    f32 toSinIdx = 4096.0f / (2.0f * Pi);\n',
                 '    FFTComplex w = {1.0f, 0.0f};\n    f32 toSinIdx = 4096.0f / (2.0f * Pi);\n')],
 'w top init2': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex step;\n'),
                 ('    f32 toSinIdx = 4096.0f / (2.0f * Pi);\n',
                  '    f32 toSinIdx = 4096.0f / (2.0f * Pi);\n    FFTComplex w = {1.0f, 0.0f};\n')],
 'w top init noreset': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex step;\n'),
                        ('    f32 toSinIdx = 4096.0f / (2.0f * Pi);\n',
                         '    f32 toSinIdx = 4096.0f / (2.0f * Pi);\n    FFTComplex w = {1.0f, 0.0f};\n'),
                        ('        w.re = 1.0f;\n        w.im = 0.0f;\n', '')],
 'mul decl': [('    f32 im = a->re * b->im + a->im * b->re;\n'
               '    a->re = a->re * b->re - a->im * b->im;\n'
               '    a->im = im;\n',
               '    f32 im;\n'
               '\n'
               '    im = a->re * b->im + a->im * b->re;\n'
               '    a->re = a->re * b->re - a->im * b->im;\n'
               '    a->im = im;\n')],
 'w init top stmt': [('        FFTComplex step;\n        FFTComplex w;\n', '        FFTComplex step;\n'),
                     ('    f32 toSinIdx = 4096.0f / (2.0f * Pi);\n',
                      '    FFTComplex w;\n    f32 toSinIdx = 4096.0f / (2.0f * Pi);\n'),
                     ('    int i;\n    s32 le;\n\n', '    int i;\n    s32 le;\n\n    w.im = 0.0f;\n')],
 'toSinIdx 0123': [('            FFTComplexMul(&w, &step);\n',
                    '            toSinIdx = w.re * step.im + w.im * step.re;\n'
                    '            w.re = w.re * step.re - w.im * step.im;\n'
                    '            w.im = toSinIdx;\n')],
 'angle 2013': [('            FFTComplexMul(&w, &step);\n',
                 '            angle = w.re * step.im + w.im * step.re;\n'
                 '            w.re = w.re * step.re - w.im * step.im;\n'
                 '            w.im = angle;\n'),
                ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                 '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                 '        w.re = 1.0f;\n'
                 '        w.im = 0.0f;\n',
                 '        w.re = 1.0f;\n'
                 '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                 '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                 '        w.im = 0.0f;\n')],
 'toSinIdx 2013': [('            FFTComplexMul(&w, &step);\n',
                    '            toSinIdx = w.re * step.im + w.im * step.re;\n'
                    '            w.re = w.re * step.re - w.im * step.im;\n'
                    '            w.im = toSinIdx;\n'),
                   ('        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                    '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                    '        w.re = 1.0f;\n'
                    '        w.im = 0.0f;\n',
                    '        w.re = 1.0f;\n'
                    '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                    '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                    '        w.im = 0.0f;\n')],
 'wim_end': [('        w.im = 0.0f;\n', ''),
             ('            FFTComplexMul(&w, &step);\n        }\n',
              '            FFTComplexMul(&w, &step);\n        }\n        w.im = 0.0f;\n')],
 'wim_in_j': [('        w.im = 0.0f;\n', ''),
              ('            FFTComplexMul(&w, &step);\n',
               '            w.im = 0.0f;\n            FFTComplexMul(&w, &step);\n')],
 'imfirst sr si t ui ur': [('        f32 angle = -Pi / le;\n'
                            '        FFTComplex step;\n'
                            '        FFTComplex w;\n'
                            '        int m;\n'
                            '        int j;\n'
                            '        int c;\n'
                            '\n'
                            '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                            '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                            '        w.re = 1.0f;\n'
                            '        w.im = 0.0f;\n'
                            '        for (m = 0; m < le; m++) {\n'
                            '            for (j = m; j < n; j += le * 2) {\n'
                            '                for (c = 0; c < 2; c++) {\n'
                            '                    FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);\n'
                            '                }\n'
                            '            }\n'
                            '            FFTComplexMul(&w, &step);\n'
                            '        }\n',
                            '        f32 angle = -Pi / le;\n'
                            '        f32 sr, si, t, ui, ur;\n'
                            '        int m;\n'
                            '        int j;\n'
                            '        int c;\n'
                            '\n'
                            '        sr = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                            '        si = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                            '        ur = 1.0f;\n'
                            '        ui = 0.0f;\n'
                            '        for (m = 0; m < le; m++) {\n'
                            '            for (j = m; j < n; j += le * 2) {\n'
                            '                for (c = 0; c < 2; c++) {\n'
                            '                    FFTButterfly(&data[j][c], &data[j + le][c], ur, ui);\n'
                            '                }\n'
                            '            }\n'
                            '            t = ur * si + ui * sr;\n'
                            '            ur = ur * sr - ui * si;\n'
                            '            ui = t;\n'
                            '        }\n')],
 'refirst sr si t ui ur': [('        f32 angle = -Pi / le;\n'
                            '        FFTComplex step;\n'
                            '        FFTComplex w;\n'
                            '        int m;\n'
                            '        int j;\n'
                            '        int c;\n'
                            '\n'
                            '        step.re = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                            '        step.im = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                            '        w.re = 1.0f;\n'
                            '        w.im = 0.0f;\n'
                            '        for (m = 0; m < le; m++) {\n'
                            '            for (j = m; j < n; j += le * 2) {\n'
                            '                for (c = 0; c < 2; c++) {\n'
                            '                    FFTButterfly(&data[j][c], &data[j + le][c], w.re, w.im);\n'
                            '                }\n'
                            '            }\n'
                            '            FFTComplexMul(&w, &step);\n'
                            '        }\n',
                            '        f32 angle = -Pi / le;\n'
                            '        f32 sr, si, t, ui, ur;\n'
                            '        int m;\n'
                            '        int j;\n'
                            '        int c;\n'
                            '\n'
                            '        sr = SinTable[((s32)(angle * toSinIdx) + 0x400) & 0xFFF];\n'
                            '        si = -SinTable[(s32)(angle * toSinIdx) & 0xFFF];\n'
                            '        ur = 1.0f;\n'
                            '        ui = 0.0f;\n'
                            '        for (m = 0; m < le; m++) {\n'
                            '            for (j = m; j < n; j += le * 2) {\n'
                            '                for (c = 0; c < 2; c++) {\n'
                            '                    FFTButterfly(&data[j][c], &data[j + le][c], ur, ui);\n'
                            '                }\n'
                            '            }\n'
                            '            t = ur * sr - ui * si;\n'
                            '            ui = ur * si + ui * sr;\n'
                            '            ur = t;\n'
                            '        }\n')]}

TRIED = {'temp_in_if': "2026-12-04: 66/4 against the source's 66/4; seeded from an earlier agent's scratch file",
 'temp_last': "2026-12-04: 66/4 against the source's 66/4; seeded from an earlier agent's scratch file",
 'temp_after_i': "2026-12-04: 66/4 against the source's 66/4; seeded from an earlier agent's scratch file",
 'inplace': "2026-12-04: 103/37 against the source's 66/4; seeded from an earlier agent's scratch file",
 'inplace2': "2026-12-04: 95/37 against the source's 66/4; seeded from an earlier agent's scratch file",
 'w_top_after': "2026-12-04: 66/4 against the source's 66/4; seeded from an earlier agent's scratch file",
 'w_top_before': "2026-12-04: 66/4 against the source's 66/4; seeded from an earlier agent's scratch file",
 'w_only_top': "2026-12-04: 66/4 against the source's 66/4; seeded from an earlier agent's scratch file",
 'w_only_top_before': "2026-12-09: 62/0 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'w_first_top': "2026-12-04: 66/4 against the source's 66/4; seeded from an earlier agent's scratch file",
 'blocktemps': "2026-12-04: 70/8 against the source's 66/4; seeded from an earlier agent's scratch file",
 'blocktemps_wtop': "2026-12-04: 70/8 against the source's 66/4; seeded from an earlier agent's scratch file",
 'mul_temp': "2026-12-04: 103/53 against the source's 66/4; seeded from an earlier agent's scratch file",
 'mul_temp2': "2026-12-04: 103/53 against the source's 66/4; seeded from an earlier agent's scratch file",
 'mul_temp3': "2026-12-04: 100/49 against the source's 66/4; seeded from an earlier agent's scratch file",
 'mul_temp4': "2026-12-04: 87/31 against the source's 66/4; seeded from an earlier agent's scratch file",
 'swap_inline': "2026-12-04: 99/19 against the source's 66/4; seeded from an earlier agent's scratch file",
 'swap_inline_t': "2026-12-04: 99/19 against the source's 66/4; seeded from an earlier agent's scratch file",
 'mul_re_temp': "2026-12-05: 66/6 against the source's 66/4",
 'mul_struct_temp': "2026-12-05: 99/49 against the source's 66/4",
 'mul_struct_temp_im_first': "2026-12-05: 99/49 against the source's 66/4",
 'mul_both_locals': "2026-12-05: 78/20 against the source's 66/4",
 'temp_as_w': "2026-12-05: 99/49 against the source's 66/4",
 'temp_as_step': "2026-12-05: 119/38 against the source's 66/4",
 'angle_reuse': "2026-12-05: 79/21 against the source's 66/4",
 'angle_reuse_re': "2026-12-05: 79/23 against the source's 66/4",
 'bf_by_value': "2026-12-05: 114/53 against the source's 66/4",
 'bf_by_ptr': "2026-12-05: 78/20 against the source's 66/4",
 'after m loop: w': "2026-12-06: 86/35 against the source's 66/4; DEBUG_PRINT of FFT locals and data at loop "
                    'boundaries (2026-12-06): none helps',
 'after mul: w': "2026-12-06: 86/35 against the source's 66/4; DEBUG_PRINT of FFT locals and data at loop boundaries "
                 '(2026-12-06): none helps',
 'after w init: w': "2026-12-06: 86/35 against the source's 66/4; DEBUG_PRINT of FFT locals and data at loop "
                    'boundaries (2026-12-06): none helps',
 'before mul: w': "2026-12-06: 86/35 against the source's 66/4; DEBUG_PRINT of FFT locals and data at loop boundaries "
                  '(2026-12-06): none helps',
 'after m loop: w.re': "2026-12-06: 66/4 against the source's 66/4; DEBUG_PRINT of FFT locals and data at loop "
                       'boundaries (2026-12-06): none helps',
 'after mul: w.re': "2026-12-06: 66/4 against the source's 66/4; DEBUG_PRINT of FFT locals and data at loop boundaries "
                    '(2026-12-06): none helps',
 'after w init: w.re': "2026-12-06: 66/4 against the source's 66/4; DEBUG_PRINT of FFT locals and data at loop "
                       'boundaries (2026-12-06): none helps',
 'before mul: w.re': "2026-12-06: 66/4 against the source's 66/4; DEBUG_PRINT of FFT locals and data at loop "
                     'boundaries (2026-12-06): none helps',
 'after m loop: w.im': "2026-12-06: 86/35 against the source's 66/4; DEBUG_PRINT of FFT locals and data at loop "
                       'boundaries (2026-12-06): none helps',
 'after mul: w.im': "2026-12-06: 86/35 against the source's 66/4; DEBUG_PRINT of FFT locals and data at loop "
                    'boundaries (2026-12-06): none helps',
 'after w init: w.im': "2026-12-06: 86/35 against the source's 66/4; DEBUG_PRINT of FFT locals and data at loop "
                       'boundaries (2026-12-06): none helps',
 'before mul: w.im': "2026-12-06: 86/35 against the source's 66/4; DEBUG_PRINT of FFT locals and data at loop "
                     'boundaries (2026-12-06): none helps',
 'after m loop: step': "2026-12-06: 105/25 against the source's 66/4; DEBUG_PRINT of FFT locals and data at loop "
                       'boundaries (2026-12-06): none helps',
 'after mul: step': "2026-12-06: 105/25 against the source's 66/4; DEBUG_PRINT of FFT locals and data at loop "
                    'boundaries (2026-12-06): none helps',
 'after w init: step': "2026-12-06: 105/25 against the source's 66/4; DEBUG_PRINT of FFT locals and data at loop "
                       'boundaries (2026-12-06): none helps',
 'before mul: step': "2026-12-06: 105/25 against the source's 66/4; DEBUG_PRINT of FFT locals and data at loop "
                     'boundaries (2026-12-06): none helps',
 'after m loop: angle': "2026-12-06: 66/4 against the source's 66/4; DEBUG_PRINT of FFT locals and data at loop "
                        'boundaries (2026-12-06): none helps',
 'after mul: angle': "2026-12-06: 66/4 against the source's 66/4; DEBUG_PRINT of FFT locals and data at loop "
                     'boundaries (2026-12-06): none helps',
 'after w init: angle': "2026-12-06: 66/4 against the source's 66/4; DEBUG_PRINT of FFT locals and data at loop "
                        'boundaries (2026-12-06): none helps',
 'before mul: angle': "2026-12-06: 66/4 against the source's 66/4; DEBUG_PRINT of FFT locals and data at loop "
                      'boundaries (2026-12-06): none helps',
 'after m loop: le': "2026-12-06: 78/20 against the source's 66/4; DEBUG_PRINT of FFT locals and data at loop "
                     'boundaries (2026-12-06): none helps',
 'after mul: le': "2026-12-06: 78/20 against the source's 66/4; DEBUG_PRINT of FFT locals and data at loop boundaries "
                  '(2026-12-06): none helps',
 'after w init: le': "2026-12-06: 78/20 against the source's 66/4; DEBUG_PRINT of FFT locals and data at loop "
                     'boundaries (2026-12-06): none helps',
 'before mul: le': "2026-12-06: 78/20 against the source's 66/4; DEBUG_PRINT of FFT locals and data at loop boundaries "
                   '(2026-12-06): none helps',
 'after m loop: toSinIdx': "2026-12-06: 66/4 against the source's 66/4; DEBUG_PRINT of FFT locals and data at loop "
                           'boundaries (2026-12-06): none helps',
 'after mul: toSinIdx': "2026-12-06: 66/4 against the source's 66/4; DEBUG_PRINT of FFT locals and data at loop "
                        'boundaries (2026-12-06): none helps',
 'after w init: toSinIdx': "2026-12-06: 66/4 against the source's 66/4; DEBUG_PRINT of FFT locals and data at loop "
                           'boundaries (2026-12-06): none helps',
 'before mul: toSinIdx': "2026-12-06: 66/4 against the source's 66/4; DEBUG_PRINT of FFT locals and data at loop "
                         'boundaries (2026-12-06): none helps',
 'after m loop: angle toSinIdx': "2026-12-06: 66/4 against the source's 66/4; DEBUG_PRINT of FFT locals and data at "
                                 'loop boundaries (2026-12-06): none helps',
 'after mul: angle toSinIdx': "2026-12-06: 66/4 against the source's 66/4; DEBUG_PRINT of FFT locals and data at loop "
                              'boundaries (2026-12-06): none helps',
 'after w init: angle toSinIdx': "2026-12-06: 66/4 against the source's 66/4; DEBUG_PRINT of FFT locals and data at "
                                 'loop boundaries (2026-12-06): none helps',
 'before mul: angle toSinIdx': "2026-12-06: 66/4 against the source's 66/4; DEBUG_PRINT of FFT locals and data at loop "
                               'boundaries (2026-12-06): none helps',
 'after m loop: sinidx': "2026-12-06: 68/6 against the source's 66/4; DEBUG_PRINT of FFT locals and data at loop "
                         'boundaries (2026-12-06): none helps',
 'after mul: sinidx': "2026-12-06: 71/9 against the source's 66/4; DEBUG_PRINT of FFT locals and data at loop "
                      'boundaries (2026-12-06): none helps',
 'after w init: sinidx': "2026-12-06: 79/26 against the source's 66/4; DEBUG_PRINT of FFT locals and data at loop "
                         'boundaries (2026-12-06): none helps',
 'before mul: sinidx': "2026-12-06: 71/9 against the source's 66/4; DEBUG_PRINT of FFT locals and data at loop "
                       'boundaries (2026-12-06): none helps',
 'after m loop: data0': "2026-12-06: 66/4 against the source's 66/4; DEBUG_PRINT of FFT locals and data at loop "
                        'boundaries (2026-12-06): none helps',
 'after mul: data0': "2026-12-06: 66/4 against the source's 66/4; DEBUG_PRINT of FFT locals and data at loop "
                     'boundaries (2026-12-06): none helps',
 'after w init: data0': "2026-12-06: 66/4 against the source's 66/4; DEBUG_PRINT of FFT locals and data at loop "
                        'boundaries (2026-12-06): none helps',
 'before mul: data0': "2026-12-06: 66/4 against the source's 66/4; DEBUG_PRINT of FFT locals and data at loop "
                      'boundaries (2026-12-06): none helps',
 '0123 ws': "2026-12-09: 62/0 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '0132 sw': "2026-12-09: 62/0 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '0132 ws': "2026-12-09: 62/0 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '0213 sw': "2026-12-09: 61/0 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '0213 ws': "2026-12-09: 61/0 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '0231 sw': "2026-12-09: 61/0 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '0231 ws': "2026-12-09: 61/0 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '0312 sw': "2026-12-09: 61/0 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '0312 ws': "2026-12-09: 61/0 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '0321 sw': "2026-12-09: 61/0 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '0321 ws': "2026-12-09: 61/0 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '1023 sw': "2026-12-09: 70/5 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '1023 ws': "2026-12-09: 70/5 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '1032 sw': "2026-12-09: 70/5 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '1032 ws': "2026-12-09: 70/5 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '1203 sw': "2026-12-09: 68/5 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '1203 ws': "2026-12-09: 68/5 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '1230 sw': "2026-12-09: 69/5 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '1230 ws': "2026-12-09: 69/5 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '1302 sw': "2026-12-09: 68/5 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '1302 ws': "2026-12-09: 68/5 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '1320 sw': "2026-12-09: 69/5 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '1320 ws': "2026-12-09: 69/5 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '2013 sw': "2026-12-09: 62/0 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '2013 ws': "2026-12-09: 62/0 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '2031 sw': "2026-12-09: 62/0 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '2031 ws': "2026-12-09: 62/0 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '2103 sw': "2026-12-09: 69/5 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '2103 ws': "2026-12-09: 69/5 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '2130 sw': "2026-12-09: 70/5 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '2130 ws': "2026-12-09: 70/5 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '2301 sw': "2026-12-09: 66/0 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '2301 ws': "2026-12-09: 66/0 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '2310 sw': "2026-12-09: 75/5 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '2310 ws': "2026-12-09: 75/5 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '3012 sw': "2026-12-09: 62/0 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '3012 ws': "2026-12-09: 62/0 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '3021 sw': "2026-12-09: 62/0 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '3021 ws': "2026-12-09: 62/0 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '3102 sw': "2026-12-09: 69/5 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '3102 ws': "2026-12-09: 69/5 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '3120 sw': "2026-12-09: 70/5 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '3120 ws': "2026-12-09: 70/5 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '3201 sw': "2026-12-09: 66/0 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '3201 ws': "2026-12-09: 66/0 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '3210 sw': "2026-12-09: 75/5 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '3210 ws': "2026-12-09: 75/5 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'copy': "2026-12-09: 96/45 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'copy 2013': "2026-12-09: 95/45 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'copy_imfirst': "2026-12-09: 97/49 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'copy_imfirst 2013': "2026-12-09: 96/49 against the source's 62/0; 2026-12-09, on the nested-swap source",
 're_local': "2026-12-09: 62/2 against the source's 62/0; 2026-12-09, on the nested-swap source",
 're_local 2013': "2026-12-09: 62/2 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'two_locals': "2026-12-09: 74/18 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'two_locals 2013': "2026-12-09: 74/18 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'two_locals_im': "2026-12-09: 74/16 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'two_locals_im 2013': "2026-12-09: 74/16 against the source's 62/0; 2026-12-09, on the nested-swap source",
 't_struct': "2026-12-09: 95/45 against the source's 62/0; 2026-12-09, on the nested-swap source",
 't_struct 2013': "2026-12-09: 94/45 against the source's 62/0; 2026-12-09, on the nested-swap source",
 't_members': "2026-12-09: 82/23 against the source's 62/0; 2026-12-09, on the nested-swap source",
 't_members 2013': "2026-12-09: 82/23 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'ptr locals': "2026-12-09: 62/0 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'ptr locals 2013': "2026-12-09: 62/0 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'ptr locals2': "2026-12-09: 62/0 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'ptr locals2 2013': "2026-12-09: 62/0 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'ptr locals3': "2026-12-09: 62/0 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'ptr locals3 2013': "2026-12-09: 62/0 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'swapped params': "2026-12-09: 62/0 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'swapped params 2013': "2026-12-09: 62/0 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'incr': "2026-12-09: 62/0 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'incr 2013': "2026-12-09: 62/0 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'c outer': "2026-12-09: 92/31 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'c outer 2013': "2026-12-09: 89/31 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'byval bfcur 0123': "2026-12-09: 137/62 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'byval bfcur 2013': "2026-12-09: 135/62 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'byval bfcur ww': "2026-12-09: 136/61 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'byval bfptr 0123': "2026-12-09: 137/62 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'byval bfptr 2013': "2026-12-09: 135/62 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'byval bfptr ww': "2026-12-09: 136/61 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'byval bfval 0123': "2026-12-09: 146/83 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'byval bfval 2013': "2026-12-09: 131/83 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'byval bfval ww': "2026-12-09: 183/84 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'byval_imfirst bfcur 0123': "2026-12-09: 174/62 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'byval_imfirst bfcur 2013': "2026-12-09: 172/62 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'byval_imfirst bfcur ww': "2026-12-09: 173/61 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'byval_imfirst bfptr 0123': "2026-12-09: 174/62 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'byval_imfirst bfptr 2013': "2026-12-09: 172/62 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'byval_imfirst bfptr ww': "2026-12-09: 173/61 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'byval_imfirst bfval 0123': "2026-12-09: 183/83 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'byval_imfirst bfval 2013': "2026-12-09: 131/83 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'byval_imfirst bfval ww': "2026-12-09: 146/84 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'ptr_ret bfcur 0123': "2026-12-09: 103/53 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'ptr_ret bfcur 2013': "2026-12-09: 102/53 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'ptr_ret bfcur ww': "2026-12-09: 94/47 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'ptr_ret bfptr 0123': "2026-12-09: 103/53 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'ptr_ret bfptr 2013': "2026-12-09: 102/53 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'ptr_ret bfptr ww': "2026-12-09: 94/47 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'ptr_ret bfval 0123': "2026-12-09: 133/74 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'ptr_ret bfval 2013': "2026-12-09: 131/74 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'ptr_ret bfval ww': "2026-12-09: 129/68 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'out3 bfcur 0123': "2026-12-09: 95/45 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'out3 bfcur 2013': "2026-12-09: 94/45 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'out3 bfcur ww': "2026-12-09: 86/40 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'out3 bfptr 0123': "2026-12-09: 84/32 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'out3 bfptr 2013': "2026-12-09: 83/32 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'out3 bfptr ww': "2026-12-09: 74/24 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'out3 bfval 0123': "2026-12-09: 125/62 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'out3 bfval 2013': "2026-12-09: 123/62 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'out3 bfval ww': "2026-12-09: 121/57 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'out3_im bfcur 0123': "2026-12-09: 62/0 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'out3_im bfcur 2013': "2026-12-09: 62/0 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'out3_im bfcur ww': "2026-12-09: 66/0 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'out3_im bfptr 0123': "2026-12-09: 74/16 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'out3_im bfptr 2013': "2026-12-09: 74/16 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'out3_im bfptr ww': "2026-12-09: 78/16 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'out3_im bfval 0123': "2026-12-09: 110/49 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'out3_im bfval 2013': "2026-12-09: 108/49 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'out3_im bfval ww': "2026-12-09: 105/41 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'cur bfptr 2013': "2026-12-09: 74/16 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'cur bfptr ww': "2026-12-09: 78/16 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'cur bfval 2013': "2026-12-09: 108/49 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'cur bfval ww': "2026-12-09: 105/41 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '4prod': "2026-12-09: 74/17 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '4prod 2013': "2026-12-09: 74/17 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '4prod_im': "2026-12-09: 74/15 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '4prod_im 2013': "2026-12-09: 74/15 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '4prod_im2': "2026-12-09: 74/17 against the source's 62/0; 2026-12-09, on the nested-swap source",
 '4prod_im2 2013': "2026-12-09: 74/17 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'ab': "2026-12-09: 74/17 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'ab 2013': "2026-12-09: 74/17 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'ab_im': "2026-12-09: 74/15 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'ab_im 2013': "2026-12-09: 74/15 against the source's 62/0; 2026-12-09, on the nested-swap source",
 're_im': "2026-12-09: 74/16 against the source's 62/0; 2026-12-09, on the nested-swap source",
 're_im 2013': "2026-12-09: 74/16 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'im_re': "2026-12-09: 74/16 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'im_re 2013': "2026-12-09: 74/16 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'im_re2': "2026-12-09: 74/18 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'im_re2 2013': "2026-12-09: 74/18 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'w top init': "2026-12-09: 85/33 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'w top init2': "2026-12-09: 85/33 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'w top init noreset': "2026-12-09: 73/22 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'mul decl': "2026-12-09: 62/0 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'w init top stmt': "2026-12-09: 62/0 against the source's 62/0; 2026-12-09, on the nested-swap source",
 'toSinIdx 0123': "2026-12-09: 61/1 against the source's 62/0; 2026-12-09: reuses a variable for the rotation temp, or "
                  'leaves w.im uninitialized in the first pass (wim_end: every loop register, entry temps move); '
                  'fakematch',
 'angle 2013': "2026-12-09: 75/17 against the source's 62/0; 2026-12-09: reuses a variable for the rotation temp, or "
               'leaves w.im uninitialized in the first pass (wim_end: every loop register, entry temps move); '
               'fakematch',
 'toSinIdx 2013': "2026-12-09: 62/1 against the source's 62/0; 2026-12-09: reuses a variable for the rotation temp, or "
                  'leaves w.im uninitialized in the first pass (wim_end: every loop register, entry temps move); '
                  'fakematch',
 'wim_end': "2026-12-09: 21/2 against the source's 62/0; 2026-12-09: reuses a variable for the rotation temp, or "
            'leaves w.im uninitialized in the first pass (wim_end: every loop register, entry temps move); fakematch',
 'wim_in_j': "2026-12-09: 64/6 against the source's 62/0; 2026-12-09: reuses a variable for the rotation temp, or "
             'leaves w.im uninitialized in the first pass (wim_end: every loop register, entry temps move); fakematch',
 'imfirst sr si t ui ur': "2026-12-09: 74/16 against the source's 62/0; 2026-12-09: w and step as named scalars (loop "
                          'registers close, fmr and frame 0x18 short)',
 'refirst sr si t ui ur': "2026-12-09: 28/17 against the source's 62/0; 2026-12-09: w and step as named scalars (loop "
                          'registers close, fmr and frame 0x18 short)'}
