# Spellings tried on wave:UpdateOceanRippleSim, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'sum_first': [('        for (x = 1; x < 64; x++) {\n            COUPLE_WAVE_CELLS(prev, cur, 5, 9);',
                '        for (x = 1; x < 64; x++) {\n'
                '            {\n'
                '                s32 sum = (cur->height + prev->height) >> 9;\n'
                '                s32 diff = (cur->height - prev->height) >> 5;\n'
                '                prev->velocity += diff - sum;\n'
                '                cur->velocity -= diff + sum;\n'
                '            }')],
 'b_first': [('        for (x = 1; x < 64; x++) {\n            COUPLE_WAVE_CELLS(prev, cur, 5, 9);',
              '        for (x = 1; x < 64; x++) {\n'
              '            {\n'
              '                s32 diff = (cur->height - prev->height) >> 5;\n'
              '                s32 sum = (cur->height + prev->height) >> 9;\n'
              '                cur->velocity -= diff + sum;\n'
              '                prev->velocity += diff - sum;\n'
              '            }')],
 'sum_ops_swapped': [('        for (x = 1; x < 64; x++) {\n            COUPLE_WAVE_CELLS(prev, cur, 5, 9);',
                      '        for (x = 1; x < 64; x++) {\n'
                      '            {\n'
                      '                s32 diff = (cur->height - prev->height) >> 5;\n'
                      '                s32 sum = (prev->height + cur->height) >> 9;\n'
                      '                prev->velocity += diff - sum;\n'
                      '                cur->velocity -= diff + sum;\n'
                      '            }')],
 'sum_plus_diff': [('        for (x = 1; x < 64; x++) {\n            COUPLE_WAVE_CELLS(prev, cur, 5, 9);',
                    '        for (x = 1; x < 64; x++) {\n'
                    '            {\n'
                    '                s32 diff = (cur->height - prev->height) >> 5;\n'
                    '                s32 sum = (cur->height + prev->height) >> 9;\n'
                    '                prev->velocity += diff - sum;\n'
                    '                cur->velocity -= sum + diff;\n'
                    '            }')],
 'neg_form': [('        for (x = 1; x < 64; x++) {\n            COUPLE_WAVE_CELLS(prev, cur, 5, 9);',
               '        for (x = 1; x < 64; x++) {\n'
               '            {\n'
               '                s32 diff = (cur->height - prev->height) >> 5;\n'
               '                s32 sum = (cur->height + prev->height) >> 9;\n'
               '                prev->velocity += diff - sum;\n'
               '                cur->velocity += -diff - sum;\n'
               '            }')],
 'from0': [('        for (x = 1; x < 64; x++) {\n'
            '            COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
            '            prev = cur;\n'
            '            cur++;\n'
            '        }',
            '        for (x = 0; x < 63; x++) {\n'
            '            COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
            '            prev = cur;\n'
            '            cur++;\n'
            '        }')],
 'count_down': [('        for (x = 1; x < 64; x++) {\n'
                 '            COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                 '            prev = cur;\n'
                 '            cur++;\n'
                 '        }',
                 '        for (x = 63; x > 0; x--) {\n'
                 '            COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                 '            prev = cur;\n'
                 '            cur++;\n'
                 '        }')],
 'count_down2': [('        for (x = 1; x < 64; x++) {\n'
                  '            COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                  '            prev = cur;\n'
                  '            cur++;\n'
                  '        }',
                  '        for (x = 63; x != 0; x--) {\n'
                  '            COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                  '            prev = cur;\n'
                  '            cur++;\n'
                  '        }')],
 'le63': [('        for (x = 1; x < 64; x++) {\n'
           '            COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
           '            prev = cur;\n'
           '            cur++;\n'
           '        }',
           '        for (x = 1; x <= 63; x++) {\n'
           '            COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
           '            prev = cur;\n'
           '            cur++;\n'
           '        }')],
 'while': [('        for (x = 1; x < 64; x++) {\n'
            '            COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
            '            prev = cur;\n'
            '            cur++;\n'
            '        }',
            '        x = 1;\n'
            '        while (x < 64) {\n'
            '            COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
            '            prev = cur;\n'
            '            cur++;\n'
            '            x++;\n'
            '        }')],
 'inc_first': [('        for (x = 1; x < 64; x++) {\n'
                '            COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                '            prev = cur;\n'
                '            cur++;\n'
                '        }',
                '        for (x = 1; x < 64; x++) {\n'
                '            COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                '            cur++;\n'
                '            prev = cur - 1;\n'
                '        }')],
 'prev_plus1': [('        for (x = 1; x < 64; x++) {\n'
                 '            COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                 '            prev = cur;\n'
                 '            cur++;\n'
                 '        }',
                 '        for (x = 1; x < 64; x++) {\n'
                 '            COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                 '            prev++;\n'
                 '            cur = prev + 1;\n'
                 '        }')],
 'both_inc': [('        for (x = 1; x < 64; x++) {\n'
               '            COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
               '            prev = cur;\n'
               '            cur++;\n'
               '        }',
               '        for (x = 1; x < 64; x++) {\n'
               '            COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
               '            prev++;\n'
               '            cur++;\n'
               '        }')],
 'cur_then_prev': [('        for (x = 1; x < 64; x++) {\n'
                    '            COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                    '            prev = cur;\n'
                    '            cur++;\n'
                    '        }',
                    '        for (x = 1; x < 64; x++) {\n'
                    '            COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                    '            cur++;\n'
                    '            prev++;\n'
                    '        }')],
 'cell_wrap': [('        cur = &OceanSim.grid[((i + 64) & 0x7F) << 6];\n        COUPLE_WAVE_CELLS(prev, cur, 5, 9);',
                '        cell = &OceanSim.grid[((i + 64) & 0x7F) << 6];\n'
                '        COUPLE_WAVE_CELLS(prev, cell, 5, 9);')],
 'cell_wrap_both': [('        cur = &OceanSim.grid[((i + 64) & 0x7F) << 6];\n'
                     '        COUPLE_WAVE_CELLS(prev, cur, 5, 9);',
                     '        cell = &OceanSim.grid[((i + 64) & 0x7F) << 6];\n'
                     '        COUPLE_WAVE_CELLS(prev, cell, 5, 9);'),
                    ('        cur = &OceanSim.grid[i];\n        COUPLE_WAVE_CELLS(prev, cur, 5, 9);',
                     '        cell = &OceanSim.grid[i];\n        COUPLE_WAVE_CELLS(prev, cell, 5, 9);')],
 'cell_wrap_col': [('        cur = &OceanSim.grid[i];\n        COUPLE_WAVE_CELLS(prev, cur, 5, 9);',
                    '        cell = &OceanSim.grid[i];\n        COUPLE_WAVE_CELLS(prev, cell, 5, 9);')],
 'inline_wrap': [('        cur = &OceanSim.grid[((i + 64) & 0x7F) << 6];\n        COUPLE_WAVE_CELLS(prev, cur, 5, 9);',
                  '        COUPLE_WAVE_CELLS(prev, &OceanSim.grid[((i + 64) & 0x7F) << 6], 5, 9);')],
 'inline_wrap_both': [('        cur = &OceanSim.grid[((i + 64) & 0x7F) << 6];\n'
                       '        COUPLE_WAVE_CELLS(prev, cur, 5, 9);',
                       '        COUPLE_WAVE_CELLS(prev, &OceanSim.grid[((i + 64) & 0x7F) << 6], 5, 9);'),
                      ('        cur = &OceanSim.grid[i];\n        COUPLE_WAVE_CELLS(prev, cur, 5, 9);',
                       '        COUPLE_WAVE_CELLS(prev, &OceanSim.grid[i], 5, 9);')],
 'plus_grid': [('        cur = &OceanSim.grid[((i + 64) & 0x7F) << 6];\n        COUPLE_WAVE_CELLS(prev, cur, 5, 9);',
                '        cur = OceanSim.grid + (((i + 64) & 0x7F) << 6);\n'
                '        COUPLE_WAVE_CELLS(prev, cur, 5, 9);')],
 'mod': [('        cur = &OceanSim.grid[((i + 64) & 0x7F) << 6];\n        COUPLE_WAVE_CELLS(prev, cur, 5, 9);',
          '        cur = &OceanSim.grid[((i + 64) % 128) * 64];\n        COUPLE_WAVE_CELLS(prev, cur, 5, 9);')],
 'prev = cur++': [('        for (x = 1; x < 64; x++) {\n'
                   '            COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                   '            prev = cur;\n'
                   '            cur++;\n'
                   '        }\n',
                   '        for (x = 1; x < 64; x++) {\n'
                   '            COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                   '            prev = cur++;\n'
                   '        }\n')],
 'for incr': [('        for (x = 1; x < 64; x++) {\n'
               '            COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
               '            prev = cur;\n'
               '            cur++;\n'
               '        }\n',
               '        for (x = 1; x < 64; x++, prev++, cur++) {\n'
               '            COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
               '        }\n')],
 'for incr2': [('        for (x = 1; x < 64; x++) {\n'
                '            COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                '            prev = cur;\n'
                '            cur++;\n'
                '        }\n',
                '        for (x = 1; x < 64; x++, prev = cur, cur++) {\n'
                '            COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                '        }\n')],
 'cur = prev + 1': [('        for (x = 1; x < 64; x++) {\n'
                     '            COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                     '            prev = cur;\n'
                     '            cur++;\n'
                     '        }\n',
                     '        for (x = 1; x < 64; x++) {\n'
                     '            COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                     '            prev = cur;\n'
                     '            cur = prev + 1;\n'
                     '        }\n')],
 'index': [('        for (x = 1; x < 64; x++) {\n'
            '            COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
            '            prev = cur;\n'
            '            cur++;\n'
            '        }\n',
            '        for (x = 1; x < 64; x++) {\n'
            '            COUPLE_WAVE_CELLS(&prev[x - 1], &prev[x], 5, 9);\n'
            '        }\n'
            '        prev += 63;\n')],
 'mul64': [('prev = &OceanSim.grid[i << 6];', 'prev = &OceanSim.grid[i * 64];')],
 'mul64 both': [('prev = &OceanSim.grid[i << 6];', 'prev = &OceanSim.grid[i * 64];'),
                ('cur = &OceanSim.grid[((i + 64) & 0x7F) << 6];', 'cur = &OceanSim.grid[((i + 64) & 0x7F) * 64];')],
 'cur idx': [('        prev = &OceanSim.grid[i << 6];\n        cur = prev + 1;\n',
              '        prev = &OceanSim.grid[i << 6];\n        cur = &OceanSim.grid[(i << 6) + 1];\n')],
 'cur first': [('        prev = &OceanSim.grid[i << 6];\n        cur = prev + 1;\n',
                '        cur = &OceanSim.grid[(i << 6) + 1];\n        prev = cur - 1;\n')],
 '2d': [('        prev = &OceanSim.grid[i << 6];\n', '        prev = OceanSim.grid + (i << 6);\n')],
 'L1 0..127': [('        for (z = 1; z < 128; z++) {', '        for (z = 0; z < 127; z++) {')],
 'both': [('        for (x = 1; x < 64; x++) {', '        for (x = 0; x < 63; x++) {'),
          ('        for (z = 1; z < 128; z++) {', '        for (z = 0; z < 127; z++) {')],
 'row_cell_prev': [('        prev = &OceanSim.grid[i << 6];\n'
                    '        cur = prev + 1;\n'
                    '        for (x = 1; x < 64; x++) {\n'
                    '            COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                    '            prev = cur;\n'
                    '            cur++;\n'
                    '        }\n'
                    '        cur = &OceanSim.grid[((i + 64) & 0x7F) << 6];\n'
                    '        COUPLE_WAVE_CELLS(prev, cur, 5, 9);',
                    '        cell = &OceanSim.grid[i << 6];\n'
                    '        cur = cell + 1;\n'
                    '        for (x = 1; x < 64; x++) {\n'
                    '            COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n'
                    '            cell = cur;\n'
                    '            cur++;\n'
                    '        }\n'
                    '        cur = &OceanSim.grid[((i + 64) & 0x7F) << 6];\n'
                    '        COUPLE_WAVE_CELLS(cell, cur, 5, 9);')],
 'row_cell_cur': [('        prev = &OceanSim.grid[i << 6];\n'
                   '        cur = prev + 1;\n'
                   '        for (x = 1; x < 64; x++) {\n'
                   '            COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                   '            prev = cur;\n'
                   '            cur++;\n'
                   '        }\n'
                   '        cur = &OceanSim.grid[((i + 64) & 0x7F) << 6];\n'
                   '        COUPLE_WAVE_CELLS(prev, cur, 5, 9);',
                   '        prev = &OceanSim.grid[i << 6];\n'
                   '        cell = prev + 1;\n'
                   '        for (x = 1; x < 64; x++) {\n'
                   '            COUPLE_WAVE_CELLS(prev, cell, 5, 9);\n'
                   '            prev = cell;\n'
                   '            cell++;\n'
                   '        }\n'
                   '        cell = &OceanSim.grid[((i + 64) & 0x7F) << 6];\n'
                   '        COUPLE_WAVE_CELLS(prev, cell, 5, 9);')],
 'col_cell_prev': [('        prev = &OceanSim.grid[i];\n'
                    '        cur = prev + 64;\n'
                    '        for (z = 1; z < 128; z++) {\n'
                    '            COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                    '            prev = cur;\n'
                    '            cur += 64;\n'
                    '        }\n'
                    '        cur = &OceanSim.grid[i];\n'
                    '        COUPLE_WAVE_CELLS(prev, cur, 5, 9);',
                    '        cell = &OceanSim.grid[i];\n'
                    '        cur = cell + 64;\n'
                    '        for (z = 1; z < 128; z++) {\n'
                    '            COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n'
                    '            cell = cur;\n'
                    '            cur += 64;\n'
                    '        }\n'
                    '        cur = &OceanSim.grid[i];\n'
                    '        COUPLE_WAVE_CELLS(cell, cur, 5, 9);')],
 'col_cell_cur': [('        prev = &OceanSim.grid[i];\n'
                   '        cur = prev + 64;\n'
                   '        for (z = 1; z < 128; z++) {\n'
                   '            COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                   '            prev = cur;\n'
                   '            cur += 64;\n'
                   '        }\n'
                   '        cur = &OceanSim.grid[i];\n'
                   '        COUPLE_WAVE_CELLS(prev, cur, 5, 9);',
                   '        prev = &OceanSim.grid[i];\n'
                   '        cell = prev + 64;\n'
                   '        for (z = 1; z < 128; z++) {\n'
                   '            COUPLE_WAVE_CELLS(prev, cell, 5, 9);\n'
                   '            prev = cell;\n'
                   '            cell += 64;\n'
                   '        }\n'
                   '        cell = &OceanSim.grid[i];\n'
                   '        COUPLE_WAVE_CELLS(prev, cell, 5, 9);')],
 'decay_prev': [('    for (cell = &OceanSim.grid[0x2000 - 1]; cell >= OceanSim.grid; cell--) {\n'
                 '        cell->height += (cell->velocity * 0x2AA) >> 10;\n'
                 '        cell->velocity -= cell->velocity >> 8;\n'
                 '    }',
                 '    for (prev = &OceanSim.grid[0x2000 - 1]; prev >= OceanSim.grid; prev--) {\n'
                 '        prev->height += (prev->velocity * 0x2AA) >> 10;\n'
                 '        prev->velocity -= prev->velocity >> 8;\n'
                 '    }')],
 'decay_cur': [('    for (cell = &OceanSim.grid[0x2000 - 1]; cell >= OceanSim.grid; cell--) {\n'
                '        cell->height += (cell->velocity * 0x2AA) >> 10;\n'
                '        cell->velocity -= cell->velocity >> 8;\n'
                '    }',
                '    for (cur = &OceanSim.grid[0x2000 - 1]; cur >= OceanSim.grid; cur--) {\n'
                '        cur->height += (cur->velocity * 0x2AA) >> 10;\n'
                '        cur->velocity -= cur->velocity >> 8;\n'
                '    }')],
 'row_z': [('        prev = &OceanSim.grid[i << 6];\n'
            '        cur = prev + 1;\n'
            '        for (x = 1; x < 64; x++) {\n'
            '            COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
            '            prev = cur;\n'
            '            cur++;\n'
            '        }\n'
            '        cur = &OceanSim.grid[((i + 64) & 0x7F) << 6];\n'
            '        COUPLE_WAVE_CELLS(prev, cur, 5, 9);',
            '        prev = &OceanSim.grid[i << 6];\n'
            '        cur = prev + 1;\n'
            '        for (z = 1; z < 64; z++) {\n'
            '            COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
            '            prev = cur;\n'
            '            cur++;\n'
            '        }\n'
            '        cur = &OceanSim.grid[((i + 64) & 0x7F) << 6];\n'
            '        COUPLE_WAVE_CELLS(prev, cur, 5, 9);')],
 'row_swap_names': [('        prev = &OceanSim.grid[i << 6];\n'
                     '        cur = prev + 1;\n'
                     '        for (x = 1; x < 64; x++) {\n'
                     '            COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                     '            prev = cur;\n'
                     '            cur++;\n'
                     '        }\n'
                     '        cur = &OceanSim.grid[((i + 64) & 0x7F) << 6];\n'
                     '        COUPLE_WAVE_CELLS(prev, cur, 5, 9);',
                     '        cur = &OceanSim.grid[i << 6];\n'
                     '        prev = cur + 1;\n'
                     '        for (x = 1; x < 64; x++) {\n'
                     '            COUPLE_WAVE_CELLS(cur, prev, 5, 9);\n'
                     '            cur = prev;\n'
                     '            prev++;\n'
                     '        }\n'
                     '        prev = &OceanSim.grid[((i + 64) & 0x7F) << 6];\n'
                     '        COUPLE_WAVE_CELLS(cur, prev, 5, 9);')],
 'col_swap_names': [('        prev = &OceanSim.grid[i];\n'
                     '        cur = prev + 64;\n'
                     '        for (z = 1; z < 128; z++) {\n'
                     '            COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                     '            prev = cur;\n'
                     '            cur += 64;\n'
                     '        }\n'
                     '        cur = &OceanSim.grid[i];\n'
                     '        COUPLE_WAVE_CELLS(prev, cur, 5, 9);',
                     '        cur = &OceanSim.grid[i];\n'
                     '        prev = cur + 64;\n'
                     '        for (z = 1; z < 128; z++) {\n'
                     '            COUPLE_WAVE_CELLS(cur, prev, 5, 9);\n'
                     '            cur = prev;\n'
                     '            prev += 64;\n'
                     '        }\n'
                     '        prev = &OceanSim.grid[i];\n'
                     '        COUPLE_WAVE_CELLS(cur, prev, 5, 9);')],
 'macro_locals': [('        s32 diff = ((b)->height - (a)->height) >> (diffShift); \\\n'
                   '        s32 sum = ((b)->height + (a)->height) >> (sumShift);   \\',
                   '        s32 ha = (a)->height;                                 \\\n'
                   '        s32 hb = (b)->height;                                 \\\n'
                   '        s32 diff = (hb - ha) >> (diffShift);                  \\\n'
                   '        s32 sum = (hb + ha) >> (sumShift);                    \\')],
 'diff and sum at the top (row loop)': [('    WaveCell* cur;\n\n    for (x = 0; x < OceanSim.numSplashSources; x++) {',
                                         '    WaveCell* cur;\n'
                                         '    s32 diff;\n'
                                         '    s32 sum;\n'
                                         '\n'
                                         '    for (x = 0; x < OceanSim.numSplashSources; x++) {'),
                                        ('        for (x = 1; x < 64; x++) {\n'
                                         '            COUPLE_WAVE_CELLS(prev, cur, 5, 9);',
                                         '        for (x = 1; x < 64; x++) {\n'
                                         '            diff = (cur->height - prev->height) >> 5;\n'
                                         '            sum = (cur->height + prev->height) >> 9;\n'
                                         '            prev->velocity += diff - sum;\n'
                                         '            cur->velocity -= diff + sum;')]}

