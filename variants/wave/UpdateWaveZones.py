# Spellings tried on wave:UpdateWaveZones, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'inplace': [('    lap = MAX_ZERO(maxLap - 1);\n', '    lap = maxLap - 1;\n    lap = MAX_ZERO(lap);\n')],
 'maxLap inplace': [('    lap = MAX_ZERO(maxLap - 1);\n', '    maxLap = MAX_ZERO(maxLap - 1);\n    lap = maxLap;\n')],
 'pad after vel': [('    Vec vel;\n', '    Vec vel;\n    PAD_STACK(4);\n')],
 'col_prev_cur': [('                    cell = (WaveCell*)zone->cells + col;\n'
                   '                    cur = cell + zone->paddedGridWidth;\n'
                   '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                   '                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n'
                   '                        cell = cur;\n'
                   '                        cur += zone->paddedGridWidth;\n'
                   '                    }',
                   '                    prev = (WaveCell*)zone->cells + col;\n'
                   '                    cur = prev + zone->paddedGridWidth;\n'
                   '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                   '                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                   '                        prev = cur;\n'
                   '                        cur += zone->paddedGridWidth;\n'
                   '                    }')],
 'col_cell_prev': [('                    cell = (WaveCell*)zone->cells + col;\n'
                    '                    cur = cell + zone->paddedGridWidth;\n'
                    '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                    '                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n'
                    '                        cell = cur;\n'
                    '                        cur += zone->paddedGridWidth;\n'
                    '                    }',
                    '                    cell = (WaveCell*)zone->cells + col;\n'
                    '                    prev = cell + zone->paddedGridWidth;\n'
                    '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                    '                        COUPLE_WAVE_CELLS(cell, prev, 5, 9);\n'
                    '                        cell = prev;\n'
                    '                        prev += zone->paddedGridWidth;\n'
                    '                    }')],
 'col_prev_cell': [('                    cell = (WaveCell*)zone->cells + col;\n'
                    '                    cur = cell + zone->paddedGridWidth;\n'
                    '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                    '                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n'
                    '                        cell = cur;\n'
                    '                        cur += zone->paddedGridWidth;\n'
                    '                    }',
                    '                    prev = (WaveCell*)zone->cells + col;\n'
                    '                    cell = prev + zone->paddedGridWidth;\n'
                    '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                    '                        COUPLE_WAVE_CELLS(prev, cell, 5, 9);\n'
                    '                        prev = cell;\n'
                    '                        cell += zone->paddedGridWidth;\n'
                    '                    }')],
 'col_cur_cell': [('                    cell = (WaveCell*)zone->cells + col;\n'
                   '                    cur = cell + zone->paddedGridWidth;\n'
                   '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                   '                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n'
                   '                        cell = cur;\n'
                   '                        cur += zone->paddedGridWidth;\n'
                   '                    }',
                   '                    cur = (WaveCell*)zone->cells + col;\n'
                   '                    cell = cur + zone->paddedGridWidth;\n'
                   '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                   '                        COUPLE_WAVE_CELLS(cur, cell, 5, 9);\n'
                   '                        cur = cell;\n'
                   '                        cell += zone->paddedGridWidth;\n'
                   '                    }')],
 'col_cur_prev': [('                    cell = (WaveCell*)zone->cells + col;\n'
                   '                    cur = cell + zone->paddedGridWidth;\n'
                   '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                   '                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n'
                   '                        cell = cur;\n'
                   '                        cur += zone->paddedGridWidth;\n'
                   '                    }',
                   '                    cur = (WaveCell*)zone->cells + col;\n'
                   '                    prev = cur + zone->paddedGridWidth;\n'
                   '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                   '                        COUPLE_WAVE_CELLS(cur, prev, 5, 9);\n'
                   '                        cur = prev;\n'
                   '                        prev += zone->paddedGridWidth;\n'
                   '                    }')],
 'cell_top': [('    WaveCell* cell;\n', ''),
              ('    s32 i;\n    s32 j;\n', '    WaveCell* cell;\n    s32 i;\n    s32 j;\n')],
 'inner_cur': [('                    cell = (WaveCell*)zone->cells + col;\n'
                '                    cur = cell + zone->paddedGridWidth;\n'
                '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                '                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n'
                '                        cell = cur;\n'
                '                        cur += zone->paddedGridWidth;\n'
                '                    }',
                '                    cell = (WaveCell*)zone->cells + col;\n'
                '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                '                        cur = cell + zone->paddedGridWidth;\n'
                '                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n'
                '                        cell = cur;\n'
                '                    }')],
 'inner_cur_step': [('                    cell = (WaveCell*)zone->cells + col;\n'
                     '                    cur = cell + zone->paddedGridWidth;\n'
                     '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                     '                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n'
                     '                        cell = cur;\n'
                     '                        cur += zone->paddedGridWidth;\n'
                     '                    }',
                     '                    cell = (WaveCell*)zone->cells + col;\n'
                     '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                     '                        cur = cell + zone->paddedGridWidth;\n'
                     '                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n'
                     '                        cell += zone->paddedGridWidth;\n'
                     '                    }')],
 'cur_from_cells': [('                    cell = (WaveCell*)zone->cells + col;\n'
                     '                    cur = cell + zone->paddedGridWidth;\n'
                     '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                     '                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n'
                     '                        cell = cur;\n'
                     '                        cur += zone->paddedGridWidth;\n'
                     '                    }',
                     '                    cell = (WaveCell*)zone->cells + col;\n'
                     '                    cur = (WaveCell*)zone->cells + col + zone->paddedGridWidth;\n'
                     '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                     '                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n'
                     '                        cell = cur;\n'
                     '                        cur += zone->paddedGridWidth;\n'
                     '                    }')],
 'both_step': [('                    cell = (WaveCell*)zone->cells + col;\n'
                '                    cur = cell + zone->paddedGridWidth;\n'
                '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                '                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n'
                '                        cell = cur;\n'
                '                        cur += zone->paddedGridWidth;\n'
                '                    }',
                '                    cell = (WaveCell*)zone->cells + col;\n'
                '                    cur = cell + zone->paddedGridWidth;\n'
                '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                '                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n'
                '                        cell += zone->paddedGridWidth;\n'
                '                        cur += zone->paddedGridWidth;\n'
                '                    }')],
 'for_header': [('                    cell = (WaveCell*)zone->cells + col;\n'
                 '                    cur = cell + zone->paddedGridWidth;\n'
                 '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                 '                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n'
                 '                        cell = cur;\n'
                 '                        cur += zone->paddedGridWidth;\n'
                 '                    }',
                 '                    cell = (WaveCell*)zone->cells + col;\n'
                 '                    cur = cell + zone->paddedGridWidth;\n'
                 '                    for (row = 1; row < zone->paddedGridHeight; row++, cell = cur, cur += '
                 'zone->paddedGridWidth) {\n'
                 '                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n'
                 '                    }')],
 'swap': [('    lap = MAX_ZERO(maxLap - 1);\n', '    lap = (maxLap - 1) & ~((maxLap - 1) >> 31);\n')],
 'dec': [('    lap = MAX_ZERO(maxLap - 1);\n', '    maxLap--;\n    lap = MAX_ZERO(maxLap);\n')],
 'if': [('    lap = MAX_ZERO(maxLap - 1);\n', '    lap = maxLap - 1;\n    if (lap < 0) {\n        lap = 0;\n    }\n')],
 'tern': [('    lap = MAX_ZERO(maxLap - 1);\n', '    lap = maxLap - 1 > 0 ? maxLap - 1 : 0;\n')],
 'maxdecl': [('    s32 maxLap;\n', ''), ('    s32 lap;\n', '    s32 lap;\n    s32 maxLap;\n')],
 'lapdecl': [('    s32 lap;\n', ''), ('    s32 maxLap;\n', '    s32 maxLap;\n    s32 lap;\n')],
 'swapmul': [('if ((WavePatternMasks[zone->patternOrLimit] >> (31 - (p >> 9))) & 1) {\n'
              '                            cell->height += ((s32)(zone->currentWaveHeight * ((*amp >> 4) * SinTable[(p '
              '* 4) & 0xFFF])) - cell->height) >> 3;',
              'if ((WavePatternMasks[zone->patternOrLimit] >> (31 - (p >> 9))) & 1) {\n'
              '                            cell->height += ((s32)(((*amp >> 4) * SinTable[(p * 4) & 0xFFF]) * '
              'zone->currentWaveHeight) - cell->height) >> 3;'),
             ('} else if (p < zone->patternOrLimit) {\n'
              '                        cell->height += ((s32)(zone->currentWaveHeight * ((*amp >> 4) * SinTable[(p * '
              '4) & 0xFFF])) - cell->height) >> 3;',
              '} else if (p < zone->patternOrLimit) {\n'
              '                        cell->height += ((s32)(((*amp >> 4) * SinTable[(p * 4) & 0xFFF]) * '
              'zone->currentWaveHeight) - cell->height) >> 3;')],
 'swapint': [('if ((WavePatternMasks[zone->patternOrLimit] >> (31 - (p >> 9))) & 1) {\n'
              '                            cell->height += ((s32)(zone->currentWaveHeight * ((*amp >> 4) * SinTable[(p '
              '* 4) & 0xFFF])) - cell->height) >> 3;',
              'if ((WavePatternMasks[zone->patternOrLimit] >> (31 - (p >> 9))) & 1) {\n'
              '                            cell->height += ((s32)(zone->currentWaveHeight * (SinTable[(p * 4) & 0xFFF] '
              '* (*amp >> 4))) - cell->height) >> 3;'),
             ('} else if (p < zone->patternOrLimit) {\n'
              '                        cell->height += ((s32)(zone->currentWaveHeight * ((*amp >> 4) * SinTable[(p * '
              '4) & 0xFFF])) - cell->height) >> 3;',
              '} else if (p < zone->patternOrLimit) {\n'
              '                        cell->height += ((s32)(zone->currentWaveHeight * (SinTable[(p * 4) & 0xFFF] * '
              '(*amp >> 4))) - cell->height) >> 3;')],
 'eq': [('if ((WavePatternMasks[zone->patternOrLimit] >> (31 - (p >> 9))) & 1) {\n'
         '                            cell->height += ((s32)(zone->currentWaveHeight * ((*amp >> 4) * SinTable[(p * 4) '
         '& 0xFFF])) - cell->height) >> 3;',
         'if ((WavePatternMasks[zone->patternOrLimit] >> (31 - (p >> 9))) & 1) {\n'
         '                            cell->height = cell->height + (((s32)(zone->currentWaveHeight * ((*amp >> 4) * '
         'SinTable[(p * 4) & 0xFFF])) - cell->height) >> 3);'),
        ('} else if (p < zone->patternOrLimit) {\n'
         '                        cell->height += ((s32)(zone->currentWaveHeight * ((*amp >> 4) * SinTable[(p * 4) & '
         '0xFFF])) - cell->height) >> 3;',
         '} else if (p < zone->patternOrLimit) {\n'
         '                        cell->height = cell->height + (((s32)(zone->currentWaveHeight * ((*amp >> 4) * '
         'SinTable[(p * 4) & 0xFFF])) - cell->height) >> 3);')],
 'p4': [('if ((WavePatternMasks[zone->patternOrLimit] >> (31 - (p >> 9))) & 1) {\n'
         '                            cell->height += ((s32)(zone->currentWaveHeight * ((*amp >> 4) * SinTable[(p * 4) '
         '& 0xFFF])) - cell->height) >> 3;',
         'if ((WavePatternMasks[zone->patternOrLimit] >> (31 - (p >> 9))) & 1) {\n'
         '                            cell->height += ((s32)(zone->currentWaveHeight * ((*amp >> 4) * SinTable[(p << '
         '2) & 0xFFF])) - cell->height) >> 3;'),
        ('} else if (p < zone->patternOrLimit) {\n'
         '                        cell->height += ((s32)(zone->currentWaveHeight * ((*amp >> 4) * SinTable[(p * 4) & '
         '0xFFF])) - cell->height) >> 3;',
         '} else if (p < zone->patternOrLimit) {\n'
         '                        cell->height += ((s32)(zone->currentWaveHeight * ((*amp >> 4) * SinTable[(p << 2) & '
         '0xFFF])) - cell->height) >> 3;')],
 'fn_diffsum_end': [('    s32 lap;\n', '    s32 lap;\n    s32 diff;\n    s32 sum;\n'),
                    ('                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n',
                     '                        diff = (cur->height - cell->height) >> 5;\n'
                     '                        sum = (cur->height + cell->height) >> 9;\n'
                     '                        cell->velocity += diff - sum;\n'
                     '                        cur->velocity -= diff + sum;\n'),
                    ('                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n',
                     '                        diff = (cur->height - prev->height) >> 5;\n'
                     '                        sum = (cur->height + prev->height) >> 9;\n'
                     '                        prev->velocity += diff - sum;\n'
                     '                        cur->velocity -= diff + sum;\n')],
 'fn_sumdiff_end': [('    s32 lap;\n', '    s32 lap;\n    s32 sum;\n    s32 diff;\n'),
                    ('                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n',
                     '                        diff = (cur->height - cell->height) >> 5;\n'
                     '                        sum = (cur->height + cell->height) >> 9;\n'
                     '                        cell->velocity += diff - sum;\n'
                     '                        cur->velocity -= diff + sum;\n'),
                    ('                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n',
                     '                        diff = (cur->height - prev->height) >> 5;\n'
                     '                        sum = (cur->height + prev->height) >> 9;\n'
                     '                        prev->velocity += diff - sum;\n'
                     '                        cur->velocity -= diff + sum;\n')],
 'fn_diffsum_top': [('    s32 i;\n    s32 j;\n', '    s32 diff;\n    s32 sum;\n    s32 i;\n    s32 j;\n'),
                    ('                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n',
                     '                        diff = (cur->height - cell->height) >> 5;\n'
                     '                        sum = (cur->height + cell->height) >> 9;\n'
                     '                        cell->velocity += diff - sum;\n'
                     '                        cur->velocity -= diff + sum;\n'),
                    ('                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n',
                     '                        diff = (cur->height - prev->height) >> 5;\n'
                     '                        sum = (cur->height + prev->height) >> 9;\n'
                     '                        prev->velocity += diff - sum;\n'
                     '                        cur->velocity -= diff + sum;\n')],
 'fn_diffsum_after_cur': [('    WaveCell* cur;\n', '    WaveCell* cur;\n    s32 diff;\n    s32 sum;\n'),
                          ('                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n',
                           '                        diff = (cur->height - cell->height) >> 5;\n'
                           '                        sum = (cur->height + cell->height) >> 9;\n'
                           '                        cell->velocity += diff - sum;\n'
                           '                        cur->velocity -= diff + sum;\n'),
                          ('                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n',
                           '                        diff = (cur->height - prev->height) >> 5;\n'
                           '                        sum = (cur->height + prev->height) >> 9;\n'
                           '                        prev->velocity += diff - sum;\n'
                           '                        cur->velocity -= diff + sum;\n')],
 'fn_diffsum_after_p': [('    s32 p;\n', '    s32 p;\n    s32 diff;\n    s32 sum;\n'),
                        ('                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n',
                         '                        diff = (cur->height - cell->height) >> 5;\n'
                         '                        sum = (cur->height + cell->height) >> 9;\n'
                         '                        cell->velocity += diff - sum;\n'
                         '                        cur->velocity -= diff + sum;\n'),
                        ('                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n',
                         '                        diff = (cur->height - prev->height) >> 5;\n'
                         '                        sum = (cur->height + prev->height) >> 9;\n'
                         '                        prev->velocity += diff - sum;\n'
                         '                        cur->velocity -= diff + sum;\n')],
 'fn_diffsum_col_only': [('    s32 lap;\n', '    s32 lap;\n    s32 diff;\n    s32 sum;\n'),
                         ('                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n',
                          '                        diff = (cur->height - cell->height) >> 5;\n'
                          '                        sum = (cur->height + cell->height) >> 9;\n'
                          '                        cell->velocity += diff - sum;\n'
                          '                        cur->velocity -= diff + sum;\n')],
 'fn_diffsum_row_only': [('    s32 lap;\n', '    s32 lap;\n    s32 diff;\n    s32 sum;\n'),
                         ('                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n',
                          '                        diff = (cur->height - prev->height) >> 5;\n'
                          '                        sum = (cur->height + prev->height) >> 9;\n'
                          '                        prev->velocity += diff - sum;\n'
                          '                        cur->velocity -= diff + sum;\n')],
 'lap_in_loop_top': [('    lap = MAX_ZERO(maxLap - 1);\n', ''),
                     ('    for (i = 0; i < NumWaveZones; i++) {\n        zone = &WaveZones[i];\n',
                      '    for (i = 0; i < NumWaveZones; i++) {\n'
                      '        lap = MAX_ZERO(maxLap - 1);\n'
                      '        zone = &WaveZones[i];\n')],
 'lap_in_loop_after_zone': [('    lap = MAX_ZERO(maxLap - 1);\n', ''),
                            ('    for (i = 0; i < NumWaveZones; i++) {\n        zone = &WaveZones[i];\n',
                             '    for (i = 0; i < NumWaveZones; i++) {\n'
                             '        zone = &WaveZones[i];\n'
                             '        lap = MAX_ZERO(maxLap - 1);\n')],
 'lap_andassign': [('    lap = MAX_ZERO(maxLap - 1);\n', '    lap = maxLap - 1;\n    lap &= ~(lap >> 31);\n')],
 'lap_inline_expr': [('    lap = MAX_ZERO(maxLap - 1);\n', ''),
                     ('!((zone->flags >> (lap + 8)) & 1)', '!((zone->flags >> (MAX_ZERO(maxLap - 1) + 8)) & 1)'),
                     ('if ((zone->flags >> (lap + 8)) & 1) {',
                      'if ((zone->flags >> (MAX_ZERO(maxLap - 1) + 8)) & 1) {')],
 'maxLap_after_loop': [('    lap = MAX_ZERO(maxLap - 1);\n', '    maxLap = MAX_ZERO(maxLap - 1);\n'),
                       ('!((zone->flags >> (lap + 8)) & 1)', '!((zone->flags >> (maxLap + 8)) & 1)'),
                       ('if ((zone->flags >> (lap + 8)) & 1) {', 'if ((zone->flags >> (maxLap + 8)) & 1) {')],
 'col_in_for_herenext': [('                for (col = 0; col < zone->paddedGridWidth; col++) {\n'
                          '                    cell = (WaveCell*)zone->cells + col;\n'
                          '                    cur = cell + zone->paddedGridWidth;\n'
                          '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                          '                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n'
                          '                        cell = cur;\n'
                          '                        cur += zone->paddedGridWidth;\n'
                          '                    }\n',
                          '                for (col = 0; col < zone->paddedGridWidth; col++) {\n'
                          '                    WaveCell* here;\n'
                          '                    WaveCell* next;\n'
                          '\n'
                          '                    here = (WaveCell*)zone->cells + col;\n'
                          '                    next = here + zone->paddedGridWidth;\n'
                          '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                          '                        COUPLE_WAVE_CELLS(here, next, 5, 9);\n'
                          '                        here = next;\n'
                          '                        next += zone->paddedGridWidth;\n'
                          '                    }\n')],
 'row_in_for_herenext': [('                for (row = 0; row < zone->paddedGridHeight; row++) {\n'
                          '                    prev = (WaveCell*)zone->cells + row * zone->paddedGridWidth;\n'
                          '                    cur = prev + 1;\n'
                          '                    for (col = 1; col < zone->paddedGridWidth; col++) {\n'
                          '                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                          '                        prev = cur;\n'
                          '                        cur++;\n'
                          '                    }\n',
                          '                for (row = 0; row < zone->paddedGridHeight; row++) {\n'
                          '                    WaveCell* here;\n'
                          '                    WaveCell* next;\n'
                          '\n'
                          '                    here = (WaveCell*)zone->cells + row * zone->paddedGridWidth;\n'
                          '                    next = here + 1;\n'
                          '                    for (col = 1; col < zone->paddedGridWidth; col++) {\n'
                          '                        COUPLE_WAVE_CELLS(here, next, 5, 9);\n'
                          '                        here = next;\n'
                          '                        next++;\n'
                          '                    }\n')],
 'both_in_for_herenext': [('                for (col = 0; col < zone->paddedGridWidth; col++) {\n'
                           '                    cell = (WaveCell*)zone->cells + col;\n'
                           '                    cur = cell + zone->paddedGridWidth;\n'
                           '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                           '                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n'
                           '                        cell = cur;\n'
                           '                        cur += zone->paddedGridWidth;\n'
                           '                    }\n',
                           '                for (col = 0; col < zone->paddedGridWidth; col++) {\n'
                           '                    WaveCell* here;\n'
                           '                    WaveCell* next;\n'
                           '\n'
                           '                    here = (WaveCell*)zone->cells + col;\n'
                           '                    next = here + zone->paddedGridWidth;\n'
                           '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                           '                        COUPLE_WAVE_CELLS(here, next, 5, 9);\n'
                           '                        here = next;\n'
                           '                        next += zone->paddedGridWidth;\n'
                           '                    }\n'),
                          ('                for (row = 0; row < zone->paddedGridHeight; row++) {\n'
                           '                    prev = (WaveCell*)zone->cells + row * zone->paddedGridWidth;\n'
                           '                    cur = prev + 1;\n'
                           '                    for (col = 1; col < zone->paddedGridWidth; col++) {\n'
                           '                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                           '                        prev = cur;\n'
                           '                        cur++;\n'
                           '                    }\n',
                           '                for (row = 0; row < zone->paddedGridHeight; row++) {\n'
                           '                    WaveCell* here;\n'
                           '                    WaveCell* next;\n'
                           '\n'
                           '                    here = (WaveCell*)zone->cells + row * zone->paddedGridWidth;\n'
                           '                    next = here + 1;\n'
                           '                    for (col = 1; col < zone->paddedGridWidth; col++) {\n'
                           '                        COUPLE_WAVE_CELLS(here, next, 5, 9);\n'
                           '                        here = next;\n'
                           '                        next++;\n'
                           '                    }\n')],
 'col_in_if_herenext': [('            if (NumHumanPlayers < 4 || !(FrameCounterMaybe & 1)) {\n',
                         '            if (NumHumanPlayers < 4 || !(FrameCounterMaybe & 1)) {\n'
                         '                WaveCell* here;\n'
                         '                WaveCell* next;\n'
                         '\n'),
                        ('                for (col = 0; col < zone->paddedGridWidth; col++) {\n'
                         '                    cell = (WaveCell*)zone->cells + col;\n'
                         '                    cur = cell + zone->paddedGridWidth;\n'
                         '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                         '                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n'
                         '                        cell = cur;\n'
                         '                        cur += zone->paddedGridWidth;\n'
                         '                    }\n',
                         '                for (col = 0; col < zone->paddedGridWidth; col++) {\n'
                         '                    here = (WaveCell*)zone->cells + col;\n'
                         '                    next = here + zone->paddedGridWidth;\n'
                         '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                         '                        COUPLE_WAVE_CELLS(here, next, 5, 9);\n'
                         '                        here = next;\n'
                         '                        next += zone->paddedGridWidth;\n'
                         '                    }\n')],
 'row_in_if_herenext': [('            if (NumHumanPlayers < 4 || (FrameCounterMaybe & 1) == 1) {\n',
                         '            if (NumHumanPlayers < 4 || (FrameCounterMaybe & 1) == 1) {\n'
                         '                WaveCell* here;\n'
                         '                WaveCell* next;\n'
                         '\n'),
                        ('                for (row = 0; row < zone->paddedGridHeight; row++) {\n'
                         '                    prev = (WaveCell*)zone->cells + row * zone->paddedGridWidth;\n'
                         '                    cur = prev + 1;\n'
                         '                    for (col = 1; col < zone->paddedGridWidth; col++) {\n'
                         '                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                         '                        prev = cur;\n'
                         '                        cur++;\n'
                         '                    }\n',
                         '                for (row = 0; row < zone->paddedGridHeight; row++) {\n'
                         '                    here = (WaveCell*)zone->cells + row * zone->paddedGridWidth;\n'
                         '                    next = here + 1;\n'
                         '                    for (col = 1; col < zone->paddedGridWidth; col++) {\n'
                         '                        COUPLE_WAVE_CELLS(here, next, 5, 9);\n'
                         '                        here = next;\n'
                         '                        next++;\n'
                         '                    }\n')],
 'both_in_if_herenext': [('            if (NumHumanPlayers < 4 || !(FrameCounterMaybe & 1)) {\n',
                          '            if (NumHumanPlayers < 4 || !(FrameCounterMaybe & 1)) {\n'
                          '                WaveCell* here;\n'
                          '                WaveCell* next;\n'
                          '\n'),
                         ('                for (col = 0; col < zone->paddedGridWidth; col++) {\n'
                          '                    cell = (WaveCell*)zone->cells + col;\n'
                          '                    cur = cell + zone->paddedGridWidth;\n'
                          '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                          '                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n'
                          '                        cell = cur;\n'
                          '                        cur += zone->paddedGridWidth;\n'
                          '                    }\n',
                          '                for (col = 0; col < zone->paddedGridWidth; col++) {\n'
                          '                    here = (WaveCell*)zone->cells + col;\n'
                          '                    next = here + zone->paddedGridWidth;\n'
                          '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                          '                        COUPLE_WAVE_CELLS(here, next, 5, 9);\n'
                          '                        here = next;\n'
                          '                        next += zone->paddedGridWidth;\n'
                          '                    }\n'),
                         ('            if (NumHumanPlayers < 4 || (FrameCounterMaybe & 1) == 1) {\n',
                          '            if (NumHumanPlayers < 4 || (FrameCounterMaybe & 1) == 1) {\n'
                          '                WaveCell* here;\n'
                          '                WaveCell* next;\n'
                          '\n'),
                         ('                for (row = 0; row < zone->paddedGridHeight; row++) {\n'
                          '                    prev = (WaveCell*)zone->cells + row * zone->paddedGridWidth;\n'
                          '                    cur = prev + 1;\n'
                          '                    for (col = 1; col < zone->paddedGridWidth; col++) {\n'
                          '                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                          '                        prev = cur;\n'
                          '                        cur++;\n'
                          '                    }\n',
                          '                for (row = 0; row < zone->paddedGridHeight; row++) {\n'
                          '                    here = (WaveCell*)zone->cells + row * zone->paddedGridWidth;\n'
                          '                    next = here + 1;\n'
                          '                    for (col = 1; col < zone->paddedGridWidth; col++) {\n'
                          '                        COUPLE_WAVE_CELLS(here, next, 5, 9);\n'
                          '                        here = next;\n'
                          '                        next++;\n'
                          '                    }\n')],
 'grid_if_herenext': [('        if (zone->gridPadding != 0 && !(zone->currentWaveHeight < 1.0f)) {\n',
                       '        if (zone->gridPadding != 0 && !(zone->currentWaveHeight < 1.0f)) {\n'
                       '            WaveCell* here;\n'
                       '            WaveCell* next;\n'
                       '\n'),
                      ('                for (col = 0; col < zone->paddedGridWidth; col++) {\n'
                       '                    cell = (WaveCell*)zone->cells + col;\n'
                       '                    cur = cell + zone->paddedGridWidth;\n'
                       '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                       '                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n'
                       '                        cell = cur;\n'
                       '                        cur += zone->paddedGridWidth;\n'
                       '                    }\n',
                       '                for (col = 0; col < zone->paddedGridWidth; col++) {\n'
                       '                    here = (WaveCell*)zone->cells + col;\n'
                       '                    next = here + zone->paddedGridWidth;\n'
                       '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                       '                        COUPLE_WAVE_CELLS(here, next, 5, 9);\n'
                       '                        here = next;\n'
                       '                        next += zone->paddedGridWidth;\n'
                       '                    }\n'),
                      ('                for (row = 0; row < zone->paddedGridHeight; row++) {\n'
                       '                    prev = (WaveCell*)zone->cells + row * zone->paddedGridWidth;\n'
                       '                    cur = prev + 1;\n'
                       '                    for (col = 1; col < zone->paddedGridWidth; col++) {\n'
                       '                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                       '                        prev = cur;\n'
                       '                        cur++;\n'
                       '                    }\n',
                       '                for (row = 0; row < zone->paddedGridHeight; row++) {\n'
                       '                    here = (WaveCell*)zone->cells + row * zone->paddedGridWidth;\n'
                       '                    next = here + 1;\n'
                       '                    for (col = 1; col < zone->paddedGridWidth; col++) {\n'
                       '                        COUPLE_WAVE_CELLS(here, next, 5, 9);\n'
                       '                        here = next;\n'
                       '                        next++;\n'
                       '                    }\n')],
 'fn_herenext_both': [('    s32 lap;\n', '    s32 lap;\n    WaveCell* here;\n    WaveCell* next;\n'),
                      ('                for (col = 0; col < zone->paddedGridWidth; col++) {\n'
                       '                    cell = (WaveCell*)zone->cells + col;\n'
                       '                    cur = cell + zone->paddedGridWidth;\n'
                       '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                       '                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n'
                       '                        cell = cur;\n'
                       '                        cur += zone->paddedGridWidth;\n'
                       '                    }\n',
                       '                for (col = 0; col < zone->paddedGridWidth; col++) {\n'
                       '                    here = (WaveCell*)zone->cells + col;\n'
                       '                    next = here + zone->paddedGridWidth;\n'
                       '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                       '                        COUPLE_WAVE_CELLS(here, next, 5, 9);\n'
                       '                        here = next;\n'
                       '                        next += zone->paddedGridWidth;\n'
                       '                    }\n'),
                      ('                for (row = 0; row < zone->paddedGridHeight; row++) {\n'
                       '                    prev = (WaveCell*)zone->cells + row * zone->paddedGridWidth;\n'
                       '                    cur = prev + 1;\n'
                       '                    for (col = 1; col < zone->paddedGridWidth; col++) {\n'
                       '                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                       '                        prev = cur;\n'
                       '                        cur++;\n'
                       '                    }\n',
                       '                for (row = 0; row < zone->paddedGridHeight; row++) {\n'
                       '                    here = (WaveCell*)zone->cells + row * zone->paddedGridWidth;\n'
                       '                    next = here + 1;\n'
                       '                    for (col = 1; col < zone->paddedGridWidth; col++) {\n'
                       '                        COUPLE_WAVE_CELLS(here, next, 5, 9);\n'
                       '                        here = next;\n'
                       '                        next++;\n'
                       '                    }\n')],
 'fn_herenext_col': [('    s32 lap;\n', '    s32 lap;\n    WaveCell* here;\n    WaveCell* next;\n'),
                     ('                for (col = 0; col < zone->paddedGridWidth; col++) {\n'
                      '                    cell = (WaveCell*)zone->cells + col;\n'
                      '                    cur = cell + zone->paddedGridWidth;\n'
                      '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                      '                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n'
                      '                        cell = cur;\n'
                      '                        cur += zone->paddedGridWidth;\n'
                      '                    }\n',
                      '                for (col = 0; col < zone->paddedGridWidth; col++) {\n'
                      '                    here = (WaveCell*)zone->cells + col;\n'
                      '                    next = here + zone->paddedGridWidth;\n'
                      '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                      '                        COUPLE_WAVE_CELLS(here, next, 5, 9);\n'
                      '                        here = next;\n'
                      '                        next += zone->paddedGridWidth;\n'
                      '                    }\n')],
 'fn_herenext_row': [('    s32 lap;\n', '    s32 lap;\n    WaveCell* here;\n    WaveCell* next;\n'),
                     ('                for (row = 0; row < zone->paddedGridHeight; row++) {\n'
                      '                    prev = (WaveCell*)zone->cells + row * zone->paddedGridWidth;\n'
                      '                    cur = prev + 1;\n'
                      '                    for (col = 1; col < zone->paddedGridWidth; col++) {\n'
                      '                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                      '                        prev = cur;\n'
                      '                        cur++;\n'
                      '                    }\n',
                      '                for (row = 0; row < zone->paddedGridHeight; row++) {\n'
                      '                    here = (WaveCell*)zone->cells + row * zone->paddedGridWidth;\n'
                      '                    next = here + 1;\n'
                      '                    for (col = 1; col < zone->paddedGridWidth; col++) {\n'
                      '                        COUPLE_WAVE_CELLS(here, next, 5, 9);\n'
                      '                        here = next;\n'
                      '                        next++;\n'
                      '                    }\n')],
 'fn_top_herenext_both': [('    s32 i;\n    s32 j;\n',
                           '    s32 i;\n    s32 j;\n    WaveCell* here;\n    WaveCell* next;\n'),
                          ('                for (col = 0; col < zone->paddedGridWidth; col++) {\n'
                           '                    cell = (WaveCell*)zone->cells + col;\n'
                           '                    cur = cell + zone->paddedGridWidth;\n'
                           '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                           '                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n'
                           '                        cell = cur;\n'
                           '                        cur += zone->paddedGridWidth;\n'
                           '                    }\n',
                           '                for (col = 0; col < zone->paddedGridWidth; col++) {\n'
                           '                    here = (WaveCell*)zone->cells + col;\n'
                           '                    next = here + zone->paddedGridWidth;\n'
                           '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                           '                        COUPLE_WAVE_CELLS(here, next, 5, 9);\n'
                           '                        here = next;\n'
                           '                        next += zone->paddedGridWidth;\n'
                           '                    }\n'),
                          ('                for (row = 0; row < zone->paddedGridHeight; row++) {\n'
                           '                    prev = (WaveCell*)zone->cells + row * zone->paddedGridWidth;\n'
                           '                    cur = prev + 1;\n'
                           '                    for (col = 1; col < zone->paddedGridWidth; col++) {\n'
                           '                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                           '                        prev = cur;\n'
                           '                        cur++;\n'
                           '                    }\n',
                           '                for (row = 0; row < zone->paddedGridHeight; row++) {\n'
                           '                    here = (WaveCell*)zone->cells + row * zone->paddedGridWidth;\n'
                           '                    next = here + 1;\n'
                           '                    for (col = 1; col < zone->paddedGridWidth; col++) {\n'
                           '                        COUPLE_WAVE_CELLS(here, next, 5, 9);\n'
                           '                        here = next;\n'
                           '                        next++;\n'
                           '                    }\n')],
 'noloc_both': [('                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n',
                 '                        cell->velocity += ((cur->height - cell->height) >> 5) - ((cur->height + '
                 'cell->height) >> 9);\n'
                 '                        cur->velocity -= ((cur->height - cell->height) >> 5) + ((cur->height + '
                 'cell->height) >> 9);\n'),
                ('                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n',
                 '                        prev->velocity += ((cur->height - prev->height) >> 5) - ((cur->height + '
                 'prev->height) >> 9);\n'
                 '                        cur->velocity -= ((cur->height - prev->height) >> 5) + ((cur->height + '
                 'prev->height) >> 9);\n')],
 'noloc_col': [('                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n',
                '                        cell->velocity += ((cur->height - cell->height) >> 5) - ((cur->height + '
                'cell->height) >> 9);\n'
                '                        cur->velocity -= ((cur->height - cell->height) >> 5) + ((cur->height + '
                'cell->height) >> 9);\n')],
 'noloc_row': [('                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n',
                '                        prev->velocity += ((cur->height - prev->height) >> 5) - ((cur->height + '
                'prev->height) >> 9);\n'
                '                        cur->velocity -= ((cur->height - prev->height) >> 5) + ((cur->height + '
                'prev->height) >> 9);\n')],
 'sumfirst_both': [('                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n',
                    '                        {\n'
                    '                            s32 sum = (cur->height + cell->height) >> 9;\n'
                    '                            s32 diff = (cur->height - cell->height) >> 5;\n'
                    '                            cell->velocity += diff - sum;\n'
                    '                            cur->velocity -= diff + sum;\n'
                    '                        }\n'),
                   ('                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n',
                    '                        {\n'
                    '                            s32 sum = (cur->height + prev->height) >> 9;\n'
                    '                            s32 diff = (cur->height - prev->height) >> 5;\n'
                    '                            prev->velocity += diff - sum;\n'
                    '                            cur->velocity -= diff + sum;\n'
                    '                        }\n')],
 'sumfirst_col': [('                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n',
                   '                        {\n'
                   '                            s32 sum = (cur->height + cell->height) >> 9;\n'
                   '                            s32 diff = (cur->height - cell->height) >> 5;\n'
                   '                            cell->velocity += diff - sum;\n'
                   '                            cur->velocity -= diff + sum;\n'
                   '                        }\n')],
 'sumfirst_row': [('                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n',
                   '                        {\n'
                   '                            s32 sum = (cur->height + prev->height) >> 9;\n'
                   '                            s32 diff = (cur->height - prev->height) >> 5;\n'
                   '                            prev->velocity += diff - sum;\n'
                   '                            cur->velocity -= diff + sum;\n'
                   '                        }\n')],
 'hloc_both': [('                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n',
                '                        {\n'
                '                            s32 h0 = cell->height;\n'
                '                            s32 h1 = cur->height;\n'
                '                            s32 diff = (h1 - h0) >> 5;\n'
                '                            s32 sum = (h1 + h0) >> 9;\n'
                '                            cell->velocity += diff - sum;\n'
                '                            cur->velocity -= diff + sum;\n'
                '                        }\n'),
               ('                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n',
                '                        {\n'
                '                            s32 h0 = prev->height;\n'
                '                            s32 h1 = cur->height;\n'
                '                            s32 diff = (h1 - h0) >> 5;\n'
                '                            s32 sum = (h1 + h0) >> 9;\n'
                '                            prev->velocity += diff - sum;\n'
                '                            cur->velocity -= diff + sum;\n'
                '                        }\n')],
 'hloc_col': [('                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n',
               '                        {\n'
               '                            s32 h0 = cell->height;\n'
               '                            s32 h1 = cur->height;\n'
               '                            s32 diff = (h1 - h0) >> 5;\n'
               '                            s32 sum = (h1 + h0) >> 9;\n'
               '                            cell->velocity += diff - sum;\n'
               '                            cur->velocity -= diff + sum;\n'
               '                        }\n')],
 'hloc_row': [('                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n',
               '                        {\n'
               '                            s32 h0 = prev->height;\n'
               '                            s32 h1 = cur->height;\n'
               '                            s32 diff = (h1 - h0) >> 5;\n'
               '                            s32 sum = (h1 + h0) >> 9;\n'
               '                            prev->velocity += diff - sum;\n'
               '                            cur->velocity -= diff + sum;\n'
               '                        }\n')],
 'aplus_both': [('                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n',
                 '                        {\n'
                 '                            s32 diff = (cur->height - cell->height) >> 5;\n'
                 '                            s32 sum = (cur->height + cell->height) >> 9;\n'
                 '                            cell->velocity = cell->velocity + diff - sum;\n'
                 '                            cur->velocity = cur->velocity - (diff + sum);\n'
                 '                        }\n'),
                ('                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n',
                 '                        {\n'
                 '                            s32 diff = (cur->height - prev->height) >> 5;\n'
                 '                            s32 sum = (cur->height + prev->height) >> 9;\n'
                 '                            prev->velocity = prev->velocity + diff - sum;\n'
                 '                            cur->velocity = cur->velocity - (diff + sum);\n'
                 '                        }\n')],
 'aplus_col': [('                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n',
                '                        {\n'
                '                            s32 diff = (cur->height - cell->height) >> 5;\n'
                '                            s32 sum = (cur->height + cell->height) >> 9;\n'
                '                            cell->velocity = cell->velocity + diff - sum;\n'
                '                            cur->velocity = cur->velocity - (diff + sum);\n'
                '                        }\n')],
 'aplus_row': [('                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n',
                '                        {\n'
                '                            s32 diff = (cur->height - prev->height) >> 5;\n'
                '                            s32 sum = (cur->height + prev->height) >> 9;\n'
                '                            prev->velocity = prev->velocity + diff - sum;\n'
                '                            cur->velocity = cur->velocity - (diff + sum);\n'
                '                        }\n')],
 'swapops_both': [('                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n',
                   '                        {\n'
                   '                            s32 diff = (cur->height - cell->height) >> 5;\n'
                   '                            s32 sum = (cell->height + cur->height) >> 9;\n'
                   '                            cell->velocity += diff - sum;\n'
                   '                            cur->velocity -= sum + diff;\n'
                   '                        }\n'),
                  ('                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n',
                   '                        {\n'
                   '                            s32 diff = (cur->height - prev->height) >> 5;\n'
                   '                            s32 sum = (prev->height + cur->height) >> 9;\n'
                   '                            prev->velocity += diff - sum;\n'
                   '                            cur->velocity -= sum + diff;\n'
                   '                        }\n')],
 'swapops_col': [('                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n',
                  '                        {\n'
                  '                            s32 diff = (cur->height - cell->height) >> 5;\n'
                  '                            s32 sum = (cell->height + cur->height) >> 9;\n'
                  '                            cell->velocity += diff - sum;\n'
                  '                            cur->velocity -= sum + diff;\n'
                  '                        }\n')],
 'swapops_row': [('                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n',
                  '                        {\n'
                  '                            s32 diff = (cur->height - prev->height) >> 5;\n'
                  '                            s32 sum = (prev->height + cur->height) >> 9;\n'
                  '                            prev->velocity += diff - sum;\n'
                  '                            cur->velocity -= sum + diff;\n'
                  '                        }\n')],
 'diffonly_both': [('                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n',
                    '                        {\n'
                    '                            s32 diff = (cur->height - cell->height) >> 5;\n'
                    '                            cell->velocity += diff - ((cur->height + cell->height) >> 9);\n'
                    '                            cur->velocity -= diff + ((cur->height + cell->height) >> 9);\n'
                    '                        }\n'),
                   ('                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n',
                    '                        {\n'
                    '                            s32 diff = (cur->height - prev->height) >> 5;\n'
                    '                            prev->velocity += diff - ((cur->height + prev->height) >> 9);\n'
                    '                            cur->velocity -= diff + ((cur->height + prev->height) >> 9);\n'
                    '                        }\n')],
 'diffonly_col': [('                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n',
                   '                        {\n'
                   '                            s32 diff = (cur->height - cell->height) >> 5;\n'
                   '                            cell->velocity += diff - ((cur->height + cell->height) >> 9);\n'
                   '                            cur->velocity -= diff + ((cur->height + cell->height) >> 9);\n'
                   '                        }\n')],
 'diffonly_row': [('                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n',
                   '                        {\n'
                   '                            s32 diff = (cur->height - prev->height) >> 5;\n'
                   '                            prev->velocity += diff - ((cur->height + prev->height) >> 9);\n'
                   '                            cur->velocity -= diff + ((cur->height + prev->height) >> 9);\n'
                   '                        }\n')],
 'p_lap1': [('    lap = MAX_ZERO(maxLap - 1);\n',
             '    lap = MAX_ZERO(maxLap - 1);\n    DEBUG_PRINT("lap %d\\n", lap + 1);\n')],
 'p_bit': [('    lap = MAX_ZERO(maxLap - 1);\n',
            '    lap = MAX_ZERO(maxLap - 1);\n    DEBUG_PRINT("lap %d\\n", 1 << (lap + 8));\n')],
 'p_bit2': [('    lap = MAX_ZERO(maxLap - 1);\n',
             '    lap = MAX_ZERO(maxLap - 1);\n    DEBUG_PRINT("lap %d\\n", 0x100 << lap);\n')],
 'p_shr': [('    lap = MAX_ZERO(maxLap - 1);\n',
            '    lap = MAX_ZERO(maxLap - 1);\n    DEBUG_PRINT("lap %d\\n", lap >> 1);\n')],
 'p_neg': [('    lap = MAX_ZERO(maxLap - 1);\n',
            '    lap = MAX_ZERO(maxLap - 1);\n    DEBUG_PRINT("lap %d\\n", -lap);\n')],
 'p_mul': [('    lap = MAX_ZERO(maxLap - 1);\n',
            '    lap = MAX_ZERO(maxLap - 1);\n    DEBUG_PRINT("lap %d\\n", lap * 3);\n')],
 'p_lap8': [('    lap = MAX_ZERO(maxLap - 1);\n',
             '    lap = MAX_ZERO(maxLap - 1);\n    DEBUG_PRINT("lap %d\\n", lap + 8);\n')],
 'p_maxlap': [('    lap = MAX_ZERO(maxLap - 1);\n',
               '    lap = MAX_ZERO(maxLap - 1);\n    DEBUG_PRINT("lap %d\\n", maxLap);\n')],
 'p_bothlap': [('    lap = MAX_ZERO(maxLap - 1);\n',
                '    lap = MAX_ZERO(maxLap - 1);\n    DEBUG_PRINT("lap %d\\n", maxLap, lap);\n')],
 'p_eq': [('    lap = MAX_ZERO(maxLap - 1);\n',
           '    lap = MAX_ZERO(maxLap - 1);\n    DEBUG_PRINT("lap %d\\n", lap == 0);\n')],
 'p_lap1x2': [('    lap = MAX_ZERO(maxLap - 1);\n',
               '    lap = MAX_ZERO(maxLap - 1);\n    DEBUG_PRINT("lap %d\\n", maxLap + 1, lap + 1);\n')],
 'inlfn_both': [('void UpdateWaveZones(void) {\n',
                 'static inline void CoupleWaveCells(WaveCell* a, WaveCell* b) {\n'
                 '    s32 diff = (b->height - a->height) >> 5;\n'
                 '    s32 sum = (b->height + a->height) >> 9;\n'
                 '    a->velocity += diff - sum;\n'
                 '    b->velocity -= diff + sum;\n'
                 '}\n'
                 '\n'
                 'void UpdateWaveZones(void) {\n'),
                ('                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n',
                 '                        CoupleWaveCells(cell, cur);\n'),
                ('                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n',
                 '                        CoupleWaveCells(prev, cur);\n')],
 'inlfn_col': [('void UpdateWaveZones(void) {\n',
                'static inline void CoupleWaveCells(WaveCell* a, WaveCell* b) {\n'
                '    s32 diff = (b->height - a->height) >> 5;\n'
                '    s32 sum = (b->height + a->height) >> 9;\n'
                '    a->velocity += diff - sum;\n'
                '    b->velocity -= diff + sum;\n'
                '}\n'
                '\n'
                'void UpdateWaveZones(void) {\n'),
               ('                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n',
                '                        CoupleWaveCells(cell, cur);\n')],
 'inlfn_row': [('void UpdateWaveZones(void) {\n',
                'static inline void CoupleWaveCells(WaveCell* a, WaveCell* b) {\n'
                '    s32 diff = (b->height - a->height) >> 5;\n'
                '    s32 sum = (b->height + a->height) >> 9;\n'
                '    a->velocity += diff - sum;\n'
                '    b->velocity -= diff + sum;\n'
                '}\n'
                '\n'
                'void UpdateWaveZones(void) {\n'),
               ('                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n',
                '                        CoupleWaveCells(prev, cur);\n')],
 'inlfn2_both': [('void UpdateWaveZones(void) {\n',
                  'static inline void CoupleWaveCells(WaveCell* a, WaveCell* b) {\n'
                  '    s32 diff;\n'
                  '    s32 sum;\n'
                  '\n'
                  '    diff = (b->height - a->height) >> 5;\n'
                  '    sum = (b->height + a->height) >> 9;\n'
                  '    a->velocity += diff - sum;\n'
                  '    b->velocity -= diff + sum;\n'
                  '}\n'
                  '\n'
                  'void UpdateWaveZones(void) {\n'),
                 ('                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n',
                  '                        CoupleWaveCells(cell, cur);\n'),
                 ('                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n',
                  '                        CoupleWaveCells(prev, cur);\n')],
 'inlfn_both_step': [('void UpdateWaveZones(void) {\n',
                      'static inline void CoupleWaveCells(WaveCell* a, WaveCell* b) {\n'
                      '    s32 diff = (b->height - a->height) >> 5;\n'
                      '    s32 sum = (b->height + a->height) >> 9;\n'
                      '    a->velocity += diff - sum;\n'
                      '    b->velocity -= diff + sum;\n'
                      '}\n'
                      '\n'
                      'void UpdateWaveZones(void) {\n'),
                     ('                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n'
                      '                        cell = cur;\n',
                      '                        CoupleWaveCells(cell, cur);\n                        cell = cur;\n'),
                     ('                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                      '                        prev = cur;\n'
                      '                        cur++;\n',
                      '                        CoupleWaveCells(prev, cur);\n                        prev = cur++;\n')],
 'c_prev_cur__r_left_right__d_cell': [('    WaveCell* cur;\n    s32 p;\n',
                                       '    WaveCell* cur;\n    WaveCell* left;\n    WaveCell* right;\n    s32 p;\n'),
                                      ('                    cell = (WaveCell*)zone->cells + col;\n'
                                       '                    cur = cell + zone->paddedGridWidth;\n'
                                       '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                                       '                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n'
                                       '                        cell = cur;\n'
                                       '                        cur += zone->paddedGridWidth;\n'
                                       '                    }\n',
                                       '                    prev = (WaveCell*)zone->cells + col;\n'
                                       '                    cur = prev + zone->paddedGridWidth;\n'
                                       '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                                       '                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                                       '                        prev = cur;\n'
                                       '                        cur += zone->paddedGridWidth;\n'
                                       '                    }\n'),
                                      ('                    prev = (WaveCell*)zone->cells + row * '
                                       'zone->paddedGridWidth;\n'
                                       '                    cur = prev + 1;\n'
                                       '                    for (col = 1; col < zone->paddedGridWidth; col++) {\n'
                                       '                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                                       '                        prev = cur;\n'
                                       '                        cur++;\n'
                                       '                    }\n',
                                       '                    left = (WaveCell*)zone->cells + row * '
                                       'zone->paddedGridWidth;\n'
                                       '                    right = left + 1;\n'
                                       '                    for (col = 1; col < zone->paddedGridWidth; col++) {\n'
                                       '                        COUPLE_WAVE_CELLS(left, right, 5, 9);\n'
                                       '                        left = right;\n'
                                       '                        right++;\n'
                                       '                    }\n'),
                                      ('            cur = (WaveCell*)zone->cells + zone->paddedGridWidth + 1;\n'
                                       '            for (row = 1; row < zone->paddedGridHeight - 1; row++) {\n'
                                       '                for (col = 1; col < zone->paddedGridWidth - 1; col++) {\n'
                                       '                    cur->height += (cur->velocity * 0x2AA) >> 10;\n'
                                       '                    cur->velocity -= cur->velocity >> 7;\n'
                                       '                    cur++;\n'
                                       '                }\n'
                                       '                cur += 2;\n',
                                       '            cell = (WaveCell*)zone->cells + zone->paddedGridWidth + 1;\n'
                                       '            for (row = 1; row < zone->paddedGridHeight - 1; row++) {\n'
                                       '                for (col = 1; col < zone->paddedGridWidth - 1; col++) {\n'
                                       '                    cell->height += (cell->velocity * 0x2AA) >> 10;\n'
                                       '                    cell->velocity -= cell->velocity >> 7;\n'
                                       '                    cell++;\n'
                                       '                }\n'
                                       '                cell += 2;\n')],
 'c_prev_cur__r_left_right__d_cur': [('    WaveCell* cur;\n    s32 p;\n',
                                      '    WaveCell* cur;\n    WaveCell* left;\n    WaveCell* right;\n    s32 p;\n'),
                                     ('                    cell = (WaveCell*)zone->cells + col;\n'
                                      '                    cur = cell + zone->paddedGridWidth;\n'
                                      '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                                      '                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n'
                                      '                        cell = cur;\n'
                                      '                        cur += zone->paddedGridWidth;\n'
                                      '                    }\n',
                                      '                    prev = (WaveCell*)zone->cells + col;\n'
                                      '                    cur = prev + zone->paddedGridWidth;\n'
                                      '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                                      '                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                                      '                        prev = cur;\n'
                                      '                        cur += zone->paddedGridWidth;\n'
                                      '                    }\n'),
                                     ('                    prev = (WaveCell*)zone->cells + row * '
                                      'zone->paddedGridWidth;\n'
                                      '                    cur = prev + 1;\n'
                                      '                    for (col = 1; col < zone->paddedGridWidth; col++) {\n'
                                      '                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                                      '                        prev = cur;\n'
                                      '                        cur++;\n'
                                      '                    }\n',
                                      '                    left = (WaveCell*)zone->cells + row * '
                                      'zone->paddedGridWidth;\n'
                                      '                    right = left + 1;\n'
                                      '                    for (col = 1; col < zone->paddedGridWidth; col++) {\n'
                                      '                        COUPLE_WAVE_CELLS(left, right, 5, 9);\n'
                                      '                        left = right;\n'
                                      '                        right++;\n'
                                      '                    }\n'),
                                     ('            cur = (WaveCell*)zone->cells + zone->paddedGridWidth + 1;\n'
                                      '            for (row = 1; row < zone->paddedGridHeight - 1; row++) {\n'
                                      '                for (col = 1; col < zone->paddedGridWidth - 1; col++) {\n'
                                      '                    cur->height += (cur->velocity * 0x2AA) >> 10;\n'
                                      '                    cur->velocity -= cur->velocity >> 7;\n'
                                      '                    cur++;\n'
                                      '                }\n'
                                      '                cur += 2;\n',
                                      '            cur = (WaveCell*)zone->cells + zone->paddedGridWidth + 1;\n'
                                      '            for (row = 1; row < zone->paddedGridHeight - 1; row++) {\n'
                                      '                for (col = 1; col < zone->paddedGridWidth - 1; col++) {\n'
                                      '                    cur->height += (cur->velocity * 0x2AA) >> 10;\n'
                                      '                    cur->velocity -= cur->velocity >> 7;\n'
                                      '                    cur++;\n'
                                      '                }\n'
                                      '                cur += 2;\n')],
 'c_cell_cur__r_left_right__d_cur': [('    WaveCell* cur;\n    s32 p;\n',
                                      '    WaveCell* cur;\n    WaveCell* left;\n    WaveCell* right;\n    s32 p;\n'),
                                     ('                    cell = (WaveCell*)zone->cells + col;\n'
                                      '                    cur = cell + zone->paddedGridWidth;\n'
                                      '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                                      '                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n'
                                      '                        cell = cur;\n'
                                      '                        cur += zone->paddedGridWidth;\n'
                                      '                    }\n',
                                      '                    cell = (WaveCell*)zone->cells + col;\n'
                                      '                    cur = cell + zone->paddedGridWidth;\n'
                                      '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                                      '                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n'
                                      '                        cell = cur;\n'
                                      '                        cur += zone->paddedGridWidth;\n'
                                      '                    }\n'),
                                     ('                    prev = (WaveCell*)zone->cells + row * '
                                      'zone->paddedGridWidth;\n'
                                      '                    cur = prev + 1;\n'
                                      '                    for (col = 1; col < zone->paddedGridWidth; col++) {\n'
                                      '                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                                      '                        prev = cur;\n'
                                      '                        cur++;\n'
                                      '                    }\n',
                                      '                    left = (WaveCell*)zone->cells + row * '
                                      'zone->paddedGridWidth;\n'
                                      '                    right = left + 1;\n'
                                      '                    for (col = 1; col < zone->paddedGridWidth; col++) {\n'
                                      '                        COUPLE_WAVE_CELLS(left, right, 5, 9);\n'
                                      '                        left = right;\n'
                                      '                        right++;\n'
                                      '                    }\n'),
                                     ('            cur = (WaveCell*)zone->cells + zone->paddedGridWidth + 1;\n'
                                      '            for (row = 1; row < zone->paddedGridHeight - 1; row++) {\n'
                                      '                for (col = 1; col < zone->paddedGridWidth - 1; col++) {\n'
                                      '                    cur->height += (cur->velocity * 0x2AA) >> 10;\n'
                                      '                    cur->velocity -= cur->velocity >> 7;\n'
                                      '                    cur++;\n'
                                      '                }\n'
                                      '                cur += 2;\n',
                                      '            cur = (WaveCell*)zone->cells + zone->paddedGridWidth + 1;\n'
                                      '            for (row = 1; row < zone->paddedGridHeight - 1; row++) {\n'
                                      '                for (col = 1; col < zone->paddedGridWidth - 1; col++) {\n'
                                      '                    cur->height += (cur->velocity * 0x2AA) >> 10;\n'
                                      '                    cur->velocity -= cur->velocity >> 7;\n'
                                      '                    cur++;\n'
                                      '                }\n'
                                      '                cur += 2;\n')],
 'c_cell_cur__r_left_right__d_cell': [('    WaveCell* cur;\n    s32 p;\n',
                                       '    WaveCell* cur;\n    WaveCell* left;\n    WaveCell* right;\n    s32 p;\n'),
                                      ('                    cell = (WaveCell*)zone->cells + col;\n'
                                       '                    cur = cell + zone->paddedGridWidth;\n'
                                       '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                                       '                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n'
                                       '                        cell = cur;\n'
                                       '                        cur += zone->paddedGridWidth;\n'
                                       '                    }\n',
                                       '                    cell = (WaveCell*)zone->cells + col;\n'
                                       '                    cur = cell + zone->paddedGridWidth;\n'
                                       '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                                       '                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n'
                                       '                        cell = cur;\n'
                                       '                        cur += zone->paddedGridWidth;\n'
                                       '                    }\n'),
                                      ('                    prev = (WaveCell*)zone->cells + row * '
                                       'zone->paddedGridWidth;\n'
                                       '                    cur = prev + 1;\n'
                                       '                    for (col = 1; col < zone->paddedGridWidth; col++) {\n'
                                       '                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                                       '                        prev = cur;\n'
                                       '                        cur++;\n'
                                       '                    }\n',
                                       '                    left = (WaveCell*)zone->cells + row * '
                                       'zone->paddedGridWidth;\n'
                                       '                    right = left + 1;\n'
                                       '                    for (col = 1; col < zone->paddedGridWidth; col++) {\n'
                                       '                        COUPLE_WAVE_CELLS(left, right, 5, 9);\n'
                                       '                        left = right;\n'
                                       '                        right++;\n'
                                       '                    }\n'),
                                      ('            cur = (WaveCell*)zone->cells + zone->paddedGridWidth + 1;\n'
                                       '            for (row = 1; row < zone->paddedGridHeight - 1; row++) {\n'
                                       '                for (col = 1; col < zone->paddedGridWidth - 1; col++) {\n'
                                       '                    cur->height += (cur->velocity * 0x2AA) >> 10;\n'
                                       '                    cur->velocity -= cur->velocity >> 7;\n'
                                       '                    cur++;\n'
                                       '                }\n'
                                       '                cur += 2;\n',
                                       '            cell = (WaveCell*)zone->cells + zone->paddedGridWidth + 1;\n'
                                       '            for (row = 1; row < zone->paddedGridHeight - 1; row++) {\n'
                                       '                for (col = 1; col < zone->paddedGridWidth - 1; col++) {\n'
                                       '                    cell->height += (cell->velocity * 0x2AA) >> 10;\n'
                                       '                    cell->velocity -= cell->velocity >> 7;\n'
                                       '                    cell++;\n'
                                       '                }\n'
                                       '                cell += 2;\n')],
 'c_prev_cur__r_left_right__d_right': [('    WaveCell* cur;\n    s32 p;\n',
                                        '    WaveCell* cur;\n    WaveCell* left;\n    WaveCell* right;\n    s32 p;\n'),
                                       ('                    cell = (WaveCell*)zone->cells + col;\n'
                                        '                    cur = cell + zone->paddedGridWidth;\n'
                                        '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                                        '                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n'
                                        '                        cell = cur;\n'
                                        '                        cur += zone->paddedGridWidth;\n'
                                        '                    }\n',
                                        '                    prev = (WaveCell*)zone->cells + col;\n'
                                        '                    cur = prev + zone->paddedGridWidth;\n'
                                        '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                                        '                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                                        '                        prev = cur;\n'
                                        '                        cur += zone->paddedGridWidth;\n'
                                        '                    }\n'),
                                       ('                    prev = (WaveCell*)zone->cells + row * '
                                        'zone->paddedGridWidth;\n'
                                        '                    cur = prev + 1;\n'
                                        '                    for (col = 1; col < zone->paddedGridWidth; col++) {\n'
                                        '                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                                        '                        prev = cur;\n'
                                        '                        cur++;\n'
                                        '                    }\n',
                                        '                    left = (WaveCell*)zone->cells + row * '
                                        'zone->paddedGridWidth;\n'
                                        '                    right = left + 1;\n'
                                        '                    for (col = 1; col < zone->paddedGridWidth; col++) {\n'
                                        '                        COUPLE_WAVE_CELLS(left, right, 5, 9);\n'
                                        '                        left = right;\n'
                                        '                        right++;\n'
                                        '                    }\n'),
                                       ('            cur = (WaveCell*)zone->cells + zone->paddedGridWidth + 1;\n'
                                        '            for (row = 1; row < zone->paddedGridHeight - 1; row++) {\n'
                                        '                for (col = 1; col < zone->paddedGridWidth - 1; col++) {\n'
                                        '                    cur->height += (cur->velocity * 0x2AA) >> 10;\n'
                                        '                    cur->velocity -= cur->velocity >> 7;\n'
                                        '                    cur++;\n'
                                        '                }\n'
                                        '                cur += 2;\n',
                                        '            right = (WaveCell*)zone->cells + zone->paddedGridWidth + 1;\n'
                                        '            for (row = 1; row < zone->paddedGridHeight - 1; row++) {\n'
                                        '                for (col = 1; col < zone->paddedGridWidth - 1; col++) {\n'
                                        '                    right->height += (right->velocity * 0x2AA) >> 10;\n'
                                        '                    right->velocity -= right->velocity >> 7;\n'
                                        '                    right++;\n'
                                        '                }\n'
                                        '                right += 2;\n')],
 'c_cell_cur__r_left_right__d_right': [('    WaveCell* cur;\n    s32 p;\n',
                                        '    WaveCell* cur;\n    WaveCell* left;\n    WaveCell* right;\n    s32 p;\n'),
                                       ('                    cell = (WaveCell*)zone->cells + col;\n'
                                        '                    cur = cell + zone->paddedGridWidth;\n'
                                        '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                                        '                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n'
                                        '                        cell = cur;\n'
                                        '                        cur += zone->paddedGridWidth;\n'
                                        '                    }\n',
                                        '                    cell = (WaveCell*)zone->cells + col;\n'
                                        '                    cur = cell + zone->paddedGridWidth;\n'
                                        '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                                        '                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n'
                                        '                        cell = cur;\n'
                                        '                        cur += zone->paddedGridWidth;\n'
                                        '                    }\n'),
                                       ('                    prev = (WaveCell*)zone->cells + row * '
                                        'zone->paddedGridWidth;\n'
                                        '                    cur = prev + 1;\n'
                                        '                    for (col = 1; col < zone->paddedGridWidth; col++) {\n'
                                        '                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                                        '                        prev = cur;\n'
                                        '                        cur++;\n'
                                        '                    }\n',
                                        '                    left = (WaveCell*)zone->cells + row * '
                                        'zone->paddedGridWidth;\n'
                                        '                    right = left + 1;\n'
                                        '                    for (col = 1; col < zone->paddedGridWidth; col++) {\n'
                                        '                        COUPLE_WAVE_CELLS(left, right, 5, 9);\n'
                                        '                        left = right;\n'
                                        '                        right++;\n'
                                        '                    }\n'),
                                       ('            cur = (WaveCell*)zone->cells + zone->paddedGridWidth + 1;\n'
                                        '            for (row = 1; row < zone->paddedGridHeight - 1; row++) {\n'
                                        '                for (col = 1; col < zone->paddedGridWidth - 1; col++) {\n'
                                        '                    cur->height += (cur->velocity * 0x2AA) >> 10;\n'
                                        '                    cur->velocity -= cur->velocity >> 7;\n'
                                        '                    cur++;\n'
                                        '                }\n'
                                        '                cur += 2;\n',
                                        '            right = (WaveCell*)zone->cells + zone->paddedGridWidth + 1;\n'
                                        '            for (row = 1; row < zone->paddedGridHeight - 1; row++) {\n'
                                        '                for (col = 1; col < zone->paddedGridWidth - 1; col++) {\n'
                                        '                    right->height += (right->velocity * 0x2AA) >> 10;\n'
                                        '                    right->velocity -= right->velocity >> 7;\n'
                                        '                    right++;\n'
                                        '                }\n'
                                        '                right += 2;\n')],
 'c_prev_cur__r_prev_cur__d_cell': [('    WaveCell* cur;\n    s32 p;\n',
                                     '    WaveCell* cur;\n    WaveCell* left;\n    WaveCell* right;\n    s32 p;\n'),
                                    ('                    cell = (WaveCell*)zone->cells + col;\n'
                                     '                    cur = cell + zone->paddedGridWidth;\n'
                                     '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                                     '                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n'
                                     '                        cell = cur;\n'
                                     '                        cur += zone->paddedGridWidth;\n'
                                     '                    }\n',
                                     '                    prev = (WaveCell*)zone->cells + col;\n'
                                     '                    cur = prev + zone->paddedGridWidth;\n'
                                     '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                                     '                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                                     '                        prev = cur;\n'
                                     '                        cur += zone->paddedGridWidth;\n'
                                     '                    }\n'),
                                    ('                    prev = (WaveCell*)zone->cells + row * '
                                     'zone->paddedGridWidth;\n'
                                     '                    cur = prev + 1;\n'
                                     '                    for (col = 1; col < zone->paddedGridWidth; col++) {\n'
                                     '                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                                     '                        prev = cur;\n'
                                     '                        cur++;\n'
                                     '                    }\n',
                                     '                    prev = (WaveCell*)zone->cells + row * '
                                     'zone->paddedGridWidth;\n'
                                     '                    cur = prev + 1;\n'
                                     '                    for (col = 1; col < zone->paddedGridWidth; col++) {\n'
                                     '                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                                     '                        prev = cur;\n'
                                     '                        cur++;\n'
                                     '                    }\n'),
                                    ('            cur = (WaveCell*)zone->cells + zone->paddedGridWidth + 1;\n'
                                     '            for (row = 1; row < zone->paddedGridHeight - 1; row++) {\n'
                                     '                for (col = 1; col < zone->paddedGridWidth - 1; col++) {\n'
                                     '                    cur->height += (cur->velocity * 0x2AA) >> 10;\n'
                                     '                    cur->velocity -= cur->velocity >> 7;\n'
                                     '                    cur++;\n'
                                     '                }\n'
                                     '                cur += 2;\n',
                                     '            cell = (WaveCell*)zone->cells + zone->paddedGridWidth + 1;\n'
                                     '            for (row = 1; row < zone->paddedGridHeight - 1; row++) {\n'
                                     '                for (col = 1; col < zone->paddedGridWidth - 1; col++) {\n'
                                     '                    cell->height += (cell->velocity * 0x2AA) >> 10;\n'
                                     '                    cell->velocity -= cell->velocity >> 7;\n'
                                     '                    cell++;\n'
                                     '                }\n'
                                     '                cell += 2;\n')],
 'c_cell_cur__r_prev_cur__d_cell': [('    WaveCell* cur;\n    s32 p;\n',
                                     '    WaveCell* cur;\n    WaveCell* left;\n    WaveCell* right;\n    s32 p;\n'),
                                    ('                    cell = (WaveCell*)zone->cells + col;\n'
                                     '                    cur = cell + zone->paddedGridWidth;\n'
                                     '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                                     '                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n'
                                     '                        cell = cur;\n'
                                     '                        cur += zone->paddedGridWidth;\n'
                                     '                    }\n',
                                     '                    cell = (WaveCell*)zone->cells + col;\n'
                                     '                    cur = cell + zone->paddedGridWidth;\n'
                                     '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                                     '                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n'
                                     '                        cell = cur;\n'
                                     '                        cur += zone->paddedGridWidth;\n'
                                     '                    }\n'),
                                    ('                    prev = (WaveCell*)zone->cells + row * '
                                     'zone->paddedGridWidth;\n'
                                     '                    cur = prev + 1;\n'
                                     '                    for (col = 1; col < zone->paddedGridWidth; col++) {\n'
                                     '                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                                     '                        prev = cur;\n'
                                     '                        cur++;\n'
                                     '                    }\n',
                                     '                    prev = (WaveCell*)zone->cells + row * '
                                     'zone->paddedGridWidth;\n'
                                     '                    cur = prev + 1;\n'
                                     '                    for (col = 1; col < zone->paddedGridWidth; col++) {\n'
                                     '                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                                     '                        prev = cur;\n'
                                     '                        cur++;\n'
                                     '                    }\n'),
                                    ('            cur = (WaveCell*)zone->cells + zone->paddedGridWidth + 1;\n'
                                     '            for (row = 1; row < zone->paddedGridHeight - 1; row++) {\n'
                                     '                for (col = 1; col < zone->paddedGridWidth - 1; col++) {\n'
                                     '                    cur->height += (cur->velocity * 0x2AA) >> 10;\n'
                                     '                    cur->velocity -= cur->velocity >> 7;\n'
                                     '                    cur++;\n'
                                     '                }\n'
                                     '                cur += 2;\n',
                                     '            cell = (WaveCell*)zone->cells + zone->paddedGridWidth + 1;\n'
                                     '            for (row = 1; row < zone->paddedGridHeight - 1; row++) {\n'
                                     '                for (col = 1; col < zone->paddedGridWidth - 1; col++) {\n'
                                     '                    cell->height += (cell->velocity * 0x2AA) >> 10;\n'
                                     '                    cell->velocity -= cell->velocity >> 7;\n'
                                     '                    cell++;\n'
                                     '                }\n'
                                     '                cell += 2;\n')],
 'c_prev_cur__r_cell_cur__d_cell': [('    WaveCell* cur;\n    s32 p;\n',
                                     '    WaveCell* cur;\n    WaveCell* left;\n    WaveCell* right;\n    s32 p;\n'),
                                    ('                    cell = (WaveCell*)zone->cells + col;\n'
                                     '                    cur = cell + zone->paddedGridWidth;\n'
                                     '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                                     '                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n'
                                     '                        cell = cur;\n'
                                     '                        cur += zone->paddedGridWidth;\n'
                                     '                    }\n',
                                     '                    prev = (WaveCell*)zone->cells + col;\n'
                                     '                    cur = prev + zone->paddedGridWidth;\n'
                                     '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                                     '                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                                     '                        prev = cur;\n'
                                     '                        cur += zone->paddedGridWidth;\n'
                                     '                    }\n'),
                                    ('                    prev = (WaveCell*)zone->cells + row * '
                                     'zone->paddedGridWidth;\n'
                                     '                    cur = prev + 1;\n'
                                     '                    for (col = 1; col < zone->paddedGridWidth; col++) {\n'
                                     '                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                                     '                        prev = cur;\n'
                                     '                        cur++;\n'
                                     '                    }\n',
                                     '                    cell = (WaveCell*)zone->cells + row * '
                                     'zone->paddedGridWidth;\n'
                                     '                    cur = cell + 1;\n'
                                     '                    for (col = 1; col < zone->paddedGridWidth; col++) {\n'
                                     '                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n'
                                     '                        cell = cur;\n'
                                     '                        cur++;\n'
                                     '                    }\n'),
                                    ('            cur = (WaveCell*)zone->cells + zone->paddedGridWidth + 1;\n'
                                     '            for (row = 1; row < zone->paddedGridHeight - 1; row++) {\n'
                                     '                for (col = 1; col < zone->paddedGridWidth - 1; col++) {\n'
                                     '                    cur->height += (cur->velocity * 0x2AA) >> 10;\n'
                                     '                    cur->velocity -= cur->velocity >> 7;\n'
                                     '                    cur++;\n'
                                     '                }\n'
                                     '                cur += 2;\n',
                                     '            cell = (WaveCell*)zone->cells + zone->paddedGridWidth + 1;\n'
                                     '            for (row = 1; row < zone->paddedGridHeight - 1; row++) {\n'
                                     '                for (col = 1; col < zone->paddedGridWidth - 1; col++) {\n'
                                     '                    cell->height += (cell->velocity * 0x2AA) >> 10;\n'
                                     '                    cell->velocity -= cell->velocity >> 7;\n'
                                     '                    cell++;\n'
                                     '                }\n'
                                     '                cell += 2;\n')],
 'c_prev_cur__r_cell_cur__d_cur': [('    WaveCell* cur;\n    s32 p;\n',
                                    '    WaveCell* cur;\n    WaveCell* left;\n    WaveCell* right;\n    s32 p;\n'),
                                   ('                    cell = (WaveCell*)zone->cells + col;\n'
                                    '                    cur = cell + zone->paddedGridWidth;\n'
                                    '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                                    '                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n'
                                    '                        cell = cur;\n'
                                    '                        cur += zone->paddedGridWidth;\n'
                                    '                    }\n',
                                    '                    prev = (WaveCell*)zone->cells + col;\n'
                                    '                    cur = prev + zone->paddedGridWidth;\n'
                                    '                    for (row = 1; row < zone->paddedGridHeight; row++) {\n'
                                    '                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                                    '                        prev = cur;\n'
                                    '                        cur += zone->paddedGridWidth;\n'
                                    '                    }\n'),
                                   ('                    prev = (WaveCell*)zone->cells + row * zone->paddedGridWidth;\n'
                                    '                    cur = prev + 1;\n'
                                    '                    for (col = 1; col < zone->paddedGridWidth; col++) {\n'
                                    '                        COUPLE_WAVE_CELLS(prev, cur, 5, 9);\n'
                                    '                        prev = cur;\n'
                                    '                        cur++;\n'
                                    '                    }\n',
                                    '                    cell = (WaveCell*)zone->cells + row * zone->paddedGridWidth;\n'
                                    '                    cur = cell + 1;\n'
                                    '                    for (col = 1; col < zone->paddedGridWidth; col++) {\n'
                                    '                        COUPLE_WAVE_CELLS(cell, cur, 5, 9);\n'
                                    '                        cell = cur;\n'
                                    '                        cur++;\n'
                                    '                    }\n'),
                                   ('            cur = (WaveCell*)zone->cells + zone->paddedGridWidth + 1;\n'
                                    '            for (row = 1; row < zone->paddedGridHeight - 1; row++) {\n'
                                    '                for (col = 1; col < zone->paddedGridWidth - 1; col++) {\n'
                                    '                    cur->height += (cur->velocity * 0x2AA) >> 10;\n'
                                    '                    cur->velocity -= cur->velocity >> 7;\n'
                                    '                    cur++;\n'
                                    '                }\n'
                                    '                cur += 2;\n',
                                    '            cur = (WaveCell*)zone->cells + zone->paddedGridWidth + 1;\n'
                                    '            for (row = 1; row < zone->paddedGridHeight - 1; row++) {\n'
                                    '                for (col = 1; col < zone->paddedGridWidth - 1; col++) {\n'
                                    '                    cur->height += (cur->velocity * 0x2AA) >> 10;\n'
                                    '                    cur->velocity -= cur->velocity >> 7;\n'
                                    '                    cur++;\n'
                                    '                }\n'
                                    '                cur += 2;\n')]}

