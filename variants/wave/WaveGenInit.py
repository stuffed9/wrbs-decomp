# Spellings tried on wave:WaveGenInit, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'nopad': [('    f32 ampX;\n    PAD_STACK(4);\n', '    f32 ampX;\n')],
 'zone_walk': [('    region = cfg->regions;\n'
                '    for (n = 0; region->angle1 != -1 && n < 12; n++) {\n'
                '        zone = &WaveZones[n];\n',
                '    region = cfg->regions;\n'
                '    zone = WaveZones;\n'
                '    for (n = 0; region->angle1 != -1 && n < 12; n++) {\n'),
               ('        region++;\n    }\n    if (WaveZoneCellPhaseOffsetsBuf',
                '        region++;\n        zone++;\n    }\n    if (WaveZoneCellPhaseOffsetsBuf')],
 'zone_walk_zone_first': [('    region = cfg->regions;\n'
                           '    for (n = 0; region->angle1 != -1 && n < 12; n++) {\n'
                           '        zone = &WaveZones[n];\n',
                           '    zone = WaveZones;\n'
                           '    region = cfg->regions;\n'
                           '    for (n = 0; region->angle1 != -1 && n < 12; n++) {\n'),
                          ('        region++;\n    }\n    if (WaveZoneCellPhaseOffsetsBuf',
                           '        zone++;\n        region++;\n    }\n    if (WaveZoneCellPhaseOffsetsBuf')],
 'region_before_counts': [('    numCells = 0;\n    numPaddedCells = 0;\n    region = cfg->regions;\n',
                           '    region = cfg->regions;\n    numCells = 0;\n    numPaddedCells = 0;\n')],
 'region_mid_counts': [('    numCells = 0;\n    numPaddedCells = 0;\n    region = cfg->regions;\n',
                        '    numCells = 0;\n    region = cfg->regions;\n    numPaddedCells = 0;\n')],
 'region_init_in_for': [('    region = cfg->regions;\n    for (n = 0; region',
                         '    for (n = 0, region = cfg->regions; region')],
 'mask_from_log2': [('    OceanSim.cellMask = OceanSim.cellSize - 1;\n',
                     '    OceanSim.cellMask = (1 << OceanSim.cellSizeLog2) - 1;\n')],
 'mask_minus_first': [('    OceanSim.cellMask = OceanSim.cellSize - 1;\n',
                       '    OceanSim.cellMask = -1 + OceanSim.cellSize;\n')],
 'mask_tilde': [('    OceanSim.cellMask = OceanSim.cellSize - 1;\n',
                 '    OceanSim.cellMask = ~(-1 << OceanSim.cellSizeLog2);\n')],
 'r8828_ge': [('        if (OceanSim.unk8828 <= OceanSim.unk8824) {\n',
               '        if (OceanSim.unk8824 >= OceanSim.unk8828) {\n')],
 'r8828_lt': [('        if (OceanSim.unk8828 <= OceanSim.unk8824) {\n',
               '        if (!(OceanSim.unk8824 < OceanSim.unk8828)) {\n')],
 'r8828_plus_first': [('            OceanSim.unk8828 = OceanSim.unk8824 + 1;\n',
                       '            OceanSim.unk8828 = 1 + OceanSim.unk8824;\n')],
 'size_then_mask_swap_ops': [('    OceanSim.cellMask = OceanSim.cellSize - 1;\n',
                              '    OceanSim.cellMask = OceanSim.cellSize + -1;\n')],
 'chain': [('    OceanSim.cellSize = 1 << OceanSim.cellSizeLog2;\n    OceanSim.cellMask = OceanSim.cellSize - 1;\n',
            '    OceanSim.cellMask = (OceanSim.cellSize = 1 << OceanSim.cellSizeLog2) - 1;\n')],
 'crest print none': [('        DEBUG_PRINT("crest tint %d %d %d %d\\n", '
                       'OceanCrestTintConfigTable[CourseId][WeatherIndex].tintR,\n'
                       '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintG,\n'
                       '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintB,\n'
                       '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintA);\n',
                       '')],
 'crest print via tint': [('        DEBUG_PRINT("crest tint %d %d %d %d\\n", '
                           'OceanCrestTintConfigTable[CourseId][WeatherIndex].tintR,\n'
                           '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintG,\n'
                           '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintB,\n'
                           '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintA);\n',
                           '        DEBUG_PRINT("crest tint %d %d %d %d\\n", tint->tintR, tint->tintG, tint->tintB, '
                           'tint->tintA);\n')],
 'crest print tbl minAmp': [('        DEBUG_PRINT("crest tint %d %d %d %d\\n", '
                             'OceanCrestTintConfigTable[CourseId][WeatherIndex].tintR,\n'
                             '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintG,\n'
                             '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintB,\n'
                             '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintA);\n',
                             '        DEBUG_PRINT("crest tint min amplitude %d\\n", '
                             'OceanCrestTintConfigTable[CourseId][WeatherIndex].minOceanAmplitude);\n')],
 'crest print tbl tintA': [('        DEBUG_PRINT("crest tint %d %d %d %d\\n", '
                            'OceanCrestTintConfigTable[CourseId][WeatherIndex].tintR,\n'
                            '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintG,\n'
                            '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintB,\n'
                            '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintA);\n',
                            '        DEBUG_PRINT("crest tint %d\\n", '
                            'OceanCrestTintConfigTable[CourseId][WeatherIndex].tintA);\n')],
 'crest print tbl gba': [('        DEBUG_PRINT("crest tint %d %d %d %d\\n", '
                          'OceanCrestTintConfigTable[CourseId][WeatherIndex].tintR,\n'
                          '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintG,\n'
                          '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintB,\n'
                          '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintA);\n',
                          '        DEBUG_PRINT("crest tint %d %d %d\\n", '
                          'OceanCrestTintConfigTable[CourseId][WeatherIndex].tintG, '
                          'OceanCrestTintConfigTable[CourseId][WeatherIndex].tintB, '
                          'OceanCrestTintConfigTable[CourseId][WeatherIndex].tintA);\n')],
 'crest print tbl rgba radii': [('        DEBUG_PRINT("crest tint %d %d %d %d\\n", '
                                 'OceanCrestTintConfigTable[CourseId][WeatherIndex].tintR,\n'
                                 '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintG,\n'
                                 '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintB,\n'
                                 '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintA);\n',
                                 '        DEBUG_PRINT("crest tint %d %d %d %d, radii %d %d\\n", '
                                 'OceanCrestTintConfigTable[CourseId][WeatherIndex].tintR, '
                                 'OceanCrestTintConfigTable[CourseId][WeatherIndex].tintG, '
                                 'OceanCrestTintConfigTable[CourseId][WeatherIndex].tintB, '
                                 'OceanCrestTintConfigTable[CourseId][WeatherIndex].tintA, '
                                 'OceanCrestTintConfigTable[CourseId][WeatherIndex].innerRadiusMaybe, '
                                 'OceanCrestTintConfigTable[CourseId][WeatherIndex].outerRadiusHalfMaybe);\n')],
 'course weather + rgba': [('        DEBUG_PRINT("crest tint %d %d %d %d\\n", '
                            'OceanCrestTintConfigTable[CourseId][WeatherIndex].tintR,\n'
                            '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintG,\n'
                            '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintB,\n'
                            '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintA);\n',
                            '        DEBUG_PRINT("course %d weather %d: crest tint %d %d %d %d\\n", CourseId, '
                            'WeatherIndex, OceanCrestTintConfigTable[CourseId][WeatherIndex].tintR,\n'
                            '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintG,\n'
                            '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintB,\n'
                            '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintA);\n')],
 'course + rgba': [('        DEBUG_PRINT("crest tint %d %d %d %d\\n", '
                    'OceanCrestTintConfigTable[CourseId][WeatherIndex].tintR,\n'
                    '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintG,\n'
                    '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintB,\n'
                    '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintA);\n',
                    '        DEBUG_PRINT("course %d: crest tint %d %d %d %d\\n", CourseId, '
                    'OceanCrestTintConfigTable[CourseId][WeatherIndex].tintR,\n'
                    '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintG,\n'
                    '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintB,\n'
                    '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintA);\n')],
 'row ptr + rgba': [('        DEBUG_PRINT("crest tint %d %d %d %d\\n", '
                     'OceanCrestTintConfigTable[CourseId][WeatherIndex].tintR,\n'
                     '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintG,\n'
                     '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintB,\n'
                     '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintA);\n',
                     '        DEBUG_PRINT("course table %p: crest tint %d %d %d %d\\n", '
                     'OceanCrestTintConfigTable[CourseId], OceanCrestTintConfigTable[CourseId][WeatherIndex].tintR,\n'
                     '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintG,\n'
                     '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintB,\n'
                     '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintA);\n')],
 'row ptr print before': [('        DEBUG_PRINT("crest tint %d %d %d %d\\n", '
                           'OceanCrestTintConfigTable[CourseId][WeatherIndex].tintR,\n'
                           '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintG,\n'
                           '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintB,\n'
                           '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintA);\n',
                           '        DEBUG_PRINT("course tints %p\\n", OceanCrestTintConfigTable[CourseId]);\n'
                           '        DEBUG_PRINT("crest tint %d %d %d %d\\n", '
                           'OceanCrestTintConfigTable[CourseId][WeatherIndex].tintR,\n'
                           '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintG,\n'
                           '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintB,\n'
                           '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintA);\n')],
 'row0 + rgba': [('        DEBUG_PRINT("crest tint %d %d %d %d\\n", '
                  'OceanCrestTintConfigTable[CourseId][WeatherIndex].tintR,\n'
                  '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintG,\n'
                  '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintB,\n'
                  '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintA);\n',
                  '        DEBUG_PRINT("course %d: crest tint %d %d %d %d\\n", '
                  'OceanCrestTintConfigTable[CourseId][0].tintR, '
                  'OceanCrestTintConfigTable[CourseId][WeatherIndex].tintR,\n'
                  '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintG,\n'
                  '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintB,\n'
                  '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintA);\n')],
 'entry addr + rgba': [('        DEBUG_PRINT("crest tint %d %d %d %d\\n", '
                        'OceanCrestTintConfigTable[CourseId][WeatherIndex].tintR,\n'
                        '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintG,\n'
                        '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintB,\n'
                        '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintA);\n',
                        '        DEBUG_PRINT("%p: crest tint %d %d %d %d\\n", '
                        '&OceanCrestTintConfigTable[CourseId][WeatherIndex], '
                        'OceanCrestTintConfigTable[CourseId][WeatherIndex].tintR,\n'
                        '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintG,\n'
                        '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintB,\n'
                        '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintA);\n')],
 'row plus weather + rgba': [('        DEBUG_PRINT("crest tint %d %d %d %d\\n", '
                              'OceanCrestTintConfigTable[CourseId][WeatherIndex].tintR,\n'
                              '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintG,\n'
                              '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintB,\n'
                              '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintA);\n',
                              '        DEBUG_PRINT("%p: crest tint %d %d %d %d\\n", '
                              'OceanCrestTintConfigTable[CourseId] + WeatherIndex, '
                              'OceanCrestTintConfigTable[CourseId][WeatherIndex].tintR,\n'
                              '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintG,\n'
                              '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintB,\n'
                              '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintA);\n')],
 'sizeof-ish row index': [('        DEBUG_PRINT("crest tint %d %d %d %d\\n", '
                           'OceanCrestTintConfigTable[CourseId][WeatherIndex].tintR,\n'
                           '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintG,\n'
                           '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintB,\n'
                           '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintA);\n',
                           '        DEBUG_PRINT("%p: crest tint %d %d %d %d\\n", &OceanCrestTintConfigTable[CourseId], '
                           'OceanCrestTintConfigTable[CourseId][WeatherIndex].tintR,\n'
                           '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintG,\n'
                           '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintB,\n'
                           '                    OceanCrestTintConfigTable[CourseId][WeatherIndex].tintA);\n')],
 'pad2_first': [('(region->gridWidth + zone->gridPadding * 2) *\n'
                 '                              (region->gridHeight + zone->gridPadding * 2)',
                 '(region->gridWidth + 2 * zone->gridPadding) *\n'
                 '                              (region->gridHeight + 2 * zone->gridPadding)')],
 'pad_ge16': [('if (zone->gridPadding > 15) {', 'if (zone->gridPadding >= 16) {')],
 'cells_hw': [('numCells += region->gridWidth * region->gridHeight;',
               'numCells += region->gridHeight * region->gridWidth;')],
 'amp_le': [('OceanSim.amplitude < tint->minOceanAmplitude ||', 'tint->minOceanAmplitude > OceanSim.amplitude ||')],
 'mask_from_log': [('OceanSim.cellMask = OceanSim.cellSize - 1;', 'OceanSim.cellMask = OceanSim.cellSize - 1;\n')],
 'rng_before_memset': [('    memset(OceanSim.splashSources, 0, sizeof(OceanSim.splashSources));\n'
                        '    OceanSim.rngState = 0;',
                        '    OceanSim.rngState = 0;\n'
                        '    memset(OceanSim.splashSources, 0, sizeof(OceanSim.splashSources));')],
 'water_before_amp': [('    OceanSim.amplitude = cfg->oceanWaveAmplitude;\n'
                       '    CurrentWaterLevel = cfg->waterLevelLap0;',
                       '    CurrentWaterLevel = cfg->waterLevelLap0;\n'
                       '    OceanSim.amplitude = cfg->oceanWaveAmplitude;')],
 'cur_after_lap': [('    CurrentWaterLevel = cfg->waterLevelLap0;\n    WaterLevelPerLap[0] = cfg->waterLevelLap0;',
                    '    WaterLevelPerLap[0] = cfg->waterLevelLap0;\n    CurrentWaterLevel = cfg->waterLevelLap0;')],
 'cur_from_lap': [('    CurrentWaterLevel = cfg->waterLevelLap0;\n    WaterLevelPerLap[0] = cfg->waterLevelLap0;',
                   '    WaterLevelPerLap[0] = cfg->waterLevelLap0;\n    CurrentWaterLevel = WaterLevelPerLap[0];')],
 'amp_lt2_last': [('OceanSim.amplitude < 2 ||\n        (tint', 'OceanSim.amplitude <= 1 ||\n        (tint')],
 'edge local first': [('                    t = (ampZ - 0.5f) / 0.5f;\n'
                       '                    ampZ = (1.0f - t) + t * (((region->flags >> 4) & 7) / 7.0f);\n',
                       '                    edge = ((region->flags >> 4) & 7) / 7.0f;\n'
                       '                    t = (ampZ - 0.5f) / 0.5f;\n'
                       '                    ampZ = (1.0f - t) + t * edge;\n'),
                      ('    f32 t;\n    f32 ampZ;\n', '    f32 t;\n    f32 edge;\n    f32 ampZ;\n')],
 'edge in ampX first': [('                    t = (ampZ - 0.5f) / 0.5f;\n'
                         '                    ampZ = (1.0f - t) + t * (((region->flags >> 4) & 7) / 7.0f);\n',
                         '                    ampX = ((region->flags >> 4) & 7) / 7.0f;\n'
                         '                    t = (ampZ - 0.5f) / 0.5f;\n'
                         '                    ampZ = (1.0f - t) + t * ampX;\n')],
 't written out': [('                    t = (ampZ - 0.5f) / 0.5f;\n'
                    '                    ampZ = (1.0f - t) + t * (((region->flags >> 4) & 7) / 7.0f);\n',
                    '                    ampZ = (1.0f - (ampZ - 0.5f) / 0.5f) + (ampZ - 0.5f) / 0.5f * ((region->flags '
                    '>> 4) & 7) / 7.0f;\n'),
                   ('    f32 t;\n    f32 ampZ;\n', '    f32 ampZ;\n')],
 't written out, edge first in product': [('                    t = (ampZ - 0.5f) / 0.5f;\n'
                                           '                    ampZ = (1.0f - t) + t * (((region->flags >> 4) & 7) / '
                                           '7.0f);\n',
                                           '                    ampZ = (1.0f - (ampZ - 0.5f) / 0.5f) + ((region->flags '
                                           '>> 4) & 7) / 7.0f * (ampZ - 0.5f) / 0.5f;\n'),
                                          ('    f32 t;\n    f32 ampZ;\n', '    f32 ampZ;\n')],
 't reuses ampZ': [('                    t = (ampZ - 0.5f) / 0.5f;\n'
                    '                    ampZ = (1.0f - t) + t * (((region->flags >> 4) & 7) / 7.0f);\n',
                    '                    ampZ = (ampZ - 0.5f) / 0.5f;\n'
                    '                    ampZ = (1.0f - ampZ) + ampZ * (((region->flags >> 4) & 7) / 7.0f);\n'),
                   ('    f32 t;\n    f32 ampZ;\n', '    f32 ampZ;\n')],
 'edge inline instead of cfg inline': [('// fabricated\nstatic inline WaveGenConfig* GetWaveGenConfig(',
                                        '// fabricated\n'
                                        'static inline f32 EdgeFade(WaveRegionConfig* region) {\n'
                                        '    return ((region->flags >> 4) & 7) / 7.0f;\n'
                                        '}\n'
                                        '\n'
                                        '// fabricated\n'
                                        'static inline WaveGenConfig* GetWaveGenConfig('),
                                       ('                    t = (ampZ - 0.5f) / 0.5f;\n'
                                        '                    ampZ = (1.0f - t) + t * (((region->flags >> 4) & 7) / '
                                        '7.0f);\n',
                                        '                    ampZ = (1.0f - (ampZ - 0.5f) / 0.5f) + (ampZ - 0.5f) / '
                                        '0.5f * EdgeFade(region);\n'),
                                       ('    f32 t;\n    f32 ampZ;\n', '    f32 ampZ;\n'),
                                       ('cfg = GetWaveGenConfig(course, weather);',
                                        'cfg = course >= 10 ? &EmptyWaveGenConfig : '
                                        '&WaveGenConfigTable[course][weather];')],
 'fade helper (edge, t)': [('// fabricated\nstatic inline WaveGenConfig* GetWaveGenConfig(',
                            '// fabricated\n'
                            'static inline f32 FadeTo(f32 edge, f32 t) {\n'
                            '    return (1.0f - t) + t * edge;\n'
                            '}\n'
                            '\n'
                            '// fabricated\n'
                            'static inline WaveGenConfig* GetWaveGenConfig('),
                           ('                    t = (ampZ - 0.5f) / 0.5f;\n'
                            '                    ampZ = (1.0f - t) + t * (((region->flags >> 4) & 7) / 7.0f);\n',
                            '                    ampZ = FadeTo(((region->flags >> 4) & 7) / 7.0f, (ampZ - 0.5f) / '
                            '0.5f);\n'),
                           ('    f32 t;\n    f32 ampZ;\n', '    f32 ampZ;\n')]}

