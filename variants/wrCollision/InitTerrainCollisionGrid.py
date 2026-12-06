# Spellings tried on wrCollision:InitTerrainCollisionGrid, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'before look: CourseId >= 10': [('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                  '    if (CourseId >= 10) {\n    }\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top: CourseId >= 10': [('    if (header == 0) {\n    }\n',
                          '    if (header == 0) {\n    }\n    if (CourseId >= 10) {\n    }\n')],
 'before look: CourseId < 0 || CourseId >= 10': [('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                                  '    if (CourseId < 0 || CourseId >= 10) {\n'
                                                  '    }\n'
                                                  '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top: CourseId < 0 || CourseId >= 10': [('    if (header == 0) {\n    }\n',
                                          '    if (header == 0) {\n'
                                          '    }\n'
                                          '    if (CourseId < 0 || CourseId >= 10) {\n'
                                          '    }\n')],
 'before look: CourseId < 10': [('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                 '    if (CourseId < 10) {\n    }\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top: CourseId < 10': [('    if (header == 0) {\n    }\n',
                         '    if (header == 0) {\n    }\n    if (CourseId < 10) {\n    }\n')],
 'before look: (u16)CourseId >= 10': [('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                       '    if ((u16)CourseId >= 10) {\n'
                                       '    }\n'
                                       '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top: (u16)CourseId >= 10': [('    if (header == 0) {\n    }\n',
                               '    if (header == 0) {\n    }\n    if ((u16)CourseId >= 10) {\n    }\n')],
 'helper': [('void InitTerrainCollisionGrid(CollisionGridDesc* grid) {',
             'static void SetCourseThing(void) {\n'
             '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
             '}\n'
             '\n'
             'void InitTerrainCollisionGrid(CollisionGridDesc* grid) {'),
            ('    lbl_806908B8 = lbl_802C9968[CourseId];\n}', '    SetCourseThing();\n}')],
 'helper_noif': [('void InitTerrainCollisionGrid(CollisionGridDesc* grid) {',
                  'static void SetCourseThing(void) {\n'
                  '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                  '}\n'
                  '\n'
                  'void InitTerrainCollisionGrid(CollisionGridDesc* grid) {'),
                 ('    lbl_806908B8 = lbl_802C9968[CourseId];\n}', '    SetCourseThing();\n}'),
                 ('    if (header == 0) {\n    }\n    TerrainGrid', '    TerrainGrid')],
 'helper_ret': [('void InitTerrainCollisionGrid(CollisionGridDesc* grid) {',
                 'static void SetCourseThing(void) {\n'
                 '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                 '    return;\n'
                 '}\n'
                 '\n'
                 'void InitTerrainCollisionGrid(CollisionGridDesc* grid) {'),
                ('    lbl_806908B8 = lbl_802C9968[CourseId];\n}', '    SetCourseThing();\n}')],
 'noif': [('    if (header == 0) {\n    }\n    TerrainGrid', '    TerrainGrid')],
 'block': [('    lbl_806908B8 = lbl_802C9968[CourseId];\n}',
            '    {\n        lbl_806908B8 = lbl_802C9968[CourseId];\n    }\n}')],
 'if_return': [('    if (header == 0) {\n    }\n    TerrainGrid',
                '    if (header == 0) {\n        return;\n    }\n    TerrainGrid')],
 'ptrarith': [('    lbl_806908B8 = lbl_802C9968[CourseId];\n}', '    lbl_806908B8 = *(lbl_802C9968 + CourseId);\n}')],
 'local_course': [('    lbl_806908B8 = lbl_802C9968[CourseId];\n}',
                   '    {\n        s16 c = CourseId;\n        lbl_806908B8 = lbl_802C9968[c];\n    }\n}')],
 'ptrarith_noif': [('    lbl_806908B8 = lbl_802C9968[CourseId];\n}',
                    '    lbl_806908B8 = *(lbl_802C9968 + CourseId);\n}'),
                   ('    if (header == 0) {\n    }\n    TerrainGrid', '    TerrainGrid')],
 'local_course_noif': [('    lbl_806908B8 = lbl_802C9968[CourseId];\n}',
                        '    {\n        s16 c = CourseId;\n        lbl_806908B8 = lbl_802C9968[c];\n    }\n}'),
                       ('    if (header == 0) {\n    }\n    TerrainGrid', '    TerrainGrid')],
 'pragma scheduling once': [('void InitTerrainCollisionGrid(CollisionGridDesc* grid) {',
                             '#pragma scheduling once\nvoid InitTerrainCollisionGrid(CollisionGridDesc* grid) {')],
 'dead div4 second, check x': [('    u32 header = grid->headerOffset;\n',
                                '    u32 header = grid->headerOffset;\n    s32 x = (s32)header / 4;\n'),
                               ('    if (header == 0) {\n    }\n    TerrainGrid',
                                '    if (x == 0) {\n    }\n    TerrainGrid')],
 'dead div4 second, check header': [('    u32 header = grid->headerOffset;\n',
                                     '    u32 header = grid->headerOffset;\n    s32 x = (s32)header / 4;\n')],
 'dead course CourseId / 4': [('    u32 header = grid->headerOffset;\n',
                               '    u32 header = grid->headerOffset;\n    s32 x = CourseId / 4;\n'),
                              ('    if (header == 0) {\n    }\n    TerrainGrid',
                               '    if (x == 0) {\n    }\n    TerrainGrid')],
 'dead course CourseId / 4 keep h': [('    u32 header = grid->headerOffset;\n',
                                      '    u32 header = grid->headerOffset;\n    s32 x = CourseId / 4;\n'),
                                     ('    if (header == 0) {\n    }\n    TerrainGrid',
                                      '    if (header == 0 || x == 0) {\n    }\n    TerrainGrid')],
 'dead course CourseId % 4': [('    u32 header = grid->headerOffset;\n',
                               '    u32 header = grid->headerOffset;\n    s32 x = CourseId % 4;\n'),
                              ('    if (header == 0) {\n    }\n    TerrainGrid',
                               '    if (x == 0) {\n    }\n    TerrainGrid')],
 'dead course CourseId % 4 keep h': [('    u32 header = grid->headerOffset;\n',
                                      '    u32 header = grid->headerOffset;\n    s32 x = CourseId % 4;\n'),
                                     ('    if (header == 0) {\n    }\n    TerrainGrid',
                                      '    if (header == 0 || x == 0) {\n    }\n    TerrainGrid')],
 'dead course CourseId >> 1': [('    u32 header = grid->headerOffset;\n',
                                '    u32 header = grid->headerOffset;\n    s32 x = CourseId >> 1;\n'),
                               ('    if (header == 0) {\n    }\n    TerrainGrid',
                                '    if (x == 0) {\n    }\n    TerrainGrid')],
 'dead course CourseId >> 1 keep h': [('    u32 header = grid->headerOffset;\n',
                                       '    u32 header = grid->headerOffset;\n    s32 x = CourseId >> 1;\n'),
                                      ('    if (header == 0) {\n    }\n    TerrainGrid',
                                       '    if (header == 0 || x == 0) {\n    }\n    TerrainGrid')],
 'dead shr1 second, check x': [('    u32 header = grid->headerOffset;\n',
                                '    u32 header = grid->headerOffset;\n    s32 x = (s32)header >> 1;\n'),
                               ('    if (header == 0) {\n    }\n    TerrainGrid',
                                '    if (x == 0) {\n    }\n    TerrainGrid')],
 'dead shr1 second, check header': [('    u32 header = grid->headerOffset;\n',
                                     '    u32 header = grid->headerOffset;\n    s32 x = (s32)header >> 1;\n')],
 'dead mod4 second, check x': [('    u32 header = grid->headerOffset;\n',
                                '    u32 header = grid->headerOffset;\n    s32 x = (s32)header % 4;\n'),
                               ('    if (header == 0) {\n    }\n    TerrainGrid',
                                '    if (x == 0) {\n    }\n    TerrainGrid')],
 'dead mod4 second, check header': [('    u32 header = grid->headerOffset;\n',
                                     '    u32 header = grid->headerOffset;\n    s32 x = (s32)header % 4;\n')],
 'dead div2 second, check x': [('    u32 header = grid->headerOffset;\n',
                                '    u32 header = grid->headerOffset;\n    s32 x = (s32)header / 2;\n'),
                               ('    if (header == 0) {\n    }\n    TerrainGrid',
                                '    if (x == 0) {\n    }\n    TerrainGrid')],
 'dead div2 second, check header': [('    u32 header = grid->headerOffset;\n',
                                     '    u32 header = grid->headerOffset;\n    s32 x = (s32)header / 2;\n')],
 'dead div8 second, check x': [('    u32 header = grid->headerOffset;\n',
                                '    u32 header = grid->headerOffset;\n    s32 x = (s32)header / 8;\n'),
                               ('    if (header == 0) {\n    }\n    TerrainGrid',
                                '    if (x == 0) {\n    }\n    TerrainGrid')],
 'dead div8 second, check header': [('    u32 header = grid->headerOffset;\n',
                                     '    u32 header = grid->headerOffset;\n    s32 x = (s32)header / 8;\n')],
 's after (cells - lists) / 2': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                                 ('    u32 header = grid->headerOffset;\n'
                                  '    u32 prims = grid->primitivesOffset;\n'
                                  '    u32 lists = grid->indexListsOffset;\n'
                                  '    u32 cells = grid->cellsOffset;\n'
                                  '\n'
                                  '    if (header == 0) {\n'
                                  '    }\n'
                                  '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n',
                                  '    s32 header = grid->headerOffset;\n'
                                  '    s32 prims = grid->primitivesOffset;\n'
                                  '    s32 lists = grid->indexListsOffset;\n'
                                  '    s32 cells = grid->cellsOffset;\n'
                                  '\n'
                                  '    if (header == 0) {\n'
                                  '    }\n'
                                  '    DEBUG_PRINT("%d", (cells - lists) / 2);\n'
                                  '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n')],
 's after (lists - prims) / (s32)sizeof(TerrainTriangle)': [('#include <string.h>\n',
                                                             '#include <string.h>\n#include <wr/debugprint.h>\n'),
                                                            ('    u32 header = grid->headerOffset;\n'
                                                             '    u32 prims = grid->primitivesOffset;\n'
                                                             '    u32 lists = grid->indexListsOffset;\n'
                                                             '    u32 cells = grid->cellsOffset;\n'
                                                             '\n'
                                                             '    if (header == 0) {\n'
                                                             '    }\n'
                                                             '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + '
                                                             'header);\n',
                                                             '    s32 header = grid->headerOffset;\n'
                                                             '    s32 prims = grid->primitivesOffset;\n'
                                                             '    s32 lists = grid->indexListsOffset;\n'
                                                             '    s32 cells = grid->cellsOffset;\n'
                                                             '\n'
                                                             '    if (header == 0) {\n'
                                                             '    }\n'
                                                             '    DEBUG_PRINT("%d", (lists - prims) / '
                                                             '(s32)sizeof(TerrainTriangle));\n'
                                                             '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + '
                                                             'header);\n')],
 's after (lists - prims) / 68': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                                  ('    u32 header = grid->headerOffset;\n'
                                   '    u32 prims = grid->primitivesOffset;\n'
                                   '    u32 lists = grid->indexListsOffset;\n'
                                   '    u32 cells = grid->cellsOffset;\n'
                                   '\n'
                                   '    if (header == 0) {\n'
                                   '    }\n'
                                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n',
                                   '    s32 header = grid->headerOffset;\n'
                                   '    s32 prims = grid->primitivesOffset;\n'
                                   '    s32 lists = grid->indexListsOffset;\n'
                                   '    s32 cells = grid->cellsOffset;\n'
                                   '\n'
                                   '    if (header == 0) {\n'
                                   '    }\n'
                                   '    DEBUG_PRINT("%d", (lists - prims) / 68);\n'
                                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n')],
 's after (lists - prims) / sizeof(TerrainTriangle)': [('#include <string.h>\n',
                                                        '#include <string.h>\n#include <wr/debugprint.h>\n'),
                                                       ('    u32 header = grid->headerOffset;\n'
                                                        '    u32 prims = grid->primitivesOffset;\n'
                                                        '    u32 lists = grid->indexListsOffset;\n'
                                                        '    u32 cells = grid->cellsOffset;\n'
                                                        '\n'
                                                        '    if (header == 0) {\n'
                                                        '    }\n'
                                                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n',
                                                        '    s32 header = grid->headerOffset;\n'
                                                        '    s32 prims = grid->primitivesOffset;\n'
                                                        '    s32 lists = grid->indexListsOffset;\n'
                                                        '    s32 cells = grid->cellsOffset;\n'
                                                        '\n'
                                                        '    if (header == 0) {\n'
                                                        '    }\n'
                                                        '    DEBUG_PRINT("%d", (lists - prims) / '
                                                        'sizeof(TerrainTriangle));\n'
                                                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + '
                                                        'header);\n')],
 's after cells / 1000': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                          ('    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n',
                           '    s32 header = grid->headerOffset;\n'
                           '    s32 prims = grid->primitivesOffset;\n'
                           '    s32 lists = grid->indexListsOffset;\n'
                           '    s32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    DEBUG_PRINT("%d", cells / 1000);\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n')],
 's after prims / 1000': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                          ('    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n',
                           '    s32 header = grid->headerOffset;\n'
                           '    s32 prims = grid->primitivesOffset;\n'
                           '    s32 lists = grid->indexListsOffset;\n'
                           '    s32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    DEBUG_PRINT("%d", prims / 1000);\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n')],
 's check (cells - lists) / 2': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                                 ('    u32 header = grid->headerOffset;\n'
                                  '    u32 prims = grid->primitivesOffset;\n'
                                  '    u32 lists = grid->indexListsOffset;\n'
                                  '    u32 cells = grid->cellsOffset;\n'
                                  '\n'
                                  '    if (header == 0) {\n'
                                  '    }\n'
                                  '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n',
                                  '    s32 header = grid->headerOffset;\n'
                                  '    s32 prims = grid->primitivesOffset;\n'
                                  '    s32 lists = grid->indexListsOffset;\n'
                                  '    s32 cells = grid->cellsOffset;\n'
                                  '\n'
                                  '    DEBUG_PRINT("%d", (cells - lists) / 2);\n'
                                  '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n')],
 's check (lists - prims) / (s32)sizeof(TerrainTriangle)': [('#include <string.h>\n',
                                                             '#include <string.h>\n#include <wr/debugprint.h>\n'),
                                                            ('    u32 header = grid->headerOffset;\n'
                                                             '    u32 prims = grid->primitivesOffset;\n'
                                                             '    u32 lists = grid->indexListsOffset;\n'
                                                             '    u32 cells = grid->cellsOffset;\n'
                                                             '\n'
                                                             '    if (header == 0) {\n'
                                                             '    }\n'
                                                             '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + '
                                                             'header);\n',
                                                             '    s32 header = grid->headerOffset;\n'
                                                             '    s32 prims = grid->primitivesOffset;\n'
                                                             '    s32 lists = grid->indexListsOffset;\n'
                                                             '    s32 cells = grid->cellsOffset;\n'
                                                             '\n'
                                                             '    DEBUG_PRINT("%d", (lists - prims) / '
                                                             '(s32)sizeof(TerrainTriangle));\n'
                                                             '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + '
                                                             'header);\n')],
 's check (lists - prims) / 68': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                                  ('    u32 header = grid->headerOffset;\n'
                                   '    u32 prims = grid->primitivesOffset;\n'
                                   '    u32 lists = grid->indexListsOffset;\n'
                                   '    u32 cells = grid->cellsOffset;\n'
                                   '\n'
                                   '    if (header == 0) {\n'
                                   '    }\n'
                                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n',
                                   '    s32 header = grid->headerOffset;\n'
                                   '    s32 prims = grid->primitivesOffset;\n'
                                   '    s32 lists = grid->indexListsOffset;\n'
                                   '    s32 cells = grid->cellsOffset;\n'
                                   '\n'
                                   '    DEBUG_PRINT("%d", (lists - prims) / 68);\n'
                                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n')],
 's check (lists - prims) / sizeof(TerrainTriangle)': [('#include <string.h>\n',
                                                        '#include <string.h>\n#include <wr/debugprint.h>\n'),
                                                       ('    u32 header = grid->headerOffset;\n'
                                                        '    u32 prims = grid->primitivesOffset;\n'
                                                        '    u32 lists = grid->indexListsOffset;\n'
                                                        '    u32 cells = grid->cellsOffset;\n'
                                                        '\n'
                                                        '    if (header == 0) {\n'
                                                        '    }\n'
                                                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n',
                                                        '    s32 header = grid->headerOffset;\n'
                                                        '    s32 prims = grid->primitivesOffset;\n'
                                                        '    s32 lists = grid->indexListsOffset;\n'
                                                        '    s32 cells = grid->cellsOffset;\n'
                                                        '\n'
                                                        '    DEBUG_PRINT("%d", (lists - prims) / '
                                                        'sizeof(TerrainTriangle));\n'
                                                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + '
                                                        'header);\n')],
 's check cells / 1000': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                          ('    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n',
                           '    s32 header = grid->headerOffset;\n'
                           '    s32 prims = grid->primitivesOffset;\n'
                           '    s32 lists = grid->indexListsOffset;\n'
                           '    s32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    DEBUG_PRINT("%d", cells / 1000);\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n')],
 's check prims / 1000': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                          ('    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n',
                           '    s32 header = grid->headerOffset;\n'
                           '    s32 prims = grid->primitivesOffset;\n'
                           '    s32 lists = grid->indexListsOffset;\n'
                           '    s32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    DEBUG_PRINT("%d", prims / 1000);\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n')],
 's end (cells - lists) / 2': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                               ('    u32 header = grid->headerOffset;\n'
                                '    u32 prims = grid->primitivesOffset;\n'
                                '    u32 lists = grid->indexListsOffset;\n'
                                '    u32 cells = grid->cellsOffset;\n'
                                '\n'
                                '    if (header == 0) {\n'
                                '    }\n'
                                '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n',
                                '    s32 header = grid->headerOffset;\n'
                                '    s32 prims = grid->primitivesOffset;\n'
                                '    s32 lists = grid->indexListsOffset;\n'
                                '    s32 cells = grid->cellsOffset;\n'
                                '\n'
                                '    if (header == 0) {\n'
                                '    }\n'
                                '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'),
                               ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                                '    DEBUG_PRINT("%d", (cells - lists) / 2);\n')],
 's end (lists - prims) / (s32)sizeof(TerrainTriangle)': [('#include <string.h>\n',
                                                           '#include <string.h>\n#include <wr/debugprint.h>\n'),
                                                          ('    u32 header = grid->headerOffset;\n'
                                                           '    u32 prims = grid->primitivesOffset;\n'
                                                           '    u32 lists = grid->indexListsOffset;\n'
                                                           '    u32 cells = grid->cellsOffset;\n'
                                                           '\n'
                                                           '    if (header == 0) {\n'
                                                           '    }\n'
                                                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + '
                                                           'header);\n',
                                                           '    s32 header = grid->headerOffset;\n'
                                                           '    s32 prims = grid->primitivesOffset;\n'
                                                           '    s32 lists = grid->indexListsOffset;\n'
                                                           '    s32 cells = grid->cellsOffset;\n'
                                                           '\n'
                                                           '    if (header == 0) {\n'
                                                           '    }\n'
                                                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + '
                                                           'header);\n'),
                                                          ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                                                           '    DEBUG_PRINT("%d", (lists - prims) / '
                                                           '(s32)sizeof(TerrainTriangle));\n')],
 's end (lists - prims) / 68': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                                ('    u32 header = grid->headerOffset;\n'
                                 '    u32 prims = grid->primitivesOffset;\n'
                                 '    u32 lists = grid->indexListsOffset;\n'
                                 '    u32 cells = grid->cellsOffset;\n'
                                 '\n'
                                 '    if (header == 0) {\n'
                                 '    }\n'
                                 '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n',
                                 '    s32 header = grid->headerOffset;\n'
                                 '    s32 prims = grid->primitivesOffset;\n'
                                 '    s32 lists = grid->indexListsOffset;\n'
                                 '    s32 cells = grid->cellsOffset;\n'
                                 '\n'
                                 '    if (header == 0) {\n'
                                 '    }\n'
                                 '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'),
                                ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                 '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                                 '    DEBUG_PRINT("%d", (lists - prims) / 68);\n')],
 's end (lists - prims) / sizeof(TerrainTriangle)': [('#include <string.h>\n',
                                                      '#include <string.h>\n#include <wr/debugprint.h>\n'),
                                                     ('    u32 header = grid->headerOffset;\n'
                                                      '    u32 prims = grid->primitivesOffset;\n'
                                                      '    u32 lists = grid->indexListsOffset;\n'
                                                      '    u32 cells = grid->cellsOffset;\n'
                                                      '\n'
                                                      '    if (header == 0) {\n'
                                                      '    }\n'
                                                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n',
                                                      '    s32 header = grid->headerOffset;\n'
                                                      '    s32 prims = grid->primitivesOffset;\n'
                                                      '    s32 lists = grid->indexListsOffset;\n'
                                                      '    s32 cells = grid->cellsOffset;\n'
                                                      '\n'
                                                      '    if (header == 0) {\n'
                                                      '    }\n'
                                                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'),
                                                     ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                                                      '    DEBUG_PRINT("%d", (lists - prims) / '
                                                      'sizeof(TerrainTriangle));\n')],
 's end cells / 1000': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                        ('    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n',
                         '    s32 header = grid->headerOffset;\n'
                         '    s32 prims = grid->primitivesOffset;\n'
                         '    s32 lists = grid->indexListsOffset;\n'
                         '    s32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'),
                        ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n    DEBUG_PRINT("%d", cells / 1000);\n')],
 's end prims / 1000': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                        ('    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n',
                         '    s32 header = grid->headerOffset;\n'
                         '    s32 prims = grid->primitivesOffset;\n'
                         '    s32 lists = grid->indexListsOffset;\n'
                         '    s32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'),
                        ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n    DEBUG_PRINT("%d", prims / 1000);\n')],
 'u after (cells - lists) / 2': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                                 ('    u32 header = grid->headerOffset;\n'
                                  '    u32 prims = grid->primitivesOffset;\n'
                                  '    u32 lists = grid->indexListsOffset;\n'
                                  '    u32 cells = grid->cellsOffset;\n'
                                  '\n'
                                  '    if (header == 0) {\n'
                                  '    }\n'
                                  '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n',
                                  '    u32 header = grid->headerOffset;\n'
                                  '    u32 prims = grid->primitivesOffset;\n'
                                  '    u32 lists = grid->indexListsOffset;\n'
                                  '    u32 cells = grid->cellsOffset;\n'
                                  '\n'
                                  '    if (header == 0) {\n'
                                  '    }\n'
                                  '    DEBUG_PRINT("%d", (cells - lists) / 2);\n'
                                  '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n')],
 'u after (lists - prims) / (s32)sizeof(TerrainTriangle)': [('#include <string.h>\n',
                                                             '#include <string.h>\n#include <wr/debugprint.h>\n'),
                                                            ('    u32 header = grid->headerOffset;\n'
                                                             '    u32 prims = grid->primitivesOffset;\n'
                                                             '    u32 lists = grid->indexListsOffset;\n'
                                                             '    u32 cells = grid->cellsOffset;\n'
                                                             '\n'
                                                             '    if (header == 0) {\n'
                                                             '    }\n'
                                                             '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + '
                                                             'header);\n',
                                                             '    u32 header = grid->headerOffset;\n'
                                                             '    u32 prims = grid->primitivesOffset;\n'
                                                             '    u32 lists = grid->indexListsOffset;\n'
                                                             '    u32 cells = grid->cellsOffset;\n'
                                                             '\n'
                                                             '    if (header == 0) {\n'
                                                             '    }\n'
                                                             '    DEBUG_PRINT("%d", (lists - prims) / '
                                                             '(s32)sizeof(TerrainTriangle));\n'
                                                             '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + '
                                                             'header);\n')],
 'u after (lists - prims) / 68': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                                  ('    u32 header = grid->headerOffset;\n'
                                   '    u32 prims = grid->primitivesOffset;\n'
                                   '    u32 lists = grid->indexListsOffset;\n'
                                   '    u32 cells = grid->cellsOffset;\n'
                                   '\n'
                                   '    if (header == 0) {\n'
                                   '    }\n'
                                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n',
                                   '    u32 header = grid->headerOffset;\n'
                                   '    u32 prims = grid->primitivesOffset;\n'
                                   '    u32 lists = grid->indexListsOffset;\n'
                                   '    u32 cells = grid->cellsOffset;\n'
                                   '\n'
                                   '    if (header == 0) {\n'
                                   '    }\n'
                                   '    DEBUG_PRINT("%d", (lists - prims) / 68);\n'
                                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n')],
 'u after (lists - prims) / sizeof(TerrainTriangle)': [('#include <string.h>\n',
                                                        '#include <string.h>\n#include <wr/debugprint.h>\n'),
                                                       ('    u32 header = grid->headerOffset;\n'
                                                        '    u32 prims = grid->primitivesOffset;\n'
                                                        '    u32 lists = grid->indexListsOffset;\n'
                                                        '    u32 cells = grid->cellsOffset;\n'
                                                        '\n'
                                                        '    if (header == 0) {\n'
                                                        '    }\n'
                                                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n',
                                                        '    u32 header = grid->headerOffset;\n'
                                                        '    u32 prims = grid->primitivesOffset;\n'
                                                        '    u32 lists = grid->indexListsOffset;\n'
                                                        '    u32 cells = grid->cellsOffset;\n'
                                                        '\n'
                                                        '    if (header == 0) {\n'
                                                        '    }\n'
                                                        '    DEBUG_PRINT("%d", (lists - prims) / '
                                                        'sizeof(TerrainTriangle));\n'
                                                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + '
                                                        'header);\n')],
 'u after cells / 1000': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                          ('    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n',
                           '    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    DEBUG_PRINT("%d", cells / 1000);\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n')],
 'u after prims / 1000': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                          ('    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n',
                           '    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    DEBUG_PRINT("%d", prims / 1000);\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n')],
 'u check (cells - lists) / 2': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                                 ('    u32 header = grid->headerOffset;\n'
                                  '    u32 prims = grid->primitivesOffset;\n'
                                  '    u32 lists = grid->indexListsOffset;\n'
                                  '    u32 cells = grid->cellsOffset;\n'
                                  '\n'
                                  '    if (header == 0) {\n'
                                  '    }\n'
                                  '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n',
                                  '    u32 header = grid->headerOffset;\n'
                                  '    u32 prims = grid->primitivesOffset;\n'
                                  '    u32 lists = grid->indexListsOffset;\n'
                                  '    u32 cells = grid->cellsOffset;\n'
                                  '\n'
                                  '    DEBUG_PRINT("%d", (cells - lists) / 2);\n'
                                  '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n')],
 'u check (lists - prims) / (s32)sizeof(TerrainTriangle)': [('#include <string.h>\n',
                                                             '#include <string.h>\n#include <wr/debugprint.h>\n'),
                                                            ('    u32 header = grid->headerOffset;\n'
                                                             '    u32 prims = grid->primitivesOffset;\n'
                                                             '    u32 lists = grid->indexListsOffset;\n'
                                                             '    u32 cells = grid->cellsOffset;\n'
                                                             '\n'
                                                             '    if (header == 0) {\n'
                                                             '    }\n'
                                                             '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + '
                                                             'header);\n',
                                                             '    u32 header = grid->headerOffset;\n'
                                                             '    u32 prims = grid->primitivesOffset;\n'
                                                             '    u32 lists = grid->indexListsOffset;\n'
                                                             '    u32 cells = grid->cellsOffset;\n'
                                                             '\n'
                                                             '    DEBUG_PRINT("%d", (lists - prims) / '
                                                             '(s32)sizeof(TerrainTriangle));\n'
                                                             '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + '
                                                             'header);\n')],
 'u check (lists - prims) / 68': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                                  ('    u32 header = grid->headerOffset;\n'
                                   '    u32 prims = grid->primitivesOffset;\n'
                                   '    u32 lists = grid->indexListsOffset;\n'
                                   '    u32 cells = grid->cellsOffset;\n'
                                   '\n'
                                   '    if (header == 0) {\n'
                                   '    }\n'
                                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n',
                                   '    u32 header = grid->headerOffset;\n'
                                   '    u32 prims = grid->primitivesOffset;\n'
                                   '    u32 lists = grid->indexListsOffset;\n'
                                   '    u32 cells = grid->cellsOffset;\n'
                                   '\n'
                                   '    DEBUG_PRINT("%d", (lists - prims) / 68);\n'
                                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n')],
 'u check (lists - prims) / sizeof(TerrainTriangle)': [('#include <string.h>\n',
                                                        '#include <string.h>\n#include <wr/debugprint.h>\n'),
                                                       ('    u32 header = grid->headerOffset;\n'
                                                        '    u32 prims = grid->primitivesOffset;\n'
                                                        '    u32 lists = grid->indexListsOffset;\n'
                                                        '    u32 cells = grid->cellsOffset;\n'
                                                        '\n'
                                                        '    if (header == 0) {\n'
                                                        '    }\n'
                                                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n',
                                                        '    u32 header = grid->headerOffset;\n'
                                                        '    u32 prims = grid->primitivesOffset;\n'
                                                        '    u32 lists = grid->indexListsOffset;\n'
                                                        '    u32 cells = grid->cellsOffset;\n'
                                                        '\n'
                                                        '    DEBUG_PRINT("%d", (lists - prims) / '
                                                        'sizeof(TerrainTriangle));\n'
                                                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + '
                                                        'header);\n')],
 'u check cells / 1000': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                          ('    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n',
                           '    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    DEBUG_PRINT("%d", cells / 1000);\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n')],
 'u check prims / 1000': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                          ('    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n',
                           '    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    DEBUG_PRINT("%d", prims / 1000);\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n')],
 'u end (cells - lists) / 2': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                               ('    u32 header = grid->headerOffset;\n'
                                '    u32 prims = grid->primitivesOffset;\n'
                                '    u32 lists = grid->indexListsOffset;\n'
                                '    u32 cells = grid->cellsOffset;\n'
                                '\n'
                                '    if (header == 0) {\n'
                                '    }\n'
                                '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n',
                                '    u32 header = grid->headerOffset;\n'
                                '    u32 prims = grid->primitivesOffset;\n'
                                '    u32 lists = grid->indexListsOffset;\n'
                                '    u32 cells = grid->cellsOffset;\n'
                                '\n'
                                '    if (header == 0) {\n'
                                '    }\n'
                                '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'),
                               ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                                '    DEBUG_PRINT("%d", (cells - lists) / 2);\n')],
 'u end (lists - prims) / (s32)sizeof(TerrainTriangle)': [('#include <string.h>\n',
                                                           '#include <string.h>\n#include <wr/debugprint.h>\n'),
                                                          ('    u32 header = grid->headerOffset;\n'
                                                           '    u32 prims = grid->primitivesOffset;\n'
                                                           '    u32 lists = grid->indexListsOffset;\n'
                                                           '    u32 cells = grid->cellsOffset;\n'
                                                           '\n'
                                                           '    if (header == 0) {\n'
                                                           '    }\n'
                                                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + '
                                                           'header);\n',
                                                           '    u32 header = grid->headerOffset;\n'
                                                           '    u32 prims = grid->primitivesOffset;\n'
                                                           '    u32 lists = grid->indexListsOffset;\n'
                                                           '    u32 cells = grid->cellsOffset;\n'
                                                           '\n'
                                                           '    if (header == 0) {\n'
                                                           '    }\n'
                                                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + '
                                                           'header);\n'),
                                                          ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                                                           '    DEBUG_PRINT("%d", (lists - prims) / '
                                                           '(s32)sizeof(TerrainTriangle));\n')],
 'u end (lists - prims) / 68': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                                ('    u32 header = grid->headerOffset;\n'
                                 '    u32 prims = grid->primitivesOffset;\n'
                                 '    u32 lists = grid->indexListsOffset;\n'
                                 '    u32 cells = grid->cellsOffset;\n'
                                 '\n'
                                 '    if (header == 0) {\n'
                                 '    }\n'
                                 '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n',
                                 '    u32 header = grid->headerOffset;\n'
                                 '    u32 prims = grid->primitivesOffset;\n'
                                 '    u32 lists = grid->indexListsOffset;\n'
                                 '    u32 cells = grid->cellsOffset;\n'
                                 '\n'
                                 '    if (header == 0) {\n'
                                 '    }\n'
                                 '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'),
                                ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                 '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                                 '    DEBUG_PRINT("%d", (lists - prims) / 68);\n')],
 'u end (lists - prims) / sizeof(TerrainTriangle)': [('#include <string.h>\n',
                                                      '#include <string.h>\n#include <wr/debugprint.h>\n'),
                                                     ('    u32 header = grid->headerOffset;\n'
                                                      '    u32 prims = grid->primitivesOffset;\n'
                                                      '    u32 lists = grid->indexListsOffset;\n'
                                                      '    u32 cells = grid->cellsOffset;\n'
                                                      '\n'
                                                      '    if (header == 0) {\n'
                                                      '    }\n'
                                                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n',
                                                      '    u32 header = grid->headerOffset;\n'
                                                      '    u32 prims = grid->primitivesOffset;\n'
                                                      '    u32 lists = grid->indexListsOffset;\n'
                                                      '    u32 cells = grid->cellsOffset;\n'
                                                      '\n'
                                                      '    if (header == 0) {\n'
                                                      '    }\n'
                                                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'),
                                                     ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                                                      '    DEBUG_PRINT("%d", (lists - prims) / '
                                                      'sizeof(TerrainTriangle));\n')],
 'u end cells / 1000': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                        ('    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n',
                         '    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'),
                        ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n    DEBUG_PRINT("%d", cells / 1000);\n')],
 'u end prims / 1000': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                        ('    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n',
                         '    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'),
                        ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n    DEBUG_PRINT("%d", prims / 1000);\n')]}

