# Spellings tried on wrCourseCull:IsCullCellInFrustum, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'ret helper': [('s32 IsCullCellInFrustum(s32 player, s32 x, s32 z, s32 useObjectBounds) {\n',
                 'static inline f32 CellMinX(s32 x) {\n'
                 '    return CourseCenterXZ + ((x - 16) << 11) - 64.0f;\n'
                 '}\n'
                 '\n'
                 'static inline f32 CellMinZ(s32 z) {\n'
                 '    return CourseCenterZ + ((z - 16) << 11) - 64.0f;\n'
                 '}\n'
                 '\n'
                 's32 IsCullCellInFrustum(s32 player, s32 x, s32 z, s32 useObjectBounds) {\n'),
                ('    minX = CourseCenterXZ + ((x - 16) << 11) - 64.0f;\n', '    minX = CellMinX(x);\n'),
                ('    minZ = CourseCenterZ + ((z - 16) << 11) - 64.0f;\n', '    minZ = CellMinZ(z);\n')],
 'ret helper nopad': [('s32 IsCullCellInFrustum(s32 player, s32 x, s32 z, s32 useObjectBounds) {\n',
                       'static inline f32 CellMinX(s32 x) {\n'
                       '    return CourseCenterXZ + ((x - 16) << 11) - 64.0f;\n'
                       '}\n'
                       '\n'
                       'static inline f32 CellMinZ(s32 z) {\n'
                       '    return CourseCenterZ + ((z - 16) << 11) - 64.0f;\n'
                       '}\n'
                       '\n'
                       's32 IsCullCellInFrustum(s32 player, s32 x, s32 z, s32 useObjectBounds) {\n'),
                      ('    minX = CourseCenterXZ + ((x - 16) << 11) - 64.0f;\n', '    minX = CellMinX(x);\n'),
                      ('    minZ = CourseCenterZ + ((z - 16) << 11) - 64.0f;\n', '    minZ = CellMinZ(z);\n'),
                      ('    PAD_STACK(0x30);\n', '')],
 'nopad': [('    PAD_STACK(0x30);\n', '')],
 'vec corners': [('    PAD_STACK(0x30);\n', '    Vec corners[4];\n')],
 'int params': [('s32 IsCullCellInFrustum(s32 player, s32 x, s32 z, s32 useObjectBounds) {\n',
                 's32 IsCullCellInFrustum(s32 player, int x, int z, s32 useObjectBounds) {\n')],
 'mul': [('    minX = CourseCenterXZ + ((x - 16) << 11) - 64.0f;\n',
          '    minX = CourseCenterXZ + (x - 16) * 2048 - 64.0f;\n'),
         ('    minZ = CourseCenterZ + ((z - 16) << 11) - 64.0f;\n',
          '    minZ = CourseCenterZ + (z - 16) * 2048 - 64.0f;\n')],
 'int locals': [('s32 IsCullCellInFrustum(s32 player, s32 x, s32 z, s32 useObjectBounds) {\n',
                 's32 IsCullCellInFrustum(s32 player, s32 x, s32 z, s32 useObjectBounds) {\n'
                 '    int cx = (x - 16) << 11;\n'
                 '    int cz = (z - 16) << 11;\n'),
                ('    minX = CourseCenterXZ + ((x - 16) << 11) - 64.0f;\n',
                 '    minX = CourseCenterXZ + cx - 64.0f;\n'),
                ('    minZ = CourseCenterZ + ((z - 16) << 11) - 64.0f;\n', '    minZ = CourseCenterZ + cz - 64.0f;\n')],
 'f32 base locals': [('s32 IsCullCellInFrustum(s32 player, s32 x, s32 z, s32 useObjectBounds) {\n',
                      's32 IsCullCellInFrustum(s32 player, s32 x, s32 z, s32 useObjectBounds) {\n'
                      '    f32 cx;\n'
                      '    f32 cz;\n'),
                     ('    minX = CourseCenterXZ + ((x - 16) << 11) - 64.0f;\n',
                      '    cx = CourseCenterXZ + ((x - 16) << 11);\n    minX = cx - 64.0f;\n'),
                     ('    minZ = CourseCenterZ + ((z - 16) << 11) - 64.0f;\n',
                      '    cz = CourseCenterZ + ((z - 16) << 11);\n    minZ = cz - 64.0f;\n')],
 'maxplus': [('    minX = CourseCenterXZ + ((x - 16) << 11) - 64.0f;\n'
              '    minZ = CourseCenterZ + ((z - 16) << 11) - 64.0f;\n'
              '    maxX = minX + 2048.0f + 128.0f;\n'
              '    maxZ = minZ + 2048.0f + 128.0f;\n',
              '    minX = CourseCenterXZ + ((x - 16) << 11) - 64.0f;\n'
              '    minZ = CourseCenterZ + ((z - 16) << 11) - 64.0f;\n'
              '    maxX = minX + 2048.0f;\n'
              '    maxZ = minZ + 2048.0f;\n'
              '    maxX += 128.0f;\n'
              '    maxZ += 128.0f;\n')],
 'minsub_inter': [('    minX = CourseCenterXZ + ((x - 16) << 11) - 64.0f;\n'
                   '    minZ = CourseCenterZ + ((z - 16) << 11) - 64.0f;\n'
                   '    maxX = minX + 2048.0f + 128.0f;\n'
                   '    maxZ = minZ + 2048.0f + 128.0f;\n',
                   '    minX = CourseCenterXZ + ((x - 16) << 11);\n'
                   '    minX -= 64.0f;\n'
                   '    minZ = CourseCenterZ + ((z - 16) << 11);\n'
                   '    minZ -= 64.0f;\n'
                   '    maxX = minX + 2048.0f + 128.0f;\n'
                   '    maxZ = minZ + 2048.0f + 128.0f;\n')],
 'maxfirst': [('    minX = CourseCenterXZ + ((x - 16) << 11) - 64.0f;\n'
               '    minZ = CourseCenterZ + ((z - 16) << 11) - 64.0f;\n'
               '    maxX = minX + 2048.0f + 128.0f;\n'
               '    maxZ = minZ + 2048.0f + 128.0f;\n',
               '    minX = CourseCenterXZ + ((x - 16) << 11) - 64.0f;\n'
               '    minZ = CourseCenterZ + ((z - 16) << 11) - 64.0f;\n'
               '    maxZ = minZ + 2048.0f + 128.0f;\n'
               '    maxX = minX + 2048.0f + 128.0f;\n')],
 'decl_min_first': [('    f32 maxX;\n'
                     '    f32 maxZ;\n'
                     '    f32 nz;\n'
                     '    f32 nx;\n'
                     '    f32 d;\n'
                     '    f32 minX;\n'
                     '    f32 minZ;\n',
                     '    f32 minX;\n'
                     '    f32 minZ;\n'
                     '    f32 maxX;\n'
                     '    f32 maxZ;\n'
                     '    f32 nz;\n'
                     '    f32 nx;\n'
                     '    f32 d;\n')],
 'test_in_block': [('    minX = CourseCenterXZ + ((x - 16) << 11) - 64.0f;\n'
                    '    minZ = CourseCenterZ + ((z - 16) << 11) - 64.0f;\n'
                    '    maxX = minX + 2048.0f + 128.0f;\n'
                    '    maxZ = minZ + 2048.0f + 128.0f;\n',
                    '    minX = CourseCenterXZ + ((x - 16) << 11) - 64.0f;\n'
                    '    minZ = CourseCenterZ + ((z - 16) << 11) - 64.0f;\n'
                    '    maxX = minX + 2048.0f + 128.0f;\n'
                    '    maxZ = minZ + 2048.0f + 128.0f;\n'
                    '    if (useObjectBounds != 0 && CourseSpatialGrid[0][x + (z << 5)] != -1) {\n'
                    '        GeomStruct* obj = '
                    '(GeomStruct*)CourseSceneQvStruct[0].scenePtr->objectPtrArray[CourseSpatialGrid[0][x + (z << '
                    '5)]];\n'
                    '\n'
                    '        if (obj->aabb.minX < minX) {\n'
                    '            minX = obj->aabb.minX;\n'
                    '        }\n'
                    '        if (obj->aabb.minZ < minZ) {\n'
                    '            minZ = obj->aabb.minZ;\n'
                    '        }\n'
                    '        if (obj->aabb.maxX > maxX) {\n'
                    '            maxX = obj->aabb.maxX;\n'
                    '        }\n'
                    '        if (obj->aabb.maxZ > maxZ) {\n'
                    '            maxZ = obj->aabb.maxZ;\n'
                    '        }\n'
                    '    }\n'
                    '    if (0) {\n')],
 'maxfull': [('    maxX = minX + 2048.0f + 128.0f;\n    maxZ = minZ + 2048.0f + 128.0f;\n',
              '    maxX = CourseCenterXZ + ((x - 16) << 11) - 64.0f + 2048.0f + 128.0f;\n'
              '    maxZ = CourseCenterZ + ((z - 16) << 11) - 64.0f + 2048.0f + 128.0f;\n')],
 'maxfull_paren': [('    maxX = minX + 2048.0f + 128.0f;\n    maxZ = minZ + 2048.0f + 128.0f;\n',
                    '    maxX = (CourseCenterXZ + ((x - 16) << 11) - 64.0f) + 2048.0f + 128.0f;\n'
                    '    maxZ = (CourseCenterZ + ((z - 16) << 11) - 64.0f) + 2048.0f + 128.0f;\n')],
 'maxfull_x_only': [('    maxX = minX + 2048.0f + 128.0f;\n    maxZ = minZ + 2048.0f + 128.0f;\n',
                     '    maxX = CourseCenterXZ + ((x - 16) << 11) - 64.0f + 2048.0f + 128.0f;\n'
                     '    maxZ = minZ + 2048.0f + 128.0f;\n')],
 'copy_then_add': [('    minX = CourseCenterXZ + ((x - 16) << 11) - 64.0f;\n'
                    '    minZ = CourseCenterZ + ((z - 16) << 11) - 64.0f;\n'
                    '    maxX = minX + 2048.0f + 128.0f;\n'
                    '    maxZ = minZ + 2048.0f + 128.0f;\n',
                    '    minX = CourseCenterXZ + ((x - 16) << 11) - 64.0f;\n'
                    '    minZ = CourseCenterZ + ((z - 16) << 11) - 64.0f;\n'
                    '    maxX = minX;\n'
                    '    maxZ = minZ;\n'
                    '    maxX += 2048.0f + 128.0f;\n'
                    '    maxZ += 2048.0f + 128.0f;\n')],
 'copy_then_add2': [('    minX = CourseCenterXZ + ((x - 16) << 11) - 64.0f;\n'
                     '    minZ = CourseCenterZ + ((z - 16) << 11) - 64.0f;\n'
                     '    maxX = minX + 2048.0f + 128.0f;\n'
                     '    maxZ = minZ + 2048.0f + 128.0f;\n',
                     '    minX = CourseCenterXZ + ((x - 16) << 11) - 64.0f;\n'
                     '    minZ = CourseCenterZ + ((z - 16) << 11) - 64.0f;\n'
                     '    maxX = minX;\n'
                     '    maxZ = minZ;\n'
                     '    maxX += 2048.0f;\n'
                     '    maxZ += 2048.0f;\n'
                     '    maxX += 128.0f;\n'
                     '    maxZ += 128.0f;\n')],
 'range_inline': [('s32 IsCullCellInFrustum(s32 player, s32 x, s32 z, s32 useObjectBounds) {\n',
                   'static inline void GetCellRange(f32 center, s32 cell, f32* min, f32* max) {\n'
                   '    *min = center + ((cell - 16) << 11) - 64.0f;\n'
                   '    *max = *min + 2048.0f + 128.0f;\n'
                   '}\n'
                   '\n'
                   's32 IsCullCellInFrustum(s32 player, s32 x, s32 z, s32 useObjectBounds) {\n'),
                  ('    minX = CourseCenterXZ + ((x - 16) << 11) - 64.0f;\n'
                   '    minZ = CourseCenterZ + ((z - 16) << 11) - 64.0f;\n'
                   '    maxX = minX + 2048.0f + 128.0f;\n'
                   '    maxZ = minZ + 2048.0f + 128.0f;\n',
                   '    GetCellRange(CourseCenterXZ, x, &minX, &maxX);\n'
                   '    GetCellRange(CourseCenterZ, z, &minZ, &maxZ);\n')],
 'ret_inline': [('s32 IsCullCellInFrustum(s32 player, s32 x, s32 z, s32 useObjectBounds) {\n',
                 'static inline f32 CellMin(f32 center, s32 cell) {\n'
                 '    f32 min = center + ((cell - 16) << 11) - 64.0f;\n'
                 '    return min;\n'
                 '}\n'
                 '\n'
                 's32 IsCullCellInFrustum(s32 player, s32 x, s32 z, s32 useObjectBounds) {\n'),
                ('    minX = CourseCenterXZ + ((x - 16) << 11) - 64.0f;\n'
                 '    minZ = CourseCenterZ + ((z - 16) << 11) - 64.0f;\n'
                 '    maxX = minX + 2048.0f + 128.0f;\n'
                 '    maxZ = minZ + 2048.0f + 128.0f;\n',
                 '    minX = CellMin(CourseCenterXZ, x);\n'
                 '    minZ = CellMin(CourseCenterZ, z);\n'
                 '    maxX = minX + 2048.0f + 128.0f;\n'
                 '    maxZ = minZ + 2048.0f + 128.0f;\n')],
 'interleave': [('    minX = CourseCenterXZ + ((x - 16) << 11) - 64.0f;\n'
                 '    minZ = CourseCenterZ + ((z - 16) << 11) - 64.0f;\n'
                 '    maxX = minX + 2048.0f + 128.0f;\n'
                 '    maxZ = minZ + 2048.0f + 128.0f;\n',
                 '    minX = CourseCenterXZ + ((x - 16) << 11) - 64.0f;\n'
                 '    maxX = minX + 2048.0f + 128.0f;\n'
                 '    minZ = CourseCenterZ + ((z - 16) << 11) - 64.0f;\n'
                 '    maxZ = minZ + 2048.0f + 128.0f;\n')],
 'reffed_diag': [('    minX = CourseCenterXZ + ((x - 16) << 11) - 64.0f;\n'
                  '    minZ = CourseCenterZ + ((z - 16) << 11) - 64.0f;\n'
                  '    maxX = minX + 2048.0f + 128.0f;\n'
                  '    maxZ = minZ + 2048.0f + 128.0f;\n',
                  '    maxX = (minX = CourseCenterXZ + ((x - 16) << 11) - 64.0f) + 2048.0f + 128.0f;\n'
                  '    maxZ = (minZ = CourseCenterZ + ((z - 16) << 11) - 64.0f) + 2048.0f + 128.0f;\n')],
 'reffed_diag2': [('    minX = CourseCenterXZ + ((x - 16) << 11) - 64.0f;\n'
                   '    minZ = CourseCenterZ + ((z - 16) << 11) - 64.0f;\n'
                   '    maxX = minX + 2048.0f + 128.0f;\n'
                   '    maxZ = minZ + 2048.0f + 128.0f;\n',
                   '    minX = CourseCenterXZ + ((x - 16) << 11) - 64.0f;\n'
                   '    minZ = CourseCenterZ + ((z - 16) << 11) - 64.0f;\n'
                   '    maxX = (maxX = minX + 2048.0f) + 128.0f;\n'
                   '    maxZ = minZ + 2048.0f + 128.0f;\n')]}