TRIED = {'nopad': "2026-12-04: 173/96 against the source's 96/4; seeded from an earlier agent's scratch file",
 'zone_walk': "2026-12-04: 112/17 against the source's 91/1",
 'zone_walk_zone_first': "2026-12-04: 114/19 against the source's 91/1",
 'region_before_counts': "2026-12-04: 91/1 against the source's 91/1",
 'region_mid_counts': "2026-12-04: 91/1 against the source's 91/1",
 'region_init_in_for': "2026-12-04: 91/1 against the source's 91/1",
 'mask_from_log2': "2026-12-05: 93/3 against the source's 91/1",
 'mask_minus_first': "2026-12-04: 91/1 against the source's 91/1",
 'mask_tilde': "2026-12-04: 100/5 against the source's 91/1",
 'r8828_ge': "2026-12-04: 89/6 against the source's 91/1",
 'r8828_lt': "2026-12-04: 89/6 against the source's 91/1",
 'r8828_plus_first': "2026-12-04: 91/1 against the source's 91/1",
 'size_then_mask_swap_ops': "2026-12-05: 91/1 against the source's 91/1",
 'chain': "2026-12-05: 77/2 against the source's 91/1; fakematch",
 'crest print none': "2026-12-06: 91/1 against the source's 80/1",
 'crest print via tint': "2026-12-06: 91/1 against the source's 80/1",
 'crest print tbl minAmp': "2026-12-06: 82/1 against the source's 80/1",
 'crest print tbl tintA': "2026-12-06: 82/1 against the source's 80/1",
 'crest print tbl gba': "2026-12-06: 82/1 against the source's 80/1",
 'crest print tbl rgba radii': "2026-12-06: 80/1 against the source's 80/1",
 'course weather + rgba': "2026-12-06: 80/1 against the source's 80/1",
 'course + rgba': "2026-12-06: 80/1 against the source's 80/1",
 'row ptr + rgba': "2026-12-06: 74/1 against the source's 80/1; fakematch",
 'row ptr print before': "2026-12-06: 74/1 against the source's 80/1; fakematch",
 'row0 + rgba': "2026-12-06: 74/1 against the source's 80/1; fakematch",
 'entry addr + rgba': "2026-12-06: 80/1 against the source's 80/1",
 'row plus weather + rgba': "2026-12-06: 80/1 against the source's 80/1",
 'sizeof-ish row index': "2026-12-06: 74/1 against the source's 80/1; fakematch",
 'pad2_first': "2026-12-06: 80/1 against the source's 80/1",
 'pad_ge16': "2026-12-06: 81/3 against the source's 80/1",
 'cells_hw': "2026-12-06: 82/3 against the source's 80/1",
 'amp_le': "2026-12-06: 81/2 against the source's 80/1",
 'mask_from_log': "2026-12-06: 80/1 against the source's 80/1",
 'rng_before_memset': "2026-12-06: 114/11 against the source's 80/1",
 'water_before_amp': "2026-12-06: 93/14 against the source's 80/1",
 'cur_after_lap': "2026-12-06: 82/3 against the source's 80/1",
 'cur_from_lap': "2026-12-06: 86/7 against the source's 80/1",
 'amp_lt2_last': "2026-12-06: 81/3 against the source's 80/1",
 'edge local first': "2026-12-08: 270/219 against the source's 7/0",
 'edge in ampX first': "2026-12-08: 7/0 against the source's 7/0",
 't written out': "2026-12-08: 10/6 against the source's 7/0",
 't written out, edge first in product': "2026-12-08: 10/1 against the source's 7/0",
 't reuses ampZ': "2026-12-08: 7/0 against the source's 7/0",
 'edge inline instead of cfg inline': "2026-12-08: 7/0 against the source's 7/0",
 'fade helper (edge, t)': "2026-12-08: 263/212 against the source's 7/0"}
