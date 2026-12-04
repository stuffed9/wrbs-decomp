# Spellings tried on waveBG:WaveBGSimulateRippleGrid, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'swapnames': [('    for (y = 1; y < RIPPLE_GRID_H - 1; y++) {\n'
                '        a = &WaveBGRippleGrid[y * RIPPLE_GRID_W];\n'
                '        b = a + 1;\n'
                '        for (x = 1; x < RIPPLE_GRID_W; x++) {\n',
                '    for (x = 1; x < RIPPLE_GRID_H - 1; x++) {\n'
                '        a = &WaveBGRippleGrid[x * RIPPLE_GRID_W];\n'
                '        b = a + 1;\n'
                '        for (y = 1; y < RIPPLE_GRID_W; y++) {\n')],
 'b_first': [('    for (y = 1; y < RIPPLE_GRID_H - 1; y++) {\n'
              '        a = &WaveBGRippleGrid[y * RIPPLE_GRID_W];\n'
              '        b = a + 1;\n'
              '        for (x = 1; x < RIPPLE_GRID_W; x++) {\n',
              '    for (y = 1; y < RIPPLE_GRID_H - 1; y++) {\n'
              '        b = &WaveBGRippleGrid[y * RIPPLE_GRID_W + 1];\n'
              '        a = b - 1;\n'
              '        for (x = 1; x < RIPPLE_GRID_W; x++) {\n')],
 'a_b_index': [('    for (y = 1; y < RIPPLE_GRID_H - 1; y++) {\n'
                '        a = &WaveBGRippleGrid[y * RIPPLE_GRID_W];\n'
                '        b = a + 1;\n'
                '        for (x = 1; x < RIPPLE_GRID_W; x++) {\n',
                '    for (y = 1; y < RIPPLE_GRID_H - 1; y++) {\n'
                '        a = &WaveBGRippleGrid[y * RIPPLE_GRID_W];\n'
                '        b = &WaveBGRippleGrid[y * RIPPLE_GRID_W + 1];\n'
                '        for (x = 1; x < RIPPLE_GRID_W; x++) {\n')],
 'a_ptr_plus': [('    for (y = 1; y < RIPPLE_GRID_H - 1; y++) {\n'
                 '        a = &WaveBGRippleGrid[y * RIPPLE_GRID_W];\n'
                 '        b = a + 1;\n'
                 '        for (x = 1; x < RIPPLE_GRID_W; x++) {\n',
                 '    for (y = 1; y < RIPPLE_GRID_H - 1; y++) {\n'
                 '        a = WaveBGRippleGrid + y * RIPPLE_GRID_W;\n'
                 '        b = WaveBGRippleGrid + y * RIPPLE_GRID_W + 1;\n'
                 '        for (x = 1; x < RIPPLE_GRID_W; x++) {\n')],
 'y_le': [('    for (y = 1; y < RIPPLE_GRID_H - 1; y++) {\n'
           '        a = &WaveBGRippleGrid[y * RIPPLE_GRID_W];\n'
           '        b = a + 1;\n'
           '        for (x = 1; x < RIPPLE_GRID_W; x++) {\n',
           '    for (y = 1; y <= RIPPLE_GRID_H - 2; y++) {\n'
           '        a = &WaveBGRippleGrid[y * RIPPLE_GRID_W];\n'
           '        b = a + 1;\n'
           '        for (x = 1; x < RIPPLE_GRID_W; x++) {\n')],
 'x_le': [('    for (y = 1; y < RIPPLE_GRID_H - 1; y++) {\n'
           '        a = &WaveBGRippleGrid[y * RIPPLE_GRID_W];\n'
           '        b = a + 1;\n'
           '        for (x = 1; x < RIPPLE_GRID_W; x++) {\n',
           '    for (y = 1; y < RIPPLE_GRID_H - 1; y++) {\n'
           '        a = &WaveBGRippleGrid[y * RIPPLE_GRID_W];\n'
           '        b = a + 1;\n'
           '        for (x = 1; x <= RIPPLE_GRID_W - 1; x++) {\n')],
 'colswap': [('    for (x = 1; x < RIPPLE_GRID_W - 1; x++) {\n'
              '        a = &WaveBGRippleGrid[x];\n'
              '        b = a + RIPPLE_GRID_W;\n'
              '        for (y = 1; y < RIPPLE_GRID_H; y++) {\n',
              '    for (y = 1; y < RIPPLE_GRID_W - 1; y++) {\n'
              '        a = &WaveBGRippleGrid[y];\n'
              '        b = a + RIPPLE_GRID_W;\n'
              '        for (x = 1; x < RIPPLE_GRID_H; x++) {\n')],
 'bothswap': [('    for (x = 1; x < RIPPLE_GRID_W - 1; x++) {\n'
               '        a = &WaveBGRippleGrid[x];\n'
               '        b = a + RIPPLE_GRID_W;\n'
               '        for (y = 1; y < RIPPLE_GRID_H; y++) {\n',
               '    for (y = 1; y < RIPPLE_GRID_W - 1; y++) {\n'
               '        a = &WaveBGRippleGrid[y];\n'
               '        b = a + RIPPLE_GRID_W;\n'
               '        for (x = 1; x < RIPPLE_GRID_H; x++) {\n'),
              ('    for (y = 1; y < RIPPLE_GRID_H - 1; y++) {\n'
               '        a = &WaveBGRippleGrid[y * RIPPLE_GRID_W];\n'
               '        b = a + 1;\n'
               '        for (x = 1; x < RIPPLE_GRID_W; x++) {\n',
               '    for (x = 1; x < RIPPLE_GRID_H - 1; x++) {\n'
               '        a = &WaveBGRippleGrid[x * RIPPLE_GRID_W];\n'
               '        b = a + 1;\n'
               '        for (y = 1; y < RIPPLE_GRID_W; y++) {\n')],
 'ij_rows': [('    WaveCell* cell;\n    s32 x;\n    s32 y;\n    WaveCell* a;\n    WaveCell* b;\n',
              '    WaveCell* cell;\n'
              '    s32 x;\n'
              '    s32 y;\n'
              '    WaveCell* a;\n'
              '    WaveCell* b;\n'
              '    s32 i;\n'
              '    s32 j;\n'),
             ('    for (y = 1; y < RIPPLE_GRID_H - 1; y++) {\n'
              '        a = &WaveBGRippleGrid[y * RIPPLE_GRID_W];\n'
              '        b = a + 1;\n'
              '        for (x = 1; x < RIPPLE_GRID_W; x++) {\n',
              '    for (i = 1; i < RIPPLE_GRID_H - 1; i++) {\n'
              '        a = &WaveBGRippleGrid[i * RIPPLE_GRID_W];\n'
              '        b = a + 1;\n'
              '        for (j = 1; j < RIPPLE_GRID_W; j++) {\n')],
 'ij_cols': [('    WaveCell* cell;\n    s32 x;\n    s32 y;\n    WaveCell* a;\n    WaveCell* b;\n',
              '    WaveCell* cell;\n'
              '    s32 x;\n'
              '    s32 y;\n'
              '    WaveCell* a;\n'
              '    WaveCell* b;\n'
              '    s32 i;\n'
              '    s32 j;\n'),
             ('    for (x = 1; x < RIPPLE_GRID_W - 1; x++) {\n'
              '        a = &WaveBGRippleGrid[x];\n'
              '        b = a + RIPPLE_GRID_W;\n'
              '        for (y = 1; y < RIPPLE_GRID_H; y++) {\n',
              '    for (i = 1; i < RIPPLE_GRID_W - 1; i++) {\n'
              '        a = &WaveBGRippleGrid[i];\n'
              '        b = a + RIPPLE_GRID_W;\n'
              '        for (j = 1; j < RIPPLE_GRID_H; j++) {\n')],
 'ij_cols_first': [('    WaveCell* cell;\n    s32 x;\n    s32 y;\n    WaveCell* a;\n    WaveCell* b;\n',
                    '    s32 i;\n'
                    '    s32 j;\n'
                    '    WaveCell* cell;\n'
                    '    s32 x;\n'
                    '    s32 y;\n'
                    '    WaveCell* a;\n'
                    '    WaveCell* b;\n'),
                   ('    for (x = 1; x < RIPPLE_GRID_W - 1; x++) {\n'
                    '        a = &WaveBGRippleGrid[x];\n'
                    '        b = a + RIPPLE_GRID_W;\n'
                    '        for (y = 1; y < RIPPLE_GRID_H; y++) {\n',
                    '    for (i = 1; i < RIPPLE_GRID_W - 1; i++) {\n'
                    '        a = &WaveBGRippleGrid[i];\n'
                    '        b = a + RIPPLE_GRID_W;\n'
                    '        for (j = 1; j < RIPPLE_GRID_H; j++) {\n')],
 'b_amp': [('        a = &WaveBGRippleGrid[y * RIPPLE_GRID_W];\n        b = a + 1;\n',
            '        a = &WaveBGRippleGrid[y * RIPPLE_GRID_W];\n        b = &a[1];\n')],
 'b_plus1': [('            a = b;\n            b++;\n', '            a = b;\n            b += 1;\n')],
 'b_pre': [('            a = b;\n            b++;\n', '            a = b++;\n')],
 'a_from_b': [('            a = b;\n            b++;\n', '            a++;\n            b++;\n')],
 'a_two': [('        a = &WaveBGRippleGrid[y * RIPPLE_GRID_W];\n        b = a + 1;\n',
            '        a = WaveBGRippleGrid;\n        a += y * RIPPLE_GRID_W;\n        b = a + 1;\n')],
 'row_hdr': [('            a = b;\n            b++;\n', ''),
             ('        for (x = 1; x < RIPPLE_GRID_W; x++) {\n',
              '        for (x = 1; x < RIPPLE_GRID_W; x++, a = b, b++) {\n')],
 'row_hdr2': [('            a = b;\n            b++;\n', ''),
              ('        for (x = 1; x < RIPPLE_GRID_W; x++) {\n',
               '        for (x = 1; x < RIPPLE_GRID_W; x++, a++, b++) {\n')],
 'top_sa': [('            s32 spread;\n            s32 average;\n\n', ''),
            ('            s32 spread;\n            s32 average;\n\n', ''),
            ('    WaveCell* a;\n    WaveCell* b;\n',
             '    WaveCell* a;\n    WaveCell* b;\n    s32 spread;\n    s32 average;\n')],
 'top_as': [('            s32 spread;\n            s32 average;\n\n', ''),
            ('            s32 spread;\n            s32 average;\n\n', ''),
            ('    WaveCell* a;\n    WaveCell* b;\n',
             '    WaveCell* a;\n    WaveCell* b;\n    s32 average;\n    s32 spread;\n')],
 'top_first': [('            s32 spread;\n            s32 average;\n\n', ''),
               ('            s32 spread;\n            s32 average;\n\n', ''),
               ('    WaveCell* cell;\n', '    s32 spread;\n    s32 average;\n    WaveCell* cell;\n')],
 'no pad': [('    PAD_STACK(8);\n', '')],
 'plus': [('        a = &WaveBGRippleGrid[y * RIPPLE_GRID_W];\n        b = a + 1;\n',
           '        a = WaveBGRippleGrid + y * RIPPLE_GRID_W;\n        b = a + 1;\n')],
 'shift': [('        a = &WaveBGRippleGrid[y * RIPPLE_GRID_W];\n        b = a + 1;\n',
            '        a = &WaveBGRippleGrid[y << 7];\n        b = a + 1;\n')],
 'x outer decl': [('    s32 x;\n    s32 y;\n', '    s32 y;\n    s32 x;\n')],
 'step in body': [('            for (x = 0; x < RIPPLE_GRID_W - 2; x++, cell++) {\n'
                   '                cell->height += cell->velocity;\n'
                   '                cell->velocity -= cell->velocity >> 7;\n'
                   '            }',
                   '            for (x = 0; x < RIPPLE_GRID_W - 2; x++) {\n'
                   '                cell->height += cell->velocity;\n'
                   '                cell->velocity -= cell->velocity >> 7;\n'
                   '                cell++;\n'
                   '            }'),
                  ('        for (x = 0; x < RIPPLE_GRID_W - 2; x++, cell++) {\n'
                   '            cell->height += cell->velocity;\n'
                   '            cell->velocity -= cell->velocity >> 7;\n'
                   '            cell->height -= cell->height >> 6;\n'
                   '        }',
                   '        for (x = 0; x < RIPPLE_GRID_W - 2; x++) {\n'
                   '            cell->height += cell->velocity;\n'
                   '            cell->velocity -= cell->velocity >> 7;\n'
                   '            cell->height -= cell->height >> 6;\n'
                   '            cell++;\n'
                   '        }')],
 'step in body 1, no pad': [('            for (x = 0; x < RIPPLE_GRID_W - 2; x++, cell++) {\n'
                             '                cell->height += cell->velocity;\n'
                             '                cell->velocity -= cell->velocity >> 7;\n'
                             '            }',
                             '            for (x = 0; x < RIPPLE_GRID_W - 2; x++) {\n'
                             '                cell->height += cell->velocity;\n'
                             '                cell->velocity -= cell->velocity >> 7;\n'
                             '                cell++;\n'
                             '            }'),
                            ('    WaveCell* b;\n    PAD_STACK(8);\n', '    WaveCell* b;\n')],
 'wh_cols': [('    WaveCell* b;\n    PAD_STACK(8);\n', '    WaveCell* b;\n    s32 w;\n    s32 h;\n'),
             ("    // Neighbouring cells pull on each other's velocity, first down the columns...\n",
              '    w = RIPPLE_GRID_W;\n'
              '    h = RIPPLE_GRID_H;\n'
              "    // Neighbouring cells pull on each other's velocity, first down the columns...\n"),
             ('    for (x = 1; x < RIPPLE_GRID_W - 1; x++) {\n'
              '        a = &WaveBGRippleGrid[x];\n'
              '        b = a + RIPPLE_GRID_W;\n'
              '        for (y = 1; y < RIPPLE_GRID_H; y++) {\n',
              '    for (x = 1; x < w - 1; x++) {\n'
              '        a = &WaveBGRippleGrid[x];\n'
              '        b = a + w;\n'
              '        for (y = 1; y < h; y++) {\n'),
             ('            b += RIPPLE_GRID_W;\n', '            b += w;\n')],
 'wh_rows': [('    WaveCell* b;\n    PAD_STACK(8);\n', '    WaveCell* b;\n    s32 w;\n    s32 h;\n'),
             ("    // Neighbouring cells pull on each other's velocity, first down the columns...\n",
              '    w = RIPPLE_GRID_W;\n'
              '    h = RIPPLE_GRID_H;\n'
              "    // Neighbouring cells pull on each other's velocity, first down the columns...\n"),
             ('    for (y = 1; y < RIPPLE_GRID_H - 1; y++) {\n'
              '        a = &WaveBGRippleGrid[y * RIPPLE_GRID_W];\n'
              '        b = a + 1;\n'
              '        for (x = 1; x < RIPPLE_GRID_W; x++) {\n',
              '    for (y = 1; y < h - 1; y++) {\n'
              '        a = &WaveBGRippleGrid[y * w];\n'
              '        b = a + 1;\n'
              '        for (x = 1; x < w; x++) {\n')],
 'pad_only_locals': [('    WaveCell* b;\n    PAD_STACK(8);\n', '    WaveCell* b;\n    s32 w;\n    s32 h;\n')],
 'a': [('    WaveCell* b;\n    PAD_STACK(8);\n', '    WaveCell* b;\n    s32 v;\n    s32 h;\n'),
       ('                cell->height += cell->velocity;\n'
        '                cell->velocity -= cell->velocity >> 7;\n'
        '            }\n',
        '                v = cell->velocity;\n'
        '                cell->height += v;\n'
        '                cell->velocity = v - (v >> 7);\n'
        '            }\n'),
       ('            cell->height += cell->velocity;\n'
        '            cell->velocity -= cell->velocity >> 7;\n'
        '            cell->height -= cell->height >> 6;\n',
        '            v = cell->velocity;\n'
        '            h = cell->height + v;\n'
        '            cell->velocity = v - (v >> 7);\n'
        '            cell->height = h - (h >> 6);\n')],
 'b': [('    WaveCell* b;\n    PAD_STACK(8);\n', '    WaveCell* b;\n    s32 v;\n    s32 h;\n'),
       ('                cell->height += cell->velocity;\n'
        '                cell->velocity -= cell->velocity >> 7;\n'
        '            }\n',
        '                v = cell->velocity;\n'
        '                cell->height += v;\n'
        '                cell->velocity -= v >> 7;\n'
        '            }\n'),
       ('            cell->height += cell->velocity;\n'
        '            cell->velocity -= cell->velocity >> 7;\n'
        '            cell->height -= cell->height >> 6;\n',
        '            v = cell->velocity;\n'
        '            cell->height += v;\n'
        '            cell->velocity -= v >> 7;\n'
        '            h = cell->height;\n'
        '            cell->height -= h >> 6;\n')],
 'c': [('    WaveCell* b;\n    PAD_STACK(8);\n', '    WaveCell* b;\n    s32 v;\n    s32 h;\n'),
       ('                cell->height += cell->velocity;\n'
        '                cell->velocity -= cell->velocity >> 7;\n'
        '            }\n',
        '                v = cell->velocity;\n'
        '                cell->height += v;\n'
        '                cell->velocity -= v >> 7;\n'
        '            }\n'),
       ('            cell->height += cell->velocity;\n'
        '            cell->velocity -= cell->velocity >> 7;\n'
        '            cell->height -= cell->height >> 6;\n',
        '            v = cell->velocity;\n'
        '            h = cell->height + v;\n'
        '            cell->velocity = v - (v >> 7);\n'
        '            cell->height = h - (h >> 6);\n')],
 'e': [('    WaveCell* b;\n    PAD_STACK(8);\n', '    WaveCell* b;\n    s32 v;\n    s32 h;\n'),
       ('            cell->height += cell->velocity;\n'
        '            cell->velocity -= cell->velocity >> 7;\n'
        '            cell->height -= cell->height >> 6;\n',
        '            h = cell->height + cell->velocity;\n'
        '            cell->height = h - (h >> 6);\n'
        '            cell->velocity -= cell->velocity >> 7;\n')],
 'row_local': [('    WaveCell* b;\n    PAD_STACK(8);\n', '    WaveCell* b;\n    s32 row;\n    PAD_STACK(4);\n'),
               ('        a = &WaveBGRippleGrid[y * RIPPLE_GRID_W];\n        b = a + 1;\n',
                '        row = y * RIPPLE_GRID_W;\n        a = &WaveBGRippleGrid[row];\n        b = a + 1;\n')],
 'row_local_pad8': [('    WaveCell* b;\n    PAD_STACK(8);\n', '    WaveCell* b;\n    s32 row;\n    PAD_STACK(8);\n'),
                    ('        a = &WaveBGRippleGrid[y * RIPPLE_GRID_W];\n        b = a + 1;\n',
                     '        row = y * RIPPLE_GRID_W;\n        a = &WaveBGRippleGrid[row];\n        b = a + 1;\n')],
 'cell_based': [('        a = &WaveBGRippleGrid[y * RIPPLE_GRID_W];\n        b = a + 1;\n',
                 '        cell = &WaveBGRippleGrid[y * RIPPLE_GRID_W];\n        a = cell;\n        b = cell + 1;\n')],
 'cell_based2': [('        a = &WaveBGRippleGrid[y * RIPPLE_GRID_W];\n        b = a + 1;\n',
                  '        cell = &WaveBGRippleGrid[y * RIPPLE_GRID_W];\n'
                  '        a = &cell[0];\n'
                  '        b = &cell[1];\n')],
 'd1raca': [('    WaveCell* b;\n    PAD_STACK(8);\n', '    WaveCell* b;\n    s32 row;\n    s32 col;\n'),
            ('        a = &WaveBGRippleGrid[y * RIPPLE_GRID_W];\n        b = a + 1;\n',
             '        row = y * RIPPLE_GRID_W;\n        a = &WaveBGRippleGrid[row];\n        b = a + 1;\n'),
            ('        a = &WaveBGRippleGrid[x];\n        b = a + RIPPLE_GRID_W;\n',
             '        col = x;\n        a = &WaveBGRippleGrid[col];\n        b = a + RIPPLE_GRID_W;\n')],
 'd1racb': [('    WaveCell* b;\n    PAD_STACK(8);\n', '    WaveCell* b;\n    s32 row;\n    s32 col;\n'),
            ('        a = &WaveBGRippleGrid[y * RIPPLE_GRID_W];\n        b = a + 1;\n',
             '        row = y * RIPPLE_GRID_W;\n        a = &WaveBGRippleGrid[row];\n        b = a + 1;\n'),
            ('        a = &WaveBGRippleGrid[x];\n        b = a + RIPPLE_GRID_W;\n',
             '        col = x + RIPPLE_GRID_W;\n'
             '        a = &WaveBGRippleGrid[x];\n'
             '        b = &WaveBGRippleGrid[col];\n')],
 'd1racc': [('    WaveCell* b;\n    PAD_STACK(8);\n', '    WaveCell* b;\n    s32 row;\n    s32 col;\n'),
            ('        a = &WaveBGRippleGrid[y * RIPPLE_GRID_W];\n        b = a + 1;\n',
             '        row = y * RIPPLE_GRID_W;\n        a = &WaveBGRippleGrid[row];\n        b = a + 1;\n'),
            ('        a = &WaveBGRippleGrid[x];\n        b = a + RIPPLE_GRID_W;\n',
             '        a = &WaveBGRippleGrid[x];\n        col = RIPPLE_GRID_W;\n        b = a + col;\n')],
 'd1rbca': [('    WaveCell* b;\n    PAD_STACK(8);\n', '    WaveCell* b;\n    s32 row;\n    s32 col;\n'),
            ('        a = &WaveBGRippleGrid[y * RIPPLE_GRID_W];\n        b = a + 1;\n',
             '        row = y * RIPPLE_GRID_W;\n'
             '        a = &WaveBGRippleGrid[row];\n'
             '        b = &WaveBGRippleGrid[row + 1];\n'),
            ('        a = &WaveBGRippleGrid[x];\n        b = a + RIPPLE_GRID_W;\n',
             '        col = x;\n        a = &WaveBGRippleGrid[col];\n        b = a + RIPPLE_GRID_W;\n')],
 'd1rbcb': [('    WaveCell* b;\n    PAD_STACK(8);\n', '    WaveCell* b;\n    s32 row;\n    s32 col;\n'),
            ('        a = &WaveBGRippleGrid[y * RIPPLE_GRID_W];\n        b = a + 1;\n',
             '        row = y * RIPPLE_GRID_W;\n'
             '        a = &WaveBGRippleGrid[row];\n'
             '        b = &WaveBGRippleGrid[row + 1];\n'),
            ('        a = &WaveBGRippleGrid[x];\n        b = a + RIPPLE_GRID_W;\n',
             '        col = x + RIPPLE_GRID_W;\n'
             '        a = &WaveBGRippleGrid[x];\n'
             '        b = &WaveBGRippleGrid[col];\n')],
 'd1rbcc': [('    WaveCell* b;\n    PAD_STACK(8);\n', '    WaveCell* b;\n    s32 row;\n    s32 col;\n'),
            ('        a = &WaveBGRippleGrid[y * RIPPLE_GRID_W];\n        b = a + 1;\n',
             '        row = y * RIPPLE_GRID_W;\n'
             '        a = &WaveBGRippleGrid[row];\n'
             '        b = &WaveBGRippleGrid[row + 1];\n'),
            ('        a = &WaveBGRippleGrid[x];\n        b = a + RIPPLE_GRID_W;\n',
             '        a = &WaveBGRippleGrid[x];\n        col = RIPPLE_GRID_W;\n        b = a + col;\n')],
 'd2raca': [('    WaveCell* b;\n    PAD_STACK(8);\n', '    WaveCell* b;\n    s32 col;\n    s32 row;\n'),
            ('        a = &WaveBGRippleGrid[y * RIPPLE_GRID_W];\n        b = a + 1;\n',
             '        row = y * RIPPLE_GRID_W;\n        a = &WaveBGRippleGrid[row];\n        b = a + 1;\n'),
            ('        a = &WaveBGRippleGrid[x];\n        b = a + RIPPLE_GRID_W;\n',
             '        col = x;\n        a = &WaveBGRippleGrid[col];\n        b = a + RIPPLE_GRID_W;\n')],
 'd2racb': [('    WaveCell* b;\n    PAD_STACK(8);\n', '    WaveCell* b;\n    s32 col;\n    s32 row;\n'),
            ('        a = &WaveBGRippleGrid[y * RIPPLE_GRID_W];\n        b = a + 1;\n',
             '        row = y * RIPPLE_GRID_W;\n        a = &WaveBGRippleGrid[row];\n        b = a + 1;\n'),
            ('        a = &WaveBGRippleGrid[x];\n        b = a + RIPPLE_GRID_W;\n',
             '        col = x + RIPPLE_GRID_W;\n'
             '        a = &WaveBGRippleGrid[x];\n'
             '        b = &WaveBGRippleGrid[col];\n')],
 'd2racc': [('    WaveCell* b;\n    PAD_STACK(8);\n', '    WaveCell* b;\n    s32 col;\n    s32 row;\n'),
            ('        a = &WaveBGRippleGrid[y * RIPPLE_GRID_W];\n        b = a + 1;\n',
             '        row = y * RIPPLE_GRID_W;\n        a = &WaveBGRippleGrid[row];\n        b = a + 1;\n'),
            ('        a = &WaveBGRippleGrid[x];\n        b = a + RIPPLE_GRID_W;\n',
             '        a = &WaveBGRippleGrid[x];\n        col = RIPPLE_GRID_W;\n        b = a + col;\n')],
 'd2rbca': [('    WaveCell* b;\n    PAD_STACK(8);\n', '    WaveCell* b;\n    s32 col;\n    s32 row;\n'),
            ('        a = &WaveBGRippleGrid[y * RIPPLE_GRID_W];\n        b = a + 1;\n',
             '        row = y * RIPPLE_GRID_W;\n'
             '        a = &WaveBGRippleGrid[row];\n'
             '        b = &WaveBGRippleGrid[row + 1];\n'),
            ('        a = &WaveBGRippleGrid[x];\n        b = a + RIPPLE_GRID_W;\n',
             '        col = x;\n        a = &WaveBGRippleGrid[col];\n        b = a + RIPPLE_GRID_W;\n')],
 'd2rbcb': [('    WaveCell* b;\n    PAD_STACK(8);\n', '    WaveCell* b;\n    s32 col;\n    s32 row;\n'),
            ('        a = &WaveBGRippleGrid[y * RIPPLE_GRID_W];\n        b = a + 1;\n',
             '        row = y * RIPPLE_GRID_W;\n'
             '        a = &WaveBGRippleGrid[row];\n'
             '        b = &WaveBGRippleGrid[row + 1];\n'),
            ('        a = &WaveBGRippleGrid[x];\n        b = a + RIPPLE_GRID_W;\n',
             '        col = x + RIPPLE_GRID_W;\n'
             '        a = &WaveBGRippleGrid[x];\n'
             '        b = &WaveBGRippleGrid[col];\n')],
 'd2rbcc': [('    WaveCell* b;\n    PAD_STACK(8);\n', '    WaveCell* b;\n    s32 col;\n    s32 row;\n'),
            ('        a = &WaveBGRippleGrid[y * RIPPLE_GRID_W];\n        b = a + 1;\n',
             '        row = y * RIPPLE_GRID_W;\n'
             '        a = &WaveBGRippleGrid[row];\n'
             '        b = &WaveBGRippleGrid[row + 1];\n'),
            ('        a = &WaveBGRippleGrid[x];\n        b = a + RIPPLE_GRID_W;\n',
             '        a = &WaveBGRippleGrid[x];\n        col = RIPPLE_GRID_W;\n        b = a + col;\n')],
 'row_idx': [('        a = &WaveBGRippleGrid[y * RIPPLE_GRID_W];\n'
              '        b = a + 1;\n'
              '        for (x = 1; x < RIPPLE_GRID_W; x++) {\n'
              '            s32 spread;\n'
              '            s32 average;\n'
              '\n'
              '            spread = (b->height - a->height) >> 5;\n'
              '            average = (b->height + a->height) >> 9;\n'
              '            a->velocity += spread - average;\n'
              '            b->velocity -= spread + average;\n'
              '            a = b;\n'
              '            b++;\n'
              '        }\n',
              '        for (x = 1; x < RIPPLE_GRID_W; x++) {\n'
              '            s32 spread;\n'
              '            s32 average;\n'
              '\n'
              '            spread = (WaveBGRippleGrid[y * RIPPLE_GRID_W + x].height - WaveBGRippleGrid[y * '
              'RIPPLE_GRID_W + x - 1].height) >> 5;\n'
              '            average = (WaveBGRippleGrid[y * RIPPLE_GRID_W + x].height + WaveBGRippleGrid[y * '
              'RIPPLE_GRID_W + x - 1].height) >> 9;\n'
              '            WaveBGRippleGrid[y * RIPPLE_GRID_W + x - 1].velocity += spread - average;\n'
              '            WaveBGRippleGrid[y * RIPPLE_GRID_W + x].velocity -= spread + average;\n'
              '        }\n')],
 'row_ab_in_body': [('        a = &WaveBGRippleGrid[y * RIPPLE_GRID_W];\n'
                     '        b = a + 1;\n'
                     '        for (x = 1; x < RIPPLE_GRID_W; x++) {\n'
                     '            s32 spread;\n'
                     '            s32 average;\n'
                     '\n'
                     '            spread = (b->height - a->height) >> 5;\n'
                     '            average = (b->height + a->height) >> 9;\n'
                     '            a->velocity += spread - average;\n'
                     '            b->velocity -= spread + average;\n'
                     '            a = b;\n'
                     '            b++;\n'
                     '        }\n',
                     '        for (x = 1; x < RIPPLE_GRID_W; x++) {\n'
                     '            s32 spread;\n'
                     '            s32 average;\n'
                     '\n'
                     '            a = &WaveBGRippleGrid[y * RIPPLE_GRID_W + x - 1];\n'
                     '            b = &WaveBGRippleGrid[y * RIPPLE_GRID_W + x];\n'
                     '            spread = (b->height - a->height) >> 5;\n'
                     '            average = (b->height + a->height) >> 9;\n'
                     '            a->velocity += spread - average;\n'
                     '            b->velocity -= spread + average;\n'
                     '        }\n')],
 'row_a_idx_b_step': [('        a = &WaveBGRippleGrid[y * RIPPLE_GRID_W];\n'
                       '        b = a + 1;\n'
                       '        for (x = 1; x < RIPPLE_GRID_W; x++) {\n'
                       '            s32 spread;\n'
                       '            s32 average;\n'
                       '\n'
                       '            spread = (b->height - a->height) >> 5;\n'
                       '            average = (b->height + a->height) >> 9;\n'
                       '            a->velocity += spread - average;\n'
                       '            b->velocity -= spread + average;\n'
                       '            a = b;\n'
                       '            b++;\n'
                       '        }\n',
                       '        a = &WaveBGRippleGrid[y * RIPPLE_GRID_W];\n'
                       '        for (x = 1; x < RIPPLE_GRID_W; x++) {\n'
                       '            s32 spread;\n'
                       '            s32 average;\n'
                       '\n'
                       '            b = &a[1];\n'
                       '            spread = (b->height - a->height) >> 5;\n'
                       '            average = (b->height + a->height) >> 9;\n'
                       '            a->velocity += spread - average;\n'
                       '            b->velocity -= spread + average;\n'
                       '            a = b;\n'
                       '        }\n')],
 'col_idx': [('        a = &WaveBGRippleGrid[x];\n'
              '        b = a + RIPPLE_GRID_W;\n'
              '        for (y = 1; y < RIPPLE_GRID_H; y++) {\n'
              '            s32 spread;\n'
              '            s32 average;\n'
              '\n'
              '            spread = (b->height - a->height) >> 5;\n'
              '            average = (b->height + a->height) >> 9;\n'
              '            a->velocity += spread - average;\n'
              '            b->velocity -= spread + average;\n'
              '            a = b;\n'
              '            b += RIPPLE_GRID_W;\n'
              '        }\n',
              '        for (y = 1; y < RIPPLE_GRID_H; y++) {\n'
              '            s32 spread;\n'
              '            s32 average;\n'
              '\n'
              '            spread = (WaveBGRippleGrid[y * RIPPLE_GRID_W + x].height - WaveBGRippleGrid[(y - 1) * '
              'RIPPLE_GRID_W + x].height) >> 5;\n'
              '            average = (WaveBGRippleGrid[y * RIPPLE_GRID_W + x].height + WaveBGRippleGrid[(y - 1) * '
              'RIPPLE_GRID_W + x].height) >> 9;\n'
              '            WaveBGRippleGrid[(y - 1) * RIPPLE_GRID_W + x].velocity += spread - average;\n'
              '            WaveBGRippleGrid[y * RIPPLE_GRID_W + x].velocity -= spread + average;\n'
              '        }\n')],
 'col_ab_in_body': [('        a = &WaveBGRippleGrid[x];\n'
                     '        b = a + RIPPLE_GRID_W;\n'
                     '        for (y = 1; y < RIPPLE_GRID_H; y++) {\n'
                     '            s32 spread;\n'
                     '            s32 average;\n'
                     '\n'
                     '            spread = (b->height - a->height) >> 5;\n'
                     '            average = (b->height + a->height) >> 9;\n'
                     '            a->velocity += spread - average;\n'
                     '            b->velocity -= spread + average;\n'
                     '            a = b;\n'
                     '            b += RIPPLE_GRID_W;\n'
                     '        }\n',
                     '        for (y = 1; y < RIPPLE_GRID_H; y++) {\n'
                     '            s32 spread;\n'
                     '            s32 average;\n'
                     '\n'
                     '            a = &WaveBGRippleGrid[(y - 1) * RIPPLE_GRID_W + x];\n'
                     '            b = &WaveBGRippleGrid[y * RIPPLE_GRID_W + x];\n'
                     '            spread = (b->height - a->height) >> 5;\n'
                     '            average = (b->height + a->height) >> 9;\n'
                     '            a->velocity += spread - average;\n'
                     '            b->velocity -= spread + average;\n'
                     '        }\n')],
 'both_idx': [('        a = &WaveBGRippleGrid[y * RIPPLE_GRID_W];\n'
               '        b = a + 1;\n'
               '        for (x = 1; x < RIPPLE_GRID_W; x++) {\n'
               '            s32 spread;\n'
               '            s32 average;\n'
               '\n'
               '            spread = (b->height - a->height) >> 5;\n'
               '            average = (b->height + a->height) >> 9;\n'
               '            a->velocity += spread - average;\n'
               '            b->velocity -= spread + average;\n'
               '            a = b;\n'
               '            b++;\n'
               '        }\n',
               '        for (x = 1; x < RIPPLE_GRID_W; x++) {\n'
               '            s32 spread;\n'
               '            s32 average;\n'
               '\n'
               '            spread = (WaveBGRippleGrid[y * RIPPLE_GRID_W + x].height - WaveBGRippleGrid[y * '
               'RIPPLE_GRID_W + x - 1].height) >> 5;\n'
               '            average = (WaveBGRippleGrid[y * RIPPLE_GRID_W + x].height + WaveBGRippleGrid[y * '
               'RIPPLE_GRID_W + x - 1].height) >> 9;\n'
               '            WaveBGRippleGrid[y * RIPPLE_GRID_W + x - 1].velocity += spread - average;\n'
               '            WaveBGRippleGrid[y * RIPPLE_GRID_W + x].velocity -= spread + average;\n'
               '        }\n'),
              ('        a = &WaveBGRippleGrid[x];\n'
               '        b = a + RIPPLE_GRID_W;\n'
               '        for (y = 1; y < RIPPLE_GRID_H; y++) {\n'
               '            s32 spread;\n'
               '            s32 average;\n'
               '\n'
               '            spread = (b->height - a->height) >> 5;\n'
               '            average = (b->height + a->height) >> 9;\n'
               '            a->velocity += spread - average;\n'
               '            b->velocity -= spread + average;\n'
               '            a = b;\n'
               '            b += RIPPLE_GRID_W;\n'
               '        }\n',
               '        for (y = 1; y < RIPPLE_GRID_H; y++) {\n'
               '            s32 spread;\n'
               '            s32 average;\n'
               '\n'
               '            spread = (WaveBGRippleGrid[y * RIPPLE_GRID_W + x].height - WaveBGRippleGrid[(y - 1) * '
               'RIPPLE_GRID_W + x].height) >> 5;\n'
               '            average = (WaveBGRippleGrid[y * RIPPLE_GRID_W + x].height + WaveBGRippleGrid[(y - 1) * '
               'RIPPLE_GRID_W + x].height) >> 9;\n'
               '            WaveBGRippleGrid[(y - 1) * RIPPLE_GRID_W + x].velocity += spread - average;\n'
               '            WaveBGRippleGrid[y * RIPPLE_GRID_W + x].velocity -= spread + average;\n'
               '        }\n')],
 'both_ab_in_body': [('        a = &WaveBGRippleGrid[y * RIPPLE_GRID_W];\n'
                      '        b = a + 1;\n'
                      '        for (x = 1; x < RIPPLE_GRID_W; x++) {\n'
                      '            s32 spread;\n'
                      '            s32 average;\n'
                      '\n'
                      '            spread = (b->height - a->height) >> 5;\n'
                      '            average = (b->height + a->height) >> 9;\n'
                      '            a->velocity += spread - average;\n'
                      '            b->velocity -= spread + average;\n'
                      '            a = b;\n'
                      '            b++;\n'
                      '        }\n',
                      '        for (x = 1; x < RIPPLE_GRID_W; x++) {\n'
                      '            s32 spread;\n'
                      '            s32 average;\n'
                      '\n'
                      '            a = &WaveBGRippleGrid[y * RIPPLE_GRID_W + x - 1];\n'
                      '            b = &WaveBGRippleGrid[y * RIPPLE_GRID_W + x];\n'
                      '            spread = (b->height - a->height) >> 5;\n'
                      '            average = (b->height + a->height) >> 9;\n'
                      '            a->velocity += spread - average;\n'
                      '            b->velocity -= spread + average;\n'
                      '        }\n'),
                     ('        a = &WaveBGRippleGrid[x];\n'
                      '        b = a + RIPPLE_GRID_W;\n'
                      '        for (y = 1; y < RIPPLE_GRID_H; y++) {\n'
                      '            s32 spread;\n'
                      '            s32 average;\n'
                      '\n'
                      '            spread = (b->height - a->height) >> 5;\n'
                      '            average = (b->height + a->height) >> 9;\n'
                      '            a->velocity += spread - average;\n'
                      '            b->velocity -= spread + average;\n'
                      '            a = b;\n'
                      '            b += RIPPLE_GRID_W;\n'
                      '        }\n',
                      '        for (y = 1; y < RIPPLE_GRID_H; y++) {\n'
                      '            s32 spread;\n'
                      '            s32 average;\n'
                      '\n'
                      '            a = &WaveBGRippleGrid[(y - 1) * RIPPLE_GRID_W + x];\n'
                      '            b = &WaveBGRippleGrid[y * RIPPLE_GRID_W + x];\n'
                      '            spread = (b->height - a->height) >> 5;\n'
                      '            average = (b->height + a->height) >> 9;\n'
                      '            a->velocity += spread - average;\n'
                      '            b->velocity -= spread + average;\n'
                      '        }\n')],
 'rowidx_colab': [('        a = &WaveBGRippleGrid[y * RIPPLE_GRID_W];\n'
                   '        b = a + 1;\n'
                   '        for (x = 1; x < RIPPLE_GRID_W; x++) {\n'
                   '            s32 spread;\n'
                   '            s32 average;\n'
                   '\n'
                   '            spread = (b->height - a->height) >> 5;\n'
                   '            average = (b->height + a->height) >> 9;\n'
                   '            a->velocity += spread - average;\n'
                   '            b->velocity -= spread + average;\n'
                   '            a = b;\n'
                   '            b++;\n'
                   '        }\n',
                   '        for (x = 1; x < RIPPLE_GRID_W; x++) {\n'
                   '            s32 spread;\n'
                   '            s32 average;\n'
                   '\n'
                   '            spread = (WaveBGRippleGrid[y * RIPPLE_GRID_W + x].height - WaveBGRippleGrid[y * '
                   'RIPPLE_GRID_W + x - 1].height) >> 5;\n'
                   '            average = (WaveBGRippleGrid[y * RIPPLE_GRID_W + x].height + WaveBGRippleGrid[y * '
                   'RIPPLE_GRID_W + x - 1].height) >> 9;\n'
                   '            WaveBGRippleGrid[y * RIPPLE_GRID_W + x - 1].velocity += spread - average;\n'
                   '            WaveBGRippleGrid[y * RIPPLE_GRID_W + x].velocity -= spread + average;\n'
                   '        }\n'),
                  ('        a = &WaveBGRippleGrid[x];\n'
                   '        b = a + RIPPLE_GRID_W;\n'
                   '        for (y = 1; y < RIPPLE_GRID_H; y++) {\n'
                   '            s32 spread;\n'
                   '            s32 average;\n'
                   '\n'
                   '            spread = (b->height - a->height) >> 5;\n'
                   '            average = (b->height + a->height) >> 9;\n'
                   '            a->velocity += spread - average;\n'
                   '            b->velocity -= spread + average;\n'
                   '            a = b;\n'
                   '            b += RIPPLE_GRID_W;\n'
                   '        }\n',
                   '        for (y = 1; y < RIPPLE_GRID_H; y++) {\n'
                   '            s32 spread;\n'
                   '            s32 average;\n'
                   '\n'
                   '            a = &WaveBGRippleGrid[(y - 1) * RIPPLE_GRID_W + x];\n'
                   '            b = &WaveBGRippleGrid[y * RIPPLE_GRID_W + x];\n'
                   '            spread = (b->height - a->height) >> 5;\n'
                   '            average = (b->height + a->height) >> 9;\n'
                   '            a->velocity += spread - average;\n'
                   '            b->velocity -= spread + average;\n'
                   '        }\n')],
 'rowab_colidx': [('        a = &WaveBGRippleGrid[y * RIPPLE_GRID_W];\n'
                   '        b = a + 1;\n'
                   '        for (x = 1; x < RIPPLE_GRID_W; x++) {\n'
                   '            s32 spread;\n'
                   '            s32 average;\n'
                   '\n'
                   '            spread = (b->height - a->height) >> 5;\n'
                   '            average = (b->height + a->height) >> 9;\n'
                   '            a->velocity += spread - average;\n'
                   '            b->velocity -= spread + average;\n'
                   '            a = b;\n'
                   '            b++;\n'
                   '        }\n',
                   '        for (x = 1; x < RIPPLE_GRID_W; x++) {\n'
                   '            s32 spread;\n'
                   '            s32 average;\n'
                   '\n'
                   '            a = &WaveBGRippleGrid[y * RIPPLE_GRID_W + x - 1];\n'
                   '            b = &WaveBGRippleGrid[y * RIPPLE_GRID_W + x];\n'
                   '            spread = (b->height - a->height) >> 5;\n'
                   '            average = (b->height + a->height) >> 9;\n'
                   '            a->velocity += spread - average;\n'
                   '            b->velocity -= spread + average;\n'
                   '        }\n'),
                  ('        a = &WaveBGRippleGrid[x];\n'
                   '        b = a + RIPPLE_GRID_W;\n'
                   '        for (y = 1; y < RIPPLE_GRID_H; y++) {\n'
                   '            s32 spread;\n'
                   '            s32 average;\n'
                   '\n'
                   '            spread = (b->height - a->height) >> 5;\n'
                   '            average = (b->height + a->height) >> 9;\n'
                   '            a->velocity += spread - average;\n'
                   '            b->velocity -= spread + average;\n'
                   '            a = b;\n'
                   '            b += RIPPLE_GRID_W;\n'
                   '        }\n',
                   '        for (y = 1; y < RIPPLE_GRID_H; y++) {\n'
                   '            s32 spread;\n'
                   '            s32 average;\n'
                   '\n'
                   '            spread = (WaveBGRippleGrid[y * RIPPLE_GRID_W + x].height - WaveBGRippleGrid[(y - 1) * '
                   'RIPPLE_GRID_W + x].height) >> 5;\n'
                   '            average = (WaveBGRippleGrid[y * RIPPLE_GRID_W + x].height + WaveBGRippleGrid[(y - 1) * '
                   'RIPPLE_GRID_W + x].height) >> 9;\n'
                   '            WaveBGRippleGrid[(y - 1) * RIPPLE_GRID_W + x].velocity += spread - average;\n'
                   '            WaveBGRippleGrid[y * RIPPLE_GRID_W + x].velocity -= spread + average;\n'
                   '        }\n')],
 'ij_shift': [('        a = &WaveBGRippleGrid[i * RIPPLE_GRID_W];\n        b = a + 1;\n',
               '        a = &WaveBGRippleGrid[i << 7];\n        b = a + 1;\n')],
 'ij_plus_shift': [('        a = &WaveBGRippleGrid[i * RIPPLE_GRID_W];\n        b = a + 1;\n',
                    '        a = WaveBGRippleGrid + (i << 7);\n        b = a + 1;\n')],
 'ij_plus': [('        a = &WaveBGRippleGrid[i * RIPPLE_GRID_W];\n        b = a + 1;\n',
              '        a = WaveBGRippleGrid + i * RIPPLE_GRID_W;\n        b = a + 1;\n')],
 'ij_b_first': [('        a = &WaveBGRippleGrid[i * RIPPLE_GRID_W];\n        b = a + 1;\n',
                 '        b = &WaveBGRippleGrid[i * RIPPLE_GRID_W + 1];\n        a = b - 1;\n')],
 'ij_both_idx': [('        a = &WaveBGRippleGrid[i * RIPPLE_GRID_W];\n        b = a + 1;\n',
                  '        a = &WaveBGRippleGrid[i * RIPPLE_GRID_W];\n'
                  '        b = &WaveBGRippleGrid[i * RIPPLE_GRID_W + 1];\n')],
 'ij_both_idx_shift': [('        a = &WaveBGRippleGrid[i * RIPPLE_GRID_W];\n        b = a + 1;\n',
                        '        a = &WaveBGRippleGrid[(i << 7)];\n        b = &WaveBGRippleGrid[(i << 7) + 1];\n')],
 'ij_col_plus': [('        a = &WaveBGRippleGrid[i];\n        b = a + RIPPLE_GRID_W;\n',
                  '        a = WaveBGRippleGrid + i;\n        b = a + RIPPLE_GRID_W;\n')],
 'ij_col_both_idx': [('        a = &WaveBGRippleGrid[i];\n        b = a + RIPPLE_GRID_W;\n',
                      '        a = &WaveBGRippleGrid[i];\n        b = &WaveBGRippleGrid[i + RIPPLE_GRID_W];\n')],
 'ij_col_b_ab': [('            a = b;\n            b += RIPPLE_GRID_W;\n',
                  '            a += RIPPLE_GRID_W;\n            b += RIPPLE_GRID_W;\n')],
 'ij_decl_ab': [('    s32 i;\n    s32 j;\n    WaveCell* a;\n    WaveCell* b;\n',
                 '    WaveCell* a;\n    WaveCell* b;\n    s32 i;\n    s32 j;\n')],
 'ij_decl_ji': [('    s32 i;\n    s32 j;\n', '    s32 j;\n    s32 i;\n')],
 'ij_inner_decl_top': [('            s32 spread;\n            s32 average;\n\n', ''),
                       ('    PAD_STACK(8);\n', '    s32 spread;\n    s32 average;\n    PAD_STACK(8);\n')]}