TRIED = {'ret helper': "2026-12-04: 27/2 against the source's 6/2; seeded from an earlier agent's scratch file",
 'ret helper nopad': "2026-12-04: 35/10 against the source's 6/2; seeded from an earlier agent's scratch file",
 'nopad': "2026-12-04: 14/10 against the source's 6/2; seeded from an earlier agent's scratch file",
 'vec corners': "2026-12-04: 6/2 against the source's 6/2; seeded from an earlier agent's scratch file",
 'int params': "2026-12-04: did not compile against the source's 6/2; seeded from an earlier agent's scratch file",
 'mul': "2026-12-04: 6/2 against the source's 6/2; seeded from an earlier agent's scratch file",
 'int locals': "2026-12-04: 16/11 against the source's 6/2; seeded from an earlier agent's scratch file",
 'f32 base locals': "2026-12-04: 16/11 against the source's 6/2; seeded from an earlier agent's scratch file",
 'maxplus': "2026-12-04: 15/2 against the source's 6/2; seeded from an earlier agent's scratch file",
 'minsub_inter': "2026-12-04: 4/0 against the source's 6/2; seeded from an earlier agent's scratch file",
 'maxfirst': "2026-12-04: 12/2 against the source's 6/2; seeded from an earlier agent's scratch file",
 'decl_min_first': "2026-12-04: 46/1 against the source's 6/2; seeded from an earlier agent's scratch file",
 'test_in_block': "2026-12-04: did not compile against the source's 6/2; seeded from an earlier agent's scratch file",
 'maxfull': "2026-12-04: 6/2 against the source's 6/2; seeded from an earlier agent's scratch file",
 'maxfull_paren': "2026-12-04: 6/2 against the source's 6/2; seeded from an earlier agent's scratch file",
 'maxfull_x_only': "2026-12-04: 6/2 against the source's 6/2; seeded from an earlier agent's scratch file",
 'copy_then_add': "2026-12-04: 16/3 against the source's 6/2; seeded from an earlier agent's scratch file",
 'copy_then_add2': "2026-12-04: 15/2 against the source's 6/2; seeded from an earlier agent's scratch file",
 'range_inline': "2026-12-04: 22/11 against the source's 6/2; seeded from an earlier agent's scratch file",
 'ret_inline': "2026-12-04: 35/10 against the source's 6/2; seeded from an earlier agent's scratch file",
 'interleave': "2026-12-04: 14/2 against the source's 6/2; seeded from an earlier agent's scratch file",
 'reffed_diag': "2026-12-04: 18/0 against the source's 6/2; seeded from an earlier agent's scratch file",
 'reffed_diag2': "2026-12-04: 12/2 against the source's 6/2; seeded from an earlier agent's scratch file"}
