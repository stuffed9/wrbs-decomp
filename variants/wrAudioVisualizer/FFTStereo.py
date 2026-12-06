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
                        '            DEBUG_PRINT("%f\\n", data[0][0].re);\n            FFTComplexMul(&w, &step);\n')]}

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
                      'boundaries (2026-12-06): none helps'}
