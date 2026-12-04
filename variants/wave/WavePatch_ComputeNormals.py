# Spellings tried on wave:WavePatch_ComputeNormals, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'shift': [('lbl_803935EC[((63 - MAX_ZERO(63 - iz)) * 64) + (63 - MAX_ZERO(63 - ix))]',
            'lbl_803935EC[((63 - MAX_ZERO(63 - iz)) << 6) + (63 - MAX_ZERO(63 - ix))]')],
 'n before verts': [('        verts = &patch->vertsCur[i];\n        n = &patch->nbtCur[i * 3];\n',
                     '        n = &patch->nbtCur[i * 3];\n        verts = &patch->vertsCur[i];\n')],
 'ptrs before start': [('        start = WavePatchRowSpans[row].start + 1;\n'
                        '        end = start + WavePatchRowSpans[row].width - 2;\n'
                        '        verts = &patch->vertsCur[i];\n'
                        '        n = &patch->nbtCur[i * 3];\n',
                        '        verts = &patch->vertsCur[i];\n'
                        '        n = &patch->nbtCur[i * 3];\n'
                        '        start = WavePatchRowSpans[row].start + 1;\n'
                        '        end = start + WavePatchRowSpans[row].width - 2;\n')],
 'n, start, verts': [('        start = WavePatchRowSpans[row].start + 1;\n'
                      '        end = start + WavePatchRowSpans[row].width - 2;\n'
                      '        verts = &patch->vertsCur[i];\n'
                      '        n = &patch->nbtCur[i * 3];\n',
                      '        n = &patch->nbtCur[i * 3];\n'
                      '        start = WavePatchRowSpans[row].start + 1;\n'
                      '        end = start + WavePatchRowSpans[row].width - 2;\n'
                      '        verts = &patch->vertsCur[i];\n')],
 'verts, start, n': [('        start = WavePatchRowSpans[row].start + 1;\n'
                      '        end = start + WavePatchRowSpans[row].width - 2;\n'
                      '        verts = &patch->vertsCur[i];\n'
                      '        n = &patch->nbtCur[i * 3];\n',
                      '        verts = &patch->vertsCur[i];\n'
                      '        start = WavePatchRowSpans[row].start + 1;\n'
                      '        end = start + WavePatchRowSpans[row].width - 2;\n'
                      '        n = &patch->nbtCur[i * 3];\n')],
 'i after start': [('        i = row * patch->gridDim;\n'
                    '        start = WavePatchRowSpans[row].start + 1;\n'
                    '        end = start + WavePatchRowSpans[row].width - 2;\n',
                    '        start = WavePatchRowSpans[row].start + 1;\n'
                    '        end = start + WavePatchRowSpans[row].width - 2;\n'
                    '        i = row * patch->gridDim;\n')],
 'i dim': [('        i = row * patch->gridDim;\n', '        i = row * dim;\n')],
 'n via i*3 local': [('        n = &patch->nbtCur[i * 3];\n', '        n = patch->nbtCur + i * 3;\n')],
 'col index start': [('            n[col * 3].x = scale * dx;\n'
                      '            n[col * 3].y = scale;\n'
                      '            n[col * 3].z = scale * dz;\n',
                      '            n[col * 3].x = dx * scale;\n'
                      '            n[col * 3].y = scale;\n'
                      '            n[col * 3].z = dz * scale;\n')],
 'col before row': [('static void WavePatch_ComputeNormals(WavePatch* patch) {\n    s32 row;\n    s32 col;\n',
                     'static void WavePatch_ComputeNormals(WavePatch* patch) {\n    s32 col;\n    s32 row;\n')],
 'verts first': [('    s32 dim = patch->gridDim;\n    Vec* verts;\n    Vec* n;\n',
                  '    s32 dim = patch->gridDim;\n    Vec* n;\n'),
                 ('static void WavePatch_ComputeNormals(WavePatch* patch) {\n    s32 row;\n    s32 col;\n',
                  'static void WavePatch_ComputeNormals(WavePatch* patch) {\n'
                  '    Vec* verts;\n'
                  '    s32 row;\n'
                  '    s32 col;\n')],
 'n first': [('    s32 dim = patch->gridDim;\n    Vec* verts;\n    Vec* n;\n',
              '    s32 dim = patch->gridDim;\n    Vec* verts;\n'),
             ('static void WavePatch_ComputeNormals(WavePatch* patch) {\n    s32 row;\n    s32 col;\n',
              'static void WavePatch_ComputeNormals(WavePatch* patch) {\n    Vec* n;\n    s32 row;\n    s32 col;\n')],
 'dim first': [('    s32 i;\n    s32 dim = patch->gridDim;\n', '    s32 i;\n'),
               ('static void WavePatch_ComputeNormals(WavePatch* patch) {\n    s32 row;\n    s32 col;\n',
                'static void WavePatch_ComputeNormals(WavePatch* patch) {\n'
                '    s32 dim = patch->gridDim;\n'
                '    s32 row;\n'
                '    s32 col;\n')],
 'cond inline': [('        start = WavePatchRowSpans[row].start + 1;\n'
                  '        end = start + WavePatchRowSpans[row].width - 2;\n',
                  ''),
                 ('        for (col = start; col < end; col++) {\n            dx = 0.5f',
                  '        for (col = WavePatchRowSpans[row].start + 1; col < WavePatchRowSpans[row].start + '
                  'WavePatchRowSpans[row].width - 1; col++) {\n'
                  '            dx = 0.5f')],
 'cond inline start': [('        start = WavePatchRowSpans[row].start + 1;\n'
                        '        end = start + WavePatchRowSpans[row].width - 2;\n',
                        '        start = WavePatchRowSpans[row].start + 1;\n'),
                       ('        for (col = start; col < end; col++) {\n            dx = 0.5f',
                        '        for (col = start; col < start + WavePatchRowSpans[row].width - 2; col++) {\n'
                        '            dx = 0.5f')],
 'span ptr': [('        start = WavePatchRowSpans[row].start + 1;\n'
               '        end = start + WavePatchRowSpans[row].width - 2;\n',
               '        span = &WavePatchRowSpans[row];\n'
               '        start = span->start + 1;\n'
               '        end = start + span->width - 2;\n'),
              ('    s32 dim = patch->gridDim;\n    Vec* verts;\n',
               '    s32 dim = patch->gridDim;\n    WavePatchRowSpan* span;\n    Vec* verts;\n')],
 'ix + iz*64': [('            scale = lbl_803935EC[((63 - MAX_ZERO(63 - iz)) * 64) + (63 - MAX_ZERO(63 - ix))];\n',
                 '            scale = lbl_803935EC[(63 - MAX_ZERO(63 - ix)) + (63 - MAX_ZERO(63 - iz)) * 64];\n')],
 'clamp stmts': [('            scale = lbl_803935EC[((63 - MAX_ZERO(63 - iz)) * 64) + (63 - MAX_ZERO(63 - ix))];\n',
                  '            ix = 63 - MAX_ZERO(63 - ix);\n'
                  '            iz = 63 - MAX_ZERO(63 - iz);\n'
                  '            scale = lbl_803935EC[iz * 64 + ix];\n')],
 'clamp stmts ix+iz': [('            scale = lbl_803935EC[((63 - MAX_ZERO(63 - iz)) * 64) + (63 - MAX_ZERO(63 - '
                        'ix))];\n',
                        '            ix = 63 - MAX_ZERO(63 - ix);\n'
                        '            iz = 63 - MAX_ZERO(63 - iz);\n'
                        '            scale = lbl_803935EC[ix + iz * 64];\n')],
 'clamp stmts z first': [('            scale = lbl_803935EC[((63 - MAX_ZERO(63 - iz)) * 64) + (63 - MAX_ZERO(63 - '
                          'ix))];\n',
                          '            iz = 63 - MAX_ZERO(63 - iz);\n'
                          '            ix = 63 - MAX_ZERO(63 - ix);\n'
                          '            scale = lbl_803935EC[iz * 64 + ix];\n')],
 'no i': [('        i = row * patch->gridDim;\n', ''),
          ('        verts = &patch->vertsCur[i];\n        n = &patch->nbtCur[i * 3];\n',
           '        verts = &patch->vertsCur[row * patch->gridDim];\n'
           '        n = &patch->nbtCur[row * patch->gridDim * 3];\n')],
 'no i dim': [('        i = row * patch->gridDim;\n', ''),
              ('        verts = &patch->vertsCur[i];\n        n = &patch->nbtCur[i * 3];\n',
               '        verts = &patch->vertsCur[row * dim];\n        n = &patch->nbtCur[row * dim * 3];\n')],
 'n from verts idx': [('        verts = &patch->vertsCur[i];\n        n = &patch->nbtCur[i * 3];\n',
                       '        verts = &patch->vertsCur[i];\n        n = &patch->nbtCur[3 * i];\n')]}

