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
                                   '    }\n')]}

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
 'srawi local div4 second': "2026-12-05: 0/0 against the source's 2/0; fakematch",
 'srawi local shr1 second': "2026-12-05: 0/0 against the source's 2/0; fakematch",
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
 'self-assign primitivesOffset': "2026-12-05: 2/0 against the source's 2/0"}