TRIED = {'inplace': "2026-12-04: 33/2 against the source's 33/2; seeded from an earlier agent's scratch file",
 'maxLap inplace': "2026-12-04: 144/84 against the source's 33/2; seeded from an earlier agent's scratch file",
 'pad after vel': "2026-12-04: did not compile against the source's 33/2; seeded from an earlier agent's scratch file",
 'col_prev_cur': "2026-12-04: 51/4 against the source's 33/2; seeded from an earlier agent's scratch file",
 'col_cell_prev': "2026-12-04: 43/3 against the source's 33/2; seeded from an earlier agent's scratch file",
 'col_prev_cell': "2026-12-04: 44/4 against the source's 33/2; seeded from an earlier agent's scratch file",
 'col_cur_cell': "2026-12-04: 34/3 against the source's 33/2; seeded from an earlier agent's scratch file",
 'col_cur_prev': "2026-12-04: 43/4 against the source's 33/2; seeded from an earlier agent's scratch file",
 'cell_top': "2026-12-04: 33/2 against the source's 33/2; seeded from an earlier agent's scratch file",
 'inner_cur': "2026-12-04: 46/11 against the source's 33/2; seeded from an earlier agent's scratch file",
 'inner_cur_step': "2026-12-04: 38/9 against the source's 33/2; seeded from an earlier agent's scratch file",
 'cur_from_cells': "2026-12-04: 33/2 against the source's 33/2; seeded from an earlier agent's scratch file",
 'both_step': "2026-12-04: 34/4 against the source's 33/2; seeded from an earlier agent's scratch file",
 'for_header': "2026-12-04: 33/2 against the source's 33/2; seeded from an earlier agent's scratch file",
 'swap': "2026-12-06: 33/2 against the source's 33/2",
 'dec': "2026-12-04: 33/2 against the source's 33/2; seeded from an earlier agent's scratch file",
 'if': "2026-12-04: 145/111 against the source's 33/2; seeded from an earlier agent's scratch file",
 'tern': "2026-12-04: 263/274 against the source's 33/2; seeded from an earlier agent's scratch file",
 'maxdecl': "2026-12-04: 33/2 against the source's 33/2; seeded from an earlier agent's scratch file",
 'lapdecl': "2026-12-04: 33/2 against the source's 33/2; seeded from an earlier agent's scratch file",
 'swapmul': "2026-12-04: 33/2 against the source's 33/2; seeded from an earlier agent's scratch file",
 'swapint': "2026-12-04: 33/2 against the source's 33/2; seeded from an earlier agent's scratch file",
 'eq': "2026-12-04: 35/4 against the source's 33/2; seeded from an earlier agent's scratch file",
 'p4': "2026-12-04: 33/2 against the source's 33/2; seeded from an earlier agent's scratch file",
 'fn_diffsum_end': "2026-12-06: 37/2 against the source's 33/2",
 'fn_sumdiff_end': "2026-12-06: 37/2 against the source's 33/2",
 'fn_diffsum_top': "2026-12-06: 43/2 against the source's 33/2",
 'fn_diffsum_after_cur': "2026-12-06: 37/2 against the source's 33/2",
 'fn_diffsum_after_p': "2026-12-06: 37/2 against the source's 33/2",
 'fn_diffsum_col_only': "2026-12-06: 33/2 against the source's 33/2",
 'fn_diffsum_row_only': "2026-12-06: 33/2 against the source's 33/2",
 'lap_in_loop_top': "2026-12-06: 149/91 against the source's 33/2",
 'lap_in_loop_after_zone': "2026-12-06: 149/91 against the source's 33/2",
 'lap_andassign': "2026-12-06: 33/2 against the source's 33/2",
 'lap_inline_expr': "2026-12-06: 238/93 against the source's 33/2",
 'maxLap_after_loop': "2026-12-06: 144/84 against the source's 33/2",
 'col_in_for_herenext': "2026-12-06: 50/3 against the source's 33/2",
 'row_in_for_herenext': "2026-12-06: 153/84 against the source's 33/2",
 'both_in_for_herenext': "2026-12-06: 161/85 against the source's 33/2",
 'col_in_if_herenext': "2026-12-06: 50/3 against the source's 33/2",
 'row_in_if_herenext': "2026-12-06: 153/84 against the source's 33/2",
 'both_in_if_herenext': "2026-12-06: 161/85 against the source's 33/2",
 'grid_if_herenext': "2026-12-06: 162/86 against the source's 33/2",
 'fn_herenext_both': "2026-12-06: 162/86 against the source's 33/2",
 'fn_herenext_col': "2026-12-06: 50/3 against the source's 33/2",
 'fn_herenext_row': "2026-12-06: 153/84 against the source's 33/2",
 'fn_top_herenext_both': "2026-12-06: 162/86 against the source's 33/2",
 'noloc_both': "2026-12-06: 71/34 against the source's 33/2",
 'noloc_col': "2026-12-06: 47/18 against the source's 33/2",
 'noloc_row': "2026-12-06: 57/18 against the source's 33/2",
 'sumfirst_both': "2026-12-06: 41/10 against the source's 33/2",
 'sumfirst_col': "2026-12-06: 34/6 against the source's 33/2",
 'sumfirst_row': "2026-12-06: 40/6 against the source's 33/2",
 'hloc_both': "2026-12-06: 48/2 against the source's 33/2",
 'hloc_col': "2026-12-06: 34/2 against the source's 33/2",
 'hloc_row': "2026-12-06: 47/2 against the source's 33/2",
 'aplus_both': "2026-12-06: 39/6 against the source's 33/2",
 'aplus_col': "2026-12-06: 34/4 against the source's 33/2",
 'aplus_row': "2026-12-06: 38/4 against the source's 33/2",
 'swapops_both': "2026-12-06: 35/2 against the source's 33/2",
 'swapops_col': "2026-12-06: 33/2 against the source's 33/2",
 'swapops_row': "2026-12-06: 35/2 against the source's 33/2",
 'diffonly_both': "2026-12-06: 64/14 against the source's 33/2",
 'diffonly_col': "2026-12-06: 42/8 against the source's 33/2",
 'diffonly_row': "2026-12-06: 55/8 against the source's 33/2",
 'p_lap1': "2026-12-07: 33/2 against the source's 33/2; fakematch",
 'p_bit': "2026-12-07: 33/2 against the source's 33/2; fakematch",
 'p_bit2': "2026-12-07: 33/2 against the source's 33/2; fakematch",
 'p_shr': "2026-12-07: 28/0 against the source's 33/2; fakematch",
 'p_neg': "2026-12-07: 28/0 against the source's 33/2; fakematch",
 'p_mul': "2026-12-07: 28/0 against the source's 33/2; fakematch",
 'p_lap8': "2026-12-07: 33/2 against the source's 33/2; fakematch",
 'p_maxlap': "2026-12-07: 33/2 against the source's 33/2; fakematch",
 'p_bothlap': "2026-12-07: 33/2 against the source's 33/2; fakematch",
 'p_eq': "2026-12-07: 28/0 against the source's 33/2; fakematch",
 'p_lap1x2': "2026-12-07: 33/2 against the source's 33/2; fakematch",
 'inlfn_both': "2026-12-07: 66/2 against the source's 33/2",
 'inlfn_col': "2026-12-07: 44/2 against the source's 33/2",
 'inlfn_row': "2026-12-07: 55/2 against the source's 33/2",
 'inlfn2_both': "2026-12-07: 66/2 against the source's 33/2",
 'inlfn_both_step': "2026-12-07: 66/2 against the source's 33/2",
 'c_prev_cur__r_left_right__d_cell': "2026-12-07: 62/3 against the source's 33/2",
 'c_prev_cur__r_left_right__d_cur': "2026-12-07: 50/3 against the source's 33/2",
 'c_cell_cur__r_left_right__d_cur': "2026-12-07: 153/84 against the source's 33/2",
 'c_cell_cur__r_left_right__d_cell': "2026-12-07: 165/84 against the source's 33/2",
 'c_prev_cur__r_left_right__d_right': "2026-12-07: 50/3 against the source's 33/2",
 'c_cell_cur__r_left_right__d_right': "2026-12-07: 153/84 against the source's 33/2",
 'c_prev_cur__r_prev_cur__d_cell': "2026-12-07: 174/85 against the source's 33/2",
 'c_cell_cur__r_prev_cur__d_cell': "2026-12-07: 156/83 against the source's 33/2",
 'c_prev_cur__r_cell_cur__d_cell': "2026-12-07: 181/85 against the source's 33/2",
 'c_prev_cur__r_cell_cur__d_cur': "2026-12-07: 169/85 against the source's 33/2"}
