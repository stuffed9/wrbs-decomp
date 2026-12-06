# Spellings tried on waveJetSkiShadow:DrawJetSkiShadow, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'unused after dist': [('    f32 dist;\n\n    if (pos->y', '    f32 dist;\n    f32 unused;\n\n    if (pos->y')],
 'unused before dist': [('    f32 dist;\n\n    if (pos->y', '    f32 unused;\n    f32 dist;\n\n    if (pos->y')],
 'dist f32 copy': [('    f32 dist;\n\n    if (pos->y', '    f32 dist;\n    f32 len;\n\n    if (pos->y'),
                   ('    distSq = d.x * d.x + d.z * d.z;\n    dist = sqrtf(distSq);\n',
                    '    distSq = d.x * d.x + d.z * d.z;\n    len = sqrtf(distSq);\n    dist = len;\n')],
 'sqrt of float local': [('    f32 dist;\n\n    if (pos->y', '    f32 dist;\n    f32 sq;\n\n    if (pos->y'),
                         ('    distSq = d.x * d.x + d.z * d.z;\n    dist = sqrtf(distSq);\n',
                          '    distSq = d.x * d.x + d.z * d.z;\n    sq = distSq;\n    dist = sqrtf(sq);\n')],
 'block dist': [('    distSq = d.x * d.x + d.z * d.z;\n    dist = sqrtf(distSq);\n',
                 '    distSq = d.x * d.x + d.z * d.z;\n'
                 '    {\n'
                 '        f32 len = sqrtf(distSq);\n'
                 '        dist = len;\n'
                 '    }\n')],
 'LengthXZ': [('void DrawJetSkiShadow(s32 window',
               'static inline f32 LengthXZ(f32 x, f32 z) {\n'
               '    s32 sq = x * x + z * z;\n'
               '    return sqrtf(sq);\n'
               '}\n'
               '\n'
               'void DrawJetSkiShadow(s32 window'),
              ('    distSq = d.x * d.x + d.z * d.z;\n    dist = sqrtf(distSq);\n', '    dist = LengthXZ(d.x, d.z);\n')],
 'IntSqrt': [('void DrawJetSkiShadow(s32 window',
              'static inline f32 IntSqrt(s32 sq) {\n    return sqrtf(sq);\n}\n\nvoid DrawJetSkiShadow(s32 window'),
             ('    distSq = d.x * d.x + d.z * d.z;\n    dist = sqrtf(distSq);\n',
              '    distSq = d.x * d.x + d.z * d.z;\n    dist = IntSqrt(distSq);\n')],
 'DistSqXZ': [('void DrawJetSkiShadow(s32 window',
               'static inline s32 DistSqXZ(Vec* v) {\n'
               '    return v->x * v->x + v->z * v->z;\n'
               '}\n'
               '\n'
               'void DrawJetSkiShadow(s32 window'),
              ('    distSq = d.x * d.x + d.z * d.z;\n    dist = sqrtf(distSq);\n',
               '    distSq = DistSqXZ(&d);\n    dist = sqrtf(distSq);\n')],
 'DistSqXZ nested': [('void DrawJetSkiShadow(s32 window',
                      'static inline s32 DistSqXZ(Vec* v) {\n'
                      '    return v->x * v->x + v->z * v->z;\n'
                      '}\n'
                      '\n'
                      'void DrawJetSkiShadow(s32 window'),
                     ('    distSq = d.x * d.x + d.z * d.z;\n    dist = sqrtf(distSq);\n',
                      '    dist = sqrtf(distSq = DistSqXZ(&d));\n')],
 'i <= 15': [('        for (i = 0; i < 16; i++) {\n', '        for (i = 0; i <= 15; i++) {\n')],
 'i != 16': [('        for (i = 0; i < 16; i++) {\n', '        for (i = 0; i != 16; i++) {\n')],
 'j <= 15': [('    for (j = 0; j < 16; j++) {\n', '    for (j = 0; j <= 15; j++) {\n')],
 'both <= 15': [('        for (i = 0; i < 16; i++) {\n', '        for (i = 0; i <= 15; i++) {\n'),
                ('    for (j = 0; j < 16; j++) {\n', '    for (j = 0; j <= 15; j++) {\n')],
 'i < 16 ++i': [('        for (i = 0; i < 16; i++) {\n', '        for (i = 0; i < 16; ++i) {\n')],
 'nested': [('    x0 = MAX_ZERO(x0);\n'
             '    z0 = MAX_ZERO(z0);\n'
             '    x0 = patch->gridDim - 16 - MAX_ZERO(patch->gridDim - 16 - x0);\n'
             '    z0 = patch->gridDim - 16 - MAX_ZERO(patch->gridDim - 16 - z0);\n',
             '    x0 = patch->gridDim - 16 - MAX_ZERO(patch->gridDim - 16 - MAX_ZERO(x0));\n'
             '    z0 = patch->gridDim - 16 - MAX_ZERO(patch->gridDim - 16 - MAX_ZERO(z0));\n')],
 'x then z': [('    x0 = MAX_ZERO(x0);\n'
               '    z0 = MAX_ZERO(z0);\n'
               '    x0 = patch->gridDim - 16 - MAX_ZERO(patch->gridDim - 16 - x0);\n'
               '    z0 = patch->gridDim - 16 - MAX_ZERO(patch->gridDim - 16 - z0);\n',
               '    x0 = MAX_ZERO(x0);\n'
               '    x0 = patch->gridDim - 16 - MAX_ZERO(patch->gridDim - 16 - x0);\n'
               '    z0 = MAX_ZERO(z0);\n'
               '    z0 = patch->gridDim - 16 - MAX_ZERO(patch->gridDim - 16 - z0);\n')],
 'explicit swapped': [('    x0 = MAX_ZERO(x0);\n    z0 = MAX_ZERO(z0);\n',
                       '    x0 = ~(x0 >> 31) & x0;\n    z0 = ~(z0 >> 31) & z0;\n')],
 'int i': [('    s32 i;\n', '    int i;\n')],
 'int i j': [('    s32 i;\n    s32 j;\n', '    int i;\n    int j;\n')],
 's16 i': [('    s32 i;\n', '    s16 i;\n')],
 'u32 i': [('    s32 i;\n', '    u32 i;\n')],
 '16u': [('i < 16; i++', 'i < 16u; i++')],
 'u after dist': [('    f32 dist;\n', '    f32 dist;\n    f32 u;\n'),
                  ('            GXPosition1x16(row + i);\n'
                   '            GXTexCoord2f32(i / 15.0f, j / 16.0f);\n'
                   '            GXPosition1x16(nextRow + i);\n'
                   '            GXTexCoord2f32(i / 15.0f, (j + 1) / 16.0f);\n',
                   '            u = i / 15.0f;\n'
                   '            GXPosition1x16(row + i);\n'
                   '            GXTexCoord2f32(u, j / 16.0f);\n'
                   '            GXPosition1x16(nextRow + i);\n'
                   '            GXTexCoord2f32(u, (j + 1) / 16.0f);\n')],
 'u top': [('    WavePatch* patch;\n', '    WavePatch* patch;\n    f32 u;\n'),
           ('            GXPosition1x16(row + i);\n'
            '            GXTexCoord2f32(i / 15.0f, j / 16.0f);\n'
            '            GXPosition1x16(nextRow + i);\n'
            '            GXTexCoord2f32(i / 15.0f, (j + 1) / 16.0f);\n',
            '            u = i / 15.0f;\n'
            '            GXPosition1x16(row + i);\n'
            '            GXTexCoord2f32(u, j / 16.0f);\n'
            '            GXPosition1x16(nextRow + i);\n'
            '            GXTexCoord2f32(u, (j + 1) / 16.0f);\n')],
 'u before dist': [('    f32 dist;\n', '    f32 u;\n    f32 dist;\n'),
                   ('            GXPosition1x16(row + i);\n'
                    '            GXTexCoord2f32(i / 15.0f, j / 16.0f);\n'
                    '            GXPosition1x16(nextRow + i);\n'
                    '            GXTexCoord2f32(i / 15.0f, (j + 1) / 16.0f);\n',
                    '            u = i / 15.0f;\n'
                    '            GXPosition1x16(row + i);\n'
                    '            GXTexCoord2f32(u, j / 16.0f);\n'
                    '            GXPosition1x16(nextRow + i);\n'
                    '            GXTexCoord2f32(u, (j + 1) / 16.0f);\n')],
 'v0v1 inner': [('    f32 dist;\n', '    f32 dist;\n    f32 v0;\n    f32 v1;\n'),
                ('            GXPosition1x16(row + i);\n'
                 '            GXTexCoord2f32(i / 15.0f, j / 16.0f);\n'
                 '            GXPosition1x16(nextRow + i);\n'
                 '            GXTexCoord2f32(i / 15.0f, (j + 1) / 16.0f);\n',
                 '            v0 = j / 16.0f;\n'
                 '            v1 = (j + 1) / 16.0f;\n'
                 '            GXPosition1x16(row + i);\n'
                 '            GXTexCoord2f32(i / 15.0f, v0);\n'
                 '            GXPosition1x16(nextRow + i);\n'
                 '            GXTexCoord2f32(i / 15.0f, v1);\n')],
 'v0v1 outer': [('    f32 dist;\n', '    f32 dist;\n    f32 v0;\n    f32 v1;\n'),
                ('        GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, 32);\n',
                 '        GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, 32);\n'
                 '        v0 = j / 16.0f;\n'
                 '        v1 = (j + 1) / 16.0f;\n'),
                ('            GXPosition1x16(row + i);\n'
                 '            GXTexCoord2f32(i / 15.0f, j / 16.0f);\n'
                 '            GXPosition1x16(nextRow + i);\n'
                 '            GXTexCoord2f32(i / 15.0f, (j + 1) / 16.0f);\n',
                 '            GXPosition1x16(row + i);\n'
                 '            GXTexCoord2f32(i / 15.0f, v0);\n'
                 '            GXPosition1x16(nextRow + i);\n'
                 '            GXTexCoord2f32(i / 15.0f, v1);\n')],
 'nextRow inline': [('        nextRow = patch->gridDim + row;\n', ''),
                    ('GXPosition1x16(nextRow + i)', 'GXPosition1x16(patch->gridDim + row + i)')],
 'row inline var j*dim': [('        row = patch->gridDim * j;\n        nextRow = patch->gridDim + row;\n',
                           '        row = j * patch->gridDim;\n        nextRow = row + patch->gridDim;\n')],
 'while i': [('        for (i = 0; i < 16; i++) {\n', '        i = 0;\n        while (i < 16) {\n'),
             ('(j + 1) / 16.0f);\n        }\n', '(j + 1) / 16.0f);\n            i++;\n        }\n')],
 'inner <=15 +X': [('        for (i = 0; i < 16; i++) {\n', '        for (i = 0; i <= 15; i++) {\n'),
                   ('    f32 dist;\n', '    f32 dist;\n    f32 unused;\n')],
 'inner 16>i': [('        for (i = 0; i < 16; i++) {\n', '        for (i = 0; 16 > i; i++) {\n')],
 'inner 16>i +X': [('        for (i = 0; i < 16; i++) {\n', '        for (i = 0; 16 > i; i++) {\n'),
                   ('    f32 dist;\n', '    f32 dist;\n    f32 unused;\n')],
 'inner ++i +X': [('        for (i = 0; i < 16; i++) {\n', '        for (i = 0; i < 16; ++i) {\n'),
                  ('    f32 dist;\n', '    f32 dist;\n    f32 unused;\n')],
 'inner i+=1': [('        for (i = 0; i < 16; i++) {\n', '        for (i = 0; i < 16; i += 1) {\n')],
 'inner i+=1 +X': [('        for (i = 0; i < 16; i++) {\n', '        for (i = 0; i < 16; i += 1) {\n'),
                   ('    f32 dist;\n', '    f32 dist;\n    f32 unused;\n')],
 'inner while +X': [('        for (i = 0; i < 16; i++) {\n', '        i = 0;\n        while (i < 16) {\n'),
                    ('(j + 1) / 16.0f);\n        }\n', '(j + 1) / 16.0f);\n            i++;\n        }\n'),
                    ('    f32 dist;\n', '    f32 dist;\n    f32 unused;\n')],
 'inner do': [('        for (i = 0; i < 16; i++) {\n', '        i = 0;\n        do {\n'),
              ('(j + 1) / 16.0f);\n        }\n', '(j + 1) / 16.0f);\n            i++;\n        } while (i < 16);\n')],
 'inner do +X': [('        for (i = 0; i < 16; i++) {\n', '        i = 0;\n        do {\n'),
                 ('(j + 1) / 16.0f);\n        }\n', '(j + 1) / 16.0f);\n            i++;\n        } while (i < 16);\n'),
                 ('    f32 dist;\n', '    f32 dist;\n    f32 unused;\n')],
 'inner i=0 before GXBegin': [('        GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, 32);\n'
                               '        for (i = 0; i < 16; i++) {\n',
                               '        i = 0;\n'
                               '        GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, 32);\n'
                               '        for (; i < 16; i++) {\n')],
 'inner i=0 before GXBegin +X': [('        GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, 32);\n'
                                  '        for (i = 0; i < 16; i++) {\n',
                                  '        i = 0;\n'
                                  '        GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, 32);\n'
                                  '        for (; i < 16; i++) {\n'),
                                 ('    f32 dist;\n', '    f32 dist;\n    f32 unused;\n')],
 'outer <=15 +X': [('    for (j = 0; j < 16; j++) {\n', '    for (j = 0; j <= 15; j++) {\n'),
                   ('    f32 dist;\n', '    f32 dist;\n    f32 unused;\n')],
 'outer while': [('    for (j = 0; j < 16; j++) {\n', '    j = 0;\n    while (j < 16) {\n'),
                 ('(j + 1) / 16.0f);\n        }\n    }\n', '(j + 1) / 16.0f);\n        }\n        j++;\n    }\n')],
 'outer while +X': [('    for (j = 0; j < 16; j++) {\n', '    j = 0;\n    while (j < 16) {\n'),
                    ('(j + 1) / 16.0f);\n        }\n    }\n', '(j + 1) / 16.0f);\n        }\n        j++;\n    }\n'),
                    ('    f32 dist;\n', '    f32 dist;\n    f32 unused;\n')],
 'outer do': [('    for (j = 0; j < 16; j++) {\n', '    j = 0;\n    do {\n'),
              ('(j + 1) / 16.0f);\n        }\n    }\n',
               '(j + 1) / 16.0f);\n        }\n        j++;\n    } while (j < 16);\n')],
 'outer do +X': [('    for (j = 0; j < 16; j++) {\n', '    j = 0;\n    do {\n'),
                 ('(j + 1) / 16.0f);\n        }\n    }\n',
                  '(j + 1) / 16.0f);\n        }\n        j++;\n    } while (j < 16);\n'),
                 ('    f32 dist;\n', '    f32 dist;\n    f32 unused;\n')],
 'outer ++j': [('    for (j = 0; j < 16; j++) {\n', '    for (j = 0; j < 16; ++j) {\n')],
 'outer ++j +X': [('    for (j = 0; j < 16; j++) {\n', '    for (j = 0; j < 16; ++j) {\n'),
                  ('    f32 dist;\n', '    f32 dist;\n    f32 unused;\n')],
 'GXBegin first': [('        row = patch->gridDim * j;\n'
                    '        nextRow = patch->gridDim + row;\n'
                    '        GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, 32);\n',
                    '        GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, 32);\n'
                    '        row = patch->gridDim * j;\n'
                    '        nextRow = patch->gridDim + row;\n')],
 'GXBegin first +X': [('        row = patch->gridDim * j;\n'
                       '        nextRow = patch->gridDim + row;\n'
                       '        GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, 32);\n',
                       '        GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, 32);\n'
                       '        row = patch->gridDim * j;\n'
                       '        nextRow = patch->gridDim + row;\n'),
                      ('    f32 dist;\n', '    f32 dist;\n    f32 unused;\n')],
 'n in outer': [('    f32 dist;\n', '    f32 dist;\n    s32 n;\n'),
                ('        GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, 32);\n',
                 '        n = 16;\n        GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, 32);\n'),
                ('        for (i = 0; i < 16; i++) {\n', '        for (i = 0; i < n; i++) {\n')],
 'n top': [('    f32 dist;\n', '    f32 dist;\n    s32 n;\n'),
           ('    for (j = 0; j < 16; j++) {\n', '    n = 16;\n    for (j = 0; j < 16; j++) {\n'),
           ('        for (i = 0; i < 16; i++) {\n', '        for (i = 0; i < n; i++) {\n')],
 'n both': [('    f32 dist;\n', '    f32 dist;\n    s32 n;\n'),
            ('    for (j = 0; j < 16; j++) {\n', '    n = 16;\n    for (j = 0; j < n; j++) {\n'),
            ('        for (i = 0; i < 16; i++) {\n', '        for (i = 0; i < n; i++) {\n')],
 'n block': [('        row = patch->gridDim * j;\n', '        s32 n = 16;\n        row = patch->gridDim * j;\n'),
             ('        for (i = 0; i < 16; i++) {\n', '        for (i = 0; i < n; i++) {\n')],
 'n block 2n': [('        row = patch->gridDim * j;\n', '        s32 n = 16;\n        row = patch->gridDim * j;\n'),
                ('        GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, 32);\n',
                 '        GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, n * 2);\n'),
                ('        for (i = 0; i < 16; i++) {\n', '        for (i = 0; i < n; i++) {\n')],
 'k in outer': [('    f32 dist;\n', '    f32 dist;\n    s32 k;\n'),
                ('        GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, 32);\n',
                 '        k = 0;\n        GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, 32);\n'),
                ('        for (i = 0; i < 16; i++) {\n', '        for (i = k; i < 16; i++) {\n')],
 'k in outer +h': [('    f32 dist;\n', '    f32 dist;\n    s32 k;\n'),
                   ('        GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, 32);\n',
                    '        k = 0;\n        GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, 32);\n'),
                   ('        for (i = 0; i < 16; i++) {\n', '        for (i = k; i < 16; i++) {\n'),
                   ('    if (full) {\n        up.x = 0.0f;\n',
                    '    if (full) {\n        f32 h;\n        up.x = 0.0f;\n'),
                   ('        target.y = 20.0f + JetSkis[window].position.y;\n',
                    '        h = 20.0f + JetSkis[window].position.y;\n        target.y = h;\n')],
 'k block': [('        row = patch->gridDim * j;\n', '        s32 k = 0;\n        row = patch->gridDim * j;\n'),
             ('        for (i = 0; i < 16; i++) {\n', '        for (i = k; i < 16; i++) {\n')],
 'k block +h': [('        row = patch->gridDim * j;\n', '        s32 k = 0;\n        row = patch->gridDim * j;\n'),
                ('        for (i = 0; i < 16; i++) {\n', '        for (i = k; i < 16; i++) {\n'),
                ('    if (full) {\n        up.x = 0.0f;\n', '    if (full) {\n        f32 h;\n        up.x = 0.0f;\n'),
                ('        target.y = 20.0f + JetSkis[window].position.y;\n',
                 '        h = 20.0f + JetSkis[window].position.y;\n        target.y = h;\n')],
 'u16 i': [('    s32 i;\n', '    u16 i;\n')],
 'u8 i': [('    s32 i;\n', '    u8 i;\n')],
 's16 ij': [('    s32 i;\n', '    s16 i;\n'), ('    s32 j;\n', '    s16 j;\n')],
 'u16 ij': [('    s32 i;\n', '    u16 i;\n'), ('    s32 j;\n', '    u16 j;\n')],
 's16 j': [('    s32 j;\n', '    s16 j;\n')],
 'unused s16 i': [('    f32 dist;\n\n    if (pos->y', '    f32 dist;\n    f32 unused;\n\n    if (pos->y'),
                  ('    s32 i;\n', '    s16 i;\n')],
 'unused u16 i': [('    f32 dist;\n\n    if (pos->y', '    f32 dist;\n    f32 unused;\n\n    if (pos->y'),
                  ('    s32 i;\n', '    u16 i;\n')],
 'unused u8 i': [('    f32 dist;\n\n    if (pos->y', '    f32 dist;\n    f32 unused;\n\n    if (pos->y'),
                 ('    s32 i;\n', '    u8 i;\n')],
 'unused s16 ij': [('    f32 dist;\n\n    if (pos->y', '    f32 dist;\n    f32 unused;\n\n    if (pos->y'),
                   ('    s32 i;\n', '    s16 i;\n'),
                   ('    s32 j;\n', '    s16 j;\n')],
 'unused u16 ij': [('    f32 dist;\n\n    if (pos->y', '    f32 dist;\n    f32 unused;\n\n    if (pos->y'),
                   ('    s32 i;\n', '    u16 i;\n'),
                   ('    s32 j;\n', '    u16 j;\n')],
 'unused s16 j': [('    f32 dist;\n\n    if (pos->y', '    f32 dist;\n    f32 unused;\n\n    if (pos->y'),
                  ('    s32 j;\n', '    s16 j;\n')],
 'sqrtint s32': [('void DrawJetSkiShadow(s32 window',
                  'static inline f32 SqrtInt(s32 x) {\n    return sqrtf(x);\n}\n\nvoid DrawJetSkiShadow(s32 window'),
                 ('    distSq = d.x * d.x + d.z * d.z;\n    dist = sqrtf(distSq);\n',
                  '    distSq = d.x * d.x + d.z * d.z;\n    dist = SqrtInt(distSq);\n')],
 'sqrtint s16 i': [('void DrawJetSkiShadow(s32 window',
                    'static inline f32 SqrtInt(s32 x) {\n    return sqrtf(x);\n}\n\nvoid DrawJetSkiShadow(s32 window'),
                   ('    distSq = d.x * d.x + d.z * d.z;\n    dist = sqrtf(distSq);\n',
                    '    distSq = d.x * d.x + d.z * d.z;\n    dist = SqrtInt(distSq);\n'),
                   ('    s32 i;\n', '    s16 i;\n')],
 'sqrtint u16 i': [('void DrawJetSkiShadow(s32 window',
                    'static inline f32 SqrtInt(s32 x) {\n    return sqrtf(x);\n}\n\nvoid DrawJetSkiShadow(s32 window'),
                   ('    distSq = d.x * d.x + d.z * d.z;\n    dist = sqrtf(distSq);\n',
                    '    distSq = d.x * d.x + d.z * d.z;\n    dist = SqrtInt(distSq);\n'),
                   ('    s32 i;\n', '    u16 i;\n')],
 'sqrtint u8 i': [('void DrawJetSkiShadow(s32 window',
                   'static inline f32 SqrtInt(s32 x) {\n    return sqrtf(x);\n}\n\nvoid DrawJetSkiShadow(s32 window'),
                  ('    distSq = d.x * d.x + d.z * d.z;\n    dist = sqrtf(distSq);\n',
                   '    distSq = d.x * d.x + d.z * d.z;\n    dist = SqrtInt(distSq);\n'),
                  ('    s32 i;\n', '    u8 i;\n')],
 'sqrtint s16 ij': [('void DrawJetSkiShadow(s32 window',
                     'static inline f32 SqrtInt(s32 x) {\n    return sqrtf(x);\n}\n\nvoid DrawJetSkiShadow(s32 window'),
                    ('    distSq = d.x * d.x + d.z * d.z;\n    dist = sqrtf(distSq);\n',
                     '    distSq = d.x * d.x + d.z * d.z;\n    dist = SqrtInt(distSq);\n'),
                    ('    s32 i;\n', '    s16 i;\n'),
                    ('    s32 j;\n', '    s16 j;\n')],
 'sqrtint u16 ij': [('void DrawJetSkiShadow(s32 window',
                     'static inline f32 SqrtInt(s32 x) {\n    return sqrtf(x);\n}\n\nvoid DrawJetSkiShadow(s32 window'),
                    ('    distSq = d.x * d.x + d.z * d.z;\n    dist = sqrtf(distSq);\n',
                     '    distSq = d.x * d.x + d.z * d.z;\n    dist = SqrtInt(distSq);\n'),
                    ('    s32 i;\n', '    u16 i;\n'),
                    ('    s32 j;\n', '    u16 j;\n')],
 'sqrtint s16 j': [('void DrawJetSkiShadow(s32 window',
                    'static inline f32 SqrtInt(s32 x) {\n    return sqrtf(x);\n}\n\nvoid DrawJetSkiShadow(s32 window'),
                   ('    distSq = d.x * d.x + d.z * d.z;\n    dist = sqrtf(distSq);\n',
                    '    distSq = d.x * d.x + d.z * d.z;\n    dist = SqrtInt(distSq);\n'),
                   ('    s32 j;\n', '    s16 j;\n')],
 'lenxz s16 i': [('void DrawJetSkiShadow(s32 window',
                  'static inline f32 LengthXZ(f32 x, f32 z) {\n'
                  '    s32 sq = x * x + z * z;\n'
                  '    return sqrtf(sq);\n'
                  '}\n'
                  '\n'
                  'void DrawJetSkiShadow(s32 window'),
                 ('    distSq = d.x * d.x + d.z * d.z;\n    dist = sqrtf(distSq);\n',
                  '    dist = LengthXZ(d.x, d.z);\n'),
                 ('    s32 i;\n', '    s16 i;\n')],
 'lenxz u16 i': [('void DrawJetSkiShadow(s32 window',
                  'static inline f32 LengthXZ(f32 x, f32 z) {\n'
                  '    s32 sq = x * x + z * z;\n'
                  '    return sqrtf(sq);\n'
                  '}\n'
                  '\n'
                  'void DrawJetSkiShadow(s32 window'),
                 ('    distSq = d.x * d.x + d.z * d.z;\n    dist = sqrtf(distSq);\n',
                  '    dist = LengthXZ(d.x, d.z);\n'),
                 ('    s32 i;\n', '    u16 i;\n')],
 'lenxz u8 i': [('void DrawJetSkiShadow(s32 window',
                 'static inline f32 LengthXZ(f32 x, f32 z) {\n'
                 '    s32 sq = x * x + z * z;\n'
                 '    return sqrtf(sq);\n'
                 '}\n'
                 '\n'
                 'void DrawJetSkiShadow(s32 window'),
                ('    distSq = d.x * d.x + d.z * d.z;\n    dist = sqrtf(distSq);\n',
                 '    dist = LengthXZ(d.x, d.z);\n'),
                ('    s32 i;\n', '    u8 i;\n')],
 'lenxz s16 ij': [('void DrawJetSkiShadow(s32 window',
                   'static inline f32 LengthXZ(f32 x, f32 z) {\n'
                   '    s32 sq = x * x + z * z;\n'
                   '    return sqrtf(sq);\n'
                   '}\n'
                   '\n'
                   'void DrawJetSkiShadow(s32 window'),
                  ('    distSq = d.x * d.x + d.z * d.z;\n    dist = sqrtf(distSq);\n',
                   '    dist = LengthXZ(d.x, d.z);\n'),
                  ('    s32 i;\n', '    s16 i;\n'),
                  ('    s32 j;\n', '    s16 j;\n')],
 'lenxz u16 ij': [('void DrawJetSkiShadow(s32 window',
                   'static inline f32 LengthXZ(f32 x, f32 z) {\n'
                   '    s32 sq = x * x + z * z;\n'
                   '    return sqrtf(sq);\n'
                   '}\n'
                   '\n'
                   'void DrawJetSkiShadow(s32 window'),
                  ('    distSq = d.x * d.x + d.z * d.z;\n    dist = sqrtf(distSq);\n',
                   '    dist = LengthXZ(d.x, d.z);\n'),
                  ('    s32 i;\n', '    u16 i;\n'),
                  ('    s32 j;\n', '    u16 j;\n')],
 'lenxz s16 j': [('void DrawJetSkiShadow(s32 window',
                  'static inline f32 LengthXZ(f32 x, f32 z) {\n'
                  '    s32 sq = x * x + z * z;\n'
                  '    return sqrtf(sq);\n'
                  '}\n'
                  '\n'
                  'void DrawJetSkiShadow(s32 window'),
                 ('    distSq = d.x * d.x + d.z * d.z;\n    dist = sqrtf(distSq);\n',
                  '    dist = LengthXZ(d.x, d.z);\n'),
                 ('    s32 j;\n', '    s16 j;\n')],
 'strip inline (row, nextRow, j)': [('void DrawJetSkiShadow(s32 window',
                                     'static inline void DrawShadowStrip(s32 row, s32 nextRow, s32 j) {\n'
                                     '    s32 i;\n'
                                     '\n'
                                     '    for (i = 0; i < 16; i++) {\n'
                                     '        GXPosition1x16(row + i);\n'
                                     '        GXTexCoord2f32(i / 15.0f, j / 16.0f);\n'
                                     '        GXPosition1x16(nextRow + i);\n'
                                     '        GXTexCoord2f32(i / 15.0f, (j + 1) / 16.0f);\n'
                                     '    }\n'
                                     '}\n'
                                     '\n'
                                     'void DrawJetSkiShadow(s32 window'),
                                    ('        for (i = 0; i < 16; i++) {\n'
                                     '            GXPosition1x16(row + i);\n'
                                     '            GXTexCoord2f32(i / 15.0f, j / 16.0f);\n'
                                     '            GXPosition1x16(nextRow + i);\n'
                                     '            GXTexCoord2f32(i / 15.0f, (j + 1) / 16.0f);\n'
                                     '        }\n',
                                     '        DrawShadowStrip(row, nextRow, j);\n')],
 'strip inline (row, nextRow, v0, v1)': [('void DrawJetSkiShadow(s32 window',
                                          'static inline void DrawShadowStrip(s32 row, s32 nextRow, f32 v0, f32 v1) {\n'
                                          '    s32 i;\n'
                                          '\n'
                                          '    for (i = 0; i < 16; i++) {\n'
                                          '        GXPosition1x16(row + i);\n'
                                          '        GXTexCoord2f32(i / 15.0f, v0);\n'
                                          '        GXPosition1x16(nextRow + i);\n'
                                          '        GXTexCoord2f32(i / 15.0f, v1);\n'
                                          '    }\n'
                                          '}\n'
                                          '\n'
                                          'void DrawJetSkiShadow(s32 window'),
                                         ('        for (i = 0; i < 16; i++) {\n'
                                          '            GXPosition1x16(row + i);\n'
                                          '            GXTexCoord2f32(i / 15.0f, j / 16.0f);\n'
                                          '            GXPosition1x16(nextRow + i);\n'
                                          '            GXTexCoord2f32(i / 15.0f, (j + 1) / 16.0f);\n'
                                          '        }\n',
                                          '        DrawShadowStrip(row, nextRow, j / 16.0f, (j + 1) / 16.0f);\n')],
 'strip inline (row, nextRow, j, n)': [('void DrawJetSkiShadow(s32 window',
                                        'static inline void DrawShadowStrip(s32 row, s32 nextRow, s32 j, s32 n) {\n'
                                        '    s32 i;\n'
                                        '\n'
                                        '    for (i = 0; i < n; i++) {\n'
                                        '        GXPosition1x16(row + i);\n'
                                        '        GXTexCoord2f32(i / 15.0f, j / 16.0f);\n'
                                        '        GXPosition1x16(nextRow + i);\n'
                                        '        GXTexCoord2f32(i / 15.0f, (j + 1) / 16.0f);\n'
                                        '    }\n'
                                        '}\n'
                                        '\n'
                                        'void DrawJetSkiShadow(s32 window'),
                                       ('        for (i = 0; i < 16; i++) {\n'
                                        '            GXPosition1x16(row + i);\n'
                                        '            GXTexCoord2f32(i / 15.0f, j / 16.0f);\n'
                                        '            GXPosition1x16(nextRow + i);\n'
                                        '            GXTexCoord2f32(i / 15.0f, (j + 1) / 16.0f);\n'
                                        '        }\n',
                                        '        DrawShadowStrip(row, nextRow, j, 16);\n')],
 'strip inline (patch, j)': [('void DrawJetSkiShadow(s32 window',
                              'static inline void DrawShadowStrip(WavePatch* patch, s32 j) {\n'
                              '    s32 i;\n'
                              '    s32 row;\n'
                              '    s32 nextRow;\n'
                              '\n'
                              '    row = patch->gridDim * j;\n'
                              '    nextRow = patch->gridDim + row;\n'
                              '    GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, 32);\n'
                              '    for (i = 0; i < 16; i++) {\n'
                              '        GXPosition1x16(row + i);\n'
                              '        GXTexCoord2f32(i / 15.0f, j / 16.0f);\n'
                              '        GXPosition1x16(nextRow + i);\n'
                              '        GXTexCoord2f32(i / 15.0f, (j + 1) / 16.0f);\n'
                              '    }\n'
                              '}\n'
                              '\n'
                              'void DrawJetSkiShadow(s32 window'),
                             ('        row = patch->gridDim * j;\n'
                              '        nextRow = patch->gridDim + row;\n'
                              '        GXBegin(GX_TRIANGLESTRIP, GX_VTXFMT0, 32);\n'
                              '        for (i = 0; i < 16; i++) {\n'
                              '            GXPosition1x16(row + i);\n'
                              '            GXTexCoord2f32(i / 15.0f, j / 16.0f);\n'
                              '            GXPosition1x16(nextRow + i);\n'
                              '            GXTexCoord2f32(i / 15.0f, (j + 1) / 16.0f);\n'
                              '        }\n',
                              '        DrawShadowStrip(patch, j);\n')]}

