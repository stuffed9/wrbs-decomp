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
            '    OceanSim.cellMask = (OceanSim.cellSize = 1 << OceanSim.cellSizeLog2) - 1;\n')]}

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
 'chain': "2026-12-05: 77/2 against the source's 91/1; fakematch"}