TRIED = {'swapnames': "2026-12-04: 27/0 against the source's 30/0; seeded from an earlier agent's scratch file",
 'b_first': "2026-12-04: 121/2 against the source's 30/0; seeded from an earlier agent's scratch file",
 'a_b_index': "2026-12-04: 171/5 against the source's 30/0; seeded from an earlier agent's scratch file",
 'a_ptr_plus': "2026-12-04: 30/0 against the source's 30/0; seeded from an earlier agent's scratch file",
 'y_le': "2026-12-04: 31/2 against the source's 30/0; seeded from an earlier agent's scratch file",
 'x_le': "2026-12-04: 32/4 against the source's 30/0; seeded from an earlier agent's scratch file",
 'colswap': "2026-12-04: 38/0 against the source's 30/0; seeded from an earlier agent's scratch file",
 'bothswap': "2026-12-04: 41/0 against the source's 30/0; seeded from an earlier agent's scratch file",
 'ij_rows': "2026-12-04: 128/0 against the source's 30/0; seeded from an earlier agent's scratch file",
 'ij_cols': "2026-12-04: 213/0 against the source's 30/0; seeded from an earlier agent's scratch file",
 'ij_cols_first': "2026-12-04: 128/0 against the source's 30/0; seeded from an earlier agent's scratch file",
 'b_amp': "2026-12-04: 30/0 against the source's 30/0; seeded from an earlier agent's scratch file",
 'b_plus1': "2026-12-04: 30/0 against the source's 30/0; seeded from an earlier agent's scratch file",
 'b_pre': "2026-12-04: 229/189 against the source's 27/0",
 'a_from_b': "2026-12-04: 198/48 against the source's 27/0",
 'a_two': "2026-12-04: 171/2 against the source's 30/0; seeded from an earlier agent's scratch file",
 'row_hdr': "2026-12-04: 204/151 against the source's 30/0; seeded from an earlier agent's scratch file",
 'row_hdr2': "2026-12-04: 204/152 against the source's 30/0; seeded from an earlier agent's scratch file",
 'top_sa': "2026-12-04: 61/0 against the source's 30/0; seeded from an earlier agent's scratch file",
 'top_as': "2026-12-04: 65/0 against the source's 30/0; seeded from an earlier agent's scratch file",
 'top_first': "2026-12-04: 61/0 against the source's 30/0; seeded from an earlier agent's scratch file",
 'no pad': "2026-12-04: 34/4 against the source's 30/0; seeded from an earlier agent's scratch file",
 'plus': "2026-12-04: 30/0 against the source's 30/0; seeded from an earlier agent's scratch file",
 'shift': "2026-12-04: 120/0 against the source's 30/0; seeded from an earlier agent's scratch file",
 'x outer decl': "2026-12-04: 41/0 against the source's 30/0; seeded from an earlier agent's scratch file",
 'step in body': "2026-12-04: 400/77 against the source's 30/0; seeded from an earlier agent's scratch file",
 'step in body 1, no pad': "2026-12-04: 202/31 against the source's 30/0; seeded from an earlier agent's scratch file",
 'wh_cols': "2026-12-04: 40/10 against the source's 30/0; seeded from an earlier agent's scratch file",
 'wh_rows': "2026-12-04: 132/10 against the source's 30/0; seeded from an earlier agent's scratch file",
 'pad_only_locals': "2026-12-04: 30/0 against the source's 30/0; seeded from an earlier agent's scratch file",
 'a': "2026-12-04: 208/116 against the source's 30/0; seeded from an earlier agent's scratch file",
 'b': "2026-12-04: 190/48 against the source's 30/0; seeded from an earlier agent's scratch file",
 'c': "2026-12-04: 235/107 against the source's 30/0; seeded from an earlier agent's scratch file",
 'e': "2026-12-04: 79/42 against the source's 30/0; seeded from an earlier agent's scratch file",
 'row_local': "2026-12-04: 120/0 against the source's 30/0; seeded from an earlier agent's scratch file",
 'row_local_pad8': "2026-12-04: 124/4 against the source's 30/0; seeded from an earlier agent's scratch file",
 'cell_based': "2026-12-04: 30/0 against the source's 30/0; seeded from an earlier agent's scratch file",
 'cell_based2': "2026-12-04: 30/0 against the source's 30/0; seeded from an earlier agent's scratch file",
 'd1raca': "2026-12-04: 120/0 against the source's 30/0; seeded from an earlier agent's scratch file",
 'd1racb': "2026-12-04: 127/3 against the source's 30/0; seeded from an earlier agent's scratch file",
 'd1racc': "2026-12-04: 120/0 against the source's 30/0; seeded from an earlier agent's scratch file",
 'd1rbca': "2026-12-04: 171/7 against the source's 30/0; seeded from an earlier agent's scratch file",
 'd1rbcb': "2026-12-04: 178/10 against the source's 30/0; seeded from an earlier agent's scratch file",
 'd1rbcc': "2026-12-04: 171/7 against the source's 30/0; seeded from an earlier agent's scratch file",
 'd2raca': "2026-12-04: 120/0 against the source's 30/0; seeded from an earlier agent's scratch file",
 'd2racb': "2026-12-04: 127/3 against the source's 30/0; seeded from an earlier agent's scratch file",
 'd2racc': "2026-12-04: 120/0 against the source's 30/0; seeded from an earlier agent's scratch file",
 'd2rbca': "2026-12-04: 171/7 against the source's 30/0; seeded from an earlier agent's scratch file",
 'd2rbcb': "2026-12-04: 178/10 against the source's 30/0; seeded from an earlier agent's scratch file",
 'd2rbcc': "2026-12-04: 171/7 against the source's 30/0; seeded from an earlier agent's scratch file",
 'row_idx': "2026-12-04: 205/164 against the source's 30/0",
 'row_ab_in_body': "2026-12-04: 301/307 against the source's 30/0",
 'row_a_idx_b_step': "2026-12-04: 72/33 against the source's 30/0",
 'col_idx': "2026-12-04: 383/181 against the source's 30/0",
 'col_ab_in_body': "2026-12-04: 547/357 against the source's 30/0",
 'both_idx': "2026-12-04: 366/340 against the source's 30/0",
 'both_ab_in_body': "2026-12-04: 613/687 against the source's 30/0",
 'rowidx_colab': "2026-12-04: 405/515 against the source's 30/0",
 'rowab_colidx': "2026-12-04: 580/503 against the source's 30/0",
 'ij_shift': "2026-12-04: 124/0 against the source's 27/0",
 'ij_plus_shift': "2026-12-04: 124/0 against the source's 27/0",
 'ij_plus': "2026-12-04: 27/0 against the source's 27/0",
 'ij_b_first': "2026-12-04: 125/2 against the source's 27/0",
 'ij_both_idx': "2026-12-04: 168/5 against the source's 27/0",
 'ij_both_idx_shift': "2026-12-04: 241/5 against the source's 27/0",
 'ij_col_plus': "2026-12-04: 27/0 against the source's 27/0",
 'ij_col_both_idx': "2026-12-04: 34/3 against the source's 27/0",
 'ij_col_b_ab': "2026-12-04: 192/48 against the source's 27/0",
 'ij_decl_ab': "2026-12-04: 112/0 against the source's 27/0",
 'ij_decl_ji': "2026-12-04: 38/0 against the source's 27/0",
 'ij_inner_decl_top': "2026-12-04: 27/0 against the source's 27/0"}