TRIED = {'before look: CourseId >= 10': "2026-12-04: 21/12 against the source's 15/13; seeded from an earlier agent's scratch "
                                'file',
 'top: CourseId >= 10': "2026-12-04: 16/12 against the source's 15/13; seeded from an earlier agent's scratch file",
 'before look: CourseId < 0 || CourseId >= 10': "2026-12-04: 16/7 against the source's 15/13; seeded from an earlier "
                                                "agent's scratch file",
 'top: CourseId < 0 || CourseId >= 10': "2026-12-04: 15/7 against the source's 15/13; seeded from an earlier agent's "
                                        'scratch file',
 'before look: CourseId < 10': "2026-12-04: 18/13 against the source's 15/13; seeded from an earlier agent's scratch "
                               'file',
 'top: CourseId < 10': "2026-12-04: 21/13 against the source's 15/13; seeded from an earlier agent's scratch file",
 'before look: (u16)CourseId >= 10': "2026-12-04: 15/13 against the source's 15/13; seeded from an earlier agent's "
                                     'scratch file',
 'top: (u16)CourseId >= 10': "2026-12-04: 15/13 against the source's 15/13; seeded from an earlier agent's scratch "
                             'file',
 'helper': "2026-12-04: 15/13 against the source's 15/13; seeded from an earlier agent's scratch file",
 'helper_noif': "2026-12-04: 16/16 against the source's 15/13; seeded from an earlier agent's scratch file",
 'helper_ret': "2026-12-04: 15/13 against the source's 15/13; seeded from an earlier agent's scratch file",
 'noif': "2026-12-04: 16/16 against the source's 15/13; seeded from an earlier agent's scratch file",
 'block': "2026-12-04: 15/13 against the source's 15/13; seeded from an earlier agent's scratch file",
 'if_return': "2026-12-04: 13/7 against the source's 15/13; seeded from an earlier agent's scratch file",
 'ptrarith': "2026-12-04: 15/13 against the source's 15/13; seeded from an earlier agent's scratch file",
 'local_course': "2026-12-04: 15/13 against the source's 15/13; seeded from an earlier agent's scratch file",
 'ptrarith_noif': "2026-12-04: 16/16 against the source's 15/13; seeded from an earlier agent's scratch file",
 'local_course_noif': "2026-12-04: 16/16 against the source's 15/13; seeded from an earlier agent's scratch file",
 'pragma scheduling once': "2026-12-04: 19/12 against the source's 15/13; diagnostic: no first scheduling run; 19, the "
                           'sums then share r0, so the original did run the first scheduler; fakematch',
 'dead div4 second, check x': "2026-12-05: 16/11 against the source's 15/13",
 'dead div4 second, check header': "2026-12-05: 15/13 against the source's 15/13",
 'dead course CourseId / 4': "2026-12-05: 17/14 against the source's 15/13",
 'dead course CourseId / 4 keep h': "2026-12-05: 12/7 against the source's 15/13",
 'dead course CourseId % 4': "2026-12-05: 22/14 against the source's 15/13",
 'dead course CourseId % 4 keep h': "2026-12-05: 12/7 against the source's 15/13",
 'dead course CourseId >> 1': "2026-12-05: 16/14 against the source's 15/13",
 'dead course CourseId >> 1 keep h': "2026-12-05: 12/7 against the source's 15/13",
 'dead shr1 second, check x': "2026-12-05: 16/11 against the source's 15/13",
 'dead shr1 second, check header': "2026-12-05: 15/13 against the source's 15/13",
 'dead mod4 second, check x': "2026-12-05: 15/13 against the source's 15/13",
 'dead mod4 second, check header': "2026-12-05: 15/13 against the source's 15/13",
 'dead div2 second, check x': "2026-12-05: 16/11 against the source's 15/13",
 'dead div2 second, check header': "2026-12-05: 15/13 against the source's 15/13",
 'dead div8 second, check x': "2026-12-05: 16/11 against the source's 15/13",
 'dead div8 second, check header': "2026-12-05: 15/13 against the source's 15/13",
 's after (cells - lists) / 2': "2026-12-06: 15/13 against the source's 15/13",
 's after (lists - prims) / (s32)sizeof(TerrainTriangle)': "2026-12-06: 13/6 against the source's 15/13",
 's after (lists - prims) / 68': "2026-12-06: 13/6 against the source's 15/13",
 's after (lists - prims) / sizeof(TerrainTriangle)': "2026-12-06: 15/4 against the source's 15/13",
 's after cells / 1000': "2026-12-06: 8/4 against the source's 15/13",
 's after prims / 1000': "2026-12-06: 11/6 against the source's 15/13",
 's check (cells - lists) / 2': "2026-12-06: 16/14 against the source's 15/13",
 's check (lists - prims) / (s32)sizeof(TerrainTriangle)': "2026-12-06: 17/8 against the source's 15/13",
 's check (lists - prims) / 68': "2026-12-06: 17/8 against the source's 15/13",
 's check (lists - prims) / sizeof(TerrainTriangle)': "2026-12-06: 15/10 against the source's 15/13",
 's check cells / 1000': "2026-12-06: 8/4 against the source's 15/13",
 's check prims / 1000': "2026-12-06: 11/6 against the source's 15/13",
 's end (cells - lists) / 2': "2026-12-06: 15/13 against the source's 15/13",
 's end (lists - prims) / (s32)sizeof(TerrainTriangle)': "2026-12-06: 17/9 against the source's 15/13",
 's end (lists - prims) / 68': "2026-12-06: 17/9 against the source's 15/13",
 's end (lists - prims) / sizeof(TerrainTriangle)': "2026-12-06: 15/4 against the source's 15/13",
 's end cells / 1000': "2026-12-06: 10/10 against the source's 15/13",
 's end prims / 1000': "2026-12-06: 11/6 against the source's 15/13",
 'u after (cells - lists) / 2': "2026-12-06: 15/13 against the source's 15/13",
 'u after (lists - prims) / (s32)sizeof(TerrainTriangle)': "2026-12-06: 15/4 against the source's 15/13",
 'u after (lists - prims) / 68': "2026-12-06: 15/4 against the source's 15/13",
 'u after (lists - prims) / sizeof(TerrainTriangle)': "2026-12-06: 15/4 against the source's 15/13",
 'u after cells / 1000': "2026-12-06: 15/8 against the source's 15/13",
 'u after prims / 1000': "2026-12-06: 12/6 against the source's 15/13",
 'u check (cells - lists) / 2': "2026-12-06: 16/15 against the source's 15/13",
 'u check (lists - prims) / (s32)sizeof(TerrainTriangle)': "2026-12-06: 15/10 against the source's 15/13",
 'u check (lists - prims) / 68': "2026-12-06: 15/10 against the source's 15/13",
 'u check (lists - prims) / sizeof(TerrainTriangle)': "2026-12-06: 15/10 against the source's 15/13",
 'u check cells / 1000': "2026-12-06: 16/9 against the source's 15/13",
 'u check prims / 1000': "2026-12-06: 13/8 against the source's 15/13",
 'u end (cells - lists) / 2': "2026-12-06: 15/13 against the source's 15/13",
 'u end (lists - prims) / (s32)sizeof(TerrainTriangle)': "2026-12-06: 15/4 against the source's 15/13",
 'u end (lists - prims) / 68': "2026-12-06: 15/4 against the source's 15/13",
 'u end (lists - prims) / sizeof(TerrainTriangle)': "2026-12-06: 15/4 against the source's 15/13",
 'u end cells / 1000': "2026-12-06: 15/4 against the source's 15/13",
 'u end prims / 1000': "2026-12-06: 12/6 against the source's 15/13"}
