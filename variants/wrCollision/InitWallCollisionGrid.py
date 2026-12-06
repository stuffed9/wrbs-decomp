# Spellings tried on wrCollision:InitWallCollisionGrid, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'none (0, 1, 2, 3)': [('    if (header == 0) {\n'
                        '    }\n'
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n')],
 'none (0, 1, 3, 2)': [('    if (header == 0) {\n'
                        '    }\n'
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n')],
 'none (0, 2, 1, 3)': [('    if (header == 0) {\n'
                        '    }\n'
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n')],
 'none (0, 2, 3, 1)': [('    if (header == 0) {\n'
                        '    }\n'
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n')],
 'none (0, 3, 1, 2)': [('    if (header == 0) {\n'
                        '    }\n'
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n')],
 'none (0, 3, 2, 1)': [('    if (header == 0) {\n'
                        '    }\n'
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n')],
 'none (1, 0, 2, 3)': [('    if (header == 0) {\n'
                        '    }\n'
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n')],
 'none (1, 0, 3, 2)': [('    if (header == 0) {\n'
                        '    }\n'
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n')],
 'none (1, 2, 0, 3)': [('    if (header == 0) {\n'
                        '    }\n'
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n')],
 'none (1, 2, 3, 0)': [('    if (header == 0) {\n'
                        '    }\n'
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n')],
 'none (1, 3, 0, 2)': [('    if (header == 0) {\n'
                        '    }\n'
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n')],
 'none (1, 3, 2, 0)': [('    if (header == 0) {\n'
                        '    }\n'
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n')],
 'none (2, 0, 1, 3)': [('    if (header == 0) {\n'
                        '    }\n'
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n')],
 'none (2, 0, 3, 1)': [('    if (header == 0) {\n'
                        '    }\n'
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n')],
 'none (2, 1, 0, 3)': [('    if (header == 0) {\n'
                        '    }\n'
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n')],
 'none (2, 1, 3, 0)': [('    if (header == 0) {\n'
                        '    }\n'
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n')],
 'none (2, 3, 0, 1)': [('    if (header == 0) {\n'
                        '    }\n'
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n')],
 'none (2, 3, 1, 0)': [('    if (header == 0) {\n'
                        '    }\n'
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n')],
 'none (3, 0, 1, 2)': [('    if (header == 0) {\n'
                        '    }\n'
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n')],
 'none (3, 0, 2, 1)': [('    if (header == 0) {\n'
                        '    }\n'
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n')],
 'none (3, 1, 0, 2)': [('    if (header == 0) {\n'
                        '    }\n'
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n')],
 'none (3, 1, 2, 0)': [('    if (header == 0) {\n'
                        '    }\n'
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n')],
 'none (3, 2, 0, 1)': [('    if (header == 0) {\n'
                        '    }\n'
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n')],
 'none (3, 2, 1, 0)': [('    if (header == 0) {\n'
                        '    }\n'
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                        '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                        '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n')],
 'h0 (0, 1, 3, 2)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n')],
 'h0 (0, 2, 1, 3)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n')],
 'h0 (0, 2, 3, 1)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n')],
 'h0 (0, 3, 1, 2)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n')],
 'h0 (0, 3, 2, 1)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n')],
 'h0 (1, 0, 2, 3)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n')],
 'h0 (1, 0, 3, 2)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n')],
 'h0 (1, 2, 0, 3)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n')],
 'h0 (1, 2, 3, 0)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n')],
 'h0 (1, 3, 0, 2)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n')],
 'h0 (1, 3, 2, 0)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n')],
 'h0 (2, 0, 1, 3)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n')],
 'h0 (2, 0, 3, 1)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n')],
 'h0 (2, 1, 0, 3)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n')],
 'h0 (2, 1, 3, 0)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n')],
 'h0 (2, 3, 0, 1)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n')],
 'h0 (2, 3, 1, 0)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n')],
 'h0 (3, 0, 1, 2)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n')],
 'h0 (3, 0, 2, 1)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n')],
 'h0 (3, 1, 0, 2)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n')],
 'h0 (3, 1, 2, 0)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n')],
 'h0 (3, 2, 0, 1)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n')],
 'h0 (3, 2, 1, 0)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n')],
 'p0 (0, 1, 2, 3)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n')],
 'p0 (0, 1, 3, 2)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n')],
 'p0 (0, 2, 1, 3)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n')],
 'p0 (0, 2, 3, 1)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n')],
 'p0 (0, 3, 1, 2)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n')],
 'p0 (0, 3, 2, 1)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n')],
 'p0 (1, 0, 2, 3)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n')],
 'p0 (1, 0, 3, 2)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n')],
 'p0 (1, 2, 0, 3)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n')],
 'p0 (1, 2, 3, 0)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n')],
 'p0 (1, 3, 0, 2)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n')],
 'p0 (1, 3, 2, 0)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n')],
 'p0 (2, 0, 1, 3)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n')],
 'p0 (2, 0, 3, 1)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n')],
 'p0 (2, 1, 0, 3)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n')],
 'p0 (2, 1, 3, 0)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n')],
 'p0 (2, 3, 0, 1)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n')],
 'p0 (2, 3, 1, 0)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n')],
 'p0 (3, 0, 1, 2)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n')],
 'p0 (3, 0, 2, 1)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n')],
 'p0 (3, 1, 0, 2)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n')],
 'p0 (3, 1, 2, 0)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n')],
 'p0 (3, 2, 0, 1)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n')],
 'p0 (3, 2, 1, 0)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n')],
 'l0 (0, 1, 2, 3)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (lists == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n')],
 'l0 (0, 1, 3, 2)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (lists == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n')],
 'l0 (0, 2, 1, 3)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (lists == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n')],
 'l0 (0, 2, 3, 1)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (lists == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n')],
 'l0 (0, 3, 1, 2)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (lists == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n')],
 'l0 (0, 3, 2, 1)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (lists == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n')],
 'l0 (1, 0, 2, 3)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (lists == 0) {\n'
                      '    }\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n')],
 'l0 (1, 0, 3, 2)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (lists == 0) {\n'
                      '    }\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n')],
 'l0 (1, 2, 0, 3)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (lists == 0) {\n'
                      '    }\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n')],
 'l0 (1, 2, 3, 0)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (lists == 0) {\n'
                      '    }\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n')],
 'l0 (1, 3, 0, 2)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (lists == 0) {\n'
                      '    }\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n')],
 'l0 (1, 3, 2, 0)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (lists == 0) {\n'
                      '    }\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n')],
 'l0 (2, 0, 1, 3)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (lists == 0) {\n'
                      '    }\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n')],
 'l0 (2, 0, 3, 1)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (lists == 0) {\n'
                      '    }\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n')],
 'l0 (2, 1, 0, 3)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (lists == 0) {\n'
                      '    }\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n')],
 'l0 (2, 1, 3, 0)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (lists == 0) {\n'
                      '    }\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n')],
 'l0 (2, 3, 0, 1)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (lists == 0) {\n'
                      '    }\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n')],
 'l0 (2, 3, 1, 0)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (lists == 0) {\n'
                      '    }\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n')],
 'l0 (3, 0, 1, 2)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (lists == 0) {\n'
                      '    }\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n')],
 'l0 (3, 0, 2, 1)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (lists == 0) {\n'
                      '    }\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n')],
 'l0 (3, 1, 0, 2)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (lists == 0) {\n'
                      '    }\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n')],
 'l0 (3, 1, 2, 0)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (lists == 0) {\n'
                      '    }\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n')],
 'l0 (3, 2, 0, 1)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (lists == 0) {\n'
                      '    }\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n')],
 'l0 (3, 2, 1, 0)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (lists == 0) {\n'
                      '    }\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n')],
 'c0 (0, 1, 2, 3)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (cells == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n')],
 'c0 (0, 1, 3, 2)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (cells == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n')],
 'c0 (0, 2, 1, 3)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (cells == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n')],
 'c0 (0, 2, 3, 1)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (cells == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n')],
 'c0 (0, 3, 1, 2)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (cells == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n')],
 'c0 (0, 3, 2, 1)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (cells == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n')],
 'c0 (1, 0, 2, 3)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (cells == 0) {\n'
                      '    }\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n')],
 'c0 (1, 0, 3, 2)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (cells == 0) {\n'
                      '    }\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n')],
 'c0 (1, 2, 0, 3)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (cells == 0) {\n'
                      '    }\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n')],
 'c0 (1, 2, 3, 0)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (cells == 0) {\n'
                      '    }\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n')],
 'c0 (1, 3, 0, 2)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (cells == 0) {\n'
                      '    }\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n')],
 'c0 (1, 3, 2, 0)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (cells == 0) {\n'
                      '    }\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n')],
 'c0 (2, 0, 1, 3)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (cells == 0) {\n'
                      '    }\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n')],
 'c0 (2, 0, 3, 1)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (cells == 0) {\n'
                      '    }\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n')],
 'c0 (2, 1, 0, 3)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (cells == 0) {\n'
                      '    }\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n')],
 'c0 (2, 1, 3, 0)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (cells == 0) {\n'
                      '    }\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n')],
 'c0 (2, 3, 0, 1)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (cells == 0) {\n'
                      '    }\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n')],
 'c0 (2, 3, 1, 0)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (cells == 0) {\n'
                      '    }\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n')],
 'c0 (3, 0, 1, 2)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (cells == 0) {\n'
                      '    }\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n')],
 'c0 (3, 0, 2, 1)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (cells == 0) {\n'
                      '    }\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n')],
 'c0 (3, 1, 0, 2)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (cells == 0) {\n'
                      '    }\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n')],
 'c0 (3, 1, 2, 0)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (cells == 0) {\n'
                      '    }\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n')],
 'c0 (3, 2, 0, 1)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (cells == 0) {\n'
                      '    }\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n')],
 'c0 (3, 2, 1, 0)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (cells == 0) {\n'
                      '    }\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n')],
 'h!0 (0, 1, 2, 3)': [('    if (header == 0) {\n'
                       '    }\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                       '    if (header != 0) {\n'
                       '    }\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n')],
 'h!0 (0, 1, 3, 2)': [('    if (header == 0) {\n'
                       '    }\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                       '    if (header != 0) {\n'
                       '    }\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n')],
 'h!0 (0, 2, 1, 3)': [('    if (header == 0) {\n'
                       '    }\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                       '    if (header != 0) {\n'
                       '    }\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n')],
 'h!0 (0, 2, 3, 1)': [('    if (header == 0) {\n'
                       '    }\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                       '    if (header != 0) {\n'
                       '    }\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n')],
 'h!0 (0, 3, 1, 2)': [('    if (header == 0) {\n'
                       '    }\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                       '    if (header != 0) {\n'
                       '    }\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n')],
 'h!0 (0, 3, 2, 1)': [('    if (header == 0) {\n'
                       '    }\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                       '    if (header != 0) {\n'
                       '    }\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n')],
 'h!0 (1, 0, 2, 3)': [('    if (header == 0) {\n'
                       '    }\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                       '    if (header != 0) {\n'
                       '    }\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n')],
 'h!0 (1, 0, 3, 2)': [('    if (header == 0) {\n'
                       '    }\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                       '    if (header != 0) {\n'
                       '    }\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n')],
 'h!0 (1, 2, 0, 3)': [('    if (header == 0) {\n'
                       '    }\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                       '    if (header != 0) {\n'
                       '    }\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n')],
 'h!0 (1, 2, 3, 0)': [('    if (header == 0) {\n'
                       '    }\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                       '    if (header != 0) {\n'
                       '    }\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n')],
 'h!0 (1, 3, 0, 2)': [('    if (header == 0) {\n'
                       '    }\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                       '    if (header != 0) {\n'
                       '    }\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n')],
 'h!0 (1, 3, 2, 0)': [('    if (header == 0) {\n'
                       '    }\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                       '    if (header != 0) {\n'
                       '    }\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n')],
 'h!0 (2, 0, 1, 3)': [('    if (header == 0) {\n'
                       '    }\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                       '    if (header != 0) {\n'
                       '    }\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n')],
 'h!0 (2, 0, 3, 1)': [('    if (header == 0) {\n'
                       '    }\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                       '    if (header != 0) {\n'
                       '    }\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n')],
 'h!0 (2, 1, 0, 3)': [('    if (header == 0) {\n'
                       '    }\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                       '    if (header != 0) {\n'
                       '    }\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n')],
 'h!0 (2, 1, 3, 0)': [('    if (header == 0) {\n'
                       '    }\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                       '    if (header != 0) {\n'
                       '    }\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n')],
 'h!0 (2, 3, 0, 1)': [('    if (header == 0) {\n'
                       '    }\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                       '    if (header != 0) {\n'
                       '    }\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n')],
 'h!0 (2, 3, 1, 0)': [('    if (header == 0) {\n'
                       '    }\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                       '    if (header != 0) {\n'
                       '    }\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n')],
 'h!0 (3, 0, 1, 2)': [('    if (header == 0) {\n'
                       '    }\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                       '    if (header != 0) {\n'
                       '    }\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n')],
 'h!0 (3, 0, 2, 1)': [('    if (header == 0) {\n'
                       '    }\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                       '    if (header != 0) {\n'
                       '    }\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n')],
 'h!0 (3, 1, 0, 2)': [('    if (header == 0) {\n'
                       '    }\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                       '    if (header != 0) {\n'
                       '    }\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n')],
 'h!0 (3, 1, 2, 0)': [('    if (header == 0) {\n'
                       '    }\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                       '    if (header != 0) {\n'
                       '    }\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n')],
 'h!0 (3, 2, 0, 1)': [('    if (header == 0) {\n'
                       '    }\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                       '    if (header != 0) {\n'
                       '    }\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n')],
 'h!0 (3, 2, 1, 0)': [('    if (header == 0) {\n'
                       '    }\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                       '    if (header != 0) {\n'
                       '    }\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n')],
 'hp (0, 1, 2, 3)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n')],
 'hp (0, 1, 3, 2)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n')],
 'hp (0, 2, 1, 3)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n')],
 'hp (0, 2, 3, 1)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n')],
 'hp (0, 3, 1, 2)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n')],
 'hp (0, 3, 2, 1)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n')],
 'hp (1, 0, 2, 3)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n')],
 'hp (1, 0, 3, 2)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n')],
 'hp (1, 2, 0, 3)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n')],
 'hp (1, 2, 3, 0)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n')],
 'hp (1, 3, 0, 2)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n')],
 'hp (1, 3, 2, 0)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n')],
 'hp (2, 0, 1, 3)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n')],
 'hp (2, 0, 3, 1)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n')],
 'hp (2, 1, 0, 3)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n')],
 'hp (2, 1, 3, 0)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n')],
 'hp (2, 3, 0, 1)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n')],
 'hp (2, 3, 1, 0)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n')],
 'hp (3, 0, 1, 2)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n')],
 'hp (3, 0, 2, 1)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n')],
 'hp (3, 1, 0, 2)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n')],
 'hp (3, 1, 2, 0)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n')],
 'hp (3, 2, 0, 1)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n')],
 'hp (3, 2, 1, 0)': [('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    if (prims == 0) {\n'
                      '    }\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n')],
 'grid||h': [('    if (header == 0) {\n    }\n    WallGrid',
              '    if (grid == NULL || header == 0) {\n    }\n    WallGrid')],
 'h||grid': [('    if (header == 0) {\n    }\n    WallGrid',
              '    if (header == 0 || grid == NULL) {\n    }\n    WallGrid')],
 'grid&&h': [('    if (header == 0) {\n    }\n    WallGrid',
              '    if (grid != NULL && header == 0) {\n    }\n    WallGrid')],
 'h||p': [('    if (header == 0) {\n    }\n    WallGrid', '    if (header == 0 || prims == 0) {\n    }\n    WallGrid')],
 'h&&p': [('    if (header == 0) {\n    }\n    WallGrid', '    if (header == 0 && prims == 0) {\n    }\n    WallGrid')],
 'dowhile': [('    if (header == 0) {\n    }\n    WallGrid', '    do {\n    } while (0);\n    WallGrid')],
 'switch': [('    if (header == 0) {\n    }\n    WallGrid',
             '    switch (header) {\n    case 0:\n        break;\n    }\n    WallGrid')],
 'label': [('    if (header == 0) {\n    }\n    WallGrid', '    goto done;\ndone:\n    WallGrid')],
 'ifgrid': [('    if (header == 0) {\n    }\n    WallGrid', '    if (grid == NULL) {\n    }\n    WallGrid')],
 'if!grid': [('    if (header == 0) {\n    }\n    WallGrid', '    if (!grid) {\n    }\n    WallGrid')],
 'hneg': [('    if (header == 0) {\n    }\n    WallGrid', '    if ((s32)header < 0) {\n    }\n    WallGrid')],
 'hvoid': [('    if (header == 0) {\n    }\n    WallGrid', '    (void)(header == 0);\n    WallGrid')],
 'helper': [('void InitWallCollisionGrid(CollisionGridDesc* grid) {\n',
             'static inline void* OffsetPtr(void* base, u32 offset) {\n'
             '    return (u8*)base + offset;\n'
             '}\n'
             '\n'
             'void InitWallCollisionGrid(CollisionGridDesc* grid) {\n'),
            ('    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
             '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
             '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
             '    WallGridCells = (u16*)((u8*)grid + cells);\n',
             '    WallGrid = OffsetPtr(grid, header);\n'
             '    WallSegments = OffsetPtr(grid, prims);\n'
             '    WallGridIndexList = OffsetPtr(grid, lists);\n'
             '    WallGridCells = OffsetPtr(grid, cells);\n')],
 'helper no check': [('void InitWallCollisionGrid(CollisionGridDesc* grid) {\n',
                      'static inline void* OffsetPtr(void* base, u32 offset) {\n'
                      '    return (u8*)base + offset;\n'
                      '}\n'
                      '\n'
                      'void InitWallCollisionGrid(CollisionGridDesc* grid) {\n'),
                     ('    if (header == 0) {\n'
                      '    }\n'
                      '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                      '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                      '    WallGrid = OffsetPtr(grid, header);\n'
                      '    WallSegments = OffsetPtr(grid, prims);\n'
                      '    WallGridIndexList = OffsetPtr(grid, lists);\n'
                      '    WallGridCells = OffsetPtr(grid, cells);\n')],
 'helper noloc': [('void InitWallCollisionGrid(CollisionGridDesc* grid) {\n',
                   'static inline void* OffsetPtr(void* base, u32 offset) {\n'
                   '    return (u8*)base + offset;\n'
                   '}\n'
                   '\n'
                   'void InitWallCollisionGrid(CollisionGridDesc* grid) {\n'),
                  ('    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                   '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                   '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                   '    WallGrid = OffsetPtr(grid, grid->headerOffset);\n'
                   '    WallSegments = OffsetPtr(grid, grid->primitivesOffset);\n'
                   '    WallGridIndexList = OffsetPtr(grid, grid->indexListsOffset);\n'
                   '    WallGridCells = OffsetPtr(grid, grid->cellsOffset);\n')],
 'u8 base': [('void InitWallCollisionGrid(CollisionGridDesc* grid) {\n',
              'void InitWallCollisionGrid(CollisionGridDesc* grid) {\n    u8* base = (u8*)grid;\n'),
             ('    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
              '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
              '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
              '    WallGridCells = (u16*)((u8*)grid + cells);\n',
              '    WallGrid = (WallGridHeader*)(base + header);\n'
              '    WallSegments = (WallSegment*)(base + prims);\n'
              '    WallGridIndexList = (u16*)(base + lists);\n'
              '    WallGridCells = (u16*)(base + cells);\n')],
 'u8 base no check': [('void InitWallCollisionGrid(CollisionGridDesc* grid) {\n',
                       'void InitWallCollisionGrid(CollisionGridDesc* grid) {\n    u8* base = (u8*)grid;\n'),
                      ('    if (header == 0) {\n'
                       '    }\n'
                       '    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                       '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                       '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                       '    WallGrid = (WallGridHeader*)(base + header);\n'
                       '    WallSegments = (WallSegment*)(base + prims);\n'
                       '    WallGridIndexList = (u16*)(base + lists);\n'
                       '    WallGridCells = (u16*)(base + cells);\n')],
 'header_twice': [('    WallGrid = (WallGridHeader*)((u8*)grid + header);\n'
                   '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                   '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    WallGridCells = (u16*)((u8*)grid + cells);\n',
                   '    WallGrid = (WallGridHeader*)((u8*)grid + grid->headerOffset);\n'
                   '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                   '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    WallGridCells = (u16*)((u8*)grid + cells);\n')],
 'no_header_local': [('    u32 header = grid->headerOffset;\n', ''),
                     ('(u8*)grid + header)', '(u8*)grid + grid->headerOffset)')],
 'desc': [('    u32 header = grid->headerOffset;\n'
           '    u32 prims = grid->primitivesOffset;\n'
           '    u32 lists = grid->indexListsOffset;\n'
           '    u32 cells = grid->cellsOffset;\n'
           '\n'
           '    if (header == 0) {\n'
           '    }\n',
           '    CollisionGridDesc* desc = grid;\n'
           '    u32 header = desc->headerOffset;\n'
           '    u32 prims = desc->primitivesOffset;\n'
           '    u32 lists = desc->indexListsOffset;\n'
           '    u32 cells = desc->cellsOffset;\n')],
 'desc_check': [('    u32 header = grid->headerOffset;\n'
                 '    u32 prims = grid->primitivesOffset;\n'
                 '    u32 lists = grid->indexListsOffset;\n'
                 '    u32 cells = grid->cellsOffset;\n'
                 '\n'
                 '    if (header == 0) {\n'
                 '    }\n',
                 '    CollisionGridDesc* desc = grid;\n'
                 '    u32 header = desc->headerOffset;\n'
                 '    u32 prims = desc->primitivesOffset;\n'
                 '    u32 lists = desc->indexListsOffset;\n'
                 '    u32 cells = desc->cellsOffset;\n'
                 '\n'
                 '    if (header == 0) {\n'
                 '    }\n')],
 'offsets': [('    u32 header = grid->headerOffset;\n'
              '    u32 prims = grid->primitivesOffset;\n'
              '    u32 lists = grid->indexListsOffset;\n'
              '    u32 cells = grid->cellsOffset;\n'
              '\n'
              '    if (header == 0) {\n'
              '    }\n',
              '    u32* offsets = &grid->headerOffset;\n'
              '    u32 header = offsets[0];\n'
              '    u32 prims = offsets[2];\n'
              '    u32 lists = offsets[4];\n'
              '    u32 cells = offsets[6];\n'
              '\n'
              '    if (header == 0) {\n'
              '    }\n')],
 'offsets_nocheck': [('    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    if (header == 0) {\n'
                      '    }\n',
                      '    u32* offsets = &grid->headerOffset;\n'
                      '    u32 header = offsets[0];\n'
                      '    u32 prims = offsets[2];\n'
                      '    u32 lists = offsets[4];\n'
                      '    u32 cells = offsets[6];\n')],
 'll_header': [('void InitWallCollisionGrid(CollisionGridDesc* grid) {\n',
                'void InitWallCollisionGrid(CollisionGridDesc* grid) {\n    s64 ll;\n'),
               ('    u32 header = grid->headerOffset;\n', '    u32 header = (ll = grid->headerOffset);\n')],
 'lllast_header': [('    u32 cells = grid->cellsOffset;\n', '    u32 cells = grid->cellsOffset;\n    s64 ll;\n'),
                   ('    u32 header = grid->headerOffset;\n', '    u32 header = (ll = grid->headerOffset);\n')],
 'll_prims': [('void InitWallCollisionGrid(CollisionGridDesc* grid) {\n',
               'void InitWallCollisionGrid(CollisionGridDesc* grid) {\n    s64 ll;\n'),
              ('    u32 prims = grid->primitivesOffset;\n', '    u32 prims = (ll = grid->primitivesOffset);\n')],
 'lllast_prims': [('    u32 cells = grid->cellsOffset;\n', '    u32 cells = grid->cellsOffset;\n    s64 ll;\n'),
                  ('    u32 prims = grid->primitivesOffset;\n', '    u32 prims = (ll = grid->primitivesOffset);\n')],
 'll_lists': [('void InitWallCollisionGrid(CollisionGridDesc* grid) {\n',
               'void InitWallCollisionGrid(CollisionGridDesc* grid) {\n    s64 ll;\n'),
              ('    u32 lists = grid->indexListsOffset;\n', '    u32 lists = (ll = grid->indexListsOffset);\n')],
 'lllast_lists': [('    u32 cells = grid->cellsOffset;\n', '    u32 cells = grid->cellsOffset;\n    s64 ll;\n'),
                  ('    u32 lists = grid->indexListsOffset;\n', '    u32 lists = (ll = grid->indexListsOffset);\n')],
 'll_cells': [('void InitWallCollisionGrid(CollisionGridDesc* grid) {\n',
               'void InitWallCollisionGrid(CollisionGridDesc* grid) {\n    s64 ll;\n'),
              ('    u32 cells = grid->cellsOffset;\n', '    u32 cells = (ll = grid->cellsOffset);\n')],
 'lllast_cells': [('    u32 cells = grid->cellsOffset;\n', '    u32 cells = grid->cellsOffset;\n    s64 ll;\n'),
                  ('    u32 cells = grid->cellsOffset;\n', '    u32 cells = (ll = grid->cellsOffset);\n')],
 'header != 0 && prims != 0': [('    if (header == 0) {\n    }\n', '    if (header != 0 && prims != 0) {\n    }\n')],
 'header > prims': [('    if (header == 0) {\n    }\n', '    if (header > prims) {\n    }\n')],
 'header < prims': [('    if (header == 0) {\n    }\n', '    if (header < prims) {\n    }\n')],
 'header == prims': [('    if (header == 0) {\n    }\n', '    if (header == prims) {\n    }\n')],
 'header >= prims': [('    if (header == 0) {\n    }\n', '    if (header >= prims) {\n    }\n')],
 'header < cells': [('    if (header == 0) {\n    }\n', '    if (header < cells) {\n    }\n')],
 'header == lists': [('    if (header == 0) {\n    }\n', '    if (header == lists) {\n    }\n')],
 'header & 3': [('    if (header == 0) {\n    }\n', '    if (header & 3) {\n    }\n')],
 'header % 4': [('    if (header == 0) {\n    }\n', '    if (header % 4) {\n    }\n')],
 'header == 0 || cells == 0': [('    if (header == 0) {\n    }\n', '    if (header == 0 || cells == 0) {\n    }\n')],
 'header + prims == 0': [('    if (header == 0) {\n    }\n', '    if (header + prims == 0) {\n    }\n')],
 'header == 0 && cells == 0': [('    if (header == 0) {\n    }\n', '    if (header == 0 && cells == 0) {\n    }\n')],
 'header < 0x28': [('    if (header == 0) {\n    }\n', '    if (header < 0x28) {\n    }\n')],
 'header == 0x2C': [('    if (header == 0) {\n    }\n', '    if (header == 0x2C) {\n    }\n')],
 'header > 0x28': [('    if (header == 0) {\n    }\n', '    if (header > 0x28) {\n    }\n')],
 'header == 1': [('    if (header == 0) {\n    }\n', '    if (header == 1) {\n    }\n')],
 'header == -1': [('    if (header == 0) {\n    }\n', '    if (header == -1) {\n    }\n')],
 'header < 4': [('    if (header == 0) {\n    }\n', '    if (header < 4) {\n    }\n')],
 'srawi local div4 second': [('    u32 header = grid->headerOffset;\n',
                              '    u32 header = grid->headerOffset;\n    s32 x = (s32)header / 4;\n'),
                             ('    if (header == 0) {\n    }\n', '    if (x == 0) {\n    }\n')],
 'srawi local shr1 second': [('    u32 header = grid->headerOffset;\n',
                              '    u32 header = grid->headerOffset;\n    s32 x = (s32)header >> 1;\n'),
                             ('    if (header == 0) {\n    }\n', '    if (x == 0) {\n    }\n')],
 'srawi local mod4 second': [('    u32 header = grid->headerOffset;\n',
                              '    u32 header = grid->headerOffset;\n    s32 x = (s32)header % 4;\n'),
                             ('    if (header == 0) {\n    }\n', '    if (x == 0) {\n    }\n')],
 'srawi local div4 first': [('    u32 header = grid->headerOffset;\n',
                             '    s32 x = (s32)grid->headerOffset / 4;\n    u32 header = grid->headerOffset;\n'),
                            ('    if (header == 0) {\n    }\n', '    if (x == 0) {\n    }\n')],
 'srawi local div4 after prims': [('    u32 prims = grid->primitivesOffset;\n',
                                   '    u32 prims = grid->primitivesOffset;\n    s32 x = (s32)header / 4;\n'),
                                  ('    if (header == 0) {\n    }\n', '    if (x == 0) {\n    }\n')],
 'srawi local div4 after lists': [('    u32 lists = grid->indexListsOffset;\n',
                                   '    u32 lists = grid->indexListsOffset;\n    s32 x = (s32)header / 4;\n'),
                                  ('    if (header == 0) {\n    }\n', '    if (x == 0) {\n    }\n')],
 'srawi local div4 last': [('    u32 cells = grid->cellsOffset;\n',
                            '    u32 cells = grid->cellsOffset;\n    s32 x = (s32)header / 4;\n'),
                           ('    if (header == 0) {\n    }\n', '    if (x == 0) {\n    }\n')],
 'srawi local div4 second, check header': [('    u32 header = grid->headerOffset;\n',
                                            '    u32 header = grid->headerOffset;\n    s32 x = (s32)header / 4;\n')],
 'check (s32)header >> 1': [('    if (header == 0) {\n    }\n', '    if ((s32)header >> 1) {\n    }\n')],
 'stmt (void)((s32)header >> 1)': [('    if (header == 0) {\n    }\n', '    (void)((s32)header >> 1);\n')],
 'check (s32)header % 2': [('    if (header == 0) {\n    }\n', '    if ((s32)header % 2) {\n    }\n')],
 's32 header, check header / 4 == 0': [('    u32 header = grid->headerOffset;\n',
                                        '    s32 header = grid->headerOffset;\n'),
                                       ('    if (header == 0) {\n    }\n', '    if (header / 4 == 0) {\n    }\n')],
 'numPrimitives / 2 local second': [('    u32 header = grid->headerOffset;\n',
                                     '    u32 header = grid->headerOffset;\n'
                                     '    s32 x = (s32)grid->numPrimitives / 2;\n'),
                                    ('    if (header == 0) {\n    }\n', '    if (x == 0) {\n    }\n')],
 'check grid->primitivesOffset too': [('    if (header == 0) {\n    }\n',
                                       '    if (header == 0) {\n'
                                       '    }\n'
                                       '    if (grid->primitivesOffset == 0) {\n'
                                       '    }\n')],
 'self-assign primitivesOffset': [('    if (header == 0) {\n    }\n',
                                   '    grid->primitivesOffset = grid->primitivesOffset;\n'
                                   '    if (header == 0) {\n'
                                   '    }\n')],
 'itcg_v2: s32 locals, header check + if !(prims % 4 == 0)': [('    u32 header = grid->headerOffset;\n'
                                                               '    u32 prims = grid->primitivesOffset;\n'
                                                               '    u32 lists = grid->indexListsOffset;\n'
                                                               '    u32 cells = grid->cellsOffset;\n',
                                                               '    s32 header = grid->headerOffset;\n'
                                                               '    s32 prims = grid->primitivesOffset;\n'
                                                               '    s32 lists = grid->indexListsOffset;\n'
                                                               '    s32 cells = grid->cellsOffset;\n'),
                                                              ('    if (header == 0) {\n    }\n',
                                                               '    if (header == 0) {\n'
                                                               '    }\n'
                                                               '    if (!(prims % 4 == 0)) {\n'
                                                               '    }\n')],
 'itcg_v2: s32 locals, header check + if cells % 2 == 0': [('    u32 header = grid->headerOffset;\n'
                                                            '    u32 prims = grid->primitivesOffset;\n'
                                                            '    u32 lists = grid->indexListsOffset;\n'
                                                            '    u32 cells = grid->cellsOffset;\n',
                                                            '    s32 header = grid->headerOffset;\n'
                                                            '    s32 prims = grid->primitivesOffset;\n'
                                                            '    s32 lists = grid->indexListsOffset;\n'
                                                            '    s32 cells = grid->cellsOffset;\n'),
                                                           ('    if (header == 0) {\n    }\n',
                                                            '    if (header == 0) {\n'
                                                            '    }\n'
                                                            '    if (cells % 2 == 0) {\n'
                                                            '    }\n')],
 'itcg_v2: s32 locals, header check + if header % 4 == 0': [('    u32 header = grid->headerOffset;\n'
                                                             '    u32 prims = grid->primitivesOffset;\n'
                                                             '    u32 lists = grid->indexListsOffset;\n'
                                                             '    u32 cells = grid->cellsOffset;\n',
                                                             '    s32 header = grid->headerOffset;\n'
                                                             '    s32 prims = grid->primitivesOffset;\n'
                                                             '    s32 lists = grid->indexListsOffset;\n'
                                                             '    s32 cells = grid->cellsOffset;\n'),
                                                            ('    if (header == 0) {\n    }\n',
                                                             '    if (header == 0) {\n'
                                                             '    }\n'
                                                             '    if (header % 4 == 0) {\n'
                                                             '    }\n')],
 'itcg_v2: s32 locals, header check + if header == 0': [('    u32 header = grid->headerOffset;\n'
                                                         '    u32 prims = grid->primitivesOffset;\n'
                                                         '    u32 lists = grid->indexListsOffset;\n'
                                                         '    u32 cells = grid->cellsOffset;\n',
                                                         '    s32 header = grid->headerOffset;\n'
                                                         '    s32 prims = grid->primitivesOffset;\n'
                                                         '    s32 lists = grid->indexListsOffset;\n'
                                                         '    s32 cells = grid->cellsOffset;\n'),
                                                        ('    if (header == 0) {\n    }\n',
                                                         '    if (header == 0) {\n'
                                                         '    }\n'
                                                         '    if (header == 0) {\n'
                                                         '    }\n')],
 'itcg_v2: s32 locals, header check + if header == 0 || prims % 4 != 0': [('    u32 header = grid->headerOffset;\n'
                                                                           '    u32 prims = grid->primitivesOffset;\n'
                                                                           '    u32 lists = grid->indexListsOffset;\n'
                                                                           '    u32 cells = grid->cellsOffset;\n',
                                                                           '    s32 header = grid->headerOffset;\n'
                                                                           '    s32 prims = grid->primitivesOffset;\n'
                                                                           '    s32 lists = grid->indexListsOffset;\n'
                                                                           '    s32 cells = grid->cellsOffset;\n'),
                                                                          ('    if (header == 0) {\n    }\n',
                                                                           '    if (header == 0) {\n'
                                                                           '    }\n'
                                                                           '    if (header == 0 || prims % 4 != 0) {\n'
                                                                           '    }\n')],
 'itcg_v2: s32 locals, header check + if prims % 4 == 0': [('    u32 header = grid->headerOffset;\n'
                                                            '    u32 prims = grid->primitivesOffset;\n'
                                                            '    u32 lists = grid->indexListsOffset;\n'
                                                            '    u32 cells = grid->cellsOffset;\n',
                                                            '    s32 header = grid->headerOffset;\n'
                                                            '    s32 prims = grid->primitivesOffset;\n'
                                                            '    s32 lists = grid->indexListsOffset;\n'
                                                            '    s32 cells = grid->cellsOffset;\n'),
                                                           ('    if (header == 0) {\n    }\n',
                                                            '    if (header == 0) {\n'
                                                            '    }\n'
                                                            '    if (prims % 4 == 0) {\n'
                                                            '    }\n')],
 'itcg_v2: s32 locals, if header % 4 == 0': [('    u32 header = grid->headerOffset;\n'
                                              '    u32 prims = grid->primitivesOffset;\n'
                                              '    u32 lists = grid->indexListsOffset;\n'
                                              '    u32 cells = grid->cellsOffset;\n',
                                              '    s32 header = grid->headerOffset;\n'
                                              '    s32 prims = grid->primitivesOffset;\n'
                                              '    s32 lists = grid->indexListsOffset;\n'
                                              '    s32 cells = grid->cellsOffset;\n'),
                                             ('    if (header == 0) {\n    }\n',
                                              '    if (header % 4 == 0) {\n    }\n')],
 'itcg_v2: s32 locals, if header == 0': [('    u32 header = grid->headerOffset;\n'
                                          '    u32 prims = grid->primitivesOffset;\n'
                                          '    u32 lists = grid->indexListsOffset;\n'
                                          '    u32 cells = grid->cellsOffset;\n',
                                          '    s32 header = grid->headerOffset;\n'
                                          '    s32 prims = grid->primitivesOffset;\n'
                                          '    s32 lists = grid->indexListsOffset;\n'
                                          '    s32 cells = grid->cellsOffset;\n'),
                                         ('    if (header == 0) {\n    }\n', '    if (header == 0) {\n    }\n')],
 'itcg_v2: s32 locals, if header == 0 || prims % 4 != 0': [('    u32 header = grid->headerOffset;\n'
                                                            '    u32 prims = grid->primitivesOffset;\n'
                                                            '    u32 lists = grid->indexListsOffset;\n'
                                                            '    u32 cells = grid->cellsOffset;\n',
                                                            '    s32 header = grid->headerOffset;\n'
                                                            '    s32 prims = grid->primitivesOffset;\n'
                                                            '    s32 lists = grid->indexListsOffset;\n'
                                                            '    s32 cells = grid->cellsOffset;\n'),
                                                           ('    if (header == 0) {\n    }\n',
                                                            '    if (header == 0 || prims % 4 != 0) {\n    }\n')],
 'itcg_v2: u32 locals, header check + if !(prims % 4 == 0)': [('    u32 header = grid->headerOffset;\n'
                                                               '    u32 prims = grid->primitivesOffset;\n'
                                                               '    u32 lists = grid->indexListsOffset;\n'
                                                               '    u32 cells = grid->cellsOffset;\n',
                                                               '    u32 header = grid->headerOffset;\n'
                                                               '    u32 prims = grid->primitivesOffset;\n'
                                                               '    u32 lists = grid->indexListsOffset;\n'
                                                               '    u32 cells = grid->cellsOffset;\n'),
                                                              ('    if (header == 0) {\n    }\n',
                                                               '    if (header == 0) {\n'
                                                               '    }\n'
                                                               '    if (!(prims % 4 == 0)) {\n'
                                                               '    }\n')],
 'itcg_v2: u32 locals, header check + if cells % 2 == 0': [('    u32 header = grid->headerOffset;\n'
                                                            '    u32 prims = grid->primitivesOffset;\n'
                                                            '    u32 lists = grid->indexListsOffset;\n'
                                                            '    u32 cells = grid->cellsOffset;\n',
                                                            '    u32 header = grid->headerOffset;\n'
                                                            '    u32 prims = grid->primitivesOffset;\n'
                                                            '    u32 lists = grid->indexListsOffset;\n'
                                                            '    u32 cells = grid->cellsOffset;\n'),
                                                           ('    if (header == 0) {\n    }\n',
                                                            '    if (header == 0) {\n'
                                                            '    }\n'
                                                            '    if (cells % 2 == 0) {\n'
                                                            '    }\n')],
 'itcg_v2: u32 locals, header check + if header % 4 == 0': [('    u32 header = grid->headerOffset;\n'
                                                             '    u32 prims = grid->primitivesOffset;\n'
                                                             '    u32 lists = grid->indexListsOffset;\n'
                                                             '    u32 cells = grid->cellsOffset;\n',
                                                             '    u32 header = grid->headerOffset;\n'
                                                             '    u32 prims = grid->primitivesOffset;\n'
                                                             '    u32 lists = grid->indexListsOffset;\n'
                                                             '    u32 cells = grid->cellsOffset;\n'),
                                                            ('    if (header == 0) {\n    }\n',
                                                             '    if (header == 0) {\n'
                                                             '    }\n'
                                                             '    if (header % 4 == 0) {\n'
                                                             '    }\n')],
 'itcg_v2: u32 locals, header check + if header == 0': [('    u32 header = grid->headerOffset;\n'
                                                         '    u32 prims = grid->primitivesOffset;\n'
                                                         '    u32 lists = grid->indexListsOffset;\n'
                                                         '    u32 cells = grid->cellsOffset;\n',
                                                         '    u32 header = grid->headerOffset;\n'
                                                         '    u32 prims = grid->primitivesOffset;\n'
                                                         '    u32 lists = grid->indexListsOffset;\n'
                                                         '    u32 cells = grid->cellsOffset;\n'),
                                                        ('    if (header == 0) {\n    }\n',
                                                         '    if (header == 0) {\n'
                                                         '    }\n'
                                                         '    if (header == 0) {\n'
                                                         '    }\n')],
 'itcg_v2: u32 locals, header check + if header == 0 || prims % 4 != 0': [('    u32 header = grid->headerOffset;\n'
                                                                           '    u32 prims = grid->primitivesOffset;\n'
                                                                           '    u32 lists = grid->indexListsOffset;\n'
                                                                           '    u32 cells = grid->cellsOffset;\n',
                                                                           '    u32 header = grid->headerOffset;\n'
                                                                           '    u32 prims = grid->primitivesOffset;\n'
                                                                           '    u32 lists = grid->indexListsOffset;\n'
                                                                           '    u32 cells = grid->cellsOffset;\n'),
                                                                          ('    if (header == 0) {\n    }\n',
                                                                           '    if (header == 0) {\n'
                                                                           '    }\n'
                                                                           '    if (header == 0 || prims % 4 != 0) {\n'
                                                                           '    }\n')],
 'itcg_v2: u32 locals, header check + if prims % 4 == 0': [('    u32 header = grid->headerOffset;\n'
                                                            '    u32 prims = grid->primitivesOffset;\n'
                                                            '    u32 lists = grid->indexListsOffset;\n'
                                                            '    u32 cells = grid->cellsOffset;\n',
                                                            '    u32 header = grid->headerOffset;\n'
                                                            '    u32 prims = grid->primitivesOffset;\n'
                                                            '    u32 lists = grid->indexListsOffset;\n'
                                                            '    u32 cells = grid->cellsOffset;\n'),
                                                           ('    if (header == 0) {\n    }\n',
                                                            '    if (header == 0) {\n'
                                                            '    }\n'
                                                            '    if (prims % 4 == 0) {\n'
                                                            '    }\n')],
 'itcg_v2: u32 locals, if !(prims % 4 == 0)': [('    u32 header = grid->headerOffset;\n'
                                                '    u32 prims = grid->primitivesOffset;\n'
                                                '    u32 lists = grid->indexListsOffset;\n'
                                                '    u32 cells = grid->cellsOffset;\n',
                                                '    u32 header = grid->headerOffset;\n'
                                                '    u32 prims = grid->primitivesOffset;\n'
                                                '    u32 lists = grid->indexListsOffset;\n'
                                                '    u32 cells = grid->cellsOffset;\n'),
                                               ('    if (header == 0) {\n    }\n',
                                                '    if (!(prims % 4 == 0)) {\n    }\n')],
 'itcg_v2: u32 locals, if cells % 2 == 0': [('    u32 header = grid->headerOffset;\n'
                                             '    u32 prims = grid->primitivesOffset;\n'
                                             '    u32 lists = grid->indexListsOffset;\n'
                                             '    u32 cells = grid->cellsOffset;\n',
                                             '    u32 header = grid->headerOffset;\n'
                                             '    u32 prims = grid->primitivesOffset;\n'
                                             '    u32 lists = grid->indexListsOffset;\n'
                                             '    u32 cells = grid->cellsOffset;\n'),
                                            ('    if (header == 0) {\n    }\n', '    if (cells % 2 == 0) {\n    }\n')],
 'itcg_v2: u32 locals, if header % 4 == 0': [('    u32 header = grid->headerOffset;\n'
                                              '    u32 prims = grid->primitivesOffset;\n'
                                              '    u32 lists = grid->indexListsOffset;\n'
                                              '    u32 cells = grid->cellsOffset;\n',
                                              '    u32 header = grid->headerOffset;\n'
                                              '    u32 prims = grid->primitivesOffset;\n'
                                              '    u32 lists = grid->indexListsOffset;\n'
                                              '    u32 cells = grid->cellsOffset;\n'),
                                             ('    if (header == 0) {\n    }\n',
                                              '    if (header % 4 == 0) {\n    }\n')],
 'itcg_v2: u32 locals, if header == 0 || prims % 4 != 0': [('    u32 header = grid->headerOffset;\n'
                                                            '    u32 prims = grid->primitivesOffset;\n'
                                                            '    u32 lists = grid->indexListsOffset;\n'
                                                            '    u32 cells = grid->cellsOffset;\n',
                                                            '    u32 header = grid->headerOffset;\n'
                                                            '    u32 prims = grid->primitivesOffset;\n'
                                                            '    u32 lists = grid->indexListsOffset;\n'
                                                            '    u32 cells = grid->cellsOffset;\n'),
                                                           ('    if (header == 0) {\n    }\n',
                                                            '    if (header == 0 || prims % 4 != 0) {\n    }\n')],
 'itcg_v2: u32 locals, if prims % 4 == 0': [('    u32 header = grid->headerOffset;\n'
                                             '    u32 prims = grid->primitivesOffset;\n'
                                             '    u32 lists = grid->indexListsOffset;\n'
                                             '    u32 cells = grid->cellsOffset;\n',
                                             '    u32 header = grid->headerOffset;\n'
                                             '    u32 prims = grid->primitivesOffset;\n'
                                             '    u32 lists = grid->indexListsOffset;\n'
                                             '    u32 cells = grid->cellsOffset;\n'),
                                            ('    if (header == 0) {\n    }\n', '    if (prims % 4 == 0) {\n    }\n')],
 'iwcg_v1: after S1 cells s32/2': [('#include <wr/coursecollision.h>\n',
                                    '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                                   ('    WallSegments = (WallSegment*)((u8*)grid + prims);\n',
                                    '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                                    '    DEBUG_PRINT("%d\\n", (s32)(cells - lists) / 2);\n')],
 'iwcg_v1: after S1 h!=0': [('#include <wr/coursecollision.h>\n',
                             '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                            ('    WallSegments = (WallSegment*)((u8*)grid + prims);\n',
                             '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                             '    DEBUG_PRINT("%d\\n", header != 0);\n')],
 'iwcg_v1: after S1 h/4': [('#include <wr/coursecollision.h>\n',
                            '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                           ('    WallSegments = (WallSegment*)((u8*)grid + prims);\n',
                            '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                            '    DEBUG_PRINT("%d\\n", (s32)header / 4);\n')],
 'iwcg_v1: after S1 idx glob ptrdiff': [('#include <wr/coursecollision.h>\n',
                                         '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                                        ('    WallSegments = (WallSegment*)((u8*)grid + prims);\n',
                                         '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                                         '    DEBUG_PRINT("%d\\n", WallGridCells - WallGridIndexList);\n')],
 'iwcg_v1: after S1 idx ptrdiff': [('#include <wr/coursecollision.h>\n',
                                    '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                                   ('    WallSegments = (WallSegment*)((u8*)grid + prims);\n',
                                    '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                                    '    DEBUG_PRINT("%d\\n", (u16*)((u8*)grid + cells) - (u16*)((u8*)grid + '
                                    'lists));\n')],
 'iwcg_v1: after S1 numPrims': [('#include <wr/coursecollision.h>\n',
                                 '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                                ('    WallSegments = (WallSegment*)((u8*)grid + prims);\n',
                                 '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                                 '    DEBUG_PRINT("%d\\n", grid->numPrimitives);\n')],
 'iwcg_v1: after S1 p!=0': [('#include <wr/coursecollision.h>\n',
                             '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                            ('    WallSegments = (WallSegment*)((u8*)grid + prims);\n',
                             '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                             '    DEBUG_PRINT("%d\\n", prims != 0);\n')],
 'iwcg_v1: after S1 segs glob ptrdiff': [('#include <wr/coursecollision.h>\n',
                                          '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                                         ('    WallSegments = (WallSegment*)((u8*)grid + prims);\n',
                                          '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                                          '    DEBUG_PRINT("%d\\n", (WallSegment*)WallGridIndexList - '
                                          'WallSegments);\n')],
 'iwcg_v1: after S1 segs ptrdiff': [('#include <wr/coursecollision.h>\n',
                                     '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                                    ('    WallSegments = (WallSegment*)((u8*)grid + prims);\n',
                                     '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                                     '    DEBUG_PRINT("%d\\n", (WallSegment*)((u8*)grid + lists) - '
                                     '(WallSegment*)((u8*)grid + prims));\n')],
 'iwcg_v1: after S1 segs s32 div': [('#include <wr/coursecollision.h>\n',
                                     '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                                    ('    WallSegments = (WallSegment*)((u8*)grid + prims);\n',
                                     '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                                     '    DEBUG_PRINT("%d\\n", (s32)(lists - prims) / (s32)sizeof(WallSegment));\n')],
 'iwcg_v1: after S2 cells s32/2': [('#include <wr/coursecollision.h>\n',
                                    '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                                   ('    WallGridIndexList = (u16*)((u8*)grid + lists);\n',
                                    '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                                    '    DEBUG_PRINT("%d\\n", (s32)(cells - lists) / 2);\n')],
 'iwcg_v1: after S2 h!=0': [('#include <wr/coursecollision.h>\n',
                             '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                            ('    WallGridIndexList = (u16*)((u8*)grid + lists);\n',
                             '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                             '    DEBUG_PRINT("%d\\n", header != 0);\n')],
 'iwcg_v1: after S2 h/4': [('#include <wr/coursecollision.h>\n',
                            '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                           ('    WallGridIndexList = (u16*)((u8*)grid + lists);\n',
                            '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                            '    DEBUG_PRINT("%d\\n", (s32)header / 4);\n')],
 'iwcg_v1: after S2 idx glob ptrdiff': [('#include <wr/coursecollision.h>\n',
                                         '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                                        ('    WallGridIndexList = (u16*)((u8*)grid + lists);\n',
                                         '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                                         '    DEBUG_PRINT("%d\\n", WallGridCells - WallGridIndexList);\n')],
 'iwcg_v1: after S2 idx ptrdiff': [('#include <wr/coursecollision.h>\n',
                                    '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                                   ('    WallGridIndexList = (u16*)((u8*)grid + lists);\n',
                                    '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                                    '    DEBUG_PRINT("%d\\n", (u16*)((u8*)grid + cells) - (u16*)((u8*)grid + '
                                    'lists));\n')],
 'iwcg_v1: after S2 numPrims': [('#include <wr/coursecollision.h>\n',
                                 '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                                ('    WallGridIndexList = (u16*)((u8*)grid + lists);\n',
                                 '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                                 '    DEBUG_PRINT("%d\\n", grid->numPrimitives);\n')],
 'iwcg_v1: after S2 p!=0': [('#include <wr/coursecollision.h>\n',
                             '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                            ('    WallGridIndexList = (u16*)((u8*)grid + lists);\n',
                             '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                             '    DEBUG_PRINT("%d\\n", prims != 0);\n')],
 'iwcg_v1: after S2 segs glob ptrdiff': [('#include <wr/coursecollision.h>\n',
                                          '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                                         ('    WallGridIndexList = (u16*)((u8*)grid + lists);\n',
                                          '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                                          '    DEBUG_PRINT("%d\\n", (WallSegment*)WallGridIndexList - '
                                          'WallSegments);\n')],
 'iwcg_v1: after S2 segs ptrdiff': [('#include <wr/coursecollision.h>\n',
                                     '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                                    ('    WallGridIndexList = (u16*)((u8*)grid + lists);\n',
                                     '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                                     '    DEBUG_PRINT("%d\\n", (WallSegment*)((u8*)grid + lists) - '
                                     '(WallSegment*)((u8*)grid + prims));\n')],
 'iwcg_v1: after S2 segs s32 div': [('#include <wr/coursecollision.h>\n',
                                     '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                                    ('    WallGridIndexList = (u16*)((u8*)grid + lists);\n',
                                     '    WallGridIndexList = (u16*)((u8*)grid + lists);\n'
                                     '    DEBUG_PRINT("%d\\n", (s32)(lists - prims) / (s32)sizeof(WallSegment));\n')],
 'iwcg_v1: end cells s32/2': [('#include <wr/coursecollision.h>\n',
                               '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                              ('    WallGridCells = (u16*)((u8*)grid + cells);\n',
                               '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                               '    DEBUG_PRINT("%d\\n", (s32)(cells - lists) / 2);\n')],
 'iwcg_v1: end h!=0': [('#include <wr/coursecollision.h>\n',
                        '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                       ('    WallGridCells = (u16*)((u8*)grid + cells);\n',
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n    DEBUG_PRINT("%d\\n", header != 0);\n')],
 'iwcg_v1: end h/4': [('#include <wr/coursecollision.h>\n',
                       '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                      ('    WallGridCells = (u16*)((u8*)grid + cells);\n',
                       '    WallGridCells = (u16*)((u8*)grid + cells);\n    DEBUG_PRINT("%d\\n", (s32)header / 4);\n')],
 'iwcg_v1: end idx glob ptrdiff': [('#include <wr/coursecollision.h>\n',
                                    '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                                   ('    WallGridCells = (u16*)((u8*)grid + cells);\n',
                                    '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                                    '    DEBUG_PRINT("%d\\n", WallGridCells - WallGridIndexList);\n')],
 'iwcg_v1: end idx ptrdiff': [('#include <wr/coursecollision.h>\n',
                               '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                              ('    WallGridCells = (u16*)((u8*)grid + cells);\n',
                               '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                               '    DEBUG_PRINT("%d\\n", (u16*)((u8*)grid + cells) - (u16*)((u8*)grid + lists));\n')],
 'iwcg_v1: end numPrims': [('#include <wr/coursecollision.h>\n',
                            '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                           ('    WallGridCells = (u16*)((u8*)grid + cells);\n',
                            '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                            '    DEBUG_PRINT("%d\\n", grid->numPrimitives);\n')],
 'iwcg_v1: end p!=0': [('#include <wr/coursecollision.h>\n',
                        '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                       ('    WallGridCells = (u16*)((u8*)grid + cells);\n',
                        '    WallGridCells = (u16*)((u8*)grid + cells);\n    DEBUG_PRINT("%d\\n", prims != 0);\n')],
 'iwcg_v1: end segs glob ptrdiff': [('#include <wr/coursecollision.h>\n',
                                     '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                                    ('    WallGridCells = (u16*)((u8*)grid + cells);\n',
                                     '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                                     '    DEBUG_PRINT("%d\\n", (WallSegment*)WallGridIndexList - WallSegments);\n')],
 'iwcg_v1: end segs ptrdiff': [('#include <wr/coursecollision.h>\n',
                                '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                               ('    WallGridCells = (u16*)((u8*)grid + cells);\n',
                                '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                                '    DEBUG_PRINT("%d\\n", (WallSegment*)((u8*)grid + lists) - (WallSegment*)((u8*)grid '
                                '+ prims));\n')],
 'iwcg_v1: end segs s32 div': [('#include <wr/coursecollision.h>\n',
                                '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                               ('    WallGridCells = (u16*)((u8*)grid + cells);\n',
                                '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                                '    DEBUG_PRINT("%d\\n", (s32)(lists - prims) / (s32)sizeof(WallSegment));\n')],
 'iwcg_v1: nocheck end cells s32/2': [('#include <wr/coursecollision.h>\n',
                                       '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                                      ('    if (header == 0) {\n    }\n', ''),
                                      ('    WallGridCells = (u16*)((u8*)grid + cells);\n',
                                       '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                                       '    DEBUG_PRINT("%d\\n", (s32)(cells - lists) / 2);\n')],
 'iwcg_v1: nocheck end h!=0': [('#include <wr/coursecollision.h>\n',
                                '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                               ('    if (header == 0) {\n    }\n', ''),
                               ('    WallGridCells = (u16*)((u8*)grid + cells);\n',
                                '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                                '    DEBUG_PRINT("%d\\n", header != 0);\n')],
 'iwcg_v1: nocheck end h/4': [('#include <wr/coursecollision.h>\n',
                               '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                              ('    if (header == 0) {\n    }\n', ''),
                              ('    WallGridCells = (u16*)((u8*)grid + cells);\n',
                               '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                               '    DEBUG_PRINT("%d\\n", (s32)header / 4);\n')],
 'iwcg_v1: nocheck end idx glob ptrdiff': [('#include <wr/coursecollision.h>\n',
                                            '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                                           ('    if (header == 0) {\n    }\n', ''),
                                           ('    WallGridCells = (u16*)((u8*)grid + cells);\n',
                                            '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                                            '    DEBUG_PRINT("%d\\n", WallGridCells - WallGridIndexList);\n')],
 'iwcg_v1: nocheck end idx ptrdiff': [('#include <wr/coursecollision.h>\n',
                                       '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                                      ('    if (header == 0) {\n    }\n', ''),
                                      ('    WallGridCells = (u16*)((u8*)grid + cells);\n',
                                       '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                                       '    DEBUG_PRINT("%d\\n", (u16*)((u8*)grid + cells) - (u16*)((u8*)grid + '
                                       'lists));\n')],
 'iwcg_v1: nocheck end numPrims': [('#include <wr/coursecollision.h>\n',
                                    '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                                   ('    if (header == 0) {\n    }\n', ''),
                                   ('    WallGridCells = (u16*)((u8*)grid + cells);\n',
                                    '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                                    '    DEBUG_PRINT("%d\\n", grid->numPrimitives);\n')],
 'iwcg_v1: nocheck end p!=0': [('#include <wr/coursecollision.h>\n',
                                '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                               ('    if (header == 0) {\n    }\n', ''),
                               ('    WallGridCells = (u16*)((u8*)grid + cells);\n',
                                '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                                '    DEBUG_PRINT("%d\\n", prims != 0);\n')],
 'iwcg_v1: nocheck end segs glob ptrdiff': [('#include <wr/coursecollision.h>\n',
                                             '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                                            ('    if (header == 0) {\n    }\n', ''),
                                            ('    WallGridCells = (u16*)((u8*)grid + cells);\n',
                                             '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                                             '    DEBUG_PRINT("%d\\n", (WallSegment*)WallGridIndexList - '
                                             'WallSegments);\n')],
 'iwcg_v1: nocheck end segs ptrdiff': [('#include <wr/coursecollision.h>\n',
                                        '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                                       ('    if (header == 0) {\n    }\n', ''),
                                       ('    WallGridCells = (u16*)((u8*)grid + cells);\n',
                                        '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                                        '    DEBUG_PRINT("%d\\n", (WallSegment*)((u8*)grid + lists) - '
                                        '(WallSegment*)((u8*)grid + prims));\n')],
 'iwcg_v1: nocheck end segs s32 div': [('#include <wr/coursecollision.h>\n',
                                        '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                                       ('    if (header == 0) {\n    }\n', ''),
                                       ('    WallGridCells = (u16*)((u8*)grid + cells);\n',
                                        '    WallGridCells = (u16*)((u8*)grid + cells);\n'
                                        '    DEBUG_PRINT("%d\\n", (s32)(lists - prims) / '
                                        '(s32)sizeof(WallSegment));\n')],
 'iwcg_v1: nocheck top cells s32/2': [('#include <wr/coursecollision.h>\n',
                                       '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                                      ('    if (header == 0) {\n    }\n',
                                       '    DEBUG_PRINT("%d\\n", (s32)(cells - lists) / 2);\n')],
 'iwcg_v1: nocheck top h!=0': [('#include <wr/coursecollision.h>\n',
                                '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                               ('    if (header == 0) {\n    }\n', '    DEBUG_PRINT("%d\\n", header != 0);\n')],
 'iwcg_v1: nocheck top h/4': [('#include <wr/coursecollision.h>\n',
                               '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                              ('    if (header == 0) {\n    }\n', '    DEBUG_PRINT("%d\\n", (s32)header / 4);\n')],
 'iwcg_v1: nocheck top idx glob ptrdiff': [('#include <wr/coursecollision.h>\n',
                                            '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                                           ('    if (header == 0) {\n    }\n',
                                            '    DEBUG_PRINT("%d\\n", WallGridCells - WallGridIndexList);\n')],
 'iwcg_v1: nocheck top idx ptrdiff': [('#include <wr/coursecollision.h>\n',
                                       '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                                      ('    if (header == 0) {\n    }\n',
                                       '    DEBUG_PRINT("%d\\n", (u16*)((u8*)grid + cells) - (u16*)((u8*)grid + '
                                       'lists));\n')],
 'iwcg_v1: nocheck top numPrims': [('#include <wr/coursecollision.h>\n',
                                    '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                                   ('    if (header == 0) {\n    }\n',
                                    '    DEBUG_PRINT("%d\\n", grid->numPrimitives);\n')],
 'iwcg_v1: nocheck top p!=0': [('#include <wr/coursecollision.h>\n',
                                '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                               ('    if (header == 0) {\n    }\n', '    DEBUG_PRINT("%d\\n", prims != 0);\n')],
 'iwcg_v1: nocheck top segs glob ptrdiff': [('#include <wr/coursecollision.h>\n',
                                             '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                                            ('    if (header == 0) {\n    }\n',
                                             '    DEBUG_PRINT("%d\\n", (WallSegment*)WallGridIndexList - '
                                             'WallSegments);\n')],
 'iwcg_v1: nocheck top segs ptrdiff': [('#include <wr/coursecollision.h>\n',
                                        '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                                       ('    if (header == 0) {\n    }\n',
                                        '    DEBUG_PRINT("%d\\n", (WallSegment*)((u8*)grid + lists) - '
                                        '(WallSegment*)((u8*)grid + prims));\n')],
 'iwcg_v1: nocheck top segs s32 div': [('#include <wr/coursecollision.h>\n',
                                        '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                                       ('    if (header == 0) {\n    }\n',
                                        '    DEBUG_PRINT("%d\\n", (s32)(lists - prims) / '
                                        '(s32)sizeof(WallSegment));\n')],
 'iwcg_v1: top cells s32/2': [('#include <wr/coursecollision.h>\n',
                               '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                              ('    u32 cells = grid->cellsOffset;\n\n',
                               '    u32 cells = grid->cellsOffset;\n'
                               '\n'
                               '    DEBUG_PRINT("%d\\n", (s32)(cells - lists) / 2);\n')],
 'iwcg_v1: top h!=0': [('#include <wr/coursecollision.h>\n',
                        '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                       ('    u32 cells = grid->cellsOffset;\n\n',
                        '    u32 cells = grid->cellsOffset;\n\n    DEBUG_PRINT("%d\\n", header != 0);\n')],
 'iwcg_v1: top h/4': [('#include <wr/coursecollision.h>\n',
                       '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                      ('    u32 cells = grid->cellsOffset;\n\n',
                       '    u32 cells = grid->cellsOffset;\n\n    DEBUG_PRINT("%d\\n", (s32)header / 4);\n')],
 'iwcg_v1: top idx glob ptrdiff': [('#include <wr/coursecollision.h>\n',
                                    '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                                   ('    u32 cells = grid->cellsOffset;\n\n',
                                    '    u32 cells = grid->cellsOffset;\n'
                                    '\n'
                                    '    DEBUG_PRINT("%d\\n", WallGridCells - WallGridIndexList);\n')],
 'iwcg_v1: top idx ptrdiff': [('#include <wr/coursecollision.h>\n',
                               '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                              ('    u32 cells = grid->cellsOffset;\n\n',
                               '    u32 cells = grid->cellsOffset;\n'
                               '\n'
                               '    DEBUG_PRINT("%d\\n", (u16*)((u8*)grid + cells) - (u16*)((u8*)grid + lists));\n')],
 'iwcg_v1: top numPrims': [('#include <wr/coursecollision.h>\n',
                            '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                           ('    u32 cells = grid->cellsOffset;\n\n',
                            '    u32 cells = grid->cellsOffset;\n\n    DEBUG_PRINT("%d\\n", grid->numPrimitives);\n')],
 'iwcg_v1: top p!=0': [('#include <wr/coursecollision.h>\n',
                        '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                       ('    u32 cells = grid->cellsOffset;\n\n',
                        '    u32 cells = grid->cellsOffset;\n\n    DEBUG_PRINT("%d\\n", prims != 0);\n')],
 'iwcg_v1: top segs glob ptrdiff': [('#include <wr/coursecollision.h>\n',
                                     '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                                    ('    u32 cells = grid->cellsOffset;\n\n',
                                     '    u32 cells = grid->cellsOffset;\n'
                                     '\n'
                                     '    DEBUG_PRINT("%d\\n", (WallSegment*)WallGridIndexList - WallSegments);\n')],
 'iwcg_v1: top segs ptrdiff': [('#include <wr/coursecollision.h>\n',
                                '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                               ('    u32 cells = grid->cellsOffset;\n\n',
                                '    u32 cells = grid->cellsOffset;\n'
                                '\n'
                                '    DEBUG_PRINT("%d\\n", (WallSegment*)((u8*)grid + lists) - (WallSegment*)((u8*)grid '
                                '+ prims));\n')],
 'iwcg_v1: top segs s32 div': [('#include <wr/coursecollision.h>\n',
                                '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                               ('    u32 cells = grid->cellsOffset;\n\n',
                                '    u32 cells = grid->cellsOffset;\n'
                                '\n'
                                '    DEBUG_PRINT("%d\\n", (s32)(lists - prims) / (s32)sizeof(WallSegment));\n')],
 'iwcg_v2: if (s32)(prims - header) / 4 != 11': [('    if (header == 0) {\n    }\n',
                                                  '    if ((s32)(prims - header) / 4 != 11) {\n    }\n')],
 'iwcg_v2: if (s32)(prims - header) / 4 == 0': [('    if (header == 0) {\n    }\n',
                                                 '    if ((s32)(prims - header) / 4 == 0) {\n    }\n')],
 'iwcg_v2: if (s32)(prims - header) >> 2 == 0': [('    if (header == 0) {\n    }\n',
                                                  '    if ((s32)(prims - header) >> 2 == 0) {\n    }\n')],
 'iwcg_v2: if (s32)header / 2 == 1': [('    if (header == 0) {\n    }\n', '    if ((s32)header / 2 == 1) {\n    }\n')],
 'iwcg_v2: if (s32)header / 4 != 11': [('    if (header == 0) {\n    }\n',
                                        '    if ((s32)header / 4 != 11) {\n    }\n')],
 'iwcg_v2: if (s32)header / 4 < 0': [('    if (header == 0) {\n    }\n', '    if ((s32)header / 4 < 0) {\n    }\n')],
 'iwcg_v2: if (s32)header / 4 > 16': [('    if (header == 0) {\n    }\n', '    if ((s32)header / 4 > 16) {\n    }\n')],
 'iwcg_v2: if (s32)header >> 2 == 11': [('    if (header == 0) {\n    }\n',
                                         '    if ((s32)header >> 2 == 11) {\n    }\n')],
 'iwcg_v2: if (s32)header >> 2 > 16': [('    if (header == 0) {\n    }\n',
                                        '    if ((s32)header >> 2 > 16) {\n    }\n')],
 'iwcg_v2: if local second hsz>>2': [('    u32 header = grid->headerOffset;\n',
                                      '    u32 header = grid->headerOffset;\n'
                                      '    s32 x = (s32)(grid->primitivesOffset - header) >> 2;\n'),
                                     ('    if (header == 0) {\n    }\n', '    if (x == 0) {\n    }\n')],
 'iwcg_v2: if local second segs': [('    u32 header = grid->headerOffset;\n',
                                    '    u32 header = grid->headerOffset;\n'
                                    '    s32 x = (s32)(grid->indexListsOffset - grid->primitivesOffset) / 32;\n'),
                                   ('    if (header == 0) {\n    }\n', '    if (x == 0) {\n    }\n')],
 'iwcg_v2: if local second sz': [('    u32 header = grid->headerOffset;\n',
                                  '    u32 header = grid->headerOffset;\n'
                                  '    s32 x = (s32)(grid->primitivesOffset - header) / 4;\n'),
                                 ('    if (header == 0) {\n    }\n', '    if (x == 0) {\n    }\n')],
 'iwcg_v2: print local second h>>1': [('#include <wr/coursecollision.h>\n',
                                       '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                                      ('    u32 header = grid->headerOffset;\n',
                                       '    u32 header = grid->headerOffset;\n    s32 x = (s32)header >> 1;\n'),
                                      ('    if (header == 0) {\n    }\n', '    DEBUG_PRINT("%d\\n", x);\n')],
 'iwcg_v2: print local second hdr/2': [('#include <wr/coursecollision.h>\n',
                                        '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                                       ('    u32 header = grid->headerOffset;\n',
                                        '    u32 header = grid->headerOffset;\n    s32 x = (s32)header / 2;\n'),
                                       ('    if (header == 0) {\n    }\n', '    DEBUG_PRINT("%d\\n", x);\n')],
 'iwcg_v2: print local second hsz>>2': [('#include <wr/coursecollision.h>\n',
                                         '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                                        ('    u32 header = grid->headerOffset;\n',
                                         '    u32 header = grid->headerOffset;\n'
                                         '    s32 x = (s32)(grid->primitivesOffset - header) >> 2;\n'),
                                        ('    if (header == 0) {\n    }\n', '    DEBUG_PRINT("%d\\n", x);\n')],
 'iwcg_v2: print local second hw': [('#include <wr/coursecollision.h>\n',
                                     '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                                    ('    u32 header = grid->headerOffset;\n',
                                     '    u32 header = grid->headerOffset;\n    s32 x = (s32)header / 4;\n'),
                                    ('    if (header == 0) {\n    }\n', '    DEBUG_PRINT("%d\\n", x);\n')],
 'iwcg_v2: print local second keep check h>>1': [('#include <wr/coursecollision.h>\n',
                                                  '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                                                 ('    u32 header = grid->headerOffset;\n',
                                                  '    u32 header = grid->headerOffset;\n'
                                                  '    s32 x = (s32)header >> 1;\n'),
                                                 ('    if (header == 0) {\n    }\n',
                                                  '    if (header == 0) {\n    }\n    DEBUG_PRINT("%d\\n", x);\n')],
 'iwcg_v2: print local second keep check hdr/2': [('#include <wr/coursecollision.h>\n',
                                                   '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                                                  ('    u32 header = grid->headerOffset;\n',
                                                   '    u32 header = grid->headerOffset;\n'
                                                   '    s32 x = (s32)header / 2;\n'),
                                                  ('    if (header == 0) {\n    }\n',
                                                   '    if (header == 0) {\n    }\n    DEBUG_PRINT("%d\\n", x);\n')],
 'iwcg_v2: print local second keep check hsz>>2': [('#include <wr/coursecollision.h>\n',
                                                    '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                                                   ('    u32 header = grid->headerOffset;\n',
                                                    '    u32 header = grid->headerOffset;\n'
                                                    '    s32 x = (s32)(grid->primitivesOffset - header) >> 2;\n'),
                                                   ('    if (header == 0) {\n    }\n',
                                                    '    if (header == 0) {\n    }\n    DEBUG_PRINT("%d\\n", x);\n')],
 'iwcg_v2: print local second keep check hw': [('#include <wr/coursecollision.h>\n',
                                                '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                                               ('    u32 header = grid->headerOffset;\n',
                                                '    u32 header = grid->headerOffset;\n    s32 x = (s32)header / 4;\n'),
                                               ('    if (header == 0) {\n    }\n',
                                                '    if (header == 0) {\n    }\n    DEBUG_PRINT("%d\\n", x);\n')],
 'iwcg_v2: print local second keep check segs': [('#include <wr/coursecollision.h>\n',
                                                  '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                                                 ('    u32 header = grid->headerOffset;\n',
                                                  '    u32 header = grid->headerOffset;\n'
                                                  '    s32 x = (s32)(grid->indexListsOffset - grid->primitivesOffset) '
                                                  '/ 32;\n'),
                                                 ('    if (header == 0) {\n    }\n',
                                                  '    if (header == 0) {\n    }\n    DEBUG_PRINT("%d\\n", x);\n')],
 'iwcg_v2: print local second keep check sz': [('#include <wr/coursecollision.h>\n',
                                                '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                                               ('    u32 header = grid->headerOffset;\n',
                                                '    u32 header = grid->headerOffset;\n'
                                                '    s32 x = (s32)(grid->primitivesOffset - header) / 4;\n'),
                                               ('    if (header == 0) {\n    }\n',
                                                '    if (header == 0) {\n    }\n    DEBUG_PRINT("%d\\n", x);\n')],
 'iwcg_v2: print local second segs': [('#include <wr/coursecollision.h>\n',
                                       '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                                      ('    u32 header = grid->headerOffset;\n',
                                       '    u32 header = grid->headerOffset;\n'
                                       '    s32 x = (s32)(grid->indexListsOffset - grid->primitivesOffset) / 32;\n'),
                                      ('    if (header == 0) {\n    }\n', '    DEBUG_PRINT("%d\\n", x);\n')],
 'iwcg_v2: print local second sz': [('#include <wr/coursecollision.h>\n',
                                     '#include <wr/coursecollision.h>\n#include <wr/debugprint.h>\n'),
                                    ('    u32 header = grid->headerOffset;\n',
                                     '    u32 header = grid->headerOffset;\n'
                                     '    s32 x = (s32)(grid->primitivesOffset - header) / 4;\n'),
                                    ('    if (header == 0) {\n    }\n', '    DEBUG_PRINT("%d\\n", x);\n')],
 'iwcg_v3: afterS1 c/4': [('    if (header == 0) {\n    }\n', ''),
                          ('    WallSegments = (WallSegment*)((u8*)grid + prims);\n',
                           '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                           '    if ((s32)cells / 4 == 0) {\n'
                           '    }\n')],
 'iwcg_v3: afterS1 hdr segs ptrdiff': [('    if (header == 0) {\n    }\n', ''),
                                       ('    WallSegments = (WallSegment*)((u8*)grid + prims);\n',
                                        '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                                        '    if ((WallSegment*)((u8*)grid + prims) - (WallSegment*)((u8*)grid + '
                                        'header) == 0) {\n'
                                        '    }\n')],
 'iwcg_v3: afterS1 header==0||p/4': [('    if (header == 0) {\n    }\n', ''),
                                     ('    WallSegments = (WallSegment*)((u8*)grid + prims);\n',
                                      '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                                      '    if (header == 0 || (s32)prims / 4 == 0) {\n'
                                      '    }\n')],
 'iwcg_v3: afterS1 idxdiff==n': [('    if (header == 0) {\n    }\n', ''),
                                 ('    WallSegments = (WallSegment*)((u8*)grid + prims);\n',
                                  '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                                  '    if ((u16*)((u8*)grid + cells) - (u16*)((u8*)grid + lists) != grid->numIndices) '
                                  '{\n'
                                  '    }\n')],
 'iwcg_v3: afterS1 l/4': [('    if (header == 0) {\n    }\n', ''),
                          ('    WallSegments = (WallSegment*)((u8*)grid + prims);\n',
                           '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                           '    if ((s32)lists / 4 == 0) {\n'
                           '    }\n')],
 'iwcg_v3: afterS1 p - h / 4': [('    if (header == 0) {\n    }\n', ''),
                                ('    WallSegments = (WallSegment*)((u8*)grid + prims);\n',
                                 '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                                 '    if ((s32)(prims - header) / 4 == 0) {\n'
                                 '    }\n')],
 'iwcg_v3: afterS1 p!=0 value': [('    if (header == 0) {\n    }\n', ''),
                                 ('    WallSegments = (WallSegment*)((u8*)grid + prims);\n',
                                  '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                                  '    if ((s32)prims / 4) {\n'
                                  '    }\n')],
 'iwcg_v3: afterS1 p%32': [('    if (header == 0) {\n    }\n', ''),
                           ('    WallSegments = (WallSegment*)((u8*)grid + prims);\n',
                            '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                            '    if ((s32)prims % 32 != 0) {\n'
                            '    }\n')],
 'iwcg_v3: afterS1 p%4': [('    if (header == 0) {\n    }\n', ''),
                          ('    WallSegments = (WallSegment*)((u8*)grid + prims);\n',
                           '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                           '    if ((s32)prims % 4 != 0) {\n'
                           '    }\n')],
 'iwcg_v3: afterS1 p/2': [('    if (header == 0) {\n    }\n', ''),
                          ('    WallSegments = (WallSegment*)((u8*)grid + prims);\n',
                           '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                           '    if ((s32)prims / 2 == 0) {\n'
                           '    }\n')],
 'iwcg_v3: afterS1 p/32': [('    if (header == 0) {\n    }\n', ''),
                           ('    WallSegments = (WallSegment*)((u8*)grid + prims);\n',
                            '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                            '    if ((s32)prims / 32 == 0) {\n'
                            '    }\n')],
 'iwcg_v3: afterS1 p/4': [('    if (header == 0) {\n    }\n', ''),
                          ('    WallSegments = (WallSegment*)((u8*)grid + prims);\n',
                           '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                           '    if ((s32)prims / 4 == 0) {\n'
                           '    }\n')],
 'iwcg_v3: afterS1 p<0': [('    if (header == 0) {\n    }\n', ''),
                          ('    WallSegments = (WallSegment*)((u8*)grid + prims);\n',
                           '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                           '    if ((s32)prims < 0) {\n'
                           '    }\n')],
 'iwcg_v3: afterS1 p>>2': [('    if (header == 0) {\n    }\n', ''),
                           ('    WallSegments = (WallSegment*)((u8*)grid + prims);\n',
                            '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                            '    if ((s32)prims >> 2 == 0) {\n'
                            '    }\n')],
 'iwcg_v3: afterS1 segdiff==0': [('    if (header == 0) {\n    }\n', ''),
                                 ('    WallSegments = (WallSegment*)((u8*)grid + prims);\n',
                                  '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                                  '    if ((WallSegment*)((u8*)grid + lists) - (WallSegment*)((u8*)grid + prims) == 0) '
                                  '{\n'
                                  '    }\n')],
 'iwcg_v3: afterS1 segdiff==n': [('    if (header == 0) {\n    }\n', ''),
                                 ('    WallSegments = (WallSegment*)((u8*)grid + prims);\n',
                                  '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                                  '    if ((WallSegment*)((u8*)grid + lists) - (WallSegment*)((u8*)grid + prims) != '
                                  'grid->numPrimitives) {\n'
                                  '    }\n')],
 'iwcg_v3: afterS1 segs/32==n': [('    if (header == 0) {\n    }\n', ''),
                                 ('    WallSegments = (WallSegment*)((u8*)grid + prims);\n',
                                  '    WallSegments = (WallSegment*)((u8*)grid + prims);\n'
                                  '    if ((s32)(lists - prims) / 32 != grid->numPrimitives) {\n'
                                  '    }\n')],
 'iwcg_v3: keepH+top c/4': [('    if (header == 0) {\n    }\n',
                             '    if (header == 0) {\n    }\n    if ((s32)cells / 4 == 0) {\n    }\n')],
 'iwcg_v3: keepH+top hdr segs ptrdiff': [('    if (header == 0) {\n    }\n',
                                          '    if (header == 0) {\n'
                                          '    }\n'
                                          '    if ((WallSegment*)((u8*)grid + prims) - (WallSegment*)((u8*)grid + '
                                          'header) == 0) {\n'
                                          '    }\n')],
 'iwcg_v3: keepH+top header==0||p/4': [('    if (header == 0) {\n    }\n',
                                        '    if (header == 0) {\n'
                                        '    }\n'
                                        '    if (header == 0 || (s32)prims / 4 == 0) {\n'
                                        '    }\n')],
 'iwcg_v3: keepH+top idxdiff==n': [('    if (header == 0) {\n    }\n',
                                    '    if (header == 0) {\n'
                                    '    }\n'
                                    '    if ((u16*)((u8*)grid + cells) - (u16*)((u8*)grid + lists) != '
                                    'grid->numIndices) {\n'
                                    '    }\n')],
 'iwcg_v3: keepH+top l/4': [('    if (header == 0) {\n    }\n',
                             '    if (header == 0) {\n    }\n    if ((s32)lists / 4 == 0) {\n    }\n')],
 'iwcg_v3: keepH+top p - h / 4': [('    if (header == 0) {\n    }\n',
                                   '    if (header == 0) {\n'
                                   '    }\n'
                                   '    if ((s32)(prims - header) / 4 == 0) {\n'
                                   '    }\n')],
 'iwcg_v3: keepH+top p!=0 value': [('    if (header == 0) {\n    }\n',
                                    '    if (header == 0) {\n    }\n    if ((s32)prims / 4) {\n    }\n')],
 'iwcg_v3: keepH+top p%32': [('    if (header == 0) {\n    }\n',
                              '    if (header == 0) {\n    }\n    if ((s32)prims % 32 != 0) {\n    }\n')],
 'iwcg_v3: keepH+top p%4': [('    if (header == 0) {\n    }\n',
                             '    if (header == 0) {\n    }\n    if ((s32)prims % 4 != 0) {\n    }\n')],
 'iwcg_v3: keepH+top p/2': [('    if (header == 0) {\n    }\n',
                             '    if (header == 0) {\n    }\n    if ((s32)prims / 2 == 0) {\n    }\n')],
 'iwcg_v3: keepH+top p/32': [('    if (header == 0) {\n    }\n',
                              '    if (header == 0) {\n    }\n    if ((s32)prims / 32 == 0) {\n    }\n')],
 'iwcg_v3: keepH+top p/4': [('    if (header == 0) {\n    }\n',
                             '    if (header == 0) {\n    }\n    if ((s32)prims / 4 == 0) {\n    }\n')],
 'iwcg_v3: keepH+top p<0': [('    if (header == 0) {\n    }\n',
                             '    if (header == 0) {\n    }\n    if ((s32)prims < 0) {\n    }\n')],
 'iwcg_v3: keepH+top p>>2': [('    if (header == 0) {\n    }\n',
                              '    if (header == 0) {\n    }\n    if ((s32)prims >> 2 == 0) {\n    }\n')],
 'iwcg_v3: keepH+top segdiff==0': [('    if (header == 0) {\n    }\n',
                                    '    if (header == 0) {\n'
                                    '    }\n'
                                    '    if ((WallSegment*)((u8*)grid + lists) - (WallSegment*)((u8*)grid + prims) == '
                                    '0) {\n'
                                    '    }\n')],
 'iwcg_v3: keepH+top segdiff==n': [('    if (header == 0) {\n    }\n',
                                    '    if (header == 0) {\n'
                                    '    }\n'
                                    '    if ((WallSegment*)((u8*)grid + lists) - (WallSegment*)((u8*)grid + prims) != '
                                    'grid->numPrimitives) {\n'
                                    '    }\n')],
 'iwcg_v3: keepH+top segs/32==n': [('    if (header == 0) {\n    }\n',
                                    '    if (header == 0) {\n'
                                    '    }\n'
                                    '    if ((s32)(lists - prims) / 32 != grid->numPrimitives) {\n'
                                    '    }\n')],
 'iwcg_v3: top hdr segs ptrdiff': [('    if (header == 0) {\n    }\n',
                                    '    if ((WallSegment*)((u8*)grid + prims) - (WallSegment*)((u8*)grid + header) == '
                                    '0) {\n'
                                    '    }\n')],
 'iwcg_v3: top header==0||p/4': [('    if (header == 0) {\n    }\n',
                                  '    if (header == 0 || (s32)prims / 4 == 0) {\n    }\n')],
 'iwcg_v3: top idxdiff==n': [('    if (header == 0) {\n    }\n',
                              '    if ((u16*)((u8*)grid + cells) - (u16*)((u8*)grid + lists) != grid->numIndices) {\n'
                              '    }\n')],
 'iwcg_v3: top l/4': [('    if (header == 0) {\n    }\n', '    if ((s32)lists / 4 == 0) {\n    }\n')],
 'iwcg_v3: top p!=0 value': [('    if (header == 0) {\n    }\n', '    if ((s32)prims / 4) {\n    }\n')],
 'iwcg_v3: top p%32': [('    if (header == 0) {\n    }\n', '    if ((s32)prims % 32 != 0) {\n    }\n')],
 'iwcg_v3: top p%4': [('    if (header == 0) {\n    }\n', '    if ((s32)prims % 4 != 0) {\n    }\n')],
 'iwcg_v3: top p<0': [('    if (header == 0) {\n    }\n', '    if ((s32)prims < 0) {\n    }\n')],
 'iwcg_v3: top p>>2': [('    if (header == 0) {\n    }\n', '    if ((s32)prims >> 2 == 0) {\n    }\n')],
 'iwcg_v3: top segdiff==0': [('    if (header == 0) {\n    }\n',
                              '    if ((WallSegment*)((u8*)grid + lists) - (WallSegment*)((u8*)grid + prims) == 0) {\n'
                              '    }\n')],
 'iwcg_v3: top segdiff==n': [('    if (header == 0) {\n    }\n',
                              '    if ((WallSegment*)((u8*)grid + lists) - (WallSegment*)((u8*)grid + prims) != '
                              'grid->numPrimitives) {\n'
                              '    }\n')],
 'iwcg_v3: top segs/32==n': [('    if (header == 0) {\n    }\n',
                              '    if ((s32)(lists - prims) / 32 != grid->numPrimitives) {\n    }\n')],
 'iwcg_v4: first cells%2': [('    if (header == 0) {\n    }\n',
                             '    if ((s32)cells % 2 != 0) {\n    }\n    if (header == 0) {\n    }\n')],
 'iwcg_v4: first cells/2': [('    if (header == 0) {\n    }\n',
                             '    if ((s32)cells / 2 == 0) {\n    }\n    if (header == 0) {\n    }\n')],
 'iwcg_v4: first grid%32': [('    if (header == 0) {\n    }\n',
                             '    if ((s32)grid % 32 != 0) {\n    }\n    if (header == 0) {\n    }\n')],
 'iwcg_v4: first grid%32==0': [('    if (header == 0) {\n    }\n',
                                '    if ((s32)grid % 32 == 0) {\n    }\n    if (header == 0) {\n    }\n')],
 'iwcg_v4: first grid%4': [('    if (header == 0) {\n    }\n',
                            '    if ((s32)grid % 4 != 0) {\n    }\n    if (header == 0) {\n    }\n')],
 'iwcg_v4: first grid/4': [('    if (header == 0) {\n    }\n',
                            '    if ((s32)grid / 4 == 0) {\n    }\n    if (header == 0) {\n    }\n')],
 'iwcg_v4: first hdrptr%4': [('    if (header == 0) {\n    }\n',
                              '    if ((s32)((u8*)grid + header) % 4 != 0) {\n    }\n    if (header == 0) {\n    }\n')],
 'iwcg_v4: first header%4 int': [('    if (header == 0) {\n    }\n',
                                  '    if ((int)header % 4 != 0) {\n    }\n    if (header == 0) {\n    }\n')],
 'iwcg_v4: first int grid%32': [('    if (header == 0) {\n    }\n',
                                 '    if ((int)grid % 32) {\n    }\n    if (header == 0) {\n    }\n')],
 'iwcg_v4: first lists%2': [('    if (header == 0) {\n    }\n',
                             '    if ((s32)lists % 2 != 0) {\n    }\n    if (header == 0) {\n    }\n')],
 'iwcg_v4: first lists/2': [('    if (header == 0) {\n    }\n',
                             '    if ((s32)lists / 2 == 0) {\n    }\n    if (header == 0) {\n    }\n')],
 'iwcg_v4: first prims %4 int': [('    if (header == 0) {\n    }\n',
                                  '    if ((int)prims % 4) {\n    }\n    if (header == 0) {\n    }\n')],
 'iwcg_v4: first prims ptr %4': [('    if (header == 0) {\n    }\n',
                                  '    if ((s32)((u8*)grid + prims) % 4 != 0) {\n'
                                  '    }\n'
                                  '    if (header == 0) {\n'
                                  '    }\n')],
 'iwcg_v4: first prims%32': [('    if (header == 0) {\n    }\n',
                              '    if ((s32)prims % 32 != 0) {\n    }\n    if (header == 0) {\n    }\n')],
 'iwcg_v4: first prims/32': [('    if (header == 0) {\n    }\n',
                              '    if ((s32)prims / 32 == 0) {\n    }\n    if (header == 0) {\n    }\n')],
 'iwcg_v4: keepH cells%2': [('    if (header == 0) {\n    }\n',
                             '    if (header == 0) {\n    }\n    if ((s32)cells % 2 != 0) {\n    }\n')],
 'iwcg_v4: keepH cells/2': [('    if (header == 0) {\n    }\n',
                             '    if (header == 0) {\n    }\n    if ((s32)cells / 2 == 0) {\n    }\n')],
 'iwcg_v4: keepH grid%32': [('    if (header == 0) {\n    }\n',
                             '    if (header == 0) {\n    }\n    if ((s32)grid % 32 != 0) {\n    }\n')],
 'iwcg_v4: keepH grid%32==0': [('    if (header == 0) {\n    }\n',
                                '    if (header == 0) {\n    }\n    if ((s32)grid % 32 == 0) {\n    }\n')],
 'iwcg_v4: keepH grid%4': [('    if (header == 0) {\n    }\n',
                            '    if (header == 0) {\n    }\n    if ((s32)grid % 4 != 0) {\n    }\n')],
 'iwcg_v4: keepH grid/4': [('    if (header == 0) {\n    }\n',
                            '    if (header == 0) {\n    }\n    if ((s32)grid / 4 == 0) {\n    }\n')],
 'iwcg_v4: keepH hdrptr%4': [('    if (header == 0) {\n    }\n',
                              '    if (header == 0) {\n    }\n    if ((s32)((u8*)grid + header) % 4 != 0) {\n    }\n')],
 'iwcg_v4: keepH header%4 int': [('    if (header == 0) {\n    }\n',
                                  '    if (header == 0) {\n    }\n    if ((int)header % 4 != 0) {\n    }\n')],
 'iwcg_v4: keepH int grid%32': [('    if (header == 0) {\n    }\n',
                                 '    if (header == 0) {\n    }\n    if ((int)grid % 32) {\n    }\n')],
 'iwcg_v4: keepH lists%2': [('    if (header == 0) {\n    }\n',
                             '    if (header == 0) {\n    }\n    if ((s32)lists % 2 != 0) {\n    }\n')],
 'iwcg_v4: keepH lists/2': [('    if (header == 0) {\n    }\n',
                             '    if (header == 0) {\n    }\n    if ((s32)lists / 2 == 0) {\n    }\n')],
 'iwcg_v4: keepH prims %4 int': [('    if (header == 0) {\n    }\n',
                                  '    if (header == 0) {\n    }\n    if ((int)prims % 4) {\n    }\n')],
 'iwcg_v4: keepH prims ptr %4': [('    if (header == 0) {\n    }\n',
                                  '    if (header == 0) {\n'
                                  '    }\n'
                                  '    if ((s32)((u8*)grid + prims) % 4 != 0) {\n'
                                  '    }\n')],
 'iwcg_v4: top cells%2': [('    if (header == 0) {\n    }\n', '    if ((s32)cells % 2 != 0) {\n    }\n')],
 'iwcg_v4: top grid%32': [('    if (header == 0) {\n    }\n', '    if ((s32)grid % 32 != 0) {\n    }\n')],
 'iwcg_v4: top grid%4': [('    if (header == 0) {\n    }\n', '    if ((s32)grid % 4 != 0) {\n    }\n')],
 'iwcg_v4: top grid/4': [('    if (header == 0) {\n    }\n', '    if ((s32)grid / 4 == 0) {\n    }\n')],
 'iwcg_v4: top hdrptr%4': [('    if (header == 0) {\n    }\n',
                            '    if ((s32)((u8*)grid + header) % 4 != 0) {\n    }\n')],
 'iwcg_v4: top header%4 int': [('    if (header == 0) {\n    }\n', '    if ((int)header % 4 != 0) {\n    }\n')],
 'iwcg_v4: top int grid%32': [('    if (header == 0) {\n    }\n', '    if ((int)grid % 32) {\n    }\n')],
 'iwcg_v4: top lists%2': [('    if (header == 0) {\n    }\n', '    if ((s32)lists % 2 != 0) {\n    }\n')],
 'iwcg_v4: top lists/2': [('    if (header == 0) {\n    }\n', '    if ((s32)lists / 2 == 0) {\n    }\n')],
 'iwcg_v4: top prims %4 int': [('    if (header == 0) {\n    }\n', '    if ((int)prims % 4) {\n    }\n')],
 'iwcg_v4: top prims ptr %4': [('    if (header == 0) {\n    }\n',
                                '    if ((s32)((u8*)grid + prims) % 4 != 0) {\n    }\n')],
 'iwcg_v5: top grid&31==0': [('    if (header == 0) {\n    }\n', '    if (((u32)grid & 31) == 0) {\n    }\n')],
 'iwcg_v5: top header%4==0': [('    if (header == 0) {\n    }\n', '    if ((s32)header % 4 == 0) {\n    }\n')],
 'iwcg_v5: top lists%2==0': [('    if (header == 0) {\n    }\n', '    if ((s32)lists % 2 == 0) {\n    }\n')],
 'iwcg_v5: top prims%4==0 && cells%2==0': [('    if (header == 0) {\n    }\n',
                                            '    if ((s32)prims % 4 == 0 && (s32)cells % 2 == 0) {\n    }\n')],
 'iwcg_v5: top u32 grid%32==0': [('    if (header == 0) {\n    }\n', '    if ((u32)grid % 32 == 0) {\n    }\n')],
 'iwcg_v6: int locals, if cells % 2 != 0': [('    u32 header = grid->headerOffset;\n'
                                             '    u32 prims = grid->primitivesOffset;\n'
                                             '    u32 lists = grid->indexListsOffset;\n'
                                             '    u32 cells = grid->cellsOffset;\n',
                                             '    int header = grid->headerOffset;\n'
                                             '    int prims = grid->primitivesOffset;\n'
                                             '    int lists = grid->indexListsOffset;\n'
                                             '    int cells = grid->cellsOffset;\n'),
                                            ('    if (header == 0) {\n    }\n', '    if (cells % 2 != 0) {\n    }\n')],
 'iwcg_v6: int locals, if grid == NULL': [('    u32 header = grid->headerOffset;\n'
                                           '    u32 prims = grid->primitivesOffset;\n'
                                           '    u32 lists = grid->indexListsOffset;\n'
                                           '    u32 cells = grid->cellsOffset;\n',
                                           '    int header = grid->headerOffset;\n'
                                           '    int prims = grid->primitivesOffset;\n'
                                           '    int lists = grid->indexListsOffset;\n'
                                           '    int cells = grid->cellsOffset;\n'),
                                          ('    if (header == 0) {\n    }\n', '    if (grid == NULL) {\n    }\n')],
 'iwcg_v6: int locals, if header % 4 == 0': [('    u32 header = grid->headerOffset;\n'
                                              '    u32 prims = grid->primitivesOffset;\n'
                                              '    u32 lists = grid->indexListsOffset;\n'
                                              '    u32 cells = grid->cellsOffset;\n',
                                              '    int header = grid->headerOffset;\n'
                                              '    int prims = grid->primitivesOffset;\n'
                                              '    int lists = grid->indexListsOffset;\n'
                                              '    int cells = grid->cellsOffset;\n'),
                                             ('    if (header == 0) {\n    }\n',
                                              '    if (header % 4 == 0) {\n    }\n')],
 'iwcg_v6: int locals, if header % 4 == 0 && prims % 4 == 0': [('    u32 header = grid->headerOffset;\n'
                                                                '    u32 prims = grid->primitivesOffset;\n'
                                                                '    u32 lists = grid->indexListsOffset;\n'
                                                                '    u32 cells = grid->cellsOffset;\n',
                                                                '    int header = grid->headerOffset;\n'
                                                                '    int prims = grid->primitivesOffset;\n'
                                                                '    int lists = grid->indexListsOffset;\n'
                                                                '    int cells = grid->cellsOffset;\n'),
                                                               ('    if (header == 0) {\n    }\n',
                                                                '    if (header % 4 == 0 && prims % 4 == 0) {\n'
                                                                '    }\n')],
 'iwcg_v6: int locals, if header == 0': [('    u32 header = grid->headerOffset;\n'
                                          '    u32 prims = grid->primitivesOffset;\n'
                                          '    u32 lists = grid->indexListsOffset;\n'
                                          '    u32 cells = grid->cellsOffset;\n',
                                          '    int header = grid->headerOffset;\n'
                                          '    int prims = grid->primitivesOffset;\n'
                                          '    int lists = grid->indexListsOffset;\n'
                                          '    int cells = grid->cellsOffset;\n'),
                                         ('    if (header == 0) {\n    }\n', '    if (header == 0) {\n    }\n')],
 'iwcg_v6: int locals, if lists % 2 == 0': [('    u32 header = grid->headerOffset;\n'
                                             '    u32 prims = grid->primitivesOffset;\n'
                                             '    u32 lists = grid->indexListsOffset;\n'
                                             '    u32 cells = grid->cellsOffset;\n',
                                             '    int header = grid->headerOffset;\n'
                                             '    int prims = grid->primitivesOffset;\n'
                                             '    int lists = grid->indexListsOffset;\n'
                                             '    int cells = grid->cellsOffset;\n'),
                                            ('    if (header == 0) {\n    }\n', '    if (lists % 2 == 0) {\n    }\n')],
 'iwcg_v6: int locals, if prims % 4': [('    u32 header = grid->headerOffset;\n'
                                        '    u32 prims = grid->primitivesOffset;\n'
                                        '    u32 lists = grid->indexListsOffset;\n'
                                        '    u32 cells = grid->cellsOffset;\n',
                                        '    int header = grid->headerOffset;\n'
                                        '    int prims = grid->primitivesOffset;\n'
                                        '    int lists = grid->indexListsOffset;\n'
                                        '    int cells = grid->cellsOffset;\n'),
                                       ('    if (header == 0) {\n    }\n', '    if (prims % 4) {\n    }\n')],
 'iwcg_v6: int locals, if prims % 4 != 0': [('    u32 header = grid->headerOffset;\n'
                                             '    u32 prims = grid->primitivesOffset;\n'
                                             '    u32 lists = grid->indexListsOffset;\n'
                                             '    u32 cells = grid->cellsOffset;\n',
                                             '    int header = grid->headerOffset;\n'
                                             '    int prims = grid->primitivesOffset;\n'
                                             '    int lists = grid->indexListsOffset;\n'
                                             '    int cells = grid->cellsOffset;\n'),
                                            ('    if (header == 0) {\n    }\n', '    if (prims % 4 != 0) {\n    }\n')],
 'iwcg_v6: s32 locals, if cells % 2 != 0': [('    u32 header = grid->headerOffset;\n'
                                             '    u32 prims = grid->primitivesOffset;\n'
                                             '    u32 lists = grid->indexListsOffset;\n'
                                             '    u32 cells = grid->cellsOffset;\n',
                                             '    s32 header = grid->headerOffset;\n'
                                             '    s32 prims = grid->primitivesOffset;\n'
                                             '    s32 lists = grid->indexListsOffset;\n'
                                             '    s32 cells = grid->cellsOffset;\n'),
                                            ('    if (header == 0) {\n    }\n', '    if (cells % 2 != 0) {\n    }\n')],
 'iwcg_v6: s32 locals, if grid == NULL': [('    u32 header = grid->headerOffset;\n'
                                           '    u32 prims = grid->primitivesOffset;\n'
                                           '    u32 lists = grid->indexListsOffset;\n'
                                           '    u32 cells = grid->cellsOffset;\n',
                                           '    s32 header = grid->headerOffset;\n'
                                           '    s32 prims = grid->primitivesOffset;\n'
                                           '    s32 lists = grid->indexListsOffset;\n'
                                           '    s32 cells = grid->cellsOffset;\n'),
                                          ('    if (header == 0) {\n    }\n', '    if (grid == NULL) {\n    }\n')],
 'iwcg_v6: s32 locals, if header % 4 == 0 && prims % 4 == 0': [('    u32 header = grid->headerOffset;\n'
                                                                '    u32 prims = grid->primitivesOffset;\n'
                                                                '    u32 lists = grid->indexListsOffset;\n'
                                                                '    u32 cells = grid->cellsOffset;\n',
                                                                '    s32 header = grid->headerOffset;\n'
                                                                '    s32 prims = grid->primitivesOffset;\n'
                                                                '    s32 lists = grid->indexListsOffset;\n'
                                                                '    s32 cells = grid->cellsOffset;\n'),
                                                               ('    if (header == 0) {\n    }\n',
                                                                '    if (header % 4 == 0 && prims % 4 == 0) {\n'
                                                                '    }\n')],
 'iwcg_v6: s32 locals, if lists % 2 == 0': [('    u32 header = grid->headerOffset;\n'
                                             '    u32 prims = grid->primitivesOffset;\n'
                                             '    u32 lists = grid->indexListsOffset;\n'
                                             '    u32 cells = grid->cellsOffset;\n',
                                             '    s32 header = grid->headerOffset;\n'
                                             '    s32 prims = grid->primitivesOffset;\n'
                                             '    s32 lists = grid->indexListsOffset;\n'
                                             '    s32 cells = grid->cellsOffset;\n'),
                                            ('    if (header == 0) {\n    }\n', '    if (lists % 2 == 0) {\n    }\n')],
 'iwcg_v6: s32 locals, if prims % 4': [('    u32 header = grid->headerOffset;\n'
                                        '    u32 prims = grid->primitivesOffset;\n'
                                        '    u32 lists = grid->indexListsOffset;\n'
                                        '    u32 cells = grid->cellsOffset;\n',
                                        '    s32 header = grid->headerOffset;\n'
                                        '    s32 prims = grid->primitivesOffset;\n'
                                        '    s32 lists = grid->indexListsOffset;\n'
                                        '    s32 cells = grid->cellsOffset;\n'),
                                       ('    if (header == 0) {\n    }\n', '    if (prims % 4) {\n    }\n')],
 'iwcg_v6: s32 locals, if prims % 4 != 0': [('    u32 header = grid->headerOffset;\n'
                                             '    u32 prims = grid->primitivesOffset;\n'
                                             '    u32 lists = grid->indexListsOffset;\n'
                                             '    u32 cells = grid->cellsOffset;\n',
                                             '    s32 header = grid->headerOffset;\n'
                                             '    s32 prims = grid->primitivesOffset;\n'
                                             '    s32 lists = grid->indexListsOffset;\n'
                                             '    s32 cells = grid->cellsOffset;\n'),
                                            ('    if (header == 0) {\n    }\n', '    if (prims % 4 != 0) {\n    }\n')],
 'itcg_v2: s32 locals, if !(prims % 4 == 0)': [('    u32 header = grid->headerOffset;\n'
                                                '    u32 prims = grid->primitivesOffset;\n'
                                                '    u32 lists = grid->indexListsOffset;\n'
                                                '    u32 cells = grid->cellsOffset;\n',
                                                '    s32 header = grid->headerOffset;\n'
                                                '    s32 prims = grid->primitivesOffset;\n'
                                                '    s32 lists = grid->indexListsOffset;\n'
                                                '    s32 cells = grid->cellsOffset;\n'),
                                               ('    if (header == 0) {\n    }\n',
                                                '    if (!(prims % 4 == 0)) {\n    }\n')],
 'itcg_v2: s32 locals, if cells % 2 == 0': [('    u32 header = grid->headerOffset;\n'
                                             '    u32 prims = grid->primitivesOffset;\n'
                                             '    u32 lists = grid->indexListsOffset;\n'
                                             '    u32 cells = grid->cellsOffset;\n',
                                             '    s32 header = grid->headerOffset;\n'
                                             '    s32 prims = grid->primitivesOffset;\n'
                                             '    s32 lists = grid->indexListsOffset;\n'
                                             '    s32 cells = grid->cellsOffset;\n'),
                                            ('    if (header == 0) {\n    }\n', '    if (cells % 2 == 0) {\n    }\n')],
 'itcg_v2: s32 locals, if prims % 4 == 0': [('    u32 header = grid->headerOffset;\n'
                                             '    u32 prims = grid->primitivesOffset;\n'
                                             '    u32 lists = grid->indexListsOffset;\n'
                                             '    u32 cells = grid->cellsOffset;\n',
                                             '    s32 header = grid->headerOffset;\n'
                                             '    s32 prims = grid->primitivesOffset;\n'
                                             '    s32 lists = grid->indexListsOffset;\n'
                                             '    s32 cells = grid->cellsOffset;\n'),
                                            ('    if (header == 0) {\n    }\n', '    if (prims % 4 == 0) {\n    }\n')],
 'iwcg_v2: if (s32)prims / 4 == 0': [('    if (header == 0) {\n    }\n', '    if ((s32)prims / 4 == 0) {\n    }\n')],
 'iwcg_v2: if local second hdr/2': [('    u32 header = grid->headerOffset;\n',
                                     '    u32 header = grid->headerOffset;\n    s32 x = (s32)header / 2;\n'),
                                    ('    if (header == 0) {\n    }\n', '    if (x == 0) {\n    }\n')],
 'iwcg_v3: top c/4': [('    if (header == 0) {\n    }\n', '    if ((s32)cells / 4 == 0) {\n    }\n')],
 'iwcg_v3: top p/2': [('    if (header == 0) {\n    }\n', '    if ((s32)prims / 2 == 0) {\n    }\n')],
 'iwcg_v3: top p/32': [('    if (header == 0) {\n    }\n', '    if ((s32)prims / 32 == 0) {\n    }\n')],
 'iwcg_v4: top cells/2': [('    if (header == 0) {\n    }\n', '    if ((s32)cells / 2 == 0) {\n    }\n')],
 'iwcg_v4: top grid%32==0': [('    if (header == 0) {\n    }\n', '    if ((s32)grid % 32 == 0) {\n    }\n')],
 'iwcg_v5: top !(grid%32==0)': [('    if (header == 0) {\n    }\n', '    if (!((s32)grid % 32 == 0)) {\n    }\n')],
 'iwcg_v5: top cells%2==0': [('    if (header == 0) {\n    }\n', '    if ((s32)cells % 2 == 0) {\n    }\n')],
 'iwcg_v5: top grid%4==0': [('    if (header == 0) {\n    }\n', '    if ((s32)grid % 4 == 0) {\n    }\n')],
 'iwcg_v5: top grid%8==0': [('    if (header == 0) {\n    }\n', '    if ((s32)grid % 8 == 0) {\n    }\n')],
 'iwcg_v5: top int grid%32==0': [('    if (header == 0) {\n    }\n', '    if ((int)grid % 32 == 0) {\n    }\n')],
 'iwcg_v5: top long grid%32==0': [('    if (header == 0) {\n    }\n', '    if ((long)grid % 32 == 0) {\n    }\n')],
 'iwcg_v5: top prims%32==0': [('    if (header == 0) {\n    }\n', '    if ((s32)prims % 32 == 0) {\n    }\n')],
 'iwcg_v5: top prims%4==0': [('    if (header == 0) {\n    }\n', '    if ((s32)prims % 4 == 0) {\n    }\n')],
 'iwcg_v6: int locals, if (int)grid % 4 == 0': [('    u32 header = grid->headerOffset;\n'
                                                 '    u32 prims = grid->primitivesOffset;\n'
                                                 '    u32 lists = grid->indexListsOffset;\n'
                                                 '    u32 cells = grid->cellsOffset;\n',
                                                 '    int header = grid->headerOffset;\n'
                                                 '    int prims = grid->primitivesOffset;\n'
                                                 '    int lists = grid->indexListsOffset;\n'
                                                 '    int cells = grid->cellsOffset;\n'),
                                                ('    if (header == 0) {\n    }\n',
                                                 '    if ((int)grid % 4 == 0) {\n    }\n')],
 'iwcg_v6: int locals, if (s32)grid % 32 == 0': [('    u32 header = grid->headerOffset;\n'
                                                  '    u32 prims = grid->primitivesOffset;\n'
                                                  '    u32 lists = grid->indexListsOffset;\n'
                                                  '    u32 cells = grid->cellsOffset;\n',
                                                  '    int header = grid->headerOffset;\n'
                                                  '    int prims = grid->primitivesOffset;\n'
                                                  '    int lists = grid->indexListsOffset;\n'
                                                  '    int cells = grid->cellsOffset;\n'),
                                                 ('    if (header == 0) {\n    }\n',
                                                  '    if ((s32)grid % 32 == 0) {\n    }\n')],
 'iwcg_v6: int locals, if cells % 2 == 0': [('    u32 header = grid->headerOffset;\n'
                                             '    u32 prims = grid->primitivesOffset;\n'
                                             '    u32 lists = grid->indexListsOffset;\n'
                                             '    u32 cells = grid->cellsOffset;\n',
                                             '    int header = grid->headerOffset;\n'
                                             '    int prims = grid->primitivesOffset;\n'
                                             '    int lists = grid->indexListsOffset;\n'
                                             '    int cells = grid->cellsOffset;\n'),
                                            ('    if (header == 0) {\n    }\n', '    if (cells % 2 == 0) {\n    }\n')],
 'iwcg_v6: int locals, if prims % 4 == 0': [('    u32 header = grid->headerOffset;\n'
                                             '    u32 prims = grid->primitivesOffset;\n'
                                             '    u32 lists = grid->indexListsOffset;\n'
                                             '    u32 cells = grid->cellsOffset;\n',
                                             '    int header = grid->headerOffset;\n'
                                             '    int prims = grid->primitivesOffset;\n'
                                             '    int lists = grid->indexListsOffset;\n'
                                             '    int cells = grid->cellsOffset;\n'),
                                            ('    if (header == 0) {\n    }\n', '    if (prims % 4 == 0) {\n    }\n')],
 'iwcg_v6: int locals, if prims / 4 == 0': [('    u32 header = grid->headerOffset;\n'
                                             '    u32 prims = grid->primitivesOffset;\n'
                                             '    u32 lists = grid->indexListsOffset;\n'
                                             '    u32 cells = grid->cellsOffset;\n',
                                             '    int header = grid->headerOffset;\n'
                                             '    int prims = grid->primitivesOffset;\n'
                                             '    int lists = grid->indexListsOffset;\n'
                                             '    int cells = grid->cellsOffset;\n'),
                                            ('    if (header == 0) {\n    }\n', '    if (prims / 4 == 0) {\n    }\n')],
 'iwcg_v6: s32 locals, if (int)grid % 4 == 0': [('    u32 header = grid->headerOffset;\n'
                                                 '    u32 prims = grid->primitivesOffset;\n'
                                                 '    u32 lists = grid->indexListsOffset;\n'
                                                 '    u32 cells = grid->cellsOffset;\n',
                                                 '    s32 header = grid->headerOffset;\n'
                                                 '    s32 prims = grid->primitivesOffset;\n'
                                                 '    s32 lists = grid->indexListsOffset;\n'
                                                 '    s32 cells = grid->cellsOffset;\n'),
                                                ('    if (header == 0) {\n    }\n',
                                                 '    if ((int)grid % 4 == 0) {\n    }\n')],
 'iwcg_v6: s32 locals, if (s32)grid % 32 == 0': [('    u32 header = grid->headerOffset;\n'
                                                  '    u32 prims = grid->primitivesOffset;\n'
                                                  '    u32 lists = grid->indexListsOffset;\n'
                                                  '    u32 cells = grid->cellsOffset;\n',
                                                  '    s32 header = grid->headerOffset;\n'
                                                  '    s32 prims = grid->primitivesOffset;\n'
                                                  '    s32 lists = grid->indexListsOffset;\n'
                                                  '    s32 cells = grid->cellsOffset;\n'),
                                                 ('    if (header == 0) {\n    }\n',
                                                  '    if ((s32)grid % 32 == 0) {\n    }\n')],
 'iwcg_v6: s32 locals, if prims / 4 == 0': [('    u32 header = grid->headerOffset;\n'
                                             '    u32 prims = grid->primitivesOffset;\n'
                                             '    u32 lists = grid->indexListsOffset;\n'
                                             '    u32 cells = grid->cellsOffset;\n',
                                             '    s32 header = grid->headerOffset;\n'
                                             '    s32 prims = grid->primitivesOffset;\n'
                                             '    s32 lists = grid->indexListsOffset;\n'
                                             '    s32 cells = grid->cellsOffset;\n'),
                                            ('    if (header == 0) {\n    }\n', '    if (prims / 4 == 0) {\n    }\n')]}

TRIED = {'none (0, 1, 2, 3)': "2026-12-04: 9/5 against the source's 2/0; seeded from an earlier agent's scratch file",
 'none (0, 1, 3, 2)': "2026-12-04: 10/5 against the source's 2/0; seeded from an earlier agent's scratch file",
 'none (0, 2, 1, 3)': "2026-12-04: 10/5 against the source's 2/0; seeded from an earlier agent's scratch file",
 'none (0, 2, 3, 1)': "2026-12-04: 9/5 against the source's 2/0; seeded from an earlier agent's scratch file",
 'none (0, 3, 1, 2)': "2026-12-04: 10/5 against the source's 2/0; seeded from an earlier agent's scratch file",
 'none (0, 3, 2, 1)': "2026-12-04: 9/5 against the source's 2/0; seeded from an earlier agent's scratch file",
 'none (1, 0, 2, 3)': "2026-12-04: 8/5 against the source's 2/0; seeded from an earlier agent's scratch file",
 'none (1, 0, 3, 2)': "2026-12-04: 9/5 against the source's 2/0; seeded from an earlier agent's scratch file",
 'none (1, 2, 0, 3)': "2026-12-04: 9/5 against the source's 2/0; seeded from an earlier agent's scratch file",
 'none (1, 2, 3, 0)': "2026-12-04: 8/5 against the source's 2/0; seeded from an earlier agent's scratch file",
 'none (1, 3, 0, 2)': "2026-12-04: 9/5 against the source's 2/0; seeded from an earlier agent's scratch file",
 'none (1, 3, 2, 0)': "2026-12-04: 8/5 against the source's 2/0; seeded from an earlier agent's scratch file",
 'none (2, 0, 1, 3)': "2026-12-04: 10/6 against the source's 2/0; seeded from an earlier agent's scratch file",
 'none (2, 0, 3, 1)': "2026-12-04: 10/6 against the source's 2/0; seeded from an earlier agent's scratch file",
 'none (2, 1, 0, 3)': "2026-12-04: 8/6 against the source's 2/0; seeded from an earlier agent's scratch file",
 'none (2, 1, 3, 0)': "2026-12-04: 10/6 against the source's 2/0; seeded from an earlier agent's scratch file",
 'none (2, 3, 0, 1)': "2026-12-04: 9/6 against the source's 2/0; seeded from an earlier agent's scratch file",
 'none (2, 3, 1, 0)': "2026-12-04: 9/6 against the source's 2/0; seeded from an earlier agent's scratch file",
 'none (3, 0, 1, 2)': "2026-12-04: 9/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'none (3, 0, 2, 1)': "2026-12-04: 9/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'none (3, 1, 0, 2)': "2026-12-04: 7/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'none (3, 1, 2, 0)': "2026-12-04: 8/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'none (3, 2, 0, 1)': "2026-12-04: 8/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'none (3, 2, 1, 0)': "2026-12-04: 8/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h0 (0, 1, 3, 2)': "2026-12-04: 4/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h0 (0, 2, 1, 3)': "2026-12-04: 6/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h0 (0, 2, 3, 1)': "2026-12-04: 5/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h0 (0, 3, 1, 2)': "2026-12-04: 7/4 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h0 (0, 3, 2, 1)': "2026-12-04: 6/6 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h0 (1, 0, 2, 3)': "2026-12-04: 6/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h0 (1, 0, 3, 2)': "2026-12-04: 6/4 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h0 (1, 2, 0, 3)': "2026-12-04: 7/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h0 (1, 2, 3, 0)': "2026-12-04: 7/8 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h0 (1, 3, 0, 2)': "2026-12-04: 6/4 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h0 (1, 3, 2, 0)': "2026-12-04: 7/8 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h0 (2, 0, 1, 3)': "2026-12-04: 6/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h0 (2, 0, 3, 1)': "2026-12-04: 6/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h0 (2, 1, 0, 3)': "2026-12-04: 7/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h0 (2, 1, 3, 0)': "2026-12-04: 7/3 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h0 (2, 3, 0, 1)': "2026-12-04: 7/6 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h0 (2, 3, 1, 0)': "2026-12-04: 8/3 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h0 (3, 0, 1, 2)': "2026-12-04: 7/4 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h0 (3, 0, 2, 1)': "2026-12-04: 6/6 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h0 (3, 1, 0, 2)': "2026-12-04: 8/5 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h0 (3, 1, 2, 0)': "2026-12-04: 7/3 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h0 (3, 2, 0, 1)': "2026-12-04: 6/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h0 (3, 2, 1, 0)': "2026-12-04: 7/3 against the source's 2/0; seeded from an earlier agent's scratch file",
 'p0 (0, 1, 2, 3)': "2026-12-04: 7/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'p0 (0, 1, 3, 2)': "2026-12-04: 8/5 against the source's 2/0; seeded from an earlier agent's scratch file",
 'p0 (0, 2, 1, 3)': "2026-12-04: 7/4 against the source's 2/0; seeded from an earlier agent's scratch file",
 'p0 (0, 2, 3, 1)': "2026-12-04: 7/6 against the source's 2/0; seeded from an earlier agent's scratch file",
 'p0 (0, 3, 1, 2)': "2026-12-04: 8/5 against the source's 2/0; seeded from an earlier agent's scratch file",
 'p0 (0, 3, 2, 1)': "2026-12-04: 8/6 against the source's 2/0; seeded from an earlier agent's scratch file",
 'p0 (1, 0, 2, 3)': "2026-12-04: 3/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'p0 (1, 0, 3, 2)': "2026-12-04: 5/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'p0 (1, 2, 0, 3)': "2026-12-04: 7/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'p0 (1, 2, 3, 0)': "2026-12-04: 6/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'p0 (1, 3, 0, 2)': "2026-12-04: 8/5 against the source's 2/0; seeded from an earlier agent's scratch file",
 'p0 (1, 3, 2, 0)': "2026-12-04: 7/3 against the source's 2/0; seeded from an earlier agent's scratch file",
 'p0 (2, 0, 1, 3)': "2026-12-04: 6/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'p0 (2, 0, 3, 1)': "2026-12-04: 6/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'p0 (2, 1, 0, 3)': "2026-12-04: 7/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'p0 (2, 1, 3, 0)': "2026-12-04: 7/3 against the source's 2/0; seeded from an earlier agent's scratch file",
 'p0 (2, 3, 0, 1)': "2026-12-04: 7/6 against the source's 2/0; seeded from an earlier agent's scratch file",
 'p0 (2, 3, 1, 0)': "2026-12-04: 8/3 against the source's 2/0; seeded from an earlier agent's scratch file",
 'p0 (3, 0, 1, 2)': "2026-12-04: 7/4 against the source's 2/0; seeded from an earlier agent's scratch file",
 'p0 (3, 0, 2, 1)': "2026-12-04: 6/6 against the source's 2/0; seeded from an earlier agent's scratch file",
 'p0 (3, 1, 0, 2)': "2026-12-04: 8/5 against the source's 2/0; seeded from an earlier agent's scratch file",
 'p0 (3, 1, 2, 0)': "2026-12-04: 7/3 against the source's 2/0; seeded from an earlier agent's scratch file",
 'p0 (3, 2, 0, 1)': "2026-12-04: 6/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'p0 (3, 2, 1, 0)': "2026-12-04: 7/3 against the source's 2/0; seeded from an earlier agent's scratch file",
 'l0 (0, 1, 2, 3)': "2026-12-04: 7/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'l0 (0, 1, 3, 2)': "2026-12-04: 8/5 against the source's 2/0; seeded from an earlier agent's scratch file",
 'l0 (0, 2, 1, 3)': "2026-12-04: 7/4 against the source's 2/0; seeded from an earlier agent's scratch file",
 'l0 (0, 2, 3, 1)': "2026-12-04: 7/6 against the source's 2/0; seeded from an earlier agent's scratch file",
 'l0 (0, 3, 1, 2)': "2026-12-04: 8/5 against the source's 2/0; seeded from an earlier agent's scratch file",
 'l0 (0, 3, 2, 1)': "2026-12-04: 8/6 against the source's 2/0; seeded from an earlier agent's scratch file",
 'l0 (1, 0, 2, 3)': "2026-12-04: 6/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'l0 (1, 0, 3, 2)': "2026-12-04: 6/4 against the source's 2/0; seeded from an earlier agent's scratch file",
 'l0 (1, 2, 0, 3)': "2026-12-04: 7/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'l0 (1, 2, 3, 0)': "2026-12-04: 7/8 against the source's 2/0; seeded from an earlier agent's scratch file",
 'l0 (1, 3, 0, 2)': "2026-12-04: 6/4 against the source's 2/0; seeded from an earlier agent's scratch file",
 'l0 (1, 3, 2, 0)': "2026-12-04: 7/8 against the source's 2/0; seeded from an earlier agent's scratch file",
 'l0 (2, 0, 1, 3)': "2026-12-04: 4/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'l0 (2, 0, 3, 1)': "2026-12-04: 6/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'l0 (2, 1, 0, 3)': "2026-12-04: 7/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'l0 (2, 1, 3, 0)': "2026-12-04: 6/4 against the source's 2/0; seeded from an earlier agent's scratch file",
 'l0 (2, 3, 0, 1)': "2026-12-04: 7/6 against the source's 2/0; seeded from an earlier agent's scratch file",
 'l0 (2, 3, 1, 0)': "2026-12-04: 7/8 against the source's 2/0; seeded from an earlier agent's scratch file",
 'l0 (3, 0, 1, 2)': "2026-12-04: 7/4 against the source's 2/0; seeded from an earlier agent's scratch file",
 'l0 (3, 0, 2, 1)': "2026-12-04: 6/6 against the source's 2/0; seeded from an earlier agent's scratch file",
 'l0 (3, 1, 0, 2)': "2026-12-04: 5/4 against the source's 2/0; seeded from an earlier agent's scratch file",
 'l0 (3, 1, 2, 0)': "2026-12-04: 7/3 against the source's 2/0; seeded from an earlier agent's scratch file",
 'l0 (3, 2, 0, 1)': "2026-12-04: 7/6 against the source's 2/0; seeded from an earlier agent's scratch file",
 'l0 (3, 2, 1, 0)': "2026-12-04: 7/8 against the source's 2/0; seeded from an earlier agent's scratch file",
 'c0 (0, 1, 2, 3)': "2026-12-04: 7/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'c0 (0, 1, 3, 2)': "2026-12-04: 8/5 against the source's 2/0; seeded from an earlier agent's scratch file",
 'c0 (0, 2, 1, 3)': "2026-12-04: 4/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'c0 (0, 2, 3, 1)': "2026-12-04: 7/6 against the source's 2/0; seeded from an earlier agent's scratch file",
 'c0 (0, 3, 1, 2)': "2026-12-04: 8/5 against the source's 2/0; seeded from an earlier agent's scratch file",
 'c0 (0, 3, 2, 1)': "2026-12-04: 7/6 against the source's 2/0; seeded from an earlier agent's scratch file",
 'c0 (1, 0, 2, 3)': "2026-12-04: 6/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'c0 (1, 0, 3, 2)': "2026-12-04: 6/4 against the source's 2/0; seeded from an earlier agent's scratch file",
 'c0 (1, 2, 0, 3)': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'c0 (1, 2, 3, 0)': "2026-12-04: 7/8 against the source's 2/0; seeded from an earlier agent's scratch file",
 'c0 (1, 3, 0, 2)': "2026-12-04: 7/4 against the source's 2/0; seeded from an earlier agent's scratch file",
 'c0 (1, 3, 2, 0)': "2026-12-04: 7/8 against the source's 2/0; seeded from an earlier agent's scratch file",
 'c0 (2, 0, 1, 3)': "2026-12-04: 6/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'c0 (2, 0, 3, 1)': "2026-12-04: 6/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'c0 (2, 1, 0, 3)': "2026-12-04: 4/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'c0 (2, 1, 3, 0)': "2026-12-04: 7/3 against the source's 2/0; seeded from an earlier agent's scratch file",
 'c0 (2, 3, 0, 1)': "2026-12-04: 7/3 against the source's 2/0; seeded from an earlier agent's scratch file",
 'c0 (2, 3, 1, 0)': "2026-12-04: 7/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'c0 (3, 0, 1, 2)': "2026-12-04: 5/4 against the source's 2/0; seeded from an earlier agent's scratch file",
 'c0 (3, 0, 2, 1)': "2026-12-04: 7/4 against the source's 2/0; seeded from an earlier agent's scratch file",
 'c0 (3, 1, 0, 2)': "2026-12-04: 7/4 against the source's 2/0; seeded from an earlier agent's scratch file",
 'c0 (3, 1, 2, 0)': "2026-12-04: 7/5 against the source's 2/0; seeded from an earlier agent's scratch file",
 'c0 (3, 2, 0, 1)': "2026-12-04: 7/3 against the source's 2/0; seeded from an earlier agent's scratch file",
 'c0 (3, 2, 1, 0)': "2026-12-04: 7/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h!0 (0, 1, 2, 3)': "2026-12-04: 6/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h!0 (0, 1, 3, 2)': "2026-12-04: 5/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h!0 (0, 2, 1, 3)': "2026-12-04: 4/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h!0 (0, 2, 3, 1)': "2026-12-04: 5/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h!0 (0, 3, 1, 2)': "2026-12-04: 5/4 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h!0 (0, 3, 2, 1)': "2026-12-04: 5/6 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h!0 (1, 0, 2, 3)': "2026-12-04: 4/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h!0 (1, 0, 3, 2)': "2026-12-04: 5/4 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h!0 (1, 2, 0, 3)': "2026-12-04: 5/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h!0 (1, 2, 3, 0)': "2026-12-04: 6/8 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h!0 (1, 3, 0, 2)': "2026-12-04: 4/4 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h!0 (1, 3, 2, 0)': "2026-12-04: 5/8 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h!0 (2, 0, 1, 3)': "2026-12-04: 4/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h!0 (2, 0, 3, 1)': "2026-12-04: 5/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h!0 (2, 1, 0, 3)': "2026-12-04: 5/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h!0 (2, 1, 3, 0)': "2026-12-04: 6/3 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h!0 (2, 3, 0, 1)': "2026-12-04: 5/6 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h!0 (2, 3, 1, 0)': "2026-12-04: 6/3 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h!0 (3, 0, 1, 2)': "2026-12-04: 5/4 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h!0 (3, 0, 2, 1)': "2026-12-04: 5/6 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h!0 (3, 1, 0, 2)': "2026-12-04: 6/5 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h!0 (3, 1, 2, 0)': "2026-12-04: 6/3 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h!0 (3, 2, 0, 1)': "2026-12-04: 5/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h!0 (3, 2, 1, 0)': "2026-12-04: 6/3 against the source's 2/0; seeded from an earlier agent's scratch file",
 'hp (0, 1, 2, 3)': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'hp (0, 1, 3, 2)': "2026-12-04: 5/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'hp (0, 2, 1, 3)': "2026-12-04: 6/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'hp (0, 2, 3, 1)': "2026-12-04: 6/4 against the source's 2/0; seeded from an earlier agent's scratch file",
 'hp (0, 3, 1, 2)': "2026-12-04: 7/4 against the source's 2/0; seeded from an earlier agent's scratch file",
 'hp (0, 3, 2, 1)': "2026-12-04: 6/6 against the source's 2/0; seeded from an earlier agent's scratch file",
 'hp (1, 0, 2, 3)': "2026-12-04: 3/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'hp (1, 0, 3, 2)': "2026-12-04: 6/4 against the source's 2/0; seeded from an earlier agent's scratch file",
 'hp (1, 2, 0, 3)': "2026-12-04: 7/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'hp (1, 2, 3, 0)': "2026-12-04: 7/4 against the source's 2/0; seeded from an earlier agent's scratch file",
 'hp (1, 3, 0, 2)': "2026-12-04: 8/5 against the source's 2/0; seeded from an earlier agent's scratch file",
 'hp (1, 3, 2, 0)': "2026-12-04: 7/3 against the source's 2/0; seeded from an earlier agent's scratch file",
 'hp (2, 0, 1, 3)': "2026-12-04: 3/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'hp (2, 0, 3, 1)': "2026-12-04: 6/4 against the source's 2/0; seeded from an earlier agent's scratch file",
 'hp (2, 1, 0, 3)': "2026-12-04: 4/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'hp (2, 1, 3, 0)': "2026-12-04: 7/4 against the source's 2/0; seeded from an earlier agent's scratch file",
 'hp (2, 3, 0, 1)': "2026-12-04: 5/6 against the source's 2/0; seeded from an earlier agent's scratch file",
 'hp (2, 3, 1, 0)': "2026-12-04: 8/8 against the source's 2/0; seeded from an earlier agent's scratch file",
 'hp (3, 0, 1, 2)': "2026-12-04: 4/4 against the source's 2/0; seeded from an earlier agent's scratch file",
 'hp (3, 0, 2, 1)': "2026-12-04: 7/5 against the source's 2/0; seeded from an earlier agent's scratch file",
 'hp (3, 1, 0, 2)': "2026-12-04: 5/5 against the source's 2/0; seeded from an earlier agent's scratch file",
 'hp (3, 1, 2, 0)': "2026-12-04: 8/6 against the source's 2/0; seeded from an earlier agent's scratch file",
 'hp (3, 2, 0, 1)': "2026-12-04: 5/6 against the source's 2/0; seeded from an earlier agent's scratch file",
 'hp (3, 2, 1, 0)': "2026-12-04: 8/8 against the source's 2/0; seeded from an earlier agent's scratch file",
 'grid||h': "2026-12-04: 6/3 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h||grid': "2026-12-04: 6/3 against the source's 2/0; seeded from an earlier agent's scratch file",
 'grid&&h': "2026-12-04: 6/3 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h||p': "2026-12-04: 6/3 against the source's 2/0; seeded from an earlier agent's scratch file",
 'h&&p': "2026-12-04: 6/3 against the source's 2/0; seeded from an earlier agent's scratch file",
 'dowhile': "2026-12-04: 9/5 against the source's 2/0; seeded from an earlier agent's scratch file",
 'switch': "2026-12-04: 11/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'label': "2026-12-04: 9/5 against the source's 2/0; seeded from an earlier agent's scratch file",
 'ifgrid': "2026-12-04: 7/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'if!grid': "2026-12-04: 9/5 against the source's 2/0; seeded from an earlier agent's scratch file",
 'hneg': "2026-12-04: 8/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'hvoid': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'helper': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'helper no check': "2026-12-04: 9/5 against the source's 2/0; seeded from an earlier agent's scratch file",
 'helper noloc': "2026-12-04: 13/10 against the source's 2/0; seeded from an earlier agent's scratch file",
 'u8 base': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'u8 base no check': "2026-12-04: 9/5 against the source's 2/0; seeded from an earlier agent's scratch file",
 'header_twice': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'no_header_local': "2026-12-04: did not compile against the source's 2/0; seeded from an earlier agent's scratch file",
 'desc': "2026-12-04: 9/5 against the source's 2/0; seeded from an earlier agent's scratch file",
 'desc_check': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'offsets': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'offsets_nocheck': "2026-12-04: 9/5 against the source's 2/0; seeded from an earlier agent's scratch file",
 'll_header': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'lllast_header': "2026-12-04: did not compile against the source's 2/0; seeded from an earlier agent's scratch file",
 'll_prims': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'lllast_prims': "2026-12-04: did not compile against the source's 2/0; seeded from an earlier agent's scratch file",
 'll_lists': "2026-12-04: 4/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'lllast_lists': "2026-12-04: did not compile against the source's 2/0; seeded from an earlier agent's scratch file",
 'll_cells': "2026-12-04: 6/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'lllast_cells': "2026-12-04: did not compile against the source's 2/0; seeded from an earlier agent's scratch file",
 'header != 0 && prims != 0': "2026-12-04: 9/3 against the source's 2/0; seeded from an earlier agent's scratch file",
 'header > prims': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'header < prims': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'header == prims': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'header >= prims': "2026-12-04: 9/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'header < cells': "2026-12-04: 5/4 against the source's 2/0; seeded from an earlier agent's scratch file",
 'header == lists': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'header & 3': "2026-12-04: 10/6 against the source's 2/0; seeded from an earlier agent's scratch file",
 'header % 4': "2026-12-04: 10/6 against the source's 2/0; seeded from an earlier agent's scratch file",
 'header == 0 || cells == 0': "2026-12-04: 6/3 against the source's 2/0; seeded from an earlier agent's scratch file",
 'header + prims == 0': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'header == 0 && cells == 0': "2026-12-04: 6/3 against the source's 2/0; seeded from an earlier agent's scratch file",
 'header < 0x28': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'header == 0x2C': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'header > 0x28': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'header == 1': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'header == -1': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'header < 4': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'srawi local div4 second': "2026-12-06: 0/0 against the source's 2/0; matches; left out, see the TODO; fakematch",
 'srawi local shr1 second': "2026-12-06: 0/0 against the source's 2/0; matches; left out, see the TODO; fakematch",
 'srawi local mod4 second': "2026-12-05: 0/0 against the source's 2/0; fakematch",
 'srawi local div4 first': "2026-12-05: 0/0 against the source's 2/0; fakematch",
 'srawi local div4 after prims': "2026-12-05: 2/0 against the source's 2/0",
 'srawi local div4 after lists': "2026-12-05: 2/0 against the source's 2/0",
 'srawi local div4 last': "2026-12-05: 2/0 against the source's 2/0",
 'srawi local div4 second, check header': "2026-12-05: 2/0 against the source's 2/0",
 'check (s32)header >> 1': "2026-12-05: 9/2 against the source's 2/0",
 'stmt (void)((s32)header >> 1)': "2026-12-05: 9/2 against the source's 2/0",
 'check (s32)header % 2': "2026-12-05: 8/0 against the source's 2/0",
 's32 header, check header / 4 == 0': "2026-12-05: 2/0 against the source's 2/0",
 'numPrimitives / 2 local second': "2026-12-05: 7/4 against the source's 2/0",
 'check grid->primitivesOffset too': "2026-12-05: 2/0 against the source's 2/0",
 'self-assign primitivesOffset': "2026-12-05: 2/0 against the source's 2/0",
 'itcg_v2: s32 locals, header check + if !(prims % 4 == 0)': "2026-12-06: 2/0 against the source's 2/0",
 'itcg_v2: s32 locals, header check + if cells % 2 == 0': "2026-12-06: 7/5 against the source's 2/0",
 'itcg_v2: s32 locals, header check + if header % 4 == 0': "2026-12-06: 2/0 against the source's 2/0",
 'itcg_v2: s32 locals, header check + if header == 0': "2026-12-06: 2/0 against the source's 2/0",
 'itcg_v2: s32 locals, header check + if header == 0 || prims % 4 != 0': "2026-12-06: 9/3 against the source's 2/0",
 'itcg_v2: s32 locals, header check + if prims % 4 == 0': "2026-12-06: 2/0 against the source's 2/0",
 'itcg_v2: s32 locals, if header % 4 == 0': "2026-12-06: 2/0 against the source's 2/0",
 'itcg_v2: s32 locals, if header == 0': "2026-12-06: 2/0 against the source's 2/0",
 'itcg_v2: s32 locals, if header == 0 || prims % 4 != 0': "2026-12-06: 9/3 against the source's 2/0",
 'itcg_v2: u32 locals, header check + if !(prims % 4 == 0)': "2026-12-06: 2/0 against the source's 2/0",
 'itcg_v2: u32 locals, header check + if cells % 2 == 0': "2026-12-06: 7/5 against the source's 2/0",
 'itcg_v2: u32 locals, header check + if header % 4 == 0': "2026-12-06: 2/0 against the source's 2/0",
 'itcg_v2: u32 locals, header check + if header == 0': "2026-12-06: 2/0 against the source's 2/0",
 'itcg_v2: u32 locals, header check + if header == 0 || prims % 4 != 0': "2026-12-06: 9/3 against the source's 2/0",
 'itcg_v2: u32 locals, header check + if prims % 4 == 0': "2026-12-06: 2/0 against the source's 2/0",
 'itcg_v2: u32 locals, if !(prims % 4 == 0)': "2026-12-06: 3/2 against the source's 2/0",
 'itcg_v2: u32 locals, if cells % 2 == 0': "2026-12-06: 8/6 against the source's 2/0",
 'itcg_v2: u32 locals, if header % 4 == 0': "2026-12-06: 2/0 against the source's 2/0",
 'itcg_v2: u32 locals, if header == 0 || prims % 4 != 0': "2026-12-06: 9/3 against the source's 2/0",
 'itcg_v2: u32 locals, if prims % 4 == 0': "2026-12-06: 3/2 against the source's 2/0",
 'iwcg_v1: after S1 cells s32/2': "2026-12-06: 7/0 against the source's 2/0",
 'iwcg_v1: after S1 h!=0': "2026-12-06: 6/0 against the source's 2/0",
 'iwcg_v1: after S1 h/4': "2026-12-06: 8/0 against the source's 2/0",
 'iwcg_v1: after S1 idx glob ptrdiff': "2026-12-06: 9/2 against the source's 2/0",
 'iwcg_v1: after S1 idx ptrdiff': "2026-12-06: 10/7 against the source's 2/0",
 'iwcg_v1: after S1 numPrims': "2026-12-06: 2/0 against the source's 2/0",
 'iwcg_v1: after S1 p!=0': "2026-12-06: 7/0 against the source's 2/0",
 'iwcg_v1: after S1 segs glob ptrdiff': "2026-12-06: 8/4 against the source's 2/0",
 'iwcg_v1: after S1 segs ptrdiff': "2026-12-06: 6/2 against the source's 2/0",
 'iwcg_v1: after S1 segs s32 div': "2026-12-06: 7/0 against the source's 2/0",
 'iwcg_v1: after S2 cells s32/2': "2026-12-06: 8/0 against the source's 2/0",
 'iwcg_v1: after S2 h!=0': "2026-12-06: 6/0 against the source's 2/0",
 'iwcg_v1: after S2 h/4': "2026-12-06: 8/0 against the source's 2/0",
 'iwcg_v1: after S2 idx glob ptrdiff': "2026-12-06: 7/2 against the source's 2/0",
 'iwcg_v1: after S2 idx ptrdiff': "2026-12-06: 10/7 against the source's 2/0",
 'iwcg_v1: after S2 numPrims': "2026-12-06: 2/0 against the source's 2/0",
 'iwcg_v1: after S2 p!=0': "2026-12-06: 6/0 against the source's 2/0",
 'iwcg_v1: after S2 segs glob ptrdiff': "2026-12-06: 8/2 against the source's 2/0",
 'iwcg_v1: after S2 segs ptrdiff': "2026-12-06: 6/2 against the source's 2/0",
 'iwcg_v1: after S2 segs s32 div': "2026-12-06: 8/0 against the source's 2/0",
 'iwcg_v1: end cells s32/2': "2026-12-06: 5/2 against the source's 2/0",
 'iwcg_v1: end h!=0': "2026-12-06: 11/4 against the source's 2/0",
 'iwcg_v1: end h/4': "2026-12-06: 11/2 against the source's 2/0",
 'iwcg_v1: end idx glob ptrdiff': "2026-12-06: 10/6 against the source's 2/0",
 'iwcg_v1: end idx ptrdiff': "2026-12-06: 10/7 against the source's 2/0",
 'iwcg_v1: end numPrims': "2026-12-06: 2/0 against the source's 2/0",
 'iwcg_v1: end p!=0': "2026-12-06: 8/2 against the source's 2/0",
 'iwcg_v1: end segs glob ptrdiff': "2026-12-06: 8/2 against the source's 2/0",
 'iwcg_v1: end segs ptrdiff': "2026-12-06: 9/4 against the source's 2/0",
 'iwcg_v1: end segs s32 div': "2026-12-06: 8/2 against the source's 2/0",
 'iwcg_v1: nocheck end cells s32/2': "2026-12-06: 9/5 against the source's 2/0",
 'iwcg_v1: nocheck end h!=0': "2026-12-06: 8/2 against the source's 2/0",
 'iwcg_v1: nocheck end h/4': "2026-12-06: 10/2 against the source's 2/0",
 'iwcg_v1: nocheck end idx glob ptrdiff': "2026-12-06: 10/8 against the source's 2/0",
 'iwcg_v1: nocheck end idx ptrdiff': "2026-12-06: 12/10 against the source's 2/0",
 'iwcg_v1: nocheck end numPrims': "2026-12-06: 9/5 against the source's 2/0",
 'iwcg_v1: nocheck end p!=0': "2026-12-06: 8/4 against the source's 2/0",
 'iwcg_v1: nocheck end segs glob ptrdiff': "2026-12-06: 11/2 against the source's 2/0",
 'iwcg_v1: nocheck end segs ptrdiff': "2026-12-06: 15/4 against the source's 2/0",
 'iwcg_v1: nocheck end segs s32 div': "2026-12-06: 10/5 against the source's 2/0",
 'iwcg_v1: nocheck top cells s32/2': "2026-12-06: 5/2 against the source's 2/0",
 'iwcg_v1: nocheck top h!=0': "2026-12-06: 6/0 against the source's 2/0",
 'iwcg_v1: nocheck top h/4': "2026-12-06: 9/2 against the source's 2/0",
 'iwcg_v1: nocheck top idx glob ptrdiff': "2026-12-06: 11/4 against the source's 2/0",
 'iwcg_v1: nocheck top idx ptrdiff': "2026-12-06: 14/8 against the source's 2/0",
 'iwcg_v1: nocheck top numPrims': "2026-12-06: 9/5 against the source's 2/0",
 'iwcg_v1: nocheck top p!=0': "2026-12-06: 5/2 against the source's 2/0",
 'iwcg_v1: nocheck top segs glob ptrdiff': "2026-12-06: 11/4 against the source's 2/0",
 'iwcg_v1: nocheck top segs ptrdiff': "2026-12-06: 14/2 against the source's 2/0",
 'iwcg_v1: nocheck top segs s32 div': "2026-12-06: 7/2 against the source's 2/0",
 'iwcg_v1: top cells s32/2': "2026-12-06: 6/0 against the source's 2/0",
 'iwcg_v1: top h!=0': "2026-12-06: 6/0 against the source's 2/0",
 'iwcg_v1: top h/4': "2026-12-06: 8/0 against the source's 2/0",
 'iwcg_v1: top idx glob ptrdiff': "2026-12-06: 8/2 against the source's 2/0",
 'iwcg_v1: top idx ptrdiff': "2026-12-06: 11/8 against the source's 2/0",
 'iwcg_v1: top numPrims': "2026-12-06: 2/0 against the source's 2/0",
 'iwcg_v1: top p!=0': "2026-12-06: 6/0 against the source's 2/0",
 'iwcg_v1: top segs glob ptrdiff': "2026-12-06: 10/0 against the source's 2/0",
 'iwcg_v1: top segs ptrdiff': "2026-12-06: 14/4 against the source's 2/0",
 'iwcg_v1: top segs s32 div': "2026-12-06: 6/0 against the source's 2/0",
 'iwcg_v2: if (s32)(prims - header) / 4 != 11': "2026-12-06: 10/2 against the source's 2/0",
 'iwcg_v2: if (s32)(prims - header) / 4 == 0': "2026-12-06: 6/2 against the source's 2/0",
 'iwcg_v2: if (s32)(prims - header) >> 2 == 0': "2026-12-06: 6/2 against the source's 2/0",
 'iwcg_v2: if (s32)header / 2 == 1': "2026-12-06: 2/0 against the source's 2/0",
 'iwcg_v2: if (s32)header / 4 != 11': "2026-12-06: 6/0 against the source's 2/0",
 'iwcg_v2: if (s32)header / 4 < 0': "2026-12-06: 6/0 against the source's 2/0",
 'iwcg_v2: if (s32)header / 4 > 16': "2026-12-06: 6/0 against the source's 2/0",
 'iwcg_v2: if (s32)header >> 2 == 11': "2026-12-06: 2/0 against the source's 2/0",
 'iwcg_v2: if (s32)header >> 2 > 16': "2026-12-06: 6/0 against the source's 2/0",
 'iwcg_v2: if local second hsz>>2': "2026-12-06: 6/2 against the source's 2/0",
 'iwcg_v2: if local second segs': "2026-12-06: 7/5 against the source's 2/0",
 'iwcg_v2: if local second sz': "2026-12-06: 6/2 against the source's 2/0",
 'iwcg_v2: print local second h>>1': "2026-12-06: 9/5 against the source's 2/0",
 'iwcg_v2: print local second hdr/2': "2026-12-06: 9/5 against the source's 2/0",
 'iwcg_v2: print local second hsz>>2': "2026-12-06: 9/5 against the source's 2/0",
 'iwcg_v2: print local second hw': "2026-12-06: 9/5 against the source's 2/0",
 'iwcg_v2: print local second keep check h>>1': "2026-12-06: 2/0 against the source's 2/0",
 'iwcg_v2: print local second keep check hdr/2': "2026-12-06: 2/0 against the source's 2/0",
 'iwcg_v2: print local second keep check hsz>>2': "2026-12-06: 2/0 against the source's 2/0",
 'iwcg_v2: print local second keep check hw': "2026-12-06: 2/0 against the source's 2/0",
 'iwcg_v2: print local second keep check segs': "2026-12-06: 2/0 against the source's 2/0",
 'iwcg_v2: print local second keep check sz': "2026-12-06: 2/0 against the source's 2/0",
 'iwcg_v2: print local second segs': "2026-12-06: 9/5 against the source's 2/0",
 'iwcg_v2: print local second sz': "2026-12-06: 9/5 against the source's 2/0",
 'iwcg_v3: afterS1 c/4': "2026-12-06: 7/5 against the source's 2/0",
 'iwcg_v3: afterS1 hdr segs ptrdiff': "2026-12-06: 6/5 against the source's 2/0",
 'iwcg_v3: afterS1 header==0||p/4': "2026-12-06: 7/4 against the source's 2/0",
 'iwcg_v3: afterS1 idxdiff==n': "2026-12-06: 9/4 against the source's 2/0",
 'iwcg_v3: afterS1 l/4': "2026-12-06: 7/4 against the source's 2/0",
 'iwcg_v3: afterS1 p - h / 4': "2026-12-06: 5/4 against the source's 2/0",
 'iwcg_v3: afterS1 p!=0 value': "2026-12-06: 10/4 against the source's 2/0",
 'iwcg_v3: afterS1 p%32': "2026-12-06: 9/4 against the source's 2/0",
 'iwcg_v3: afterS1 p%4': "2026-12-06: 9/4 against the source's 2/0",
 'iwcg_v3: afterS1 p/2': "2026-12-06: 7/4 against the source's 2/0",
 'iwcg_v3: afterS1 p/32': "2026-12-06: 7/4 against the source's 2/0",
 'iwcg_v3: afterS1 p/4': "2026-12-06: 7/4 against the source's 2/0",
 'iwcg_v3: afterS1 p<0': "2026-12-06: 9/2 against the source's 2/0",
 'iwcg_v3: afterS1 p>>2': "2026-12-06: 7/4 against the source's 2/0",
 'iwcg_v3: afterS1 segdiff==0': "2026-12-06: 8/8 against the source's 2/0",
 'iwcg_v3: afterS1 segdiff==n': "2026-12-06: 10/4 against the source's 2/0",
 'iwcg_v3: afterS1 segs/32==n': "2026-12-06: 10/4 against the source's 2/0",
 'iwcg_v3: keepH+top c/4': "2026-12-06: 7/5 against the source's 2/0",
 'iwcg_v3: keepH+top hdr segs ptrdiff': "2026-12-06: 6/2 against the source's 2/0",
 'iwcg_v3: keepH+top header==0||p/4': "2026-12-06: 6/3 against the source's 2/0",
 'iwcg_v3: keepH+top idxdiff==n': "2026-12-06: 10/8 against the source's 2/0",
 'iwcg_v3: keepH+top l/4': "2026-12-06: 2/0 against the source's 2/0",
 'iwcg_v3: keepH+top p - h / 4': "2026-12-06: 2/0 against the source's 2/0",
 'iwcg_v3: keepH+top p!=0 value': "2026-12-06: 4/0 against the source's 2/0",
 'iwcg_v3: keepH+top p%32': "2026-12-06: 6/0 against the source's 2/0",
 'iwcg_v3: keepH+top p%4': "2026-12-06: 6/0 against the source's 2/0",
 'iwcg_v3: keepH+top p/2': "2026-12-06: 2/0 against the source's 2/0",
 'iwcg_v3: keepH+top p/32': "2026-12-06: 2/0 against the source's 2/0",
 'iwcg_v3: keepH+top p/4': "2026-12-06: 2/0 against the source's 2/0",
 'iwcg_v3: keepH+top p<0': "2026-12-06: 6/0 against the source's 2/0",
 'iwcg_v3: keepH+top p>>2': "2026-12-06: 2/0 against the source's 2/0",
 'iwcg_v3: keepH+top segdiff==0': "2026-12-06: 7/4 against the source's 2/0",
 'iwcg_v3: keepH+top segdiff==n': "2026-12-06: 10/4 against the source's 2/0",
 'iwcg_v3: keepH+top segs/32==n': "2026-12-06: 10/4 against the source's 2/0",
 'iwcg_v3: top hdr segs ptrdiff': "2026-12-06: 6/2 against the source's 2/0",
 'iwcg_v3: top header==0||p/4': "2026-12-06: 6/3 against the source's 2/0",
 'iwcg_v3: top idxdiff==n': "2026-12-06: 13/4 against the source's 2/0",
 'iwcg_v3: top l/4': "2026-12-06: 4/2 against the source's 2/0",
 'iwcg_v3: top p!=0 value': "2026-12-06: 10/5 against the source's 2/0",
 'iwcg_v3: top p%32': "2026-12-06: 4/0 against the source's 2/0",
 'iwcg_v3: top p%4': "2026-12-06: 4/0 against the source's 2/0",
 'iwcg_v3: top p<0': "2026-12-06: 8/2 against the source's 2/0",
 'iwcg_v3: top p>>2': "2026-12-06: 7/4 against the source's 2/0",
 'iwcg_v3: top segdiff==0': "2026-12-06: 12/3 against the source's 2/0",
 'iwcg_v3: top segdiff==n': "2026-12-06: 13/3 against the source's 2/0",
 'iwcg_v3: top segs/32==n': "2026-12-06: 9/2 against the source's 2/0",
 'iwcg_v4: first cells%2': "2026-12-06: 7/5 against the source's 2/0",
 'iwcg_v4: first cells/2': "2026-12-06: 7/5 against the source's 2/0",
 'iwcg_v4: first grid%32': "2026-12-06: 6/0 against the source's 2/0",
 'iwcg_v4: first grid%32==0': "2026-12-06: 2/0 against the source's 2/0",
 'iwcg_v4: first grid%4': "2026-12-06: 6/0 against the source's 2/0",
 'iwcg_v4: first grid/4': "2026-12-06: 2/0 against the source's 2/0",
 'iwcg_v4: first hdrptr%4': "2026-12-06: 9/4 against the source's 2/0",
 'iwcg_v4: first header%4 int': "2026-12-06: 6/0 against the source's 2/0",
 'iwcg_v4: first int grid%32': "2026-12-06: 6/0 against the source's 2/0",
 'iwcg_v4: first lists%2': "2026-12-06: 6/0 against the source's 2/0",
 'iwcg_v4: first lists/2': "2026-12-06: 2/0 against the source's 2/0",
 'iwcg_v4: first prims %4 int': "2026-12-06: 6/0 against the source's 2/0",
 'iwcg_v4: first prims ptr %4': "2026-12-06: 10/5 against the source's 2/0",
 'iwcg_v4: first prims%32': "2026-12-06: 6/0 against the source's 2/0",
 'iwcg_v4: first prims/32': "2026-12-06: 2/0 against the source's 2/0",
 'iwcg_v4: keepH cells%2': "2026-12-06: 7/5 against the source's 2/0",
 'iwcg_v4: keepH cells/2': "2026-12-06: 7/5 against the source's 2/0",
 'iwcg_v4: keepH grid%32': "2026-12-06: 6/0 against the source's 2/0",
 'iwcg_v4: keepH grid%32==0': "2026-12-06: 2/0 against the source's 2/0",
 'iwcg_v4: keepH grid%4': "2026-12-06: 6/0 against the source's 2/0",
 'iwcg_v4: keepH grid/4': "2026-12-06: 2/0 against the source's 2/0",
 'iwcg_v4: keepH hdrptr%4': "2026-12-06: 9/4 against the source's 2/0",
 'iwcg_v4: keepH header%4 int': "2026-12-06: 6/0 against the source's 2/0",
 'iwcg_v4: keepH int grid%32': "2026-12-06: 6/0 against the source's 2/0",
 'iwcg_v4: keepH lists%2': "2026-12-06: 6/0 against the source's 2/0",
 'iwcg_v4: keepH lists/2': "2026-12-06: 2/0 against the source's 2/0",
 'iwcg_v4: keepH prims %4 int': "2026-12-06: 6/0 against the source's 2/0",
 'iwcg_v4: keepH prims ptr %4': "2026-12-06: 10/5 against the source's 2/0",
 'iwcg_v4: top cells%2': "2026-12-06: 4/0 against the source's 2/0",
 'iwcg_v4: top grid%32': "2026-12-06: 4/0 against the source's 2/0",
 'iwcg_v4: top grid%4': "2026-12-06: 4/0 against the source's 2/0",
 'iwcg_v4: top grid/4': "2026-12-06: 7/4 against the source's 2/0",
 'iwcg_v4: top hdrptr%4': "2026-12-06: 9/4 against the source's 2/0",
 'iwcg_v4: top header%4 int': "2026-12-06: 6/0 against the source's 2/0",
 'iwcg_v4: top int grid%32': "2026-12-06: 5/2 against the source's 2/0",
 'iwcg_v4: top lists%2': "2026-12-06: 6/2 against the source's 2/0",
 'iwcg_v4: top lists/2': "2026-12-06: 4/2 against the source's 2/0",
 'iwcg_v4: top prims %4 int': "2026-12-06: 8/2 against the source's 2/0",
 'iwcg_v4: top prims ptr %4': "2026-12-06: 8/2 against the source's 2/0",
 'iwcg_v5: top grid&31==0': "2026-12-06: 7/2 against the source's 2/0",
 'iwcg_v5: top header%4==0': "2026-12-06: 2/0 against the source's 2/0",
 'iwcg_v5: top lists%2==0': "2026-12-06: 4/2 against the source's 2/0",
 'iwcg_v5: top prims%4==0 && cells%2==0': "2026-12-06: 10/6 against the source's 2/0",
 'iwcg_v5: top u32 grid%32==0': "2026-12-06: 7/2 against the source's 2/0",
 'iwcg_v6: int locals, if cells % 2 != 0': "2026-12-06: 4/0 against the source's 2/0",
 'iwcg_v6: int locals, if grid == NULL': "2026-12-06: 7/2 against the source's 2/0",
 'iwcg_v6: int locals, if header % 4 == 0': "2026-12-06: 2/0 against the source's 2/0",
 'iwcg_v6: int locals, if header % 4 == 0 && prims % 4 == 0': "2026-12-06: 8/5 against the source's 2/0",
 'iwcg_v6: int locals, if header == 0': "2026-12-06: 2/0 against the source's 2/0",
 'iwcg_v6: int locals, if lists % 2 == 0': "2026-12-06: 4/2 against the source's 2/0",
 'iwcg_v6: int locals, if prims % 4': "2026-12-06: 8/2 against the source's 2/0",
 'iwcg_v6: int locals, if prims % 4 != 0': "2026-12-06: 4/0 against the source's 2/0",
 'iwcg_v6: s32 locals, if cells % 2 != 0': "2026-12-06: 4/0 against the source's 2/0",
 'iwcg_v6: s32 locals, if grid == NULL': "2026-12-06: 7/2 against the source's 2/0",
 'iwcg_v6: s32 locals, if header % 4 == 0 && prims % 4 == 0': "2026-12-06: 8/5 against the source's 2/0",
 'iwcg_v6: s32 locals, if lists % 2 == 0': "2026-12-06: 4/2 against the source's 2/0",
 'iwcg_v6: s32 locals, if prims % 4': "2026-12-06: 8/2 against the source's 2/0",
 'iwcg_v6: s32 locals, if prims % 4 != 0': "2026-12-06: 4/0 against the source's 2/0",
 'itcg_v2: s32 locals, if !(prims % 4 == 0)': "2026-12-06: 0/0 against the source's 2/0; matches; left out, see the "
                                              'TODO; fakematch',
 'itcg_v2: s32 locals, if cells % 2 == 0': "2026-12-06: 0/0 against the source's 2/0; matches; left out, see the TODO; "
                                           'fakematch',
 'itcg_v2: s32 locals, if prims % 4 == 0': "2026-12-06: 0/0 against the source's 2/0; matches; left out, see the TODO; "
                                           'fakematch',
 'iwcg_v2: if (s32)prims / 4 == 0': "2026-12-06: 0/0 against the source's 2/0; matches; left out, see the TODO; "
                                    'fakematch',
 'iwcg_v2: if local second hdr/2': "2026-12-06: 0/0 against the source's 2/0; matches; left out, see the TODO; "
                                   'fakematch',
 'iwcg_v3: top c/4': "2026-12-06: 0/0 against the source's 2/0; matches; left out, see the TODO; fakematch",
 'iwcg_v3: top p/2': "2026-12-06: 0/0 against the source's 2/0; matches; left out, see the TODO; fakematch",
 'iwcg_v3: top p/32': "2026-12-06: 0/0 against the source's 2/0; matches; left out, see the TODO; fakematch",
 'iwcg_v4: top cells/2': "2026-12-06: 0/0 against the source's 2/0; matches; left out, see the TODO; fakematch",
 'iwcg_v4: top grid%32==0': "2026-12-06: 0/0 against the source's 2/0; matches; left out, see the TODO; fakematch",
 'iwcg_v5: top !(grid%32==0)': "2026-12-06: 0/0 against the source's 2/0; matches; left out, see the TODO; fakematch",
 'iwcg_v5: top cells%2==0': "2026-12-06: 0/0 against the source's 2/0; matches; left out, see the TODO; fakematch",
 'iwcg_v5: top grid%4==0': "2026-12-06: 0/0 against the source's 2/0; matches; left out, see the TODO; fakematch",
 'iwcg_v5: top grid%8==0': "2026-12-06: 0/0 against the source's 2/0; matches; left out, see the TODO; fakematch",
 'iwcg_v5: top int grid%32==0': "2026-12-06: 0/0 against the source's 2/0; matches; left out, see the TODO; fakematch",
 'iwcg_v5: top long grid%32==0': "2026-12-06: 0/0 against the source's 2/0; matches; left out, see the TODO; fakematch",
 'iwcg_v5: top prims%32==0': "2026-12-06: 0/0 against the source's 2/0; matches; left out, see the TODO; fakematch",
 'iwcg_v5: top prims%4==0': "2026-12-06: 0/0 against the source's 2/0; matches; left out, see the TODO; fakematch",
 'iwcg_v6: int locals, if (int)grid % 4 == 0': "2026-12-06: 0/0 against the source's 2/0; matches; left out, see the "
                                               'TODO; fakematch',
 'iwcg_v6: int locals, if (s32)grid % 32 == 0': "2026-12-06: 0/0 against the source's 2/0; matches; left out, see the "
                                                'TODO; fakematch',
 'iwcg_v6: int locals, if cells % 2 == 0': "2026-12-06: 0/0 against the source's 2/0; matches; left out, see the TODO; "
                                           'fakematch',
 'iwcg_v6: int locals, if prims % 4 == 0': "2026-12-06: 0/0 against the source's 2/0; matches; left out, see the TODO; "
                                           'fakematch',
 'iwcg_v6: int locals, if prims / 4 == 0': "2026-12-06: 0/0 against the source's 2/0; matches; left out, see the TODO; "
                                           'fakematch',
 'iwcg_v6: s32 locals, if (int)grid % 4 == 0': "2026-12-06: 0/0 against the source's 2/0; matches; left out, see the "
                                               'TODO; fakematch',
 'iwcg_v6: s32 locals, if (s32)grid % 32 == 0': "2026-12-06: 0/0 against the source's 2/0; matches; left out, see the "
                                                'TODO; fakematch',
 'iwcg_v6: s32 locals, if prims / 4 == 0': "2026-12-06: 0/0 against the source's 2/0; matches; left out, see the TODO; "
                                           'fakematch'}
