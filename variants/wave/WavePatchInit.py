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
                      '        WavePatchRowSpans[row].width = WavePatchRowSpans[dim - 1 - row].width = w * 2;\n')],
 'alloc numVerts local': [('    for (i = 0; i < NumWavePatches; i++) {\n'
                           '        WavePatchArray[i].gridDim = dim;\n'
                           '        WavePatchArray[i].numVerts = numVerts;\n'
                           '        for (j = 0; j < 2; j++) {\n'
                           '            if (WavePatchArray[i].vertsBuf[j] == NULL) {\n'
                           '                WavePatchArray[i].vertsBuf[j] = WaveAlloc(WavePatchArray[i].numVerts * '
                           'sizeof(Vec));\n'
                           '            }\n'
                           '            if (WavePatchArray[i].nbtBuf[j] == NULL) {\n'
                           '                WavePatchArray[i].nbtBuf[j] = WaveAlloc(WavePatchArray[i].numVerts * '
                           'sizeof(Vec) * 3);\n'
                           '            }\n'
                           '            if (WavePatchArray[i].texBuf[j][0] == NULL) {\n'
                           '                WavePatchArray[i].texBuf[j][0] = WaveAlloc(WavePatchArray[i].numVerts * '
                           'sizeof(f32) * 2);\n'
                           '            }\n'
                           '            if (WavePatchArray[i].texBuf[j][1] == NULL) {\n'
                           '                WavePatchArray[i].texBuf[j][1] = WaveAlloc(WavePatchArray[i].numVerts * '
                           'sizeof(f32) * 2);\n'
                           '            }\n'
                           '            if (WavePatchArray[i].colorsBuf[j] == NULL) {\n'
                           '                WavePatchArray[i].colorsBuf[j] = WaveAlloc(WavePatchArray[i].numVerts * '
                           'sizeof(u32));\n'
                           '            }\n'
                           '            if (WavePatchArray[i].vertsBuf[j] == NULL || WavePatchArray[i].nbtBuf[j] == '
                           'NULL ||\n'
                           '                WavePatchArray[i].texBuf[j][0] == NULL || WavePatchArray[i].texBuf[j][1] '
                           '== NULL ||\n'
                           '                WavePatchArray[i].colorsBuf[j] == NULL) {\n'
                           '                OSPanic(__FILE__, 2852, "WavePatchInit: error, cannot allocate '
                           'memory!!\\n");\n'
                           '            }\n'
                           '            memset(WavePatchArray[i].vertsBuf[j], 0, WavePatchArray[i].numVerts * '
                           'sizeof(Vec));\n'
                           '            memset(WavePatchArray[i].nbtBuf[j], 0, WavePatchArray[i].numVerts * '
                           'sizeof(Vec) * 3);\n'
                           '            memset(WavePatchArray[i].texBuf[j][0], 0, WavePatchArray[i].numVerts * '
                           'sizeof(f32) * 2);\n'
                           '            memset(WavePatchArray[i].texBuf[j][1], 0, WavePatchArray[i].numVerts * '
                           'sizeof(f32) * 2);\n'
                           '            memset(WavePatchArray[i].colorsBuf[j], 0, WavePatchArray[i].numVerts * '
                           'sizeof(u32));\n'
                           '        }\n'
                           '    }\n',
                           '    for (i = 0; i < NumWavePatches; i++) {\n'
                           '        WavePatchArray[i].gridDim = dim;\n'
                           '        WavePatchArray[i].numVerts = numVerts;\n'
                           '        for (j = 0; j < 2; j++) {\n'
                           '            if (WavePatchArray[i].vertsBuf[j] == NULL) {\n'
                           '                WavePatchArray[i].vertsBuf[j] = WaveAlloc(numVerts * sizeof(Vec));\n'
                           '            }\n'
                           '            if (WavePatchArray[i].nbtBuf[j] == NULL) {\n'
                           '                WavePatchArray[i].nbtBuf[j] = WaveAlloc(numVerts * sizeof(Vec) * 3);\n'
                           '            }\n'
                           '            if (WavePatchArray[i].texBuf[j][0] == NULL) {\n'
                           '                WavePatchArray[i].texBuf[j][0] = WaveAlloc(numVerts * sizeof(f32) * 2);\n'
                           '            }\n'
                           '            if (WavePatchArray[i].texBuf[j][1] == NULL) {\n'
                           '                WavePatchArray[i].texBuf[j][1] = WaveAlloc(numVerts * sizeof(f32) * 2);\n'
                           '            }\n'
                           '            if (WavePatchArray[i].colorsBuf[j] == NULL) {\n'
                           '                WavePatchArray[i].colorsBuf[j] = WaveAlloc(numVerts * sizeof(u32));\n'
                           '            }\n'
                           '            if (WavePatchArray[i].vertsBuf[j] == NULL || WavePatchArray[i].nbtBuf[j] == '
                           'NULL ||\n'
                           '                WavePatchArray[i].texBuf[j][0] == NULL || WavePatchArray[i].texBuf[j][1] '
                           '== NULL ||\n'
                           '                WavePatchArray[i].colorsBuf[j] == NULL) {\n'
                           '                OSPanic(__FILE__, 2852, "WavePatchInit: error, cannot allocate '
                           'memory!!\\n");\n'
                           '            }\n'
                           '            memset(WavePatchArray[i].vertsBuf[j], 0, numVerts * sizeof(Vec));\n'
                           '            memset(WavePatchArray[i].nbtBuf[j], 0, numVerts * sizeof(Vec) * 3);\n'
                           '            memset(WavePatchArray[i].texBuf[j][0], 0, numVerts * sizeof(f32) * 2);\n'
                           '            memset(WavePatchArray[i].texBuf[j][1], 0, numVerts * sizeof(f32) * 2);\n'
                           '            memset(WavePatchArray[i].colorsBuf[j], 0, numVerts * sizeof(u32));\n'
                           '        }\n'
                           '    }\n')],
 'ptr local all': [('    for (i = 0; i < NumWavePatches; i++) {\n'
                    '        WavePatchArray[i].gridDim = dim;\n'
                    '        WavePatchArray[i].numVerts = numVerts;\n'
                    '        for (j = 0; j < 2; j++) {\n'
                    '            if (WavePatchArray[i].vertsBuf[j] == NULL) {\n'
                    '                WavePatchArray[i].vertsBuf[j] = WaveAlloc(WavePatchArray[i].numVerts * '
                    'sizeof(Vec));\n'
                    '            }\n'
                    '            if (WavePatchArray[i].nbtBuf[j] == NULL) {\n'
                    '                WavePatchArray[i].nbtBuf[j] = WaveAlloc(WavePatchArray[i].numVerts * sizeof(Vec) '
                    '* 3);\n'
                    '            }\n'
                    '            if (WavePatchArray[i].texBuf[j][0] == NULL) {\n'
                    '                WavePatchArray[i].texBuf[j][0] = WaveAlloc(WavePatchArray[i].numVerts * '
                    'sizeof(f32) * 2);\n'
                    '            }\n'
                    '            if (WavePatchArray[i].texBuf[j][1] == NULL) {\n'
                    '                WavePatchArray[i].texBuf[j][1] = WaveAlloc(WavePatchArray[i].numVerts * '
                    'sizeof(f32) * 2);\n'
                    '            }\n'
                    '            if (WavePatchArray[i].colorsBuf[j] == NULL) {\n'
                    '                WavePatchArray[i].colorsBuf[j] = WaveAlloc(WavePatchArray[i].numVerts * '
                    'sizeof(u32));\n'
                    '            }\n'
                    '            if (WavePatchArray[i].vertsBuf[j] == NULL || WavePatchArray[i].nbtBuf[j] == NULL ||\n'
                    '                WavePatchArray[i].texBuf[j][0] == NULL || WavePatchArray[i].texBuf[j][1] == NULL '
                    '||\n'
                    '                WavePatchArray[i].colorsBuf[j] == NULL) {\n'
                    '                OSPanic(__FILE__, 2852, "WavePatchInit: error, cannot allocate memory!!\\n");\n'
                    '            }\n'
                    '            memset(WavePatchArray[i].vertsBuf[j], 0, WavePatchArray[i].numVerts * sizeof(Vec));\n'
                    '            memset(WavePatchArray[i].nbtBuf[j], 0, WavePatchArray[i].numVerts * sizeof(Vec) * '
                    '3);\n'
                    '            memset(WavePatchArray[i].texBuf[j][0], 0, WavePatchArray[i].numVerts * sizeof(f32) * '
                    '2);\n'
                    '            memset(WavePatchArray[i].texBuf[j][1], 0, WavePatchArray[i].numVerts * sizeof(f32) * '
                    '2);\n'
                    '            memset(WavePatchArray[i].colorsBuf[j], 0, WavePatchArray[i].numVerts * sizeof(u32));\n'
                    '        }\n'
                    '    }\n',
                    '    for (i = 0; i < NumWavePatches; i++) {\n'
                    '        p = &WavePatchArray[i];\n'
                    '        p->gridDim = dim;\n'
                    '        p->numVerts = numVerts;\n'
                    '        for (j = 0; j < 2; j++) {\n'
                    '            if (p->vertsBuf[j] == NULL) {\n'
                    '                p->vertsBuf[j] = WaveAlloc(p->numVerts * sizeof(Vec));\n'
                    '            }\n'
                    '            if (p->nbtBuf[j] == NULL) {\n'
                    '                p->nbtBuf[j] = WaveAlloc(p->numVerts * sizeof(Vec) * 3);\n'
                    '            }\n'
                    '            if (p->texBuf[j][0] == NULL) {\n'
                    '                p->texBuf[j][0] = WaveAlloc(p->numVerts * sizeof(f32) * 2);\n'
                    '            }\n'
                    '            if (p->texBuf[j][1] == NULL) {\n'
                    '                p->texBuf[j][1] = WaveAlloc(p->numVerts * sizeof(f32) * 2);\n'
                    '            }\n'
                    '            if (p->colorsBuf[j] == NULL) {\n'
                    '                p->colorsBuf[j] = WaveAlloc(p->numVerts * sizeof(u32));\n'
                    '            }\n'
                    '            if (p->vertsBuf[j] == NULL || p->nbtBuf[j] == NULL ||\n'
                    '                p->texBuf[j][0] == NULL || p->texBuf[j][1] == NULL ||\n'
                    '                p->colorsBuf[j] == NULL) {\n'
                    '                OSPanic(__FILE__, 2852, "WavePatchInit: error, cannot allocate memory!!\\n");\n'
                    '            }\n'
                    '            memset(p->vertsBuf[j], 0, p->numVerts * sizeof(Vec));\n'
                    '            memset(p->nbtBuf[j], 0, p->numVerts * sizeof(Vec) * 3);\n'
                    '            memset(p->texBuf[j][0], 0, p->numVerts * sizeof(f32) * 2);\n'
                    '            memset(p->texBuf[j][1], 0, p->numVerts * sizeof(f32) * 2);\n'
                    '            memset(p->colorsBuf[j], 0, p->numVerts * sizeof(u32));\n'
                    '        }\n'
                    '    }\n'),
                   ('    for (i = 0; i < NumWavePatches; i++) {\n'
                    '        WavePatchArray[i].charaZ_64 = 0;\n'
                    '        WavePatchArray[i].charaX_64 = 0;\n'
                    '        WavePatchArray[i].gridDim = dim;\n'
                    '        WavePatchArray[i].numVerts = numVerts;\n'
                    '        WavePatchArray[i].vertsCur = WavePatchArray[i].vertsBuf[0];\n'
                    '        WavePatchArray[i].nbtCur = WavePatchArray[i].nbtBuf[0];\n'
                    '        WavePatchArray[i].tex0Cur = WavePatchArray[i].texBuf[0][0];\n'
                    '        WavePatchArray[i].tex1Cur = WavePatchArray[i].texBuf[0][1];\n'
                    '        WavePatchArray[i].colorsCur = WavePatchArray[i].colorsBuf[0];\n'
                    '    }\n',
                    '    for (i = 0; i < NumWavePatches; i++) {\n'
                    '        p = &WavePatchArray[i];\n'
                    '        p->charaZ_64 = 0;\n'
                    '        p->charaX_64 = 0;\n'
                    '        p->gridDim = dim;\n'
                    '        p->numVerts = numVerts;\n'
                    '        p->vertsCur = p->vertsBuf[0];\n'
                    '        p->nbtCur = p->nbtBuf[0];\n'
                    '        p->tex0Cur = p->texBuf[0][0];\n'
                    '        p->tex1Cur = p->texBuf[0][1];\n'
                    '        p->colorsCur = p->colorsBuf[0];\n'
                    '    }\n'),
                   ('    for (i = 0; i < NumWavePatches; i++) {\n'
                    '        for (j = 0; j < WavePatchArray[i].numVerts; j++) {\n'
                    '            WavePatchArray[i].vertsBuf[1][j].x = 0.0f;\n'
                    '            WavePatchArray[i].vertsBuf[0][j].x = 0.0f;\n'
                    '            WavePatchArray[i].vertsBuf[1][j].y = -10000.0f;\n'
                    '            WavePatchArray[i].vertsBuf[0][j].y = -10000.0f;\n'
                    '            WavePatchArray[i].vertsBuf[1][j].z = 0.0f;\n'
                    '            WavePatchArray[i].vertsBuf[0][j].z = 0.0f;\n'
                    '        }\n'
                    '    }\n'
                    '\n',
                    '    for (i = 0; i < NumWavePatches; i++) {\n'
                    '        p = &WavePatchArray[i];\n'
                    '        for (j = 0; j < p->numVerts; j++) {\n'
                    '            p->vertsBuf[1][j].x = 0.0f;\n'
                    '            p->vertsBuf[0][j].x = 0.0f;\n'
                    '            p->vertsBuf[1][j].y = -10000.0f;\n'
                    '            p->vertsBuf[0][j].y = -10000.0f;\n'
                    '            p->vertsBuf[1][j].z = 0.0f;\n'
                    '            p->vertsBuf[0][j].z = 0.0f;\n'
                    '        }\n'
                    '    }\n'
                    '\n'),
                   ('    s32 ring;\n', '    s32 ring;\n    WavePatch* p;\n')],
 'ptr local alloc': [('    for (i = 0; i < NumWavePatches; i++) {\n'
                      '        WavePatchArray[i].gridDim = dim;\n'
                      '        WavePatchArray[i].numVerts = numVerts;\n'
                      '        for (j = 0; j < 2; j++) {\n'
                      '            if (WavePatchArray[i].vertsBuf[j] == NULL) {\n'
                      '                WavePatchArray[i].vertsBuf[j] = WaveAlloc(WavePatchArray[i].numVerts * '
                      'sizeof(Vec));\n'
                      '            }\n'
                      '            if (WavePatchArray[i].nbtBuf[j] == NULL) {\n'
                      '                WavePatchArray[i].nbtBuf[j] = WaveAlloc(WavePatchArray[i].numVerts * '
                      'sizeof(Vec) * 3);\n'
                      '            }\n'
                      '            if (WavePatchArray[i].texBuf[j][0] == NULL) {\n'
                      '                WavePatchArray[i].texBuf[j][0] = WaveAlloc(WavePatchArray[i].numVerts * '
                      'sizeof(f32) * 2);\n'
                      '            }\n'
                      '            if (WavePatchArray[i].texBuf[j][1] == NULL) {\n'
                      '                WavePatchArray[i].texBuf[j][1] = WaveAlloc(WavePatchArray[i].numVerts * '
                      'sizeof(f32) * 2);\n'
                      '            }\n'
                      '            if (WavePatchArray[i].colorsBuf[j] == NULL) {\n'
                      '                WavePatchArray[i].colorsBuf[j] = WaveAlloc(WavePatchArray[i].numVerts * '
                      'sizeof(u32));\n'
                      '            }\n'
                      '            if (WavePatchArray[i].vertsBuf[j] == NULL || WavePatchArray[i].nbtBuf[j] == NULL '
                      '||\n'
                      '                WavePatchArray[i].texBuf[j][0] == NULL || WavePatchArray[i].texBuf[j][1] == '
                      'NULL ||\n'
                      '                WavePatchArray[i].colorsBuf[j] == NULL) {\n'
                      '                OSPanic(__FILE__, 2852, "WavePatchInit: error, cannot allocate memory!!\\n");\n'
                      '            }\n'
                      '            memset(WavePatchArray[i].vertsBuf[j], 0, WavePatchArray[i].numVerts * '
                      'sizeof(Vec));\n'
                      '            memset(WavePatchArray[i].nbtBuf[j], 0, WavePatchArray[i].numVerts * sizeof(Vec) * '
                      '3);\n'
                      '            memset(WavePatchArray[i].texBuf[j][0], 0, WavePatchArray[i].numVerts * sizeof(f32) '
                      '* 2);\n'
                      '            memset(WavePatchArray[i].texBuf[j][1], 0, WavePatchArray[i].numVerts * sizeof(f32) '
                      '* 2);\n'
                      '            memset(WavePatchArray[i].colorsBuf[j], 0, WavePatchArray[i].numVerts * '
                      'sizeof(u32));\n'
                      '        }\n'
                      '    }\n',
                      '    for (i = 0; i < NumWavePatches; i++) {\n'
                      '        p = &WavePatchArray[i];\n'
                      '        p->gridDim = dim;\n'
                      '        p->numVerts = numVerts;\n'
                      '        for (j = 0; j < 2; j++) {\n'
                      '            if (p->vertsBuf[j] == NULL) {\n'
                      '                p->vertsBuf[j] = WaveAlloc(p->numVerts * sizeof(Vec));\n'
                      '            }\n'
                      '            if (p->nbtBuf[j] == NULL) {\n'
                      '                p->nbtBuf[j] = WaveAlloc(p->numVerts * sizeof(Vec) * 3);\n'
                      '            }\n'
                      '            if (p->texBuf[j][0] == NULL) {\n'
                      '                p->texBuf[j][0] = WaveAlloc(p->numVerts * sizeof(f32) * 2);\n'
                      '            }\n'
                      '            if (p->texBuf[j][1] == NULL) {\n'
                      '                p->texBuf[j][1] = WaveAlloc(p->numVerts * sizeof(f32) * 2);\n'
                      '            }\n'
                      '            if (p->colorsBuf[j] == NULL) {\n'
                      '                p->colorsBuf[j] = WaveAlloc(p->numVerts * sizeof(u32));\n'
                      '            }\n'
                      '            if (p->vertsBuf[j] == NULL || p->nbtBuf[j] == NULL ||\n'
                      '                p->texBuf[j][0] == NULL || p->texBuf[j][1] == NULL ||\n'
                      '                p->colorsBuf[j] == NULL) {\n'
                      '                OSPanic(__FILE__, 2852, "WavePatchInit: error, cannot allocate memory!!\\n");\n'
                      '            }\n'
                      '            memset(p->vertsBuf[j], 0, p->numVerts * sizeof(Vec));\n'
                      '            memset(p->nbtBuf[j], 0, p->numVerts * sizeof(Vec) * 3);\n'
                      '            memset(p->texBuf[j][0], 0, p->numVerts * sizeof(f32) * 2);\n'
                      '            memset(p->texBuf[j][1], 0, p->numVerts * sizeof(f32) * 2);\n'
                      '            memset(p->colorsBuf[j], 0, p->numVerts * sizeof(u32));\n'
                      '        }\n'
                      '    }\n'),
                     ('    s32 ring;\n', '    s32 ring;\n    WavePatch* p;\n')],
 'ptr local cur': [('    for (i = 0; i < NumWavePatches; i++) {\n'
                    '        WavePatchArray[i].charaZ_64 = 0;\n'
                    '        WavePatchArray[i].charaX_64 = 0;\n'
                    '        WavePatchArray[i].gridDim = dim;\n'
                    '        WavePatchArray[i].numVerts = numVerts;\n'
                    '        WavePatchArray[i].vertsCur = WavePatchArray[i].vertsBuf[0];\n'
                    '        WavePatchArray[i].nbtCur = WavePatchArray[i].nbtBuf[0];\n'
                    '        WavePatchArray[i].tex0Cur = WavePatchArray[i].texBuf[0][0];\n'
                    '        WavePatchArray[i].tex1Cur = WavePatchArray[i].texBuf[0][1];\n'
                    '        WavePatchArray[i].colorsCur = WavePatchArray[i].colorsBuf[0];\n'
                    '    }\n',
                    '    for (i = 0; i < NumWavePatches; i++) {\n'
                    '        p = &WavePatchArray[i];\n'
                    '        p->charaZ_64 = 0;\n'
                    '        p->charaX_64 = 0;\n'
                    '        p->gridDim = dim;\n'
                    '        p->numVerts = numVerts;\n'
                    '        p->vertsCur = p->vertsBuf[0];\n'
                    '        p->nbtCur = p->nbtBuf[0];\n'
                    '        p->tex0Cur = p->texBuf[0][0];\n'
                    '        p->tex1Cur = p->texBuf[0][1];\n'
                    '        p->colorsCur = p->colorsBuf[0];\n'
                    '    }\n'),
                   ('    s32 ring;\n', '    s32 ring;\n    WavePatch* p;\n')],
 'ptr local verts': [('    for (i = 0; i < NumWavePatches; i++) {\n'
                      '        for (j = 0; j < WavePatchArray[i].numVerts; j++) {\n'
                      '            WavePatchArray[i].vertsBuf[1][j].x = 0.0f;\n'
                      '            WavePatchArray[i].vertsBuf[0][j].x = 0.0f;\n'
                      '            WavePatchArray[i].vertsBuf[1][j].y = -10000.0f;\n'
                      '            WavePatchArray[i].vertsBuf[0][j].y = -10000.0f;\n'
                      '            WavePatchArray[i].vertsBuf[1][j].z = 0.0f;\n'
                      '            WavePatchArray[i].vertsBuf[0][j].z = 0.0f;\n'
                      '        }\n'
                      '    }\n'
                      '\n',
                      '    for (i = 0; i < NumWavePatches; i++) {\n'
                      '        p = &WavePatchArray[i];\n'
                      '        for (j = 0; j < p->numVerts; j++) {\n'
                      '            p->vertsBuf[1][j].x = 0.0f;\n'
                      '            p->vertsBuf[0][j].x = 0.0f;\n'
                      '            p->vertsBuf[1][j].y = -10000.0f;\n'
                      '            p->vertsBuf[0][j].y = -10000.0f;\n'
                      '            p->vertsBuf[1][j].z = 0.0f;\n'
                      '            p->vertsBuf[0][j].z = 0.0f;\n'
                      '        }\n'
                      '    }\n'
                      '\n'),
                     ('    s32 ring;\n', '    s32 ring;\n    WavePatch* p;\n')],
 'no print': [('    DEBUG_PRINT("WavePatchInit: %d verts per patch\\n", (int)numVerts);\n', '')],
 'print dim': [('    DEBUG_PRINT("WavePatchInit: %d verts per patch\\n", (int)numVerts);\n',
                '    DEBUG_PRINT("WavePatchInit: %d x %d grid\\n", (int)dim, (int)dim);\n')],
 'print dim numVerts': [('    DEBUG_PRINT("WavePatchInit: %d verts per patch\\n", (int)numVerts);\n',
                         '    DEBUG_PRINT("WavePatchInit: %d x %d grid, %d verts\\n", (int)dim, (int)dim, '
                         '(int)numVerts);\n')],
 'print numPatches numVerts': [('    DEBUG_PRINT("WavePatchInit: %d verts per patch\\n", (int)numVerts);\n',
                                '    DEBUG_PRINT("WavePatchInit: %d patches, %d verts\\n", NumWavePatches, '
                                '(int)numVerts);\n')],
 'panic not and': [('            if (WavePatchArray[i].vertsBuf[j] == NULL || WavePatchArray[i].nbtBuf[j] == NULL ||\n'
                    '                WavePatchArray[i].texBuf[j][0] == NULL || WavePatchArray[i].texBuf[j][1] == NULL '
                    '||\n'
                    '                WavePatchArray[i].colorsBuf[j] == NULL) {\n'
                    '                OSPanic(__FILE__, 2852, "WavePatchInit: error, cannot allocate memory!!\\n");\n'
                    '            }\n',
                    '            if (!(WavePatchArray[i].vertsBuf[j] != NULL && WavePatchArray[i].nbtBuf[j] != NULL '
                    '&&\n'
                    '                WavePatchArray[i].texBuf[j][0] != NULL && WavePatchArray[i].texBuf[j][1] != NULL '
                    '&&\n'
                    '                WavePatchArray[i].colorsBuf[j] != NULL)) {\n'
                    '                OSPanic(__FILE__, 2852, "WavePatchInit: error, cannot allocate memory!!\\n");\n'
                    '            }\n')],
 'panic ternary': [('            if (WavePatchArray[i].vertsBuf[j] == NULL || WavePatchArray[i].nbtBuf[j] == NULL ||\n'
                    '                WavePatchArray[i].texBuf[j][0] == NULL || WavePatchArray[i].texBuf[j][1] == NULL '
                    '||\n'
                    '                WavePatchArray[i].colorsBuf[j] == NULL) {\n'
                    '                OSPanic(__FILE__, 2852, "WavePatchInit: error, cannot allocate memory!!\\n");\n'
                    '            }\n',
                    '            (WavePatchArray[i].vertsBuf[j] != NULL && WavePatchArray[i].nbtBuf[j] != NULL &&\n'
                    '                WavePatchArray[i].texBuf[j][0] != NULL && WavePatchArray[i].texBuf[j][1] != NULL '
                    '&&\n'
                    '                WavePatchArray[i].colorsBuf[j] != NULL) ? (void)0 : OSPanic(__FILE__, 2852, '
                    '"WavePatchInit: error, cannot allocate memory!!\\n");\n')],
 'panic oror': [('            if (WavePatchArray[i].vertsBuf[j] == NULL || WavePatchArray[i].nbtBuf[j] == NULL ||\n'
                 '                WavePatchArray[i].texBuf[j][0] == NULL || WavePatchArray[i].texBuf[j][1] == NULL ||\n'
                 '                WavePatchArray[i].colorsBuf[j] == NULL) {\n'
                 '                OSPanic(__FILE__, 2852, "WavePatchInit: error, cannot allocate memory!!\\n");\n'
                 '            }\n',
                 '            (WavePatchArray[i].vertsBuf[j] != NULL && WavePatchArray[i].nbtBuf[j] != NULL &&\n'
                 '                WavePatchArray[i].texBuf[j][0] != NULL && WavePatchArray[i].texBuf[j][1] != NULL &&\n'
                 '                WavePatchArray[i].colorsBuf[j] != NULL) || (OSPanic(__FILE__, 2852, "WavePatchInit: '
                 'error, cannot allocate memory!!\\n"), 0);\n')],
 'j before i': [('    s32 i;\n    s32 j;\n    s32 half;\n', '    s32 j;\n    s32 i;\n    s32 half;\n')],
 'j before i + ternary': [('    s32 i;\n    s32 j;\n    s32 half;\n', '    s32 j;\n    s32 i;\n    s32 half;\n'),
                          ('            if (WavePatchArray[i].vertsBuf[j] == NULL || WavePatchArray[i].nbtBuf[j] == '
                           'NULL ||\n'
                           '                WavePatchArray[i].texBuf[j][0] == NULL || WavePatchArray[i].texBuf[j][1] '
                           '== NULL ||\n'
                           '                WavePatchArray[i].colorsBuf[j] == NULL) {\n'
                           '                OSPanic(__FILE__, 2852, "WavePatchInit: error, cannot allocate '
                           'memory!!\\n");\n'
                           '            }\n',
                           '            (WavePatchArray[i].vertsBuf[j] != NULL && WavePatchArray[i].nbtBuf[j] != NULL '
                           '&&\n'
                           '                WavePatchArray[i].texBuf[j][0] != NULL && WavePatchArray[i].texBuf[j][1] '
                           '!= NULL &&\n'
                           '                WavePatchArray[i].colorsBuf[j] != NULL) ? (void)0 : OSPanic(__FILE__, '
                           '2852, "WavePatchInit: error, cannot allocate memory!!\\n");\n')],
 'j before i + oror': [('    s32 i;\n    s32 j;\n    s32 half;\n', '    s32 j;\n    s32 i;\n    s32 half;\n'),
                       ('            if (WavePatchArray[i].vertsBuf[j] == NULL || WavePatchArray[i].nbtBuf[j] == NULL '
                        '||\n'
                        '                WavePatchArray[i].texBuf[j][0] == NULL || WavePatchArray[i].texBuf[j][1] == '
                        'NULL ||\n'
                        '                WavePatchArray[i].colorsBuf[j] == NULL) {\n'
                        '                OSPanic(__FILE__, 2852, "WavePatchInit: error, cannot allocate '
                        'memory!!\\n");\n'
                        '            }\n',
                        '            (WavePatchArray[i].vertsBuf[j] != NULL && WavePatchArray[i].nbtBuf[j] != NULL &&\n'
                        '                WavePatchArray[i].texBuf[j][0] != NULL && WavePatchArray[i].texBuf[j][1] != '
                        'NULL &&\n'
                        '                WavePatchArray[i].colorsBuf[j] != NULL) || (OSPanic(__FILE__, 2852, '
                        '"WavePatchInit: error, cannot allocate memory!!\\n"), 0);\n')],
 'j before i + not and': [('    s32 i;\n    s32 j;\n    s32 half;\n', '    s32 j;\n    s32 i;\n    s32 half;\n'),
                          ('            if (WavePatchArray[i].vertsBuf[j] == NULL || WavePatchArray[i].nbtBuf[j] == '
                           'NULL ||\n'
                           '                WavePatchArray[i].texBuf[j][0] == NULL || WavePatchArray[i].texBuf[j][1] '
                           '== NULL ||\n'
                           '                WavePatchArray[i].colorsBuf[j] == NULL) {\n'
                           '                OSPanic(__FILE__, 2852, "WavePatchInit: error, cannot allocate '
                           'memory!!\\n");\n'
                           '            }\n',
                           '            if (!(WavePatchArray[i].vertsBuf[j] != NULL && WavePatchArray[i].nbtBuf[j] != '
                           'NULL &&\n'
                           '                WavePatchArray[i].texBuf[j][0] != NULL && WavePatchArray[i].texBuf[j][1] '
                           '!= NULL &&\n'
                           '                WavePatchArray[i].colorsBuf[j] != NULL)) {\n'
                           '                OSPanic(__FILE__, 2852, "WavePatchInit: error, cannot allocate '
                           'memory!!\\n");\n'
                           '            }\n')],
 'dim*dim inline, no numVerts': [('    s32 numVerts;\n', ''),
                                 ('    numVerts = dim * dim;\n'
                                  '    DEBUG_PRINT("WavePatchInit: %d verts per patch\\n", (int)numVerts);\n',
                                  ''),
                                 ('        WavePatchArray[i].gridDim = dim;\n'
                                  '        WavePatchArray[i].numVerts = numVerts;\n'
                                  '        for (j = 0;',
                                  '        WavePatchArray[i].gridDim = dim;\n'
                                  '        WavePatchArray[i].numVerts = dim * dim;\n'
                                  '        for (j = 0;'),
                                 ('        WavePatchArray[i].numVerts = numVerts;\n        WavePatchArray[i].vertsCur',
                                  '        WavePatchArray[i].numVerts = dim * dim;\n'
                                  '        WavePatchArray[i].vertsCur')],
 'dim*dim inline, print dim*dim': [('    s32 numVerts;\n', ''),
                                   ('    numVerts = dim * dim;\n'
                                    '    DEBUG_PRINT("WavePatchInit: %d verts per patch\\n", (int)numVerts);\n',
                                    '    DEBUG_PRINT("WavePatchInit: %d verts per patch\\n", dim * dim);\n'),
                                   ('        WavePatchArray[i].gridDim = dim;\n'
                                    '        WavePatchArray[i].numVerts = numVerts;\n'
                                    '        for (j = 0;',
                                    '        WavePatchArray[i].gridDim = dim;\n'
                                    '        WavePatchArray[i].numVerts = dim * dim;\n'
                                    '        for (j = 0;'),
                                   ('        WavePatchArray[i].numVerts = numVerts;\n'
                                    '        WavePatchArray[i].vertsCur',
                                    '        WavePatchArray[i].numVerts = dim * dim;\n'
                                    '        WavePatchArray[i].vertsCur')],
 'dim*dim in loop 2 only': [('        WavePatchArray[i].numVerts = numVerts;\n        WavePatchArray[i].vertsCur',
                             '        WavePatchArray[i].numVerts = dim * dim;\n        WavePatchArray[i].vertsCur')],
 'dim*dim in loop 1 only': [('        WavePatchArray[i].gridDim = dim;\n'
                             '        WavePatchArray[i].numVerts = numVerts;\n'
                             '        for (j = 0;',
                             '        WavePatchArray[i].gridDim = dim;\n'
                             '        WavePatchArray[i].numVerts = dim * dim;\n'
                             '        for (j = 0;')],
 'dim*dim inline + j before i': [('    s32 numVerts;\n', ''),
                                 ('    numVerts = dim * dim;\n'
                                  '    DEBUG_PRINT("WavePatchInit: %d verts per patch\\n", (int)numVerts);\n',
                                  ''),
                                 ('        WavePatchArray[i].gridDim = dim;\n'
                                  '        WavePatchArray[i].numVerts = numVerts;\n'
                                  '        for (j = 0;',
                                  '        WavePatchArray[i].gridDim = dim;\n'
                                  '        WavePatchArray[i].numVerts = dim * dim;\n'
                                  '        for (j = 0;'),
                                 ('        WavePatchArray[i].numVerts = numVerts;\n        WavePatchArray[i].vertsCur',
                                  '        WavePatchArray[i].numVerts = dim * dim;\n'
                                  '        WavePatchArray[i].vertsCur'),
                                 ('    s32 i;\n    s32 j;\n    s32 half;\n',
                                  '    s32 j;\n    s32 i;\n    s32 half;\n')],
 'dim*dim inline print + j before i': [('    s32 numVerts;\n', ''),
                                       ('    numVerts = dim * dim;\n'
                                        '    DEBUG_PRINT("WavePatchInit: %d verts per patch\\n", (int)numVerts);\n',
                                        '    DEBUG_PRINT("WavePatchInit: %d verts per patch\\n", dim * dim);\n'),
                                       ('        WavePatchArray[i].gridDim = dim;\n'
                                        '        WavePatchArray[i].numVerts = numVerts;\n'
                                        '        for (j = 0;',
                                        '        WavePatchArray[i].gridDim = dim;\n'
                                        '        WavePatchArray[i].numVerts = dim * dim;\n'
                                        '        for (j = 0;'),
                                       ('        WavePatchArray[i].numVerts = numVerts;\n'
                                        '        WavePatchArray[i].vertsCur',
                                        '        WavePatchArray[i].numVerts = dim * dim;\n'
                                        '        WavePatchArray[i].vertsCur'),
                                       ('    s32 i;\n    s32 j;\n    s32 half;\n',
                                        '    s32 j;\n    s32 i;\n    s32 half;\n')],
 'loop i dz*dz first': [('    for (i = half - 1; i >= 0; i--) {\n'
                         '        dz = half - (i + 1);\n'
                         '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                         '        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                         '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n',
                         '    for (i = half - 1; i >= 0; i--) {\n'
                         '        dz = half - (i + 1);\n'
                         '        w = 0.5 + sqrt_800118d0(-(dz * dz) + half * half);\n'
                         '        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                         '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n')],
 'loop i half-1-v': [('    for (i = half - 1; i >= 0; i--) {\n'
                      '        dz = half - (i + 1);\n'
                      '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                      '        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                      '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n',
                      '    for (i = half - 1; i >= 0; i--) {\n'
                      '        dz = half - 1 - i;\n'
                      '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                      '        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                      '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n')],
 'loop i helper': [('    for (i = half - 1; i >= 0; i--) {\n'
                    '        dz = half - (i + 1);\n'
                    '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                    '        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                    '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n',
                    '    for (i = half - 1; i >= 0; i--) {\n'
                    '        dz = half - (i + 1);\n'
                    '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                    '        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                    '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n'),
                   ('void WavePatchInit(',
                    'static inline s32 CircleHalfWidth(s32 r, s32 d) {\n'
                    '    return 0.5 + sqrt_800118d0(r * r - d * d);\n'
                    '}\n'
                    '\n'
                    'void WavePatchInit('),
                   ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                    '        w = CircleHalfWidth(half, dz);\n')],
 'loop j': [('    for (i = half - 1; i >= 0; i--) {\n'
             '        dz = half - (i + 1);\n'
             '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
             '        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
             '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n',
             '    for (j = half - 1; j >= 0; j--) {\n'
             '        dz = half - (j + 1);\n'
             '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
             '        WavePatchRowSpans[j].start = WavePatchRowSpans[dim - 1 - j].start = half - w;\n'
             '        WavePatchRowSpans[j].width = WavePatchRowSpans[dim - 1 - j].width = w * 2;\n')],
 'loop j dz*dz first': [('    for (i = half - 1; i >= 0; i--) {\n'
                         '        dz = half - (i + 1);\n'
                         '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                         '        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                         '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n',
                         '    for (j = half - 1; j >= 0; j--) {\n'
                         '        dz = half - (j + 1);\n'
                         '        w = 0.5 + sqrt_800118d0(-(dz * dz) + half * half);\n'
                         '        WavePatchRowSpans[j].start = WavePatchRowSpans[dim - 1 - j].start = half - w;\n'
                         '        WavePatchRowSpans[j].width = WavePatchRowSpans[dim - 1 - j].width = w * 2;\n')],
 'loop j half-1-v': [('    for (i = half - 1; i >= 0; i--) {\n'
                      '        dz = half - (i + 1);\n'
                      '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                      '        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                      '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n',
                      '    for (j = half - 1; j >= 0; j--) {\n'
                      '        dz = half - 1 - j;\n'
                      '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                      '        WavePatchRowSpans[j].start = WavePatchRowSpans[dim - 1 - j].start = half - w;\n'
                      '        WavePatchRowSpans[j].width = WavePatchRowSpans[dim - 1 - j].width = w * 2;\n')],
 'loop j helper': [('    for (i = half - 1; i >= 0; i--) {\n'
                    '        dz = half - (i + 1);\n'
                    '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                    '        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                    '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n',
                    '    for (j = half - 1; j >= 0; j--) {\n'
                    '        dz = half - (j + 1);\n'
                    '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                    '        WavePatchRowSpans[j].start = WavePatchRowSpans[dim - 1 - j].start = half - w;\n'
                    '        WavePatchRowSpans[j].width = WavePatchRowSpans[dim - 1 - j].width = w * 2;\n'),
                   ('void WavePatchInit(',
                    'static inline s32 CircleHalfWidth(s32 r, s32 d) {\n'
                    '    return 0.5 + sqrt_800118d0(r * r - d * d);\n'
                    '}\n'
                    '\n'
                    'void WavePatchInit('),
                   ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                    '        w = CircleHalfWidth(half, dz);\n')],
 'loop row': [('    for (i = half - 1; i >= 0; i--) {\n'
               '        dz = half - (i + 1);\n'
               '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
               '        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
               '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n',
               '    for (row = half - 1; row >= 0; row--) {\n'
               '        dz = half - (row + 1);\n'
               '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
               '        WavePatchRowSpans[row].start = WavePatchRowSpans[dim - 1 - row].start = half - w;\n'
               '        WavePatchRowSpans[row].width = WavePatchRowSpans[dim - 1 - row].width = w * 2;\n')],
 'loop row dz*dz first': [('    for (i = half - 1; i >= 0; i--) {\n'
                           '        dz = half - (i + 1);\n'
                           '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                           '        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                           '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n',
                           '    for (row = half - 1; row >= 0; row--) {\n'
                           '        dz = half - (row + 1);\n'
                           '        w = 0.5 + sqrt_800118d0(-(dz * dz) + half * half);\n'
                           '        WavePatchRowSpans[row].start = WavePatchRowSpans[dim - 1 - row].start = half - w;\n'
                           '        WavePatchRowSpans[row].width = WavePatchRowSpans[dim - 1 - row].width = w * 2;\n')],
 'loop row half-1-v': [('    for (i = half - 1; i >= 0; i--) {\n'
                        '        dz = half - (i + 1);\n'
                        '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                        '        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                        '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n',
                        '    for (row = half - 1; row >= 0; row--) {\n'
                        '        dz = half - 1 - row;\n'
                        '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                        '        WavePatchRowSpans[row].start = WavePatchRowSpans[dim - 1 - row].start = half - w;\n'
                        '        WavePatchRowSpans[row].width = WavePatchRowSpans[dim - 1 - row].width = w * 2;\n')],
 'loop row helper': [('    for (i = half - 1; i >= 0; i--) {\n'
                      '        dz = half - (i + 1);\n'
                      '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                      '        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                      '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n',
                      '    for (row = half - 1; row >= 0; row--) {\n'
                      '        dz = half - (row + 1);\n'
                      '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                      '        WavePatchRowSpans[row].start = WavePatchRowSpans[dim - 1 - row].start = half - w;\n'
                      '        WavePatchRowSpans[row].width = WavePatchRowSpans[dim - 1 - row].width = w * 2;\n'),
                     ('void WavePatchInit(',
                      'static inline s32 CircleHalfWidth(s32 r, s32 d) {\n'
                      '    return 0.5 + sqrt_800118d0(r * r - d * d);\n'
                      '}\n'
                      '\n'
                      'void WavePatchInit('),
                     ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                      '        w = CircleHalfWidth(half, dz);\n')],
 'loop col': [('    for (i = half - 1; i >= 0; i--) {\n'
               '        dz = half - (i + 1);\n'
               '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
               '        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
               '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n',
               '    for (col = half - 1; col >= 0; col--) {\n'
               '        dz = half - (col + 1);\n'
               '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
               '        WavePatchRowSpans[col].start = WavePatchRowSpans[dim - 1 - col].start = half - w;\n'
               '        WavePatchRowSpans[col].width = WavePatchRowSpans[dim - 1 - col].width = w * 2;\n')],
 'loop col dz*dz first': [('    for (i = half - 1; i >= 0; i--) {\n'
                           '        dz = half - (i + 1);\n'
                           '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                           '        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                           '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n',
                           '    for (col = half - 1; col >= 0; col--) {\n'
                           '        dz = half - (col + 1);\n'
                           '        w = 0.5 + sqrt_800118d0(-(dz * dz) + half * half);\n'
                           '        WavePatchRowSpans[col].start = WavePatchRowSpans[dim - 1 - col].start = half - w;\n'
                           '        WavePatchRowSpans[col].width = WavePatchRowSpans[dim - 1 - col].width = w * 2;\n')],
 'loop col half-1-v': [('    for (i = half - 1; i >= 0; i--) {\n'
                        '        dz = half - (i + 1);\n'
                        '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                        '        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                        '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n',
                        '    for (col = half - 1; col >= 0; col--) {\n'
                        '        dz = half - 1 - col;\n'
                        '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                        '        WavePatchRowSpans[col].start = WavePatchRowSpans[dim - 1 - col].start = half - w;\n'
                        '        WavePatchRowSpans[col].width = WavePatchRowSpans[dim - 1 - col].width = w * 2;\n')],
 'loop col helper': [('    for (i = half - 1; i >= 0; i--) {\n'
                      '        dz = half - (i + 1);\n'
                      '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                      '        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                      '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n',
                      '    for (col = half - 1; col >= 0; col--) {\n'
                      '        dz = half - (col + 1);\n'
                      '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                      '        WavePatchRowSpans[col].start = WavePatchRowSpans[dim - 1 - col].start = half - w;\n'
                      '        WavePatchRowSpans[col].width = WavePatchRowSpans[dim - 1 - col].width = w * 2;\n'),
                     ('void WavePatchInit(',
                      'static inline s32 CircleHalfWidth(s32 r, s32 d) {\n'
                      '    return 0.5 + sqrt_800118d0(r * r - d * d);\n'
                      '}\n'
                      '\n'
                      'void WavePatchInit('),
                     ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                      '        w = CircleHalfWidth(half, dz);\n')],
 'loop ring': [('    for (i = half - 1; i >= 0; i--) {\n'
                '        dz = half - (i + 1);\n'
                '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                '        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n',
                '    for (ring = half - 1; ring >= 0; ring--) {\n'
                '        dz = half - (ring + 1);\n'
                '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                '        WavePatchRowSpans[ring].start = WavePatchRowSpans[dim - 1 - ring].start = half - w;\n'
                '        WavePatchRowSpans[ring].width = WavePatchRowSpans[dim - 1 - ring].width = w * 2;\n')],
 'loop ring dz*dz first': [('    for (i = half - 1; i >= 0; i--) {\n'
                            '        dz = half - (i + 1);\n'
                            '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                            '        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                            '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n',
                            '    for (ring = half - 1; ring >= 0; ring--) {\n'
                            '        dz = half - (ring + 1);\n'
                            '        w = 0.5 + sqrt_800118d0(-(dz * dz) + half * half);\n'
                            '        WavePatchRowSpans[ring].start = WavePatchRowSpans[dim - 1 - ring].start = half - '
                            'w;\n'
                            '        WavePatchRowSpans[ring].width = WavePatchRowSpans[dim - 1 - ring].width = w * '
                            '2;\n')],
 'loop ring half-1-v': [('    for (i = half - 1; i >= 0; i--) {\n'
                         '        dz = half - (i + 1);\n'
                         '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                         '        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                         '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n',
                         '    for (ring = half - 1; ring >= 0; ring--) {\n'
                         '        dz = half - 1 - ring;\n'
                         '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                         '        WavePatchRowSpans[ring].start = WavePatchRowSpans[dim - 1 - ring].start = half - w;\n'
                         '        WavePatchRowSpans[ring].width = WavePatchRowSpans[dim - 1 - ring].width = w * 2;\n')],
 'loop ring helper': [('    for (i = half - 1; i >= 0; i--) {\n'
                       '        dz = half - (i + 1);\n'
                       '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                       '        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                       '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n',
                       '    for (ring = half - 1; ring >= 0; ring--) {\n'
                       '        dz = half - (ring + 1);\n'
                       '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                       '        WavePatchRowSpans[ring].start = WavePatchRowSpans[dim - 1 - ring].start = half - w;\n'
                       '        WavePatchRowSpans[ring].width = WavePatchRowSpans[dim - 1 - ring].width = w * 2;\n'),
                      ('void WavePatchInit(',
                       'static inline s32 CircleHalfWidth(s32 r, s32 d) {\n'
                       '    return 0.5 + sqrt_800118d0(r * r - d * d);\n'
                       '}\n'
                       '\n'
                       'void WavePatchInit('),
                      ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                       '        w = CircleHalfWidth(half, dz);\n')],
 'i w reuse': [('    for (i = half - 1; i >= 0; i--) {\n'
                '        dz = half - (i + 1);\n'
                '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                '        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n',
                '    for (i = half - 1; i >= 0; i--) {\n'
                '        dz = half - (i + 1);\n'
                '        w = half * half - dz * dz;\n'
                '        w = 0.5 + sqrt_800118d0(w);\n'
                '        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n')],
 'i dz squared': [('    for (i = half - 1; i >= 0; i--) {\n'
                   '        dz = half - (i + 1);\n'
                   '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                   '        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                   '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n',
                   '    for (i = half - 1; i >= 0; i--) {\n'
                   '        dz = half - (i + 1);\n'
                   '        dz *= dz;\n'
                   '        w = 0.5 + sqrt_800118d0(half * half - dz);\n'
                   '        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                   '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n')],
 'i no dz': [('    for (i = half - 1; i >= 0; i--) {\n'
              '        dz = half - (i + 1);\n'
              '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
              '        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
              '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n',
              '    for (i = half - 1; i >= 0; i--) {\n'
              '        w = 0.5 + sqrt_800118d0(half * half - (half - (i + 1)) * (half - (i + 1)));\n'
              '        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
              '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n')],
 'i f64 cast': [('    for (i = half - 1; i >= 0; i--) {\n'
                 '        dz = half - (i + 1);\n'
                 '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                 '        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                 '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n',
                 '    for (i = half - 1; i >= 0; i--) {\n'
                 '        dz = half - (i + 1);\n'
                 '        w = 0.5 + sqrt_800118d0((f64)(half * half - dz * dz));\n'
                 '        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                 '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n')],
 'i dz mul in sqrt half sq after': [('    for (i = half - 1; i >= 0; i--) {\n'
                                     '        dz = half - (i + 1);\n'
                                     '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                                     '        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half '
                                     '- w;\n'
                                     '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * '
                                     '2;\n',
                                     '    for (i = half - 1; i >= 0; i--) {\n'
                                     '        dz = half - (i + 1);\n'
                                     '        w = sqrt_800118d0(half * half - dz * dz) + 0.5;\n'
                                     '        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half '
                                     '- w;\n'
                                     '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * '
                                     '2;\n')],
 'row w reuse': [('    for (i = half - 1; i >= 0; i--) {\n'
                  '        dz = half - (i + 1);\n'
                  '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                  '        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                  '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n',
                  '    for (row = half - 1; row >= 0; row--) {\n'
                  '        dz = half - (row + 1);\n'
                  '        w = half * half - dz * dz;\n'
                  '        w = 0.5 + sqrt_800118d0(w);\n'
                  '        WavePatchRowSpans[row].start = WavePatchRowSpans[dim - 1 - row].start = half - w;\n'
                  '        WavePatchRowSpans[row].width = WavePatchRowSpans[dim - 1 - row].width = w * 2;\n')],
 'row dz squared': [('    for (i = half - 1; i >= 0; i--) {\n'
                     '        dz = half - (i + 1);\n'
                     '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                     '        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                     '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n',
                     '    for (row = half - 1; row >= 0; row--) {\n'
                     '        dz = half - (row + 1);\n'
                     '        dz *= dz;\n'
                     '        w = 0.5 + sqrt_800118d0(half * half - dz);\n'
                     '        WavePatchRowSpans[row].start = WavePatchRowSpans[dim - 1 - row].start = half - w;\n'
                     '        WavePatchRowSpans[row].width = WavePatchRowSpans[dim - 1 - row].width = w * 2;\n')],
 'row no dz': [('    for (i = half - 1; i >= 0; i--) {\n'
                '        dz = half - (i + 1);\n'
                '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                '        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n',
                '    for (row = half - 1; row >= 0; row--) {\n'
                '        w = 0.5 + sqrt_800118d0(half * half - (half - (row + 1)) * (half - (row + 1)));\n'
                '        WavePatchRowSpans[row].start = WavePatchRowSpans[dim - 1 - row].start = half - w;\n'
                '        WavePatchRowSpans[row].width = WavePatchRowSpans[dim - 1 - row].width = w * 2;\n')],
 'row f64 cast': [('    for (i = half - 1; i >= 0; i--) {\n'
                   '        dz = half - (i + 1);\n'
                   '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                   '        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                   '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n',
                   '    for (row = half - 1; row >= 0; row--) {\n'
                   '        dz = half - (row + 1);\n'
                   '        w = 0.5 + sqrt_800118d0((f64)(half * half - dz * dz));\n'
                   '        WavePatchRowSpans[row].start = WavePatchRowSpans[dim - 1 - row].start = half - w;\n'
                   '        WavePatchRowSpans[row].width = WavePatchRowSpans[dim - 1 - row].width = w * 2;\n')],
 'row dz mul in sqrt half sq after': [('    for (i = half - 1; i >= 0; i--) {\n'
                                       '        dz = half - (i + 1);\n'
                                       '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                                       '        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = '
                                       'half - w;\n'
                                       '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w '
                                       '* 2;\n',
                                       '    for (row = half - 1; row >= 0; row--) {\n'
                                       '        dz = half - (row + 1);\n'
                                       '        w = sqrt_800118d0(half * half - dz * dz) + 0.5;\n'
                                       '        WavePatchRowSpans[row].start = WavePatchRowSpans[dim - 1 - row].start '
                                       '= half - w;\n'
                                       '        WavePatchRowSpans[row].width = WavePatchRowSpans[dim - 1 - row].width '
                                       '= w * 2;\n')],
 'r2 first, pad4': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n', '    s32 r2;\n    u8 _[4];\n'),
                    ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                     '        w = 0.5 + sqrt_800118d0(r2 - dz * dz);\n'),
                    ('    half = dim / 2;\n', '    half = dim / 2;\n    r2 = half * half;\n')],
 'r2 first, pad4 after': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n',
                           '    u8 _[4];\n    s32 r2;\n'),
                          ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                           '        w = 0.5 + sqrt_800118d0(r2 - dz * dz);\n'),
                          ('    half = dim / 2;\n', '    half = dim / 2;\n    r2 = half * half;\n')],
 'r2 first, pad8': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n',
                     '    s32 r2;\n    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n'),
                    ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                     '        w = 0.5 + sqrt_800118d0(r2 - dz * dz);\n'),
                    ('    half = dim / 2;\n', '    half = dim / 2;\n    r2 = half * half;\n')],
 'r2 first, no pad': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n', '    s32 r2;\n'),
                      ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                       '        w = 0.5 + sqrt_800118d0(r2 - dz * dz);\n'),
                      ('    half = dim / 2;\n', '    half = dim / 2;\n    r2 = half * half;\n')],
 'r2 before dim, pad4': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n', '    u8 _[4];\n'),
                         ('    s32 dim;\n', '    s32 r2;\n    s32 dim;\n'),
                         ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                          '        w = 0.5 + sqrt_800118d0(r2 - dz * dz);\n'),
                         ('    half = dim / 2;\n', '    half = dim / 2;\n    r2 = half * half;\n')],
 'r2 before size, pad4': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n', '    u8 _[4];\n'),
                          ('    s32 size;\n', '    s32 r2;\n    s32 size;\n'),
                          ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                           '        w = 0.5 + sqrt_800118d0(r2 - dz * dz);\n'),
                          ('    half = dim / 2;\n', '    half = dim / 2;\n    r2 = half * half;\n')],
 'r2 before j, pad4': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n', '    u8 _[4];\n'),
                       ('    s32 j;\n', '    s32 r2;\n    s32 j;\n'),
                       ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                        '        w = 0.5 + sqrt_800118d0(r2 - dz * dz);\n'),
                       ('    half = dim / 2;\n', '    half = dim / 2;\n    r2 = half * half;\n')],
 'r2 before i, pad4': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n', '    u8 _[4];\n'),
                       ('    s32 i;\n', '    s32 r2;\n    s32 i;\n'),
                       ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                        '        w = 0.5 + sqrt_800118d0(r2 - dz * dz);\n'),
                       ('    half = dim / 2;\n', '    half = dim / 2;\n    r2 = half * half;\n')],
 'r2 before half, pad4': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n', '    u8 _[4];\n'),
                          ('    s32 half;\n', '    s32 r2;\n    s32 half;\n'),
                          ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                           '        w = 0.5 + sqrt_800118d0(r2 - dz * dz);\n'),
                          ('    half = dim / 2;\n', '    half = dim / 2;\n    r2 = half * half;\n')],
 'r2 before row, pad4': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n', '    u8 _[4];\n'),
                         ('    s32 row;\n', '    s32 r2;\n    s32 row;\n'),
                         ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                          '        w = 0.5 + sqrt_800118d0(r2 - dz * dz);\n'),
                         ('    half = dim / 2;\n', '    half = dim / 2;\n    r2 = half * half;\n')],
 'r2 before col, pad4': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n', '    u8 _[4];\n'),
                         ('    s32 col;\n', '    s32 r2;\n    s32 col;\n'),
                         ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                          '        w = 0.5 + sqrt_800118d0(r2 - dz * dz);\n'),
                         ('    half = dim / 2;\n', '    half = dim / 2;\n    r2 = half * half;\n')],
 'r2 before dz, pad4': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n', '    u8 _[4];\n'),
                        ('    s32 dz;\n', '    s32 r2;\n    s32 dz;\n'),
                        ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                         '        w = 0.5 + sqrt_800118d0(r2 - dz * dz);\n'),
                        ('    half = dim / 2;\n', '    half = dim / 2;\n    r2 = half * half;\n')],
 'r2 before w, pad4': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n', '    u8 _[4];\n'),
                       ('    s32 w;\n', '    s32 r2;\n    s32 w;\n'),
                       ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                        '        w = 0.5 + sqrt_800118d0(r2 - dz * dz);\n'),
                       ('    half = dim / 2;\n', '    half = dim / 2;\n    r2 = half * half;\n')],
 'r2 before ring, pad4': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n', '    u8 _[4];\n'),
                          ('    s32 ring;\n', '    s32 r2;\n    s32 ring;\n'),
                          ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                           '        w = 0.5 + sqrt_800118d0(r2 - dz * dz);\n'),
                          ('    half = dim / 2;\n', '    half = dim / 2;\n    r2 = half * half;\n')],
 'halfSq first, pad4': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n',
                         '    s32 halfSq;\n    u8 _[4];\n'),
                        ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                         '        w = 0.5 + sqrt_800118d0(halfSq - dz * dz);\n'),
                        ('    half = dim / 2;\n', '    half = dim / 2;\n    halfSq = half * half;\n')],
 'halfSq first, pad4 after': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n',
                               '    u8 _[4];\n    s32 halfSq;\n'),
                              ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                               '        w = 0.5 + sqrt_800118d0(halfSq - dz * dz);\n'),
                              ('    half = dim / 2;\n', '    half = dim / 2;\n    halfSq = half * half;\n')],
 'halfSq first, pad8': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n',
                         '    s32 halfSq;\n    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n'),
                        ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                         '        w = 0.5 + sqrt_800118d0(halfSq - dz * dz);\n'),
                        ('    half = dim / 2;\n', '    half = dim / 2;\n    halfSq = half * half;\n')],
 'halfSq first, no pad': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n', '    s32 halfSq;\n'),
                          ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                           '        w = 0.5 + sqrt_800118d0(halfSq - dz * dz);\n'),
                          ('    half = dim / 2;\n', '    half = dim / 2;\n    halfSq = half * half;\n')],
 'halfSq before dim, pad4': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n', '    u8 _[4];\n'),
                             ('    s32 dim;\n', '    s32 halfSq;\n    s32 dim;\n'),
                             ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                              '        w = 0.5 + sqrt_800118d0(halfSq - dz * dz);\n'),
                             ('    half = dim / 2;\n', '    half = dim / 2;\n    halfSq = half * half;\n')],
 'halfSq before size, pad4': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n', '    u8 _[4];\n'),
                              ('    s32 size;\n', '    s32 halfSq;\n    s32 size;\n'),
                              ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                               '        w = 0.5 + sqrt_800118d0(halfSq - dz * dz);\n'),
                              ('    half = dim / 2;\n', '    half = dim / 2;\n    halfSq = half * half;\n')],
 'halfSq before j, pad4': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n', '    u8 _[4];\n'),
                           ('    s32 j;\n', '    s32 halfSq;\n    s32 j;\n'),
                           ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                            '        w = 0.5 + sqrt_800118d0(halfSq - dz * dz);\n'),
                           ('    half = dim / 2;\n', '    half = dim / 2;\n    halfSq = half * half;\n')],
 'halfSq before i, pad4': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n', '    u8 _[4];\n'),
                           ('    s32 i;\n', '    s32 halfSq;\n    s32 i;\n'),
                           ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                            '        w = 0.5 + sqrt_800118d0(halfSq - dz * dz);\n'),
                           ('    half = dim / 2;\n', '    half = dim / 2;\n    halfSq = half * half;\n')],
 'halfSq before half, pad4': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n', '    u8 _[4];\n'),
                              ('    s32 half;\n', '    s32 halfSq;\n    s32 half;\n'),
                              ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                               '        w = 0.5 + sqrt_800118d0(halfSq - dz * dz);\n'),
                              ('    half = dim / 2;\n', '    half = dim / 2;\n    halfSq = half * half;\n')],
 'halfSq before row, pad4': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n', '    u8 _[4];\n'),
                             ('    s32 row;\n', '    s32 halfSq;\n    s32 row;\n'),
                             ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                              '        w = 0.5 + sqrt_800118d0(halfSq - dz * dz);\n'),
                             ('    half = dim / 2;\n', '    half = dim / 2;\n    halfSq = half * half;\n')],
 'halfSq before col, pad4': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n', '    u8 _[4];\n'),
                             ('    s32 col;\n', '    s32 halfSq;\n    s32 col;\n'),
                             ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                              '        w = 0.5 + sqrt_800118d0(halfSq - dz * dz);\n'),
                             ('    half = dim / 2;\n', '    half = dim / 2;\n    halfSq = half * half;\n')],
 'halfSq before dz, pad4': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n', '    u8 _[4];\n'),
                            ('    s32 dz;\n', '    s32 halfSq;\n    s32 dz;\n'),
                            ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                             '        w = 0.5 + sqrt_800118d0(halfSq - dz * dz);\n'),
                            ('    half = dim / 2;\n', '    half = dim / 2;\n    halfSq = half * half;\n')],
 'halfSq before w, pad4': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n', '    u8 _[4];\n'),
                           ('    s32 w;\n', '    s32 halfSq;\n    s32 w;\n'),
                           ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                            '        w = 0.5 + sqrt_800118d0(halfSq - dz * dz);\n'),
                           ('    half = dim / 2;\n', '    half = dim / 2;\n    halfSq = half * half;\n')],
 'halfSq before ring, pad4': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n', '    u8 _[4];\n'),
                              ('    s32 ring;\n', '    s32 halfSq;\n    s32 ring;\n'),
                              ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                               '        w = 0.5 + sqrt_800118d0(halfSq - dz * dz);\n'),
                              ('    half = dim / 2;\n', '    half = dim / 2;\n    halfSq = half * half;\n')],
 'Square both': [('void WavePatchInit(s32 player, s32 numPatches) {\n',
                  'static inline s32 Square(s32 x) {\n'
                  '    return x * x;\n'
                  '}\n'
                  '\n'
                  'void WavePatchInit(s32 player, s32 numPatches) {\n'),
                 ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                  '        w = 0.5 + sqrt_800118d0(Square(half) - Square(dz));\n')],
 'Square half': [('void WavePatchInit(s32 player, s32 numPatches) {\n',
                  'static inline s32 Square(s32 x) {\n'
                  '    return x * x;\n'
                  '}\n'
                  '\n'
                  'void WavePatchInit(s32 player, s32 numPatches) {\n'),
                 ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                  '        w = 0.5 + sqrt_800118d0(Square(half) - dz * dz);\n')],
 'Square both, no pad': [('void WavePatchInit(s32 player, s32 numPatches) {\n',
                          'static inline s32 Square(s32 x) {\n'
                          '    return x * x;\n'
                          '}\n'
                          '\n'
                          'void WavePatchInit(s32 player, s32 numPatches) {\n'),
                         ('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n', ''),
                         ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                          '        w = 0.5 + sqrt_800118d0(Square(half) - Square(dz));\n')],
 'Square half, no pad': [('void WavePatchInit(s32 player, s32 numPatches) {\n',
                          'static inline s32 Square(s32 x) {\n'
                          '    return x * x;\n'
                          '}\n'
                          '\n'
                          'void WavePatchInit(s32 player, s32 numPatches) {\n'),
                         ('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n', ''),
                         ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                          '        w = 0.5 + sqrt_800118d0(Square(half) - dz * dz);\n')],
 'Square both, pad4': [('void WavePatchInit(s32 player, s32 numPatches) {\n',
                        'static inline s32 Square(s32 x) {\n'
                        '    return x * x;\n'
                        '}\n'
                        '\n'
                        'void WavePatchInit(s32 player, s32 numPatches) {\n'),
                       ('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n', '    u8 _[4];\n'),
                       ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                        '        w = 0.5 + sqrt_800118d0(Square(half) - Square(dz));\n')],
 'Square half, pad4': [('void WavePatchInit(s32 player, s32 numPatches) {\n',
                        'static inline s32 Square(s32 x) {\n'
                        '    return x * x;\n'
                        '}\n'
                        '\n'
                        'void WavePatchInit(s32 player, s32 numPatches) {\n'),
                       ('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n', '    u8 _[4];\n'),
                       ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                        '        w = 0.5 + sqrt_800118d0(Square(half) - dz * dz);\n')],
 'block dz w': [('    s32 dz;\n', ''),
                ('    s32 w;\n', ''),
                ('        dz = half - (i + 1);\n        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                 '        s32 dz = half - (i + 1);\n        s32 w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n')],
 'block dz': [('    s32 dz;\n', ''),
              ('        dz = half - (i + 1);\n        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
               '        s32 dz = half - (i + 1);\n        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n')],
 'block dz w decl first': [('    s32 dz;\n', ''),
                           ('    s32 w;\n', ''),
                           ('        dz = half - (i + 1);\n        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                            '        s32 dz;\n'
                            '        s32 w;\n'
                            '\n'
                            '        dz = half - (i + 1);\n'
                            '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n')],
 'block w dz decl first': [('    s32 dz;\n', ''),
                           ('    s32 w;\n', ''),
                           ('        dz = half - (i + 1);\n        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                            '        s32 w;\n'
                            '        s32 dz;\n'
                            '\n'
                            '        dz = half - (i + 1);\n'
                            '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n')],
 'knr proto cast': [('static f64 sqrt_800118d0(f64 x);\n', 'static f64 sqrt_800118d0();\n'),
                    ('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                     '        w = 0.5 + sqrt_800118d0((f64)(half * half - dz * dz));\n')],
 'half from expr': [('        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                     '        w = 0.5 + sqrt_800118d0((dim / 2) * (dim / 2) - dz * dz);\n')],
 'dim/2 everywhere': [('    half = dim / 2;\n'
                       '    for (i = half - 1; i >= 0; i--) {\n'
                       '        dz = half - (i + 1);\n'
                       '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                       '        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n',
                       '    for (i = dim / 2 - 1; i >= 0; i--) {\n'
                       '        dz = dim / 2 - (i + 1);\n'
                       '        w = 0.5 + sqrt_800118d0((dim / 2) * (dim / 2) - dz * dz);\n'
                       '        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = dim / 2 - w;\n'),
                      ('    s32 half;\n', '')],
 'dim/2 in loop body': [('    half = dim / 2;\n'
                         '    for (i = half - 1; i >= 0; i--) {\n'
                         '        dz = half - (i + 1);\n'
                         '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                         '        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n',
                         '    half = dim / 2;\n'
                         '    for (i = half - 1; i >= 0; i--) {\n'
                         '        dz = dim / 2 - (i + 1);\n'
                         '        w = 0.5 + sqrt_800118d0((dim / 2) * (dim / 2) - dz * dz);\n'
                         '        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = dim / 2 - w;\n')],
 'half init in for': [('    half = dim / 2;\n'
                       '    for (i = half - 1; i >= 0; i--) {\n'
                       '        dz = half - (i + 1);\n'
                       '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                       '        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n',
                       '    for (half = dim / 2, i = half - 1; i >= 0; i--) {\n'
                       '        dz = half - (i + 1);\n'
                       '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                       '        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n')],
 'i = (half = dim/2) - 1': [('    half = dim / 2;\n'
                             '    for (i = half - 1; i >= 0; i--) {\n'
                             '        dz = half - (i + 1);\n'
                             '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                             '        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n',
                             '    for (i = (half = dim / 2) - 1; i >= 0; i--) {\n'
                             '        dz = half - (i + 1);\n'
                             '        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n'
                             '        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - '
                             'w;\n')],
 'no dz, decl removed': [('        dz = half - (i + 1);\n        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                          '        w = 0.5 + sqrt_800118d0(half * half - (half - (i + 1)) * (half - (i + 1)));\n'),
                         ('    s32 dz;\n', '')],
 'no dz, decl first': [('        dz = half - (i + 1);\n        w = 0.5 + sqrt_800118d0(half * half - dz * dz);\n',
                        '        w = 0.5 + sqrt_800118d0(half * half - (half - (i + 1)) * (half - (i + 1)));\n'),
                       ('    s32 dz;\n', ''),
                       ('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n',
                        '    s32 dz;\n    u8 _[4];\n')],
 'two ptrs': [('    s32 ring;\n', '    s32 ring;\n    WavePatchRowSpan* span;\n    WavePatchRowSpan* mirror;\n'),
              ('        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
               '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n',
               '        span = &WavePatchRowSpans[i];\n'
               '        mirror = &WavePatchRowSpans[dim - 1 - i];\n'
               '        span->start = mirror->start = half - w;\n'
               '        span->width = mirror->width = w * 2;\n')],
 'mirror ptr': [('    s32 ring;\n', '    s32 ring;\n    WavePatchRowSpan* mirror;\n'),
                ('        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                 '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n',
                 '        mirror = &WavePatchRowSpans[dim - 1 - i];\n'
                 '        WavePatchRowSpans[i].start = mirror->start = half - w;\n'
                 '        WavePatchRowSpans[i].width = mirror->width = w * 2;\n')],
 'span ptr': [('    s32 ring;\n', '    s32 ring;\n    WavePatchRowSpan* span;\n'),
              ('        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
               '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n',
               '        span = &WavePatchRowSpans[i];\n'
               '        span->start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
               '        span->width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n')],
 'two ptrs first, no pad': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n',
                             '    WavePatchRowSpan* span;\n    WavePatchRowSpan* mirror;\n'),
                            ('        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                             '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n',
                             '        span = &WavePatchRowSpans[i];\n'
                             '        mirror = &WavePatchRowSpans[dim - 1 - i];\n'
                             '        span->start = mirror->start = half - w;\n'
                             '        span->width = mirror->width = w * 2;\n')],
 'two ptrs first rev, no pad': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n',
                                 '    WavePatchRowSpan* mirror;\n    WavePatchRowSpan* span;\n'),
                                ('        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - '
                                 'w;\n'
                                 '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n',
                                 '        span = &WavePatchRowSpans[i];\n'
                                 '        mirror = &WavePatchRowSpans[dim - 1 - i];\n'
                                 '        span->start = mirror->start = half - w;\n'
                                 '        span->width = mirror->width = w * 2;\n')],
 'two ptrs B first, no pad': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n',
                               '    WavePatchRowSpan* span;\n    WavePatchRowSpan* mirror;\n'),
                              ('        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                               '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n',
                               '        span = &WavePatchRowSpans[i];\n'
                               '        mirror = &WavePatchRowSpans[dim - 1 - i];\n'
                               '        mirror->start = span->start = half - w;\n'
                               '        mirror->width = span->width = w * 2;\n')],
 'two ptrs first, pad4': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n',
                           '    WavePatchRowSpan* span;\n    WavePatchRowSpan* mirror;\n    u8 _[4];\n'),
                          ('        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                           '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n',
                           '        span = &WavePatchRowSpans[i];\n'
                           '        mirror = &WavePatchRowSpans[dim - 1 - i];\n'
                           '        span->start = mirror->start = half - w;\n'
                           '        span->width = mirror->width = w * 2;\n')],
 'span first, pad4': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n',
                       '    WavePatchRowSpan* span;\n    u8 _[4];\n'),
                      ('        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                       '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n',
                       '        span = &WavePatchRowSpans[i];\n'
                       '        span->start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                       '        span->width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n')],
 'span first, no pad': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n',
                         '    WavePatchRowSpan* span;\n'),
                        ('        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                         '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n',
                         '        span = &WavePatchRowSpans[i];\n'
                         '        span->start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                         '        span->width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n')],
 'pad4 span': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n',
                '    u8 _[4];\n    WavePatchRowSpan* span;\n'),
               ('        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n',
                '        span = &WavePatchRowSpans[i];\n'
                '        span->start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                '        span->width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n')],
 'span + patch(vert)': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n',
                         '    WavePatchRowSpan* span;\n    WavePatch* patch;\n'),
                        ('        for (j = 0; j < WavePatchArray[i].numVerts; j++) {\n'
                         '            WavePatchArray[i].vertsBuf[1][j].x = 0.0f;\n'
                         '            WavePatchArray[i].vertsBuf[0][j].x = 0.0f;\n'
                         '            WavePatchArray[i].vertsBuf[1][j].y = -10000.0f;\n'
                         '            WavePatchArray[i].vertsBuf[0][j].y = -10000.0f;\n'
                         '            WavePatchArray[i].vertsBuf[1][j].z = 0.0f;\n'
                         '            WavePatchArray[i].vertsBuf[0][j].z = 0.0f;\n',
                         '        patch = &WavePatchArray[i];\n'
                         '        for (j = 0; j < patch->numVerts; j++) {\n'
                         '            patch->vertsBuf[1][j].x = 0.0f;\n'
                         '            patch->vertsBuf[0][j].x = 0.0f;\n'
                         '            patch->vertsBuf[1][j].y = -10000.0f;\n'
                         '            patch->vertsBuf[0][j].y = -10000.0f;\n'
                         '            patch->vertsBuf[1][j].z = 0.0f;\n'
                         '            patch->vertsBuf[0][j].z = 0.0f;\n'),
                        ('        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                         '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n',
                         '        span = &WavePatchRowSpans[i];\n'
                         '        span->start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                         '        span->width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n')],
 'patch + span(vert)': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n',
                         '    WavePatch* patch;\n    WavePatchRowSpan* span;\n'),
                        ('        for (j = 0; j < WavePatchArray[i].numVerts; j++) {\n'
                         '            WavePatchArray[i].vertsBuf[1][j].x = 0.0f;\n'
                         '            WavePatchArray[i].vertsBuf[0][j].x = 0.0f;\n'
                         '            WavePatchArray[i].vertsBuf[1][j].y = -10000.0f;\n'
                         '            WavePatchArray[i].vertsBuf[0][j].y = -10000.0f;\n'
                         '            WavePatchArray[i].vertsBuf[1][j].z = 0.0f;\n'
                         '            WavePatchArray[i].vertsBuf[0][j].z = 0.0f;\n',
                         '        patch = &WavePatchArray[i];\n'
                         '        for (j = 0; j < patch->numVerts; j++) {\n'
                         '            patch->vertsBuf[1][j].x = 0.0f;\n'
                         '            patch->vertsBuf[0][j].x = 0.0f;\n'
                         '            patch->vertsBuf[1][j].y = -10000.0f;\n'
                         '            patch->vertsBuf[0][j].y = -10000.0f;\n'
                         '            patch->vertsBuf[1][j].z = 0.0f;\n'
                         '            patch->vertsBuf[0][j].z = 0.0f;\n'),
                        ('        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                         '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n',
                         '        span = &WavePatchRowSpans[i];\n'
                         '        span->start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                         '        span->width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n')],
 'span + rings1': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n',
                    '    WavePatchRowSpan* span;\n    u8 _[4];\n'),
                   ('    for (row = 0; row < dim; row++) {\n'
                    '        for (col = WavePatchRowSpans[row].start + WavePatchRowSpans[row].width - 1; col >= '
                    'WavePatchRowSpans[row].start; col--) {\n'
                    '            rings[row][col] = -1;\n',
                    '    for (row = 0; row < dim; row++) {\n'
                    '        span = &WavePatchRowSpans[row];\n'
                    '        for (col = span->start + span->width - 1; col >= span->start; col--) {\n'
                    '            rings[row][col] = -1;\n'),
                   ('        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                    '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n',
                    '        span = &WavePatchRowSpans[i];\n'
                    '        span->start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                    '        span->width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n')],
 'span + rings2': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n',
                    '    WavePatchRowSpan* span;\n    u8 _[4];\n'),
                   ('        for (row = 0; row < dim; row++) {\n'
                    '            for (col = WavePatchRowSpans[row].start + WavePatchRowSpans[row].width - 1; col >= '
                    'WavePatchRowSpans[row].start; col--) {\n'
                    '                if (rings[row][col] == -1) {\n',
                    '        for (row = 0; row < dim; row++) {\n'
                    '            span = &WavePatchRowSpans[row];\n'
                    '            for (col = span->start + span->width - 1; col >= span->start; col--) {\n'
                    '                if (rings[row][col] == -1) {\n'),
                   ('        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                    '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n',
                    '        span = &WavePatchRowSpans[i];\n'
                    '        span->start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                    '        span->width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n')],
 'span + rings1+2': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n',
                      '    WavePatchRowSpan* span;\n    u8 _[4];\n'),
                     ('    for (row = 0; row < dim; row++) {\n'
                      '        for (col = WavePatchRowSpans[row].start + WavePatchRowSpans[row].width - 1; col >= '
                      'WavePatchRowSpans[row].start; col--) {\n'
                      '            rings[row][col] = -1;\n',
                      '    for (row = 0; row < dim; row++) {\n'
                      '        span = &WavePatchRowSpans[row];\n'
                      '        for (col = span->start + span->width - 1; col >= span->start; col--) {\n'
                      '            rings[row][col] = -1;\n'),
                     ('        for (row = 0; row < dim; row++) {\n'
                      '            for (col = WavePatchRowSpans[row].start + WavePatchRowSpans[row].width - 1; col >= '
                      'WavePatchRowSpans[row].start; col--) {\n'
                      '                if (rings[row][col] == -1) {\n',
                      '        for (row = 0; row < dim; row++) {\n'
                      '            span = &WavePatchRowSpans[row];\n'
                      '            for (col = span->start + span->width - 1; col >= span->start; col--) {\n'
                      '                if (rings[row][col] == -1) {\n'),
                     ('        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                      '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n',
                      '        span = &WavePatchRowSpans[i];\n'
                      '        span->start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                      '        span->width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n')],
 'span rings only': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n',
                      '    WavePatchRowSpan* span;\n    u8 _[4];\n'),
                     ('    for (row = 0; row < dim; row++) {\n'
                      '        for (col = WavePatchRowSpans[row].start + WavePatchRowSpans[row].width - 1; col >= '
                      'WavePatchRowSpans[row].start; col--) {\n'
                      '            rings[row][col] = -1;\n',
                      '    for (row = 0; row < dim; row++) {\n'
                      '        span = &WavePatchRowSpans[row];\n'
                      '        for (col = span->start + span->width - 1; col >= span->start; col--) {\n'
                      '            rings[row][col] = -1;\n'),
                     ('        for (row = 0; row < dim; row++) {\n'
                      '            for (col = WavePatchRowSpans[row].start + WavePatchRowSpans[row].width - 1; col >= '
                      'WavePatchRowSpans[row].start; col--) {\n'
                      '                if (rings[row][col] == -1) {\n',
                      '        for (row = 0; row < dim; row++) {\n'
                      '            span = &WavePatchRowSpans[row];\n'
                      '            for (col = span->start + span->width - 1; col >= span->start; col--) {\n'
                      '                if (rings[row][col] == -1) {\n')],
 'span + list': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n',
                  '    WavePatchRowSpan* span;\n    WavePatchEdgeRing* list;\n'),
                 ('            ring = rings[row][col] - 1;\n'
                  '            if (ring >= 0) {\n'
                  '                WavePatchEdgeRings[ring].verts[WavePatchEdgeRings[ring].count] = row * dim + col;\n'
                  '                WavePatchEdgeRings[ring].count++;\n',
                  '            ring = rings[row][col] - 1;\n'
                  '            if (ring >= 0) {\n'
                  '                list = &WavePatchEdgeRings[ring];\n'
                  '                list->verts[list->count] = row * dim + col;\n'
                  '                list->count++;\n'),
                 ('        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                  '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n',
                  '        span = &WavePatchRowSpans[i];\n'
                  '        span->start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                  '        span->width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n')],
 'span chained': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n    s8 rings[48][48];\n',
                   '    WavePatchRowSpan span;\n    s8 rings[48][48];\n'),
                  ('        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                   '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n',
                   '        span.start = half - w;\n'
                   '        span.width = w * 2;\n'
                   '        WavePatchRowSpans[i] = WavePatchRowSpans[dim - 1 - i] = span;\n')],
 'span two stmts mirror first': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n'
                                  '    s8 rings[48][48];\n',
                                  '    WavePatchRowSpan span;\n    s8 rings[48][48];\n'),
                                 ('        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - '
                                  'w;\n'
                                  '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * '
                                  '2;\n',
                                  '        span.start = half - w;\n'
                                  '        span.width = w * 2;\n'
                                  '        WavePatchRowSpans[dim - 1 - i] = span;\n'
                                  '        WavePatchRowSpans[i] = span;\n')],
 'span two stmts i first': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n    s8 rings[48][48];\n',
                             '    WavePatchRowSpan span;\n    s8 rings[48][48];\n'),
                            ('        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                             '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n',
                             '        span.start = half - w;\n'
                             '        span.width = w * 2;\n'
                             '        WavePatchRowSpans[i] = span;\n'
                             '        WavePatchRowSpans[dim - 1 - i] = span;\n')],
 'span chained after': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n    s8 rings[48][48];\n',
                         '    s8 rings[48][48];\n    WavePatchRowSpan span;\n'),
                        ('        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                         '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n',
                         '        span.start = half - w;\n'
                         '        span.width = w * 2;\n'
                         '        WavePatchRowSpans[i] = WavePatchRowSpans[dim - 1 - i] = span;\n')],
 'span two stmts mirror first after': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n'
                                        '    s8 rings[48][48];\n',
                                        '    s8 rings[48][48];\n    WavePatchRowSpan span;\n'),
                                       ('        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = '
                                        'half - w;\n'
                                        '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w '
                                        '* 2;\n',
                                        '        span.start = half - w;\n'
                                        '        span.width = w * 2;\n'
                                        '        WavePatchRowSpans[dim - 1 - i] = span;\n'
                                        '        WavePatchRowSpans[i] = span;\n')],
 'span fields chained': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n    s8 rings[48][48];\n',
                          '    WavePatchRowSpan span;\n    s8 rings[48][48];\n'),
                         ('        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = half - w;\n'
                          '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = w * 2;\n',
                          '        span.start = half - w;\n'
                          '        span.width = w * 2;\n'
                          '        WavePatchRowSpans[i].start = WavePatchRowSpans[dim - 1 - i].start = span.start;\n'
                          '        WavePatchRowSpans[i].width = WavePatchRowSpans[dim - 1 - i].width = span.width;\n')],
 'size ternary, size first': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n', '    s32 size;\n'),
                              ('    s32 size;\n', ''),
                              ('    if (numPatches == 1) {\n'
                               '        size = 48;\n'
                               '    } else if (numPatches == 2) {\n'
                               '        size = 48;\n'
                               '    } else {\n'
                               '        size = 24;\n'
                               '    }\n',
                               '    size = numPatches == 1 ? 48 : numPatches == 2 ? 48 : 24;\n')],
 'size ternary, pad kept': [('    if (numPatches == 1) {\n'
                             '        size = 48;\n'
                             '    } else if (numPatches == 2) {\n'
                             '        size = 48;\n'
                             '    } else {\n'
                             '        size = 24;\n'
                             '    }\n',
                             '    size = numPatches == 1 ? 48 : numPatches == 2 ? 48 : 24;\n')],
 'size ternary2, size first': [('    u8 _[8]; // TODO: unexplained frame space, like PAD_STACK\n', '    s32 size;\n'),
                               ('    s32 size;\n', ''),
                               ('    if (numPatches == 1) {\n'
                                '        size = 48;\n'
                                '    } else if (numPatches == 2) {\n'
                                '        size = 48;\n'
                                '    } else {\n'
                                '        size = 24;\n'
                                '    }\n',
                                '    size = (numPatches == 1 || numPatches == 2) ? 48 : 24;\n')]}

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
 'dz = half-1-row': "2026-12-04: 115/11 against the source's 77/0; seeded from an earlier agent's scratch file",
 'alloc numVerts local': "2026-12-05: 185/66 against the source's 77/0",
 'ptr local all': "2026-12-05: 237/153 against the source's 77/0",
 'ptr local alloc': "2026-12-05: 77/0 against the source's 77/0",
 'ptr local cur': "2026-12-05: 239/155 against the source's 77/0",
 'ptr local verts': "2026-12-05: 77/0 against the source's 77/0",
 'no print': "2026-12-06: 80/0 against the source's 70/0",
 'print dim': "2026-12-06: 80/0 against the source's 70/0",
 'print dim numVerts': "2026-12-06: 70/0 against the source's 70/0",
 'print numPatches numVerts': "2026-12-06: 70/0 against the source's 70/0",
 'panic not and': "2026-12-06: 70/0 against the source's 70/0",
 'panic ternary': "2026-12-06: 185/113 against the source's 70/0",
 'panic oror': "2026-12-06: 221/155 against the source's 70/0",
 'j before i': "2026-12-06: 73/0 against the source's 70/0",
 'j before i + ternary': "2026-12-06: 188/113 against the source's 70/0",
 'j before i + oror': "2026-12-06: 224/155 against the source's 70/0",
 'j before i + not and': "2026-12-06: 73/0 against the source's 70/0",
 'dim*dim inline, no numVerts': "2026-12-06: 81/0 against the source's 70/0",
 'dim*dim inline, print dim*dim': "2026-12-06: 99/0 against the source's 70/0",
 'dim*dim in loop 2 only': "2026-12-06: 70/0 against the source's 70/0",
 'dim*dim in loop 1 only': "2026-12-06: 70/0 against the source's 70/0",
 'dim*dim inline + j before i': "2026-12-06: 84/0 against the source's 70/0",
 'dim*dim inline print + j before i': "2026-12-06: 102/0 against the source's 70/0",
 'loop i dz*dz first': "2026-12-10: 10/0 against the source's 10/0",
 'loop i half-1-v': "2026-12-10: 116/11 against the source's 10/0",
 'loop i helper': "2026-12-10: 12/2 against the source's 10/0",
 'loop j': "2026-12-10: 10/0 against the source's 10/0",
 'loop j dz*dz first': "2026-12-10: 10/0 against the source's 10/0",
 'loop j half-1-v': "2026-12-10: 116/11 against the source's 10/0",
 'loop j helper': "2026-12-10: 12/2 against the source's 10/0",
 'loop row': "2026-12-10: 11/0 against the source's 10/0",
 'loop row dz*dz first': "2026-12-10: 11/0 against the source's 10/0",
 'loop row half-1-v': "2026-12-10: 110/11 against the source's 10/0",
 'loop row helper': "2026-12-10: 13/2 against the source's 10/0",
 'loop col': "2026-12-10: 38/0 against the source's 10/0",
 'loop col dz*dz first': "2026-12-10: 38/0 against the source's 10/0",
 'loop col half-1-v': "2026-12-10: 137/11 against the source's 10/0",
 'loop col helper': "2026-12-10: 40/2 against the source's 10/0",
 'loop ring': "2026-12-10: 45/0 against the source's 10/0",
 'loop ring dz*dz first': "2026-12-10: 45/0 against the source's 10/0",
 'loop ring half-1-v': "2026-12-10: 144/11 against the source's 10/0",
 'loop ring helper': "2026-12-10: 47/2 against the source's 10/0",
 'i w reuse': "2026-12-10: 37/0 against the source's 10/0",
 'i dz squared': "2026-12-10: 37/0 against the source's 10/0",
 'i no dz': "2026-12-10: 12/2 against the source's 10/0",
 'i f64 cast': "2026-12-10: 10/0 against the source's 10/0",
 'i dz mul in sqrt half sq after': "2026-12-10: 10/0 against the source's 10/0",
 'row w reuse': "2026-12-10: 46/0 against the source's 10/0",
 'row dz squared': "2026-12-10: 46/0 against the source's 10/0",
 'row no dz': "2026-12-10: 13/2 against the source's 10/0",
 'row f64 cast': "2026-12-10: 11/0 against the source's 10/0",
 'row dz mul in sqrt half sq after': "2026-12-10: 11/0 against the source's 10/0",
 'r2 first, pad4': "2026-12-10: 40/26 against the source's 10/0",
 'r2 first, pad4 after': "2026-12-10: 40/26 against the source's 10/0",
 'r2 first, pad8': "2026-12-10: 15/0 against the source's 10/0",
 'r2 first, no pad': "2026-12-10: 40/26 against the source's 10/0",
 'r2 before dim, pad4': "2026-12-10: 40/26 against the source's 10/0",
 'r2 before size, pad4': "2026-12-10: 40/26 against the source's 10/0",
 'r2 before j, pad4': "2026-12-10: 40/26 against the source's 10/0",
 'r2 before i, pad4': "2026-12-10: 40/26 against the source's 10/0",
 'r2 before half, pad4': "2026-12-10: 40/26 against the source's 10/0",
 'r2 before row, pad4': "2026-12-10: 40/26 against the source's 10/0",
 'r2 before col, pad4': "2026-12-10: 40/26 against the source's 10/0",
 'r2 before dz, pad4': "2026-12-10: 40/26 against the source's 10/0",
 'r2 before w, pad4': "2026-12-10: 40/26 against the source's 10/0",
 'r2 before ring, pad4': "2026-12-10: 40/26 against the source's 10/0",
 'halfSq first, pad4': "2026-12-10: 40/26 against the source's 10/0",
 'halfSq first, pad4 after': "2026-12-10: 40/26 against the source's 10/0",
 'halfSq first, pad8': "2026-12-10: 15/0 against the source's 10/0",
 'halfSq first, no pad': "2026-12-10: 40/26 against the source's 10/0",
 'halfSq before dim, pad4': "2026-12-10: 40/26 against the source's 10/0",
 'halfSq before size, pad4': "2026-12-10: 40/26 against the source's 10/0",
 'halfSq before j, pad4': "2026-12-10: 40/26 against the source's 10/0",
 'halfSq before i, pad4': "2026-12-10: 40/26 against the source's 10/0",
 'halfSq before half, pad4': "2026-12-10: 40/26 against the source's 10/0",
 'halfSq before row, pad4': "2026-12-10: 40/26 against the source's 10/0",
 'halfSq before col, pad4': "2026-12-10: 40/26 against the source's 10/0",
 'halfSq before dz, pad4': "2026-12-10: 40/26 against the source's 10/0",
 'halfSq before w, pad4': "2026-12-10: 40/26 against the source's 10/0",
 'halfSq before ring, pad4': "2026-12-10: 40/26 against the source's 10/0",
 'Square both': "2026-12-10: 10/0 against the source's 10/0",
 'Square half': "2026-12-10: 10/0 against the source's 10/0",
 'Square both, no pad': "2026-12-10: 35/26 against the source's 10/0",
 'Square half, no pad': "2026-12-10: 35/26 against the source's 10/0",
 'Square both, pad4': "2026-12-10: 35/26 against the source's 10/0",
 'Square half, pad4': "2026-12-10: 35/26 against the source's 10/0",
 'block dz w': "2026-12-10: 10/0 against the source's 10/0",
 'block dz': "2026-12-10: 10/0 against the source's 10/0",
 'block dz w decl first': "2026-12-10: 10/0 against the source's 10/0",
 'block w dz decl first': "2026-12-10: 10/0 against the source's 10/0",
 'knr proto cast': "2026-12-10: 10/0 against the source's 10/0",
 'half from expr': "2026-12-10: 10/0 against the source's 10/0",
 'dim/2 everywhere': "2026-12-10: 10/0 against the source's 10/0",
 'dim/2 in loop body': "2026-12-10: 12/2 against the source's 10/0",
 'half init in for': "2026-12-10: 10/0 against the source's 10/0",
 'i = (half = dim/2) - 1': "2026-12-10: 15/0 against the source's 10/0",
 'no dz, decl removed': "2026-12-10: 10/0 against the source's 10/0",
 'no dz, decl first': "2026-12-10: 10/0 against the source's 10/0",
 'two ptrs': "2026-12-10: 12/2 against the source's 10/0",
 'mirror ptr': "2026-12-10: 10/0 against the source's 10/0",
 'span ptr': "2026-12-10: 12/2 against the source's 10/0",
 'two ptrs first, no pad': "2026-12-10: 37/28 against the source's 10/0",
 'two ptrs first rev, no pad': "2026-12-10: 37/28 against the source's 10/0",
 'two ptrs B first, no pad': "2026-12-10: 39/30 against the source's 10/0",
 'two ptrs first, pad4': "2026-12-10: 12/2 against the source's 10/0",
 'span first, pad4': "2026-12-10: 10/0 against the source's 10/0",
 'span first, no pad': "2026-12-10: 35/26 against the source's 10/0",
 'pad4 span': "2026-12-10: 10/0 against the source's 10/0",
 'span + patch(vert)': "2026-12-10: 35/26 against the source's 10/0",
 'patch + span(vert)': "2026-12-10: 35/26 against the source's 10/0",
 'span + rings1': "2026-12-10: 138/117 against the source's 10/0",
 'span + rings2': "2026-12-10: 50/41 against the source's 10/0",
 'span + rings1+2': "2026-12-10: 147/126 against the source's 10/0",
 'span rings only': "2026-12-10: 147/126 against the source's 10/0",
 'span + list': "2026-12-10: 51/29 against the source's 10/0",
 'span chained': "2026-12-10: 95/9 against the source's 10/0",
 'span two stmts mirror first': "2026-12-10: 95/9 against the source's 10/0",
 'span two stmts i first': "2026-12-10: 96/9 against the source's 10/0",
 'span chained after': "2026-12-10: 96/11 against the source's 10/0",
 'span two stmts mirror first after': "2026-12-10: 96/11 against the source's 10/0",
 'span fields chained': "2026-12-10: 47/42 against the source's 10/0",
 'size ternary, size first': "2026-12-10: 37/28 against the source's 10/0",
 'size ternary, pad kept': "2026-12-10: 12/2 against the source's 10/0",
 'size ternary2, size first': "2026-12-10: 53/44 against the source's 10/0"}