TRIED = {'shift': "2026-12-04: 65/9 against the source's 65/1; seeded from an earlier agent's scratch file",
 'n before verts': "2026-12-04: 65/1 against the source's 65/1; seeded from an earlier agent's scratch file",
 'ptrs before start': "2026-12-04: 65/1 against the source's 65/1; seeded from an earlier agent's scratch file",
 'n, start, verts': "2026-12-04: 65/1 against the source's 65/1; seeded from an earlier agent's scratch file",
 'verts, start, n': "2026-12-04: 65/1 against the source's 65/1; seeded from an earlier agent's scratch file",
 'i after start': "2026-12-04: 65/1 against the source's 65/1; seeded from an earlier agent's scratch file",
 'i dim': "2026-12-04: 97/21 against the source's 65/1; seeded from an earlier agent's scratch file",
 'n via i*3 local': "2026-12-04: 65/1 against the source's 65/1; seeded from an earlier agent's scratch file",
 'col index start': "2026-12-04: 67/1 against the source's 65/1; seeded from an earlier agent's scratch file",
 'col before row': "2026-12-04: 67/1 against the source's 65/1; seeded from an earlier agent's scratch file",
 'verts first': "2026-12-04: 65/1 against the source's 65/1; seeded from an earlier agent's scratch file",
 'n first': "2026-12-04: 65/1 against the source's 65/1; seeded from an earlier agent's scratch file",
 'dim first': "2026-12-04: 65/1 against the source's 65/1; seeded from an earlier agent's scratch file",
 'cond inline': "2026-12-04: 88/27 against the source's 65/1; seeded from an earlier agent's scratch file",
 'cond inline start': "2026-12-04: 100/27 against the source's 65/1; seeded from an earlier agent's scratch file",
 'span ptr': "2026-12-04: 83/11 against the source's 65/1; seeded from an earlier agent's scratch file",
 'ix + iz*64': "2026-12-04: 65/1 against the source's 65/1; seeded from an earlier agent's scratch file",
 'clamp stmts': "2026-12-04: 65/1 against the source's 65/1; seeded from an earlier agent's scratch file",
 'clamp stmts ix+iz': "2026-12-04: 65/1 against the source's 65/1; seeded from an earlier agent's scratch file",
 'clamp stmts z first': "2026-12-04: 65/7 against the source's 65/1; seeded from an earlier agent's scratch file",
 'no i': "2026-12-04: 85/10 against the source's 65/1; seeded from an earlier agent's scratch file",
 'no i dim': "2026-12-04: 97/23 against the source's 65/1; seeded from an earlier agent's scratch file",
 'n from verts idx': "2026-12-04: 65/1 against the source's 65/1; seeded from an earlier agent's scratch file"}
