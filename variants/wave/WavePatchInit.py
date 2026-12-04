# Spellings tried on wave:WavePatchInit, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'halfSq before dim': [('    s32 dim;\n'
                        '    s32 size;\n'
                        '    s32 numVerts;\n'
                        '    s32 i;\n'
                        '    s32 j;\n'
                        '    s32 half;\n'
                        '    s32 row;\n'
                        '    s32 col;\n'
                        '    s32 dz;\n'
                        '    s32 w;\n'
                        '    s32 ring;\n',
                        '    s32 halfSq;\n'
                        '    s32 dim;\n'
                        '    s32 size;\n'
                        '    s32 numVerts;\n'
                        '    s32 i;\n'
                        '    s32 j;\n'
                        '    s32 half;\n'
                        '    s32 row;\n'
                        '    s32 col;\n'
                        '    s32 dz;\n'
                        '    s32 w;\n'
                        '    s32 ring;\n'),
                       ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                        '        w = 0.5 + sqrt_800118d0(halfSq - dz * dz);\n'),
                       ('    half = dim / 2;\n', '    half = dim / 2;\n    halfSq = half * half;\n')],
 'halfSq before size': [('    s32 dim;\n'
                         '    s32 size;\n'
                         '    s32 numVerts;\n'
                         '    s32 i;\n'
                         '    s32 j;\n'
                         '    s32 half;\n'
                         '    s32 row;\n'
                         '    s32 col;\n'
                         '    s32 dz;\n'
                         '    s32 w;\n'
                         '    s32 ring;\n',
                         '    s32 dim;\n'
                         '    s32 halfSq;\n'
                         '    s32 size;\n'
                         '    s32 numVerts;\n'
                         '    s32 i;\n'
                         '    s32 j;\n'
                         '    s32 half;\n'
                         '    s32 row;\n'
                         '    s32 col;\n'
                         '    s32 dz;\n'
                         '    s32 w;\n'
                         '    s32 ring;\n'),
                        ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                         '        w = 0.5 + sqrt_800118d0(halfSq - dz * dz);\n'),
                        ('    half = dim / 2;\n', '    half = dim / 2;\n    halfSq = half * half;\n')],
 'halfSq before numVerts': [('    s32 dim;\n'
                             '    s32 size;\n'
                             '    s32 numVerts;\n'
                             '    s32 i;\n'
                             '    s32 j;\n'
                             '    s32 half;\n'
                             '    s32 row;\n'
                             '    s32 col;\n'
                             '    s32 dz;\n'
                             '    s32 w;\n'
                             '    s32 ring;\n',
                             '    s32 dim;\n'
                             '    s32 size;\n'
                             '    s32 halfSq;\n'
                             '    s32 numVerts;\n'
                             '    s32 i;\n'
                             '    s32 j;\n'
                             '    s32 half;\n'
                             '    s32 row;\n'
                             '    s32 col;\n'
                             '    s32 dz;\n'
                             '    s32 w;\n'
                             '    s32 ring;\n'),
                            ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                             '        w = 0.5 + sqrt_800118d0(halfSq - dz * dz);\n'),
                            ('    half = dim / 2;\n', '    half = dim / 2;\n    halfSq = half * half;\n')],
 'halfSq before i': [('    s32 dim;\n'
                      '    s32 size;\n'
                      '    s32 numVerts;\n'
                      '    s32 i;\n'
                      '    s32 j;\n'
                      '    s32 half;\n'
                      '    s32 row;\n'
                      '    s32 col;\n'
                      '    s32 dz;\n'
                      '    s32 w;\n'
                      '    s32 ring;\n',
                      '    s32 dim;\n'
                      '    s32 size;\n'
                      '    s32 numVerts;\n'
                      '    s32 halfSq;\n'
                      '    s32 i;\n'
                      '    s32 j;\n'
                      '    s32 half;\n'
                      '    s32 row;\n'
                      '    s32 col;\n'
                      '    s32 dz;\n'
                      '    s32 w;\n'
                      '    s32 ring;\n'),
                     ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                      '        w = 0.5 + sqrt_800118d0(halfSq - dz * dz);\n'),
                     ('    half = dim / 2;\n', '    half = dim / 2;\n    halfSq = half * half;\n')],
 'halfSq before j': [('    s32 dim;\n'
                      '    s32 size;\n'
                      '    s32 numVerts;\n'
                      '    s32 i;\n'
                      '    s32 j;\n'
                      '    s32 half;\n'
                      '    s32 row;\n'
                      '    s32 col;\n'
                      '    s32 dz;\n'
                      '    s32 w;\n'
                      '    s32 ring;\n',
                      '    s32 dim;\n'
                      '    s32 size;\n'
                      '    s32 numVerts;\n'
                      '    s32 i;\n'
                      '    s32 halfSq;\n'
                      '    s32 j;\n'
                      '    s32 half;\n'
                      '    s32 row;\n'
                      '    s32 col;\n'
                      '    s32 dz;\n'
                      '    s32 w;\n'
                      '    s32 ring;\n'),
                     ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                      '        w = 0.5 + sqrt_800118d0(halfSq - dz * dz);\n'),
                     ('    half = dim / 2;\n', '    half = dim / 2;\n    halfSq = half * half;\n')],
 'halfSq before half': [('    s32 dim;\n'
                         '    s32 size;\n'
                         '    s32 numVerts;\n'
                         '    s32 i;\n'
                         '    s32 j;\n'
                         '    s32 half;\n'
                         '    s32 row;\n'
                         '    s32 col;\n'
                         '    s32 dz;\n'
                         '    s32 w;\n'
                         '    s32 ring;\n',
                         '    s32 dim;\n'
                         '    s32 size;\n'
                         '    s32 numVerts;\n'
                         '    s32 i;\n'
                         '    s32 j;\n'
                         '    s32 halfSq;\n'
                         '    s32 half;\n'
                         '    s32 row;\n'
                         '    s32 col;\n'
                         '    s32 dz;\n'
                         '    s32 w;\n'
                         '    s32 ring;\n'),
                        ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                         '        w = 0.5 + sqrt_800118d0(halfSq - dz * dz);\n'),
                        ('    half = dim / 2;\n', '    half = dim / 2;\n    halfSq = half * half;\n')],
 'halfSq before row': [('    s32 dim;\n'
                        '    s32 size;\n'
                        '    s32 numVerts;\n'
                        '    s32 i;\n'
                        '    s32 j;\n'
                        '    s32 half;\n'
                        '    s32 row;\n'
                        '    s32 col;\n'
                        '    s32 dz;\n'
                        '    s32 w;\n'
                        '    s32 ring;\n',
                        '    s32 dim;\n'
                        '    s32 size;\n'
                        '    s32 numVerts;\n'
                        '    s32 i;\n'
                        '    s32 j;\n'
                        '    s32 half;\n'
                        '    s32 halfSq;\n'
                        '    s32 row;\n'
                        '    s32 col;\n'
                        '    s32 dz;\n'
                        '    s32 w;\n'
                        '    s32 ring;\n'),
                       ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                        '        w = 0.5 + sqrt_800118d0(halfSq - dz * dz);\n'),
                       ('    half = dim / 2;\n', '    half = dim / 2;\n    halfSq = half * half;\n')],
 'halfSq before col': [('    s32 dim;\n'
                        '    s32 size;\n'
                        '    s32 numVerts;\n'
                        '    s32 i;\n'
                        '    s32 j;\n'
                        '    s32 half;\n'
                        '    s32 row;\n'
                        '    s32 col;\n'
                        '    s32 dz;\n'
                        '    s32 w;\n'
                        '    s32 ring;\n',
                        '    s32 dim;\n'
                        '    s32 size;\n'
                        '    s32 numVerts;\n'
                        '    s32 i;\n'
                        '    s32 j;\n'
                        '    s32 half;\n'
                        '    s32 row;\n'
                        '    s32 halfSq;\n'
                        '    s32 col;\n'
                        '    s32 dz;\n'
                        '    s32 w;\n'
                        '    s32 ring;\n'),
                       ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                        '        w = 0.5 + sqrt_800118d0(halfSq - dz * dz);\n'),
                       ('    half = dim / 2;\n', '    half = dim / 2;\n    halfSq = half * half;\n')],
 'halfSq before dz': [('    s32 dim;\n'
                       '    s32 size;\n'
                       '    s32 numVerts;\n'
                       '    s32 i;\n'
                       '    s32 j;\n'
                       '    s32 half;\n'
                       '    s32 row;\n'
                       '    s32 col;\n'
                       '    s32 dz;\n'
                       '    s32 w;\n'
                       '    s32 ring;\n',
                       '    s32 dim;\n'
                       '    s32 size;\n'
                       '    s32 numVerts;\n'
                       '    s32 i;\n'
                       '    s32 j;\n'
                       '    s32 half;\n'
                       '    s32 row;\n'
                       '    s32 col;\n'
                       '    s32 halfSq;\n'
                       '    s32 dz;\n'
                       '    s32 w;\n'
                       '    s32 ring;\n'),
                      ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                       '        w = 0.5 + sqrt_800118d0(halfSq - dz * dz);\n'),
                      ('    half = dim / 2;\n', '    half = dim / 2;\n    halfSq = half * half;\n')],
 'halfSq before w': [('    s32 dim;\n'
                      '    s32 size;\n'
                      '    s32 numVerts;\n'
                      '    s32 i;\n'
                      '    s32 j;\n'
                      '    s32 half;\n'
                      '    s32 row;\n'
                      '    s32 col;\n'
                      '    s32 dz;\n'
                      '    s32 w;\n'
                      '    s32 ring;\n',
                      '    s32 dim;\n'
                      '    s32 size;\n'
                      '    s32 numVerts;\n'
                      '    s32 i;\n'
                      '    s32 j;\n'
                      '    s32 half;\n'
                      '    s32 row;\n'
                      '    s32 col;\n'
                      '    s32 dz;\n'
                      '    s32 halfSq;\n'
                      '    s32 w;\n'
                      '    s32 ring;\n'),
                     ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                      '        w = 0.5 + sqrt_800118d0(halfSq - dz * dz);\n'),
                     ('    half = dim / 2;\n', '    half = dim / 2;\n    halfSq = half * half;\n')],
 'halfSq before ring': [('    s32 dim;\n'
                         '    s32 size;\n'
                         '    s32 numVerts;\n'
                         '    s32 i;\n'
                         '    s32 j;\n'
                         '    s32 half;\n'
                         '    s32 row;\n'
                         '    s32 col;\n'
                         '    s32 dz;\n'
                         '    s32 w;\n'
                         '    s32 ring;\n',
                         '    s32 dim;\n'
                         '    s32 size;\n'
                         '    s32 numVerts;\n'
                         '    s32 i;\n'
                         '    s32 j;\n'
                         '    s32 half;\n'
                         '    s32 row;\n'
                         '    s32 col;\n'
                         '    s32 dz;\n'
                         '    s32 w;\n'
                         '    s32 halfSq;\n'
                         '    s32 ring;\n'),
                        ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                         '        w = 0.5 + sqrt_800118d0(halfSq - dz * dz);\n'),
                        ('    half = dim / 2;\n', '    half = dim / 2;\n    halfSq = half * half;\n')],
 'halfSq before end': [('    s32 dim;\n'
                        '    s32 size;\n'
                        '    s32 numVerts;\n'
                        '    s32 i;\n'
                        '    s32 j;\n'
                        '    s32 half;\n'
                        '    s32 row;\n'
                        '    s32 col;\n'
                        '    s32 dz;\n'
                        '    s32 w;\n'
                        '    s32 ring;\n',
                        '    s32 dim;\n'
                        '    s32 size;\n'
                        '    s32 numVerts;\n'
                        '    s32 i;\n'
                        '    s32 j;\n'
                        '    s32 half;\n'
                        '    s32 row;\n'
                        '    s32 col;\n'
                        '    s32 dz;\n'
                        '    s32 w;\n'
                        '    s32 ring;\n'
                        '    s32 halfSq;\n'),
                       ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                        '        w = 0.5 + sqrt_800118d0(halfSq - dz * dz);\n'),
                       ('    half = dim / 2;\n', '    half = dim / 2;\n    halfSq = half * half;\n')],
 'pad8_top': [('    s8 rings[48][48];\n', '    u8 _[8];\n    s8 rings[48][48];\n')],
 'xz_top': [('    s8 rings[48][48];\n', '    s32 x;\n    s32 z;\n    s8 rings[48][48];\n')],
 'padstack8': [('    s32 ring;\n\n', '    s32 ring;\n    PAD_STACK(8);\n\n')],
 'span loop i': [('    for (row = half - 1; row >= 0; row--) {\n'
                  '        dz = half - (row + 1);\n'
                  '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                  '        WavePatchRowSpans[row].start = WavePatchRowSpans[dim - 1 - row].start = half - w;\n'
                  '        WavePatchRowSpans[row].width = WavePatchRowSpans[dim - 1 - row].width = w * 2;\n',
                  '    for (i = half - 1; i >= 0; i--) {\n'
                  '        dz = half - (i + 1);\n'
                  '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                  '        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                  '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n')],
 'span loop j': [('    for (row = half - 1; row >= 0; row--) {\n'
                  '        dz = half - (row + 1);\n'
                  '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                  '        WavePatchRowSpans[row].start = WavePatchRowSpans[dim - 1 - row].start = half - w;\n'
                  '        WavePatchRowSpans[row].width = WavePatchRowSpans[dim - 1 - row].width = w * 2;\n',
                  '    for (j = half - 1; j >= 0; j--) {\n'
                  '        dz = half - (j + 1);\n'
                  '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                  '        WavePatchRowSpans[j].start = WavePatchRowSpans[dim - 1 - j].start = half - w;\n'
                  '        WavePatchRowSpans[j].width = WavePatchRowSpans[dim - 1 - j].width = w * 2;\n')],
 'span loop col': [('    for (row = half - 1; row >= 0; row--) {\n'
                    '        dz = half - (row + 1);\n'
                    '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                    '        WavePatchRowSpans[row].start = WavePatchRowSpans[dim - 1 - row].start = half - w;\n'
                    '        WavePatchRowSpans[row].width = WavePatchRowSpans[dim - 1 - row].width = w * 2;\n',
                    '    for (col = half - 1; col >= 0; col--) {\n'
                    '        dz = half - (col + 1);\n'
                    '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                    '        WavePatchRowSpans[col].start = WavePatchRowSpans[dim - 1 - col].start = half - w;\n'
                    '        WavePatchRowSpans[col].width = WavePatchRowSpans[dim - 1 - col].width = w * 2;\n')],
 'span loop ring': [('    for (row = half - 1; row >= 0; row--) {\n'
                     '        dz = half - (row + 1);\n'
                     '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                     '        WavePatchRowSpans[row].start = WavePatchRowSpans[dim - 1 - row].start = half - w;\n'
                     '        WavePatchRowSpans[row].width = WavePatchRowSpans[dim - 1 - row].width = w * 2;\n',
                     '    for (ring = half - 1; ring >= 0; ring--) {\n'
                     '        dz = half - (ring + 1);\n'
                     '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                     '        WavePatchRowSpans[ring].start = WavePatchRowSpans[dim - 1 - ring].start = half - w;\n'
                     '        WavePatchRowSpans[ring].width = WavePatchRowSpans[dim - 1 - ring].width = w * 2;\n')],
 'dz*dz first': [('    for (row = half - 1; row >= 0; row--) {\n'
                  '        dz = half - (row + 1);\n'
                  '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                  '        WavePatchRowSpans[row].start = WavePatchRowSpans[dim - 1 - row].start = half - w;\n'
                  '        WavePatchRowSpans[row].width = WavePatchRowSpans[dim - 1 - row].width = w * 2;\n',
                  '    for (row = half - 1; row >= 0; row--) {\n'
                  '        dz = half - (row + 1);\n'
                  '        w = 0.5 + sqrt_800118d0(-(dz * dz) + half * half);\n'
                  '        WavePatchRowSpans[row].start = WavePatchRowSpans[dim - 1 - row].start = half - w;\n'
                  '        WavePatchRowSpans[row].width = WavePatchRowSpans[dim - 1 - row].width = w * 2;\n')],
 'dz = half-1-row': [('    for (row = half - 1; row >= 0; row--) {\n'
                      '        dz = half - (row + 1);\n'
                      '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                      '        WavePatchRowSpans[row].start = WavePatchRowSpans[dim - 1 - row].start = half - w;\n'
                      '        WavePatchRowSpans[row].width = WavePatchRowSpans[dim - 1 - row].width = w * 2;\n',
                      '    for (row = half - 1; row >= 0; row--) {\n'
                      '        dz = half - 1 - row;\n'
                      '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                      '        WavePatchRowSpans[row].start = WavePatchRowSpans[dim - 1 - row].start = half - w;\n'
                      '        WavePatchRowSpans[row].width = WavePatchRowSpans[dim - 1 - row].width = w * 2;\n')]}

