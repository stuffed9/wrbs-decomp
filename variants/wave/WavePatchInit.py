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
                                        '    s32 j;\n    s32 i;\n    s32 half;\n')]}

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
 'dim*dim inline print + j before i': "2026-12-06: 102/0 against the source's 70/0"}