TRIED = {'unused after dist': "2026-12-05: 50/50 against the source's 2/2",
 'unused before dist': "2026-12-04: 50/50 against the source's 2/2; seeded from an earlier agent's scratch file",
 'dist f32 copy': "2026-12-04: 2/2 against the source's 2/2; seeded from an earlier agent's scratch file",
 'sqrt of float local': "2026-12-04: 124/47 against the source's 2/2; seeded from an earlier agent's scratch file",
 'block dist': "2026-12-04: 2/2 against the source's 2/2; seeded from an earlier agent's scratch file",
 'LengthXZ': "2026-12-05: 237/116 against the source's 2/2",
 'IntSqrt': "2026-12-04: 2/2 against the source's 2/2; seeded from an earlier agent's scratch file",
 'DistSqXZ': "2026-12-04: 28/29 against the source's 2/2; seeded from an earlier agent's scratch file",
 'DistSqXZ nested': "2026-12-04: 219/139 against the source's 2/2; seeded from an earlier agent's scratch file",
 'i <= 15': "2026-12-04: 4/4 against the source's 2/2; seeded from an earlier agent's scratch file",
 'i != 16': "2026-12-04: 346/308 against the source's 2/2; seeded from an earlier agent's scratch file",
 'j <= 15': "2026-12-04: 4/4 against the source's 2/2; seeded from an earlier agent's scratch file",
 'both <= 15': "2026-12-04: 6/6 against the source's 2/2; seeded from an earlier agent's scratch file",
 'i < 16 ++i': "2026-12-04: 2/2 against the source's 2/2; seeded from an earlier agent's scratch file",
 'nested': "2026-12-04: 22/8 against the source's 2/2; seeded from an earlier agent's scratch file",
 'x then z': "2026-12-04: 22/8 against the source's 2/2; seeded from an earlier agent's scratch file",
 'explicit swapped': "2026-12-04: 2/2 against the source's 2/2; seeded from an earlier agent's scratch file",
 'int i': "2026-12-04: 9/9 against the source's 2/2; seeded from an earlier agent's scratch file",
 'int i j': "2026-12-04: 9/9 against the source's 2/2; seeded from an earlier agent's scratch file",
 's16 i': "2026-12-05: 372/315 against the source's 2/2",
 'u32 i': "2026-12-04: 186/98 against the source's 2/2; seeded from an earlier agent's scratch file",
 '16u': "2026-12-04: 346/308 against the source's 2/2; seeded from an earlier agent's scratch file",
 'u after dist': "2026-12-04: 105/53 against the source's 2/2; seeded from an earlier agent's scratch file",
 'u top': "2026-12-04: 105/53 against the source's 2/2; seeded from an earlier agent's scratch file",
 'u before dist': "2026-12-04: 105/53 against the source's 2/2; seeded from an earlier agent's scratch file",
 'v0v1 inner': "2026-12-04: 152/165 against the source's 2/2; seeded from an earlier agent's scratch file",
 'v0v1 outer': "2026-12-04: 307/200 against the source's 2/2; seeded from an earlier agent's scratch file",
 'nextRow inline': "2026-12-04: 370/250 against the source's 2/2; seeded from an earlier agent's scratch file",
 'row inline var j*dim': "2026-12-04: 4/2 against the source's 2/2; seeded from an earlier agent's scratch file",
 'while i': "2026-12-04: 2/2 against the source's 2/2; seeded from an earlier agent's scratch file",
 'inner <=15 +X': "2026-12-04: 52/52 against the source's 2/2; seeded from an earlier agent's scratch file",
 'inner 16>i': "2026-12-04: 9/9 against the source's 2/2; seeded from an earlier agent's scratch file",
 'inner 16>i +X': "2026-12-04: 57/57 against the source's 2/2; seeded from an earlier agent's scratch file",
 'inner ++i +X': "2026-12-04: 50/50 against the source's 2/2; seeded from an earlier agent's scratch file",
 'inner i+=1': "2026-12-04: 2/2 against the source's 2/2; seeded from an earlier agent's scratch file",
 'inner i+=1 +X': "2026-12-04: 50/50 against the source's 2/2; seeded from an earlier agent's scratch file",
 'inner while +X': "2026-12-04: 50/50 against the source's 2/2; seeded from an earlier agent's scratch file",
 'inner do': "2026-12-04: 299/275 against the source's 2/2; seeded from an earlier agent's scratch file",
 'inner do +X': "2026-12-04: 297/289 against the source's 2/2; seeded from an earlier agent's scratch file",
 'inner i=0 before GXBegin': "2026-12-04: 85/6 against the source's 2/2; seeded from an earlier agent's scratch file",
 'inner i=0 before GXBegin +X': "2026-12-04: 133/54 against the source's 2/2; seeded from an earlier agent's scratch "
                                'file',
 'outer <=15 +X': "2026-12-04: 52/52 against the source's 2/2; seeded from an earlier agent's scratch file",
 'outer while': "2026-12-04: 2/2 against the source's 2/2; seeded from an earlier agent's scratch file",
 'outer while +X': "2026-12-04: 50/50 against the source's 2/2; seeded from an earlier agent's scratch file",
 'outer do': "2026-12-04: 2/2 against the source's 2/2; seeded from an earlier agent's scratch file",
 'outer do +X': "2026-12-04: 50/50 against the source's 2/2; seeded from an earlier agent's scratch file",
 'outer ++j': "2026-12-04: 2/2 against the source's 2/2; seeded from an earlier agent's scratch file",
 'outer ++j +X': "2026-12-04: 50/50 against the source's 2/2; seeded from an earlier agent's scratch file",
 'GXBegin first': "2026-12-04: 90/12 against the source's 2/2; seeded from an earlier agent's scratch file",
 'GXBegin first +X': "2026-12-04: 138/60 against the source's 2/2; seeded from an earlier agent's scratch file",
 'n in outer': "2026-12-04: 57/57 against the source's 2/2; seeded from an earlier agent's scratch file",
 'n top': "2026-12-04: 57/57 against the source's 2/2; seeded from an earlier agent's scratch file",
 'n both': "2026-12-04: 57/57 against the source's 2/2; seeded from an earlier agent's scratch file",
 'n block': "2026-12-04: 57/57 against the source's 2/2; seeded from an earlier agent's scratch file",
 'n block 2n': "2026-12-04: 16/16 against the source's 2/2; seeded from an earlier agent's scratch file",
 'k in outer': "2026-12-04: 50/50 against the source's 2/2; seeded from an earlier agent's scratch file",
 'k in outer +h': "2026-12-04: 152/165 against the source's 2/2; seeded from an earlier agent's scratch file",
 'k block': "2026-12-04: 50/50 against the source's 2/2; seeded from an earlier agent's scratch file",
 'k block +h': "2026-12-04: 152/165 against the source's 2/2; seeded from an earlier agent's scratch file",
 'u16 i': "2026-12-05: 337/269 against the source's 2/2",
 'u8 i': "2026-12-05: 372/302 against the source's 2/2",
 's16 ij': "2026-12-05: 382/324 against the source's 2/2",
 'u16 ij': "2026-12-05: 386/274 against the source's 2/2",
 's16 j': "2026-12-05: 19/14 against the source's 2/2",
 'unused s16 i': "2026-12-05: 385/329 against the source's 2/2",
 'unused u16 i': "2026-12-05: 346/283 against the source's 2/2",
 'unused u8 i': "2026-12-05: 337/269 against the source's 2/2",
 'unused s16 ij': "2026-12-05: 395/338 against the source's 2/2",
 'unused u16 ij': "2026-12-05: 395/288 against the source's 2/2",
 'unused s16 j': "2026-12-05: 67/62 against the source's 2/2",
 'sqrtint s32': "2026-12-05: 2/2 against the source's 2/2",
 'sqrtint s16 i': "2026-12-05: 372/315 against the source's 2/2",
 'sqrtint u16 i': "2026-12-05: 337/269 against the source's 2/2",
 'sqrtint u8 i': "2026-12-05: 372/302 against the source's 2/2",
 'sqrtint s16 ij': "2026-12-05: 382/324 against the source's 2/2",
 'sqrtint u16 ij': "2026-12-05: 386/274 against the source's 2/2",
 'sqrtint s16 j': "2026-12-05: 19/14 against the source's 2/2",
 'lenxz s16 i': "2026-12-05: 510/369 against the source's 2/2",
 'lenxz u16 i': "2026-12-05: 477/323 against the source's 2/2",
 'lenxz u8 i': "2026-12-05: 487/348 against the source's 2/2",
 'lenxz s16 ij': "2026-12-05: 519/375 against the source's 2/2",
 'lenxz u16 ij': "2026-12-05: 514/325 against the source's 2/2",
 'lenxz s16 j': "2026-12-05: 248/122 against the source's 2/2",
 'strip inline (row, nextRow, j)': "2026-12-06: 301/253 against the source's 2/2",
 'strip inline (row, nextRow, v0, v1)': "2026-12-06: 301/253 against the source's 2/2",
 'strip inline (row, nextRow, j, n)': "2026-12-06: 301/253 against the source's 2/2",
 'strip inline (patch, j)': "2026-12-06: 302/233 against the source's 2/2"}
