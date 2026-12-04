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
         '0xFFF])) - cell->height) >> 3;')]}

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
 'swap': "2026-12-04: 33/2 against the source's 33/2; seeded from an earlier agent's scratch file",
 'dec': "2026-12-04: 33/2 against the source's 33/2; seeded from an earlier agent's scratch file",
 'if': "2026-12-04: 145/111 against the source's 33/2; seeded from an earlier agent's scratch file",
 'tern': "2026-12-04: 263/274 against the source's 33/2; seeded from an earlier agent's scratch file",
 'maxdecl': "2026-12-04: 33/2 against the source's 33/2; seeded from an earlier agent's scratch file",
 'lapdecl': "2026-12-04: 33/2 against the source's 33/2; seeded from an earlier agent's scratch file",
 'swapmul': "2026-12-04: 33/2 against the source's 33/2; seeded from an earlier agent's scratch file",
 'swapint': "2026-12-04: 33/2 against the source's 33/2; seeded from an earlier agent's scratch file",
 'eq': "2026-12-04: 35/4 against the source's 33/2; seeded from an earlier agent's scratch file",
 'p4': "2026-12-04: 33/2 against the source's 33/2; seeded from an earlier agent's scratch file"}