TRIED = {'sum_first': "2026-12-04: 79/48 against the source's 3/0; seeded from an earlier agent's scratch file",
 'b_first': "2026-12-04: 210/106 against the source's 3/0; seeded from an earlier agent's scratch file",
 'sum_ops_swapped': "2026-12-04: 30/0 against the source's 3/0; seeded from an earlier agent's scratch file",
 'sum_plus_diff': "2026-12-04: 11/0 against the source's 3/0; seeded from an earlier agent's scratch file",
 'neg_form': "2026-12-04: 3/0 against the source's 3/0; seeded from an earlier agent's scratch file",
 'from0': "2026-12-04: 7/4 against the source's 3/0; seeded from an earlier agent's scratch file",
 'count_down': "2026-12-04: 244/123 against the source's 3/0; seeded from an earlier agent's scratch file",
 'count_down2': "2026-12-04: 244/123 against the source's 3/0; seeded from an earlier agent's scratch file",
 'le63': "2026-12-04: 7/4 against the source's 3/0; seeded from an earlier agent's scratch file",
 'while': "2026-12-04: 3/0 against the source's 3/0; seeded from an earlier agent's scratch file",
 'inc_first': "2026-12-04: 36/5 against the source's 3/0; seeded from an earlier agent's scratch file",
 'prev_plus1': "2026-12-04: 291/38 against the source's 3/0; seeded from an earlier agent's scratch file",
 'both_inc': "2026-12-04: 240/48 against the source's 3/0; seeded from an earlier agent's scratch file",
 'cur_then_prev': "2026-12-04: 240/48 against the source's 3/0; seeded from an earlier agent's scratch file",
 'cell_wrap': "2026-12-04: 3/0 against the source's 3/0; seeded from an earlier agent's scratch file",
 'cell_wrap_both': "2026-12-04: 3/0 against the source's 3/0; seeded from an earlier agent's scratch file",
 'cell_wrap_col': "2026-12-04: 3/0 against the source's 3/0; seeded from an earlier agent's scratch file",
 'inline_wrap': "2026-12-04: 6/0 against the source's 3/0; seeded from an earlier agent's scratch file",
 'inline_wrap_both': "2026-12-04: 9/0 against the source's 3/0; seeded from an earlier agent's scratch file",
 'plus_grid': "2026-12-04: 3/0 against the source's 3/0; seeded from an earlier agent's scratch file",
 'mod': "2026-12-04: 13/5 against the source's 3/0; seeded from an earlier agent's scratch file",
 'prev = cur++': "2026-12-04: 241/189 against the source's 3/0; seeded from an earlier agent's scratch file",
 'for incr': "2026-12-04: 242/123 against the source's 3/0; seeded from an earlier agent's scratch file",
 'for incr2': "2026-12-04: 244/123 against the source's 3/0; seeded from an earlier agent's scratch file",
 'cur = prev + 1': "2026-12-04: 3/0 against the source's 3/0; seeded from an earlier agent's scratch file",
 'index': "2026-12-04: 237/78 against the source's 3/0; seeded from an earlier agent's scratch file",
 'mul64': "2026-12-04: 528/7 against the source's 3/0; seeded from an earlier agent's scratch file",
 'mul64 both': "2026-12-04: 528/7 against the source's 3/0; seeded from an earlier agent's scratch file",
 'cur idx': "2026-12-04: 152/9 against the source's 3/0; seeded from an earlier agent's scratch file",
 'cur first': "2026-12-04: 7/2 against the source's 3/0; seeded from an earlier agent's scratch file",
 '2d': "2026-12-04: 3/0 against the source's 3/0; seeded from an earlier agent's scratch file",
 'L1 0..127': "2026-12-04: 7/4 against the source's 3/0; seeded from an earlier agent's scratch file",
 'both': "2026-12-04: 11/8 against the source's 3/0; seeded from an earlier agent's scratch file",
 'row_cell_prev': "2026-12-04: 151/0 against the source's 3/0",
 'row_cell_cur': "2026-12-04: 129/0 against the source's 3/0",
 'col_cell_prev': "2026-12-04: 181/0 against the source's 3/0",
 'col_cell_cur': "2026-12-04: 175/0 against the source's 3/0",
 'decay_prev': "2026-12-04: 3/0 against the source's 3/0",
 'decay_cur': "2026-12-04: 3/0 against the source's 3/0",
 'row_z': "2026-12-04: 141/0 against the source's 3/0",
 'row_swap_names': "2026-12-04: 141/0 against the source's 3/0",
 'col_swap_names': "2026-12-04: 216/0 against the source's 3/0",
 'macro_locals': "2026-12-04: 109/0 against the source's 3/0",
 'diff and sum at the top (row loop)': "2026-12-04: 3/0 against the source's 3/0"}