TRIED = {'halfSq before dim': "2026-12-04: 80/0 against the source's 77/0; seeded from an earlier agent's scratch file",
 'halfSq before size': "2026-12-04: 80/0 against the source's 77/0; seeded from an earlier agent's scratch file",
 'halfSq before numVerts': "2026-12-04: 80/0 against the source's 77/0; seeded from an earlier agent's scratch file",
 'halfSq before i': "2026-12-04: 80/0 against the source's 77/0; seeded from an earlier agent's scratch file",
 'halfSq before j': "2026-12-04: 80/0 against the source's 77/0; seeded from an earlier agent's scratch file",
 'halfSq before half': "2026-12-04: 79/0 against the source's 77/0; seeded from an earlier agent's scratch file",
 'halfSq before row': "2026-12-04: 80/0 against the source's 77/0; seeded from an earlier agent's scratch file",
 'halfSq before col': "2026-12-04: 80/0 against the source's 77/0; seeded from an earlier agent's scratch file",
 'halfSq before dz': "2026-12-04: 80/0 against the source's 77/0; seeded from an earlier agent's scratch file",
 'halfSq before w': "2026-12-04: 80/0 against the source's 77/0; seeded from an earlier agent's scratch file",
 'halfSq before ring': "2026-12-04: 80/0 against the source's 77/0; seeded from an earlier agent's scratch file",
 'halfSq before end': "2026-12-04: 80/0 against the source's 77/0; seeded from an earlier agent's scratch file",
 'pad8_top': "2026-12-04: did not compile against the source's 77/0; seeded from an earlier agent's scratch file",
 'xz_top': "2026-12-04: 109/36 against the source's 77/0; seeded from an earlier agent's scratch file",
 'padstack8': "2026-12-04: 111/38 against the source's 77/0; seeded from an earlier agent's scratch file",
 'span loop i': "2026-12-04: 80/0 against the source's 77/0; seeded from an earlier agent's scratch file",
 'span loop j': "2026-12-04: 80/0 against the source's 77/0; seeded from an earlier agent's scratch file",
 'span loop col': "2026-12-04: 104/0 against the source's 77/0; seeded from an earlier agent's scratch file",
 'span loop ring': "2026-12-04: 111/0 against the source's 77/0; seeded from an earlier agent's scratch file",
 'dz*dz first': "2026-12-04: 77/0 against the source's 77/0; seeded from an earlier agent's scratch file",
 'dz = half-1-row': "2026-12-04: 115/11 against the source's 77/0; seeded from an earlier agent's scratch file"}
