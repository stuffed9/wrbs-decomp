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
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n    DEBUG_PRINT("%d", prims / 1000);\n')],
 'two dead: print prims / 1000 + if (lists % 4 != 0) after cells store': [('#include <string.h>\n',
                                                                           '#include <string.h>\n'
                                                                           '#include <wr/debugprint.h>\n'),
                                                                          ('    u32 header = grid->headerOffset;\n'
                                                                           '    u32 prims = grid->primitivesOffset;\n'
                                                                           '    u32 lists = grid->indexListsOffset;\n'
                                                                           '    u32 cells = grid->cellsOffset;\n'
                                                                           '\n'
                                                                           '    if (header == 0) {\n'
                                                                           '    }\n',
                                                                           '    s32 header = grid->headerOffset;\n'
                                                                           '    s32 prims = grid->primitivesOffset;\n'
                                                                           '    s32 lists = grid->indexListsOffset;\n'
                                                                           '    s32 cells = grid->cellsOffset;\n'
                                                                           '\n'
                                                                           '    DEBUG_PRINT("%d", prims / 1000);\n'),
                                                                          ('    TerrainGridCells = (u16*)((u8*)grid + '
                                                                           'cells);\n',
                                                                           '    TerrainGridCells = (u16*)((u8*)grid + '
                                                                           'cells);\n'
                                                                           '    if (lists % 4 != 0) {\n'
                                                                           '    }\n')],
 'two dead: print prims / 68 + if (cells % 4 != 0) after cells store': [('#include <string.h>\n',
                                                                         '#include <string.h>\n'
                                                                         '#include <wr/debugprint.h>\n'),
                                                                        ('    u32 header = grid->headerOffset;\n'
                                                                         '    u32 prims = grid->primitivesOffset;\n'
                                                                         '    u32 lists = grid->indexListsOffset;\n'
                                                                         '    u32 cells = grid->cellsOffset;\n'
                                                                         '\n'
                                                                         '    if (header == 0) {\n'
                                                                         '    }\n',
                                                                         '    s32 header = grid->headerOffset;\n'
                                                                         '    s32 prims = grid->primitivesOffset;\n'
                                                                         '    s32 lists = grid->indexListsOffset;\n'
                                                                         '    s32 cells = grid->cellsOffset;\n'
                                                                         '\n'
                                                                         '    DEBUG_PRINT("%d", prims / 68);\n'),
                                                                        ('    TerrainGridCells = (u16*)((u8*)grid + '
                                                                         'cells);\n',
                                                                         '    TerrainGridCells = (u16*)((u8*)grid + '
                                                                         'cells);\n'
                                                                         '    if (cells % 4 != 0) {\n'
                                                                         '    }\n')],
 'two dead: if (prims / 3 == 0) + if (lists >> 1 != 0) after cells store': [('    u32 header = grid->headerOffset;\n'
                                                                             '    u32 prims = grid->primitivesOffset;\n'
                                                                             '    u32 lists = grid->indexListsOffset;\n'
                                                                             '    u32 cells = grid->cellsOffset;\n'
                                                                             '\n'
                                                                             '    if (header == 0) {\n'
                                                                             '    }\n',
                                                                             '    s32 header = grid->headerOffset;\n'
                                                                             '    s32 prims = grid->primitivesOffset;\n'
                                                                             '    s32 lists = grid->indexListsOffset;\n'
                                                                             '    s32 cells = grid->cellsOffset;\n'
                                                                             '\n'
                                                                             '    if (prims / 3 == 0) {\n'
                                                                             '    }\n'),
                                                                            ('    TerrainGridCells = (u16*)((u8*)grid '
                                                                             '+ cells);\n',
                                                                             '    TerrainGridCells = (u16*)((u8*)grid '
                                                                             '+ cells);\n'
                                                                             '    if (lists >> 1 != 0) {\n'
                                                                             '    }\n')],
 'print prims / 1000, (s32)grid / 4': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                                       ('    u32 header = grid->headerOffset;\n'
                                        '    u32 prims = grid->primitivesOffset;\n'
                                        '    u32 lists = grid->indexListsOffset;\n'
                                        '    u32 cells = grid->cellsOffset;\n'
                                        '\n'
                                        '    if (header == 0) {\n'
                                        '    }\n',
                                        '    s32 header = grid->headerOffset;\n'
                                        '    s32 prims = grid->primitivesOffset;\n'
                                        '    s32 lists = grid->indexListsOffset;\n'
                                        '    s32 cells = grid->cellsOffset;\n'
                                        '\n'
                                        '    DEBUG_PRINT("%d %d", prims / 1000, (s32)grid / 4);\n')],
 'print prims / 1000 + print lists % 4 after cells store': [('#include <string.h>\n',
                                                             '#include <string.h>\n#include <wr/debugprint.h>\n'),
                                                            ('    u32 header = grid->headerOffset;\n'
                                                             '    u32 prims = grid->primitivesOffset;\n'
                                                             '    u32 lists = grid->indexListsOffset;\n'
                                                             '    u32 cells = grid->cellsOffset;\n'
                                                             '\n'
                                                             '    if (header == 0) {\n'
                                                             '    }\n',
                                                             '    s32 header = grid->headerOffset;\n'
                                                             '    s32 prims = grid->primitivesOffset;\n'
                                                             '    s32 lists = grid->indexListsOffset;\n'
                                                             '    s32 cells = grid->cellsOffset;\n'
                                                             '\n'
                                                             '    DEBUG_PRINT("%d", prims / 1000);\n'),
                                                            ('    TerrainGridCells = (u16*)((u8*)grid + cells);\n',
                                                             '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                                                             '    DEBUG_PRINT("%d", lists % 4);\n')],
 'print prims / 1000, (s32)grid / 1000': [('#include <string.h>\n',
                                           '#include <string.h>\n#include <wr/debugprint.h>\n'),
                                          ('    u32 header = grid->headerOffset;\n'
                                           '    u32 prims = grid->primitivesOffset;\n'
                                           '    u32 lists = grid->indexListsOffset;\n'
                                           '    u32 cells = grid->cellsOffset;\n'
                                           '\n'
                                           '    if (header == 0) {\n'
                                           '    }\n',
                                           '    s32 header = grid->headerOffset;\n'
                                           '    s32 prims = grid->primitivesOffset;\n'
                                           '    s32 lists = grid->indexListsOffset;\n'
                                           '    s32 cells = grid->cellsOffset;\n'
                                           '\n'
                                           '    DEBUG_PRINT("%d %d", prims / 1000, (s32)grid / 1000);\n')],
 'print prims / 1000 + s32 course local': [('#include <string.h>\n',
                                            '#include <string.h>\n#include <wr/debugprint.h>\n'),
                                           ('    u32 header = grid->headerOffset;\n'
                                            '    u32 prims = grid->primitivesOffset;\n'
                                            '    u32 lists = grid->indexListsOffset;\n'
                                            '    u32 cells = grid->cellsOffset;\n'
                                            '\n'
                                            '    if (header == 0) {\n'
                                            '    }\n',
                                            '    s32 header = grid->headerOffset;\n'
                                            '    s32 prims = grid->primitivesOffset;\n'
                                            '    s32 lists = grid->indexListsOffset;\n'
                                            '    s32 cells = grid->cellsOffset;\n'
                                            '\n'
                                            '    DEBUG_PRINT("%d", prims / 1000);\n'),
                                           ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                            '    {\n'
                                            '        s32 course = CourseId;\n'
                                            '        lbl_806908B8 = lbl_802C9968[course];\n'
                                            '    }\n')],
 'print header / 3, prims >> 1': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                                  ('    u32 header = grid->headerOffset;\n'
                                   '    u32 prims = grid->primitivesOffset;\n'
                                   '    u32 lists = grid->indexListsOffset;\n'
                                   '    u32 cells = grid->cellsOffset;\n'
                                   '\n'
                                   '    if (header == 0) {\n'
                                   '    }\n',
                                   '    s32 header = grid->headerOffset;\n'
                                   '    s32 prims = grid->primitivesOffset;\n'
                                   '    s32 lists = grid->indexListsOffset;\n'
                                   '    s32 cells = grid->cellsOffset;\n'
                                   '\n'
                                   '    DEBUG_PRINT("%d %d", header / 3, prims >> 1);\n')],
 'alignment checks: grid % 32 at top, lists % 4 after cells store': [('    u32 header = grid->headerOffset;\n'
                                                                      '    u32 prims = grid->primitivesOffset;\n'
                                                                      '    u32 lists = grid->indexListsOffset;\n'
                                                                      '    u32 cells = grid->cellsOffset;\n'
                                                                      '\n'
                                                                      '    if (header == 0) {\n'
                                                                      '    }\n',
                                                                      '    s32 header = grid->headerOffset;\n'
                                                                      '    s32 prims = grid->primitivesOffset;\n'
                                                                      '    s32 lists = grid->indexListsOffset;\n'
                                                                      '    s32 cells = grid->cellsOffset;\n'
                                                                      '\n'
                                                                      '    if ((s32)grid % 32 != 0) {\n'
                                                                      '    }\n'),
                                                                     ('    TerrainGridCells = (u16*)((u8*)grid + '
                                                                      'cells);\n',
                                                                      '    TerrainGridCells = (u16*)((u8*)grid + '
                                                                      'cells);\n'
                                                                      '    if (lists % 4 != 0) {\n'
                                                                      '    }\n')],
 'alignment checks: prims % 4 at top, lists % 4 after cells store': [('    u32 header = grid->headerOffset;\n'
                                                                      '    u32 prims = grid->primitivesOffset;\n'
                                                                      '    u32 lists = grid->indexListsOffset;\n'
                                                                      '    u32 cells = grid->cellsOffset;\n'
                                                                      '\n'
                                                                      '    if (header == 0) {\n'
                                                                      '    }\n',
                                                                      '    s32 header = grid->headerOffset;\n'
                                                                      '    s32 prims = grid->primitivesOffset;\n'
                                                                      '    s32 lists = grid->indexListsOffset;\n'
                                                                      '    s32 cells = grid->cellsOffset;\n'
                                                                      '\n'
                                                                      '    if (prims % 4 != 0) {\n'
                                                                      '    }\n'),
                                                                     ('    TerrainGridCells = (u16*)((u8*)grid + '
                                                                      'cells);\n',
                                                                      '    TerrainGridCells = (u16*)((u8*)grid + '
                                                                      'cells);\n'
                                                                      '    if (lists % 4 != 0) {\n'
                                                                      '    }\n')],
 's16 course local at top': [('    u32 header = grid->headerOffset;\n',
                              '    s16 course = CourseId;\n    u32 header = grid->headerOffset;\n'),
                             ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                              '    lbl_806908B8 = lbl_802C9968[course];\n')],
 'after_gh0': [('    u32 header = grid->headerOffset;\n'
                '    u32 prims = grid->primitivesOffset;\n'
                '    u32 lists = grid->indexListsOffset;\n'
                '    u32 cells = grid->cellsOffset;\n'
                '\n'
                '    if (header == 0) {\n'
                '    }\n',
                '    u32 prims = grid->primitivesOffset;\n'
                '    u32 lists = grid->indexListsOffset;\n'
                '    u32 header = grid->headerOffset;\n'
                '    u32 cells = grid->cellsOffset;\n'
                '\n'
                '    if (grid->headerOffset == 0) {\n'
                '    }\n')],
 'after_gnull': [('    u32 header = grid->headerOffset;\n'
                  '    u32 prims = grid->primitivesOffset;\n'
                  '    u32 lists = grid->indexListsOffset;\n'
                  '    u32 cells = grid->cellsOffset;\n'
                  '\n'
                  '    if (header == 0) {\n'
                  '    }\n',
                  '    u32 prims = grid->primitivesOffset;\n'
                  '    u32 lists = grid->indexListsOffset;\n'
                  '    u32 header = grid->headerOffset;\n'
                  '    u32 cells = grid->cellsOffset;\n'
                  '\n'
                  '    if (grid == NULL) {\n'
                  '    }\n')],
 'after_gnum0': [('    u32 header = grid->headerOffset;\n'
                  '    u32 prims = grid->primitivesOffset;\n'
                  '    u32 lists = grid->indexListsOffset;\n'
                  '    u32 cells = grid->cellsOffset;\n'
                  '\n'
                  '    if (header == 0) {\n'
                  '    }\n',
                  '    u32 prims = grid->primitivesOffset;\n'
                  '    u32 lists = grid->indexListsOffset;\n'
                  '    u32 header = grid->headerOffset;\n'
                  '    u32 cells = grid->cellsOffset;\n'
                  '\n'
                  '    if (grid->headerCount == 0) {\n'
                  '    }\n')],
 'after_none': [('    u32 header = grid->headerOffset;\n'
                 '    u32 prims = grid->primitivesOffset;\n'
                 '    u32 lists = grid->indexListsOffset;\n'
                 '    u32 cells = grid->cellsOffset;\n'
                 '\n'
                 '    if (header == 0) {\n'
                 '    }\n',
                 '    u32 prims = grid->primitivesOffset;\n'
                 '    u32 lists = grid->indexListsOffset;\n'
                 '    u32 header = grid->headerOffset;\n'
                 '    u32 cells = grid->cellsOffset;\n'
                 '\n')],
 'after2_gh0': [('    u32 header = grid->headerOffset;\n'
                 '    u32 prims = grid->primitivesOffset;\n'
                 '    u32 lists = grid->indexListsOffset;\n'
                 '    u32 cells = grid->cellsOffset;\n'
                 '\n'
                 '    if (header == 0) {\n'
                 '    }\n',
                 '    u32 prims = grid->primitivesOffset;\n'
                 '    u32 lists = grid->indexListsOffset;\n'
                 '    u32 cells = grid->cellsOffset;\n'
                 '    u32 header = grid->headerOffset;\n'
                 '\n'
                 '    if (grid->headerOffset == 0) {\n'
                 '    }\n')],
 'after2_gnull': [('    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    if (header == 0) {\n'
                   '    }\n',
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '    u32 header = grid->headerOffset;\n'
                   '\n'
                   '    if (grid == NULL) {\n'
                   '    }\n')],
 'after2_gnum0': [('    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    if (header == 0) {\n'
                   '    }\n',
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '    u32 header = grid->headerOffset;\n'
                   '\n'
                   '    if (grid->headerCount == 0) {\n'
                   '    }\n')],
 'after2_none': [('    u32 header = grid->headerOffset;\n'
                  '    u32 prims = grid->primitivesOffset;\n'
                  '    u32 lists = grid->indexListsOffset;\n'
                  '    u32 cells = grid->cellsOffset;\n'
                  '\n'
                  '    if (header == 0) {\n'
                  '    }\n',
                  '    u32 prims = grid->primitivesOffset;\n'
                  '    u32 lists = grid->indexListsOffset;\n'
                  '    u32 cells = grid->cellsOffset;\n'
                  '    u32 header = grid->headerOffset;\n'
                  '\n')],
 'orig_gh0': [('    u32 header = grid->headerOffset;\n'
               '    u32 prims = grid->primitivesOffset;\n'
               '    u32 lists = grid->indexListsOffset;\n'
               '    u32 cells = grid->cellsOffset;\n'
               '\n'
               '    if (header == 0) {\n'
               '    }\n',
               '    u32 header = grid->headerOffset;\n'
               '    u32 prims = grid->primitivesOffset;\n'
               '    u32 lists = grid->indexListsOffset;\n'
               '    u32 cells = grid->cellsOffset;\n'
               '\n'
               '    if (grid->headerOffset == 0) {\n'
               '    }\n')],
 'orig_gnull': [('    u32 header = grid->headerOffset;\n'
                 '    u32 prims = grid->primitivesOffset;\n'
                 '    u32 lists = grid->indexListsOffset;\n'
                 '    u32 cells = grid->cellsOffset;\n'
                 '\n'
                 '    if (header == 0) {\n'
                 '    }\n',
                 '    u32 header = grid->headerOffset;\n'
                 '    u32 prims = grid->primitivesOffset;\n'
                 '    u32 lists = grid->indexListsOffset;\n'
                 '    u32 cells = grid->cellsOffset;\n'
                 '\n'
                 '    if (grid == NULL) {\n'
                 '    }\n')],
 'orig_gnum0': [('    u32 header = grid->headerOffset;\n'
                 '    u32 prims = grid->primitivesOffset;\n'
                 '    u32 lists = grid->indexListsOffset;\n'
                 '    u32 cells = grid->cellsOffset;\n'
                 '\n'
                 '    if (header == 0) {\n'
                 '    }\n',
                 '    u32 header = grid->headerOffset;\n'
                 '    u32 prims = grid->primitivesOffset;\n'
                 '    u32 lists = grid->indexListsOffset;\n'
                 '    u32 cells = grid->cellsOffset;\n'
                 '\n'
                 '    if (grid->headerCount == 0) {\n'
                 '    }\n')],
 'checkfirst_gh0': [('    u32 header = grid->headerOffset;\n'
                     '    u32 prims = grid->primitivesOffset;\n'
                     '    u32 lists = grid->indexListsOffset;\n'
                     '    u32 cells = grid->cellsOffset;\n'
                     '\n'
                     '    if (header == 0) {\n'
                     '    }\n',
                     '    u32 header;\n'
                     '    u32 prims;\n'
                     '    u32 lists;\n'
                     '    u32 cells;\n'
                     '\n'
                     '    if (grid->headerOffset == 0) {\n'
                     '    }\n'
                     '    header = grid->headerOffset;\n'
                     '    prims = grid->primitivesOffset;\n'
                     '    lists = grid->indexListsOffset;\n'
                     '    cells = grid->cellsOffset;\n')],
 'checkfirst_plh_gh0': [('    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n',
                         '    u32 header;\n'
                         '    u32 prims;\n'
                         '    u32 lists;\n'
                         '    u32 cells;\n'
                         '\n'
                         '    if (grid->headerOffset == 0) {\n'
                         '    }\n'
                         '    prims = grid->primitivesOffset;\n'
                         '    lists = grid->indexListsOffset;\n'
                         '    header = grid->headerOffset;\n'
                         '    cells = grid->cellsOffset;\n')],
 'top+print prims / 2': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                         ('    u32 header = grid->headerOffset;\n'
                          '    u32 prims = grid->primitivesOffset;\n'
                          '    u32 lists = grid->indexListsOffset;\n'
                          '    u32 cells = grid->cellsOffset;\n',
                          '    s32 header = grid->headerOffset;\n'
                          '    s32 prims = grid->primitivesOffset;\n'
                          '    s32 lists = grid->indexListsOffset;\n'
                          '    s32 cells = grid->cellsOffset;\n'),
                         ('    if (header == 0) {\n    }\n',
                          '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                         ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                          '    DEBUG_PRINT("%d", prims / 2);\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top2args prims / 2': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                        ('    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n',
                         '    s32 header = grid->headerOffset;\n'
                         '    s32 prims = grid->primitivesOffset;\n'
                         '    s32 lists = grid->indexListsOffset;\n'
                         '    s32 cells = grid->cellsOffset;\n'),
                        ('    if (header == 0) {\n    }\n',
                         '    DEBUG_PRINT("%d %d", prims / (s32)sizeof(TerrainTriangle), prims / 2);\n')],
 'top+ifempty prims / 2': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                           ('    u32 header = grid->headerOffset;\n'
                            '    u32 prims = grid->primitivesOffset;\n'
                            '    u32 lists = grid->indexListsOffset;\n'
                            '    u32 cells = grid->cellsOffset;\n',
                            '    s32 header = grid->headerOffset;\n'
                            '    s32 prims = grid->primitivesOffset;\n'
                            '    s32 lists = grid->indexListsOffset;\n'
                            '    s32 cells = grid->cellsOffset;\n'),
                           ('    if (header == 0) {\n    }\n',
                            '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                           ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                            '    if (prims / 2) {\n    }\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+printend prims / 2': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                            ('    u32 header = grid->headerOffset;\n'
                             '    u32 prims = grid->primitivesOffset;\n'
                             '    u32 lists = grid->indexListsOffset;\n'
                             '    u32 cells = grid->cellsOffset;\n',
                             '    s32 header = grid->headerOffset;\n'
                             '    s32 prims = grid->primitivesOffset;\n'
                             '    s32 lists = grid->indexListsOffset;\n'
                             '    s32 cells = grid->cellsOffset;\n'),
                            ('    if (header == 0) {\n    }\n',
                             '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                            ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                             '    lbl_806908B8 = lbl_802C9968[CourseId];\n    DEBUG_PRINT("%d", prims / 2);\n')],
 'top+print prims % 4': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                         ('    u32 header = grid->headerOffset;\n'
                          '    u32 prims = grid->primitivesOffset;\n'
                          '    u32 lists = grid->indexListsOffset;\n'
                          '    u32 cells = grid->cellsOffset;\n',
                          '    s32 header = grid->headerOffset;\n'
                          '    s32 prims = grid->primitivesOffset;\n'
                          '    s32 lists = grid->indexListsOffset;\n'
                          '    s32 cells = grid->cellsOffset;\n'),
                         ('    if (header == 0) {\n    }\n',
                          '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                         ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                          '    DEBUG_PRINT("%d", prims % 4);\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top2args prims % 4': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                        ('    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n',
                         '    s32 header = grid->headerOffset;\n'
                         '    s32 prims = grid->primitivesOffset;\n'
                         '    s32 lists = grid->indexListsOffset;\n'
                         '    s32 cells = grid->cellsOffset;\n'),
                        ('    if (header == 0) {\n    }\n',
                         '    DEBUG_PRINT("%d %d", prims / (s32)sizeof(TerrainTriangle), prims % 4);\n')],
 'top+ifempty prims % 4': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                           ('    u32 header = grid->headerOffset;\n'
                            '    u32 prims = grid->primitivesOffset;\n'
                            '    u32 lists = grid->indexListsOffset;\n'
                            '    u32 cells = grid->cellsOffset;\n',
                            '    s32 header = grid->headerOffset;\n'
                            '    s32 prims = grid->primitivesOffset;\n'
                            '    s32 lists = grid->indexListsOffset;\n'
                            '    s32 cells = grid->cellsOffset;\n'),
                           ('    if (header == 0) {\n    }\n',
                            '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                           ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                            '    if (prims % 4) {\n    }\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+printend prims % 4': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                            ('    u32 header = grid->headerOffset;\n'
                             '    u32 prims = grid->primitivesOffset;\n'
                             '    u32 lists = grid->indexListsOffset;\n'
                             '    u32 cells = grid->cellsOffset;\n',
                             '    s32 header = grid->headerOffset;\n'
                             '    s32 prims = grid->primitivesOffset;\n'
                             '    s32 lists = grid->indexListsOffset;\n'
                             '    s32 cells = grid->cellsOffset;\n'),
                            ('    if (header == 0) {\n    }\n',
                             '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                            ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                             '    lbl_806908B8 = lbl_802C9968[CourseId];\n    DEBUG_PRINT("%d", prims % 4);\n')],
 'top+print prims / 68': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                          ('    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n',
                           '    s32 header = grid->headerOffset;\n'
                           '    s32 prims = grid->primitivesOffset;\n'
                           '    s32 lists = grid->indexListsOffset;\n'
                           '    s32 cells = grid->cellsOffset;\n'),
                          ('    if (header == 0) {\n    }\n',
                           '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                          ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                           '    DEBUG_PRINT("%d", prims / 68);\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top2args prims / 68': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                         ('    u32 header = grid->headerOffset;\n'
                          '    u32 prims = grid->primitivesOffset;\n'
                          '    u32 lists = grid->indexListsOffset;\n'
                          '    u32 cells = grid->cellsOffset;\n',
                          '    s32 header = grid->headerOffset;\n'
                          '    s32 prims = grid->primitivesOffset;\n'
                          '    s32 lists = grid->indexListsOffset;\n'
                          '    s32 cells = grid->cellsOffset;\n'),
                         ('    if (header == 0) {\n    }\n',
                          '    DEBUG_PRINT("%d %d", prims / (s32)sizeof(TerrainTriangle), prims / 68);\n')],
 'top+ifempty prims / 68': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                            ('    u32 header = grid->headerOffset;\n'
                             '    u32 prims = grid->primitivesOffset;\n'
                             '    u32 lists = grid->indexListsOffset;\n'
                             '    u32 cells = grid->cellsOffset;\n',
                             '    s32 header = grid->headerOffset;\n'
                             '    s32 prims = grid->primitivesOffset;\n'
                             '    s32 lists = grid->indexListsOffset;\n'
                             '    s32 cells = grid->cellsOffset;\n'),
                            ('    if (header == 0) {\n    }\n',
                             '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                            ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                             '    if (prims / 68) {\n    }\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+printend prims / 68': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                             ('    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n',
                              '    s32 header = grid->headerOffset;\n'
                              '    s32 prims = grid->primitivesOffset;\n'
                              '    s32 lists = grid->indexListsOffset;\n'
                              '    s32 cells = grid->cellsOffset;\n'),
                             ('    if (header == 0) {\n    }\n',
                              '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                             ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n    DEBUG_PRINT("%d", prims / 68);\n')],
 'top+print prims / 1000': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                            ('    u32 header = grid->headerOffset;\n'
                             '    u32 prims = grid->primitivesOffset;\n'
                             '    u32 lists = grid->indexListsOffset;\n'
                             '    u32 cells = grid->cellsOffset;\n',
                             '    s32 header = grid->headerOffset;\n'
                             '    s32 prims = grid->primitivesOffset;\n'
                             '    s32 lists = grid->indexListsOffset;\n'
                             '    s32 cells = grid->cellsOffset;\n'),
                            ('    if (header == 0) {\n    }\n',
                             '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                            ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                             '    DEBUG_PRINT("%d", prims / 1000);\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top2args prims / 1000': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                           ('    u32 header = grid->headerOffset;\n'
                            '    u32 prims = grid->primitivesOffset;\n'
                            '    u32 lists = grid->indexListsOffset;\n'
                            '    u32 cells = grid->cellsOffset;\n',
                            '    s32 header = grid->headerOffset;\n'
                            '    s32 prims = grid->primitivesOffset;\n'
                            '    s32 lists = grid->indexListsOffset;\n'
                            '    s32 cells = grid->cellsOffset;\n'),
                           ('    if (header == 0) {\n    }\n',
                            '    DEBUG_PRINT("%d %d", prims / (s32)sizeof(TerrainTriangle), prims / 1000);\n')],
 'top+ifempty prims / 1000': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                              ('    u32 header = grid->headerOffset;\n'
                               '    u32 prims = grid->primitivesOffset;\n'
                               '    u32 lists = grid->indexListsOffset;\n'
                               '    u32 cells = grid->cellsOffset;\n',
                               '    s32 header = grid->headerOffset;\n'
                               '    s32 prims = grid->primitivesOffset;\n'
                               '    s32 lists = grid->indexListsOffset;\n'
                               '    s32 cells = grid->cellsOffset;\n'),
                              ('    if (header == 0) {\n    }\n',
                               '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                              ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                               '    if (prims / 1000) {\n    }\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+printend prims / 1000': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                               ('    u32 header = grid->headerOffset;\n'
                                '    u32 prims = grid->primitivesOffset;\n'
                                '    u32 lists = grid->indexListsOffset;\n'
                                '    u32 cells = grid->cellsOffset;\n',
                                '    s32 header = grid->headerOffset;\n'
                                '    s32 prims = grid->primitivesOffset;\n'
                                '    s32 lists = grid->indexListsOffset;\n'
                                '    s32 cells = grid->cellsOffset;\n'),
                               ('    if (header == 0) {\n    }\n',
                                '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                               ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                '    lbl_806908B8 = lbl_802C9968[CourseId];\n    DEBUG_PRINT("%d", prims / 1000);\n')],
 'top+print prims >> 1': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                          ('    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n',
                           '    s32 header = grid->headerOffset;\n'
                           '    s32 prims = grid->primitivesOffset;\n'
                           '    s32 lists = grid->indexListsOffset;\n'
                           '    s32 cells = grid->cellsOffset;\n'),
                          ('    if (header == 0) {\n    }\n',
                           '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                          ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                           '    DEBUG_PRINT("%d", prims >> 1);\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top2args prims >> 1': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                         ('    u32 header = grid->headerOffset;\n'
                          '    u32 prims = grid->primitivesOffset;\n'
                          '    u32 lists = grid->indexListsOffset;\n'
                          '    u32 cells = grid->cellsOffset;\n',
                          '    s32 header = grid->headerOffset;\n'
                          '    s32 prims = grid->primitivesOffset;\n'
                          '    s32 lists = grid->indexListsOffset;\n'
                          '    s32 cells = grid->cellsOffset;\n'),
                         ('    if (header == 0) {\n    }\n',
                          '    DEBUG_PRINT("%d %d", prims / (s32)sizeof(TerrainTriangle), prims >> 1);\n')],
 'top+ifempty prims >> 1': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                            ('    u32 header = grid->headerOffset;\n'
                             '    u32 prims = grid->primitivesOffset;\n'
                             '    u32 lists = grid->indexListsOffset;\n'
                             '    u32 cells = grid->cellsOffset;\n',
                             '    s32 header = grid->headerOffset;\n'
                             '    s32 prims = grid->primitivesOffset;\n'
                             '    s32 lists = grid->indexListsOffset;\n'
                             '    s32 cells = grid->cellsOffset;\n'),
                            ('    if (header == 0) {\n    }\n',
                             '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                            ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                             '    if (prims >> 1) {\n    }\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+printend prims >> 1': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                             ('    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n',
                              '    s32 header = grid->headerOffset;\n'
                              '    s32 prims = grid->primitivesOffset;\n'
                              '    s32 lists = grid->indexListsOffset;\n'
                              '    s32 cells = grid->cellsOffset;\n'),
                             ('    if (header == 0) {\n    }\n',
                              '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                             ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n    DEBUG_PRINT("%d", prims >> 1);\n')],
 'top+print prims % 4 != 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                              ('    u32 header = grid->headerOffset;\n'
                               '    u32 prims = grid->primitivesOffset;\n'
                               '    u32 lists = grid->indexListsOffset;\n'
                               '    u32 cells = grid->cellsOffset;\n',
                               '    s32 header = grid->headerOffset;\n'
                               '    s32 prims = grid->primitivesOffset;\n'
                               '    s32 lists = grid->indexListsOffset;\n'
                               '    s32 cells = grid->cellsOffset;\n'),
                              ('    if (header == 0) {\n    }\n',
                               '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                              ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                               '    DEBUG_PRINT("%d", prims % 4 != 0);\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top2args prims % 4 != 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                             ('    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n',
                              '    s32 header = grid->headerOffset;\n'
                              '    s32 prims = grid->primitivesOffset;\n'
                              '    s32 lists = grid->indexListsOffset;\n'
                              '    s32 cells = grid->cellsOffset;\n'),
                             ('    if (header == 0) {\n    }\n',
                              '    DEBUG_PRINT("%d %d", prims / (s32)sizeof(TerrainTriangle), prims % 4 != 0);\n')],
 'top+ifempty prims % 4 != 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                ('    u32 header = grid->headerOffset;\n'
                                 '    u32 prims = grid->primitivesOffset;\n'
                                 '    u32 lists = grid->indexListsOffset;\n'
                                 '    u32 cells = grid->cellsOffset;\n',
                                 '    s32 header = grid->headerOffset;\n'
                                 '    s32 prims = grid->primitivesOffset;\n'
                                 '    s32 lists = grid->indexListsOffset;\n'
                                 '    s32 cells = grid->cellsOffset;\n'),
                                ('    if (header == 0) {\n    }\n',
                                 '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                                ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                 '    if (prims % 4 != 0) {\n    }\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+printend prims % 4 != 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                 ('    u32 header = grid->headerOffset;\n'
                                  '    u32 prims = grid->primitivesOffset;\n'
                                  '    u32 lists = grid->indexListsOffset;\n'
                                  '    u32 cells = grid->cellsOffset;\n',
                                  '    s32 header = grid->headerOffset;\n'
                                  '    s32 prims = grid->primitivesOffset;\n'
                                  '    s32 lists = grid->indexListsOffset;\n'
                                  '    s32 cells = grid->cellsOffset;\n'),
                                 ('    if (header == 0) {\n    }\n',
                                  '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                                 ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                  '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                                  '    DEBUG_PRINT("%d", prims % 4 != 0);\n')],
 'top+print prims % 4 == 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                              ('    u32 header = grid->headerOffset;\n'
                               '    u32 prims = grid->primitivesOffset;\n'
                               '    u32 lists = grid->indexListsOffset;\n'
                               '    u32 cells = grid->cellsOffset;\n',
                               '    s32 header = grid->headerOffset;\n'
                               '    s32 prims = grid->primitivesOffset;\n'
                               '    s32 lists = grid->indexListsOffset;\n'
                               '    s32 cells = grid->cellsOffset;\n'),
                              ('    if (header == 0) {\n    }\n',
                               '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                              ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                               '    DEBUG_PRINT("%d", prims % 4 == 0);\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top2args prims % 4 == 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                             ('    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n',
                              '    s32 header = grid->headerOffset;\n'
                              '    s32 prims = grid->primitivesOffset;\n'
                              '    s32 lists = grid->indexListsOffset;\n'
                              '    s32 cells = grid->cellsOffset;\n'),
                             ('    if (header == 0) {\n    }\n',
                              '    DEBUG_PRINT("%d %d", prims / (s32)sizeof(TerrainTriangle), prims % 4 == 0);\n')],
 'top+ifempty prims % 4 == 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                ('    u32 header = grid->headerOffset;\n'
                                 '    u32 prims = grid->primitivesOffset;\n'
                                 '    u32 lists = grid->indexListsOffset;\n'
                                 '    u32 cells = grid->cellsOffset;\n',
                                 '    s32 header = grid->headerOffset;\n'
                                 '    s32 prims = grid->primitivesOffset;\n'
                                 '    s32 lists = grid->indexListsOffset;\n'
                                 '    s32 cells = grid->cellsOffset;\n'),
                                ('    if (header == 0) {\n    }\n',
                                 '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                                ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                 '    if (prims % 4 == 0) {\n    }\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+printend prims % 4 == 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                 ('    u32 header = grid->headerOffset;\n'
                                  '    u32 prims = grid->primitivesOffset;\n'
                                  '    u32 lists = grid->indexListsOffset;\n'
                                  '    u32 cells = grid->cellsOffset;\n',
                                  '    s32 header = grid->headerOffset;\n'
                                  '    s32 prims = grid->primitivesOffset;\n'
                                  '    s32 lists = grid->indexListsOffset;\n'
                                  '    s32 cells = grid->cellsOffset;\n'),
                                 ('    if (header == 0) {\n    }\n',
                                  '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                                 ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                  '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                                  '    DEBUG_PRINT("%d", prims % 4 == 0);\n')],
 'top+print cells / 2': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                         ('    u32 header = grid->headerOffset;\n'
                          '    u32 prims = grid->primitivesOffset;\n'
                          '    u32 lists = grid->indexListsOffset;\n'
                          '    u32 cells = grid->cellsOffset;\n',
                          '    s32 header = grid->headerOffset;\n'
                          '    s32 prims = grid->primitivesOffset;\n'
                          '    s32 lists = grid->indexListsOffset;\n'
                          '    s32 cells = grid->cellsOffset;\n'),
                         ('    if (header == 0) {\n    }\n',
                          '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                         ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                          '    DEBUG_PRINT("%d", cells / 2);\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top2args cells / 2': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                        ('    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n',
                         '    s32 header = grid->headerOffset;\n'
                         '    s32 prims = grid->primitivesOffset;\n'
                         '    s32 lists = grid->indexListsOffset;\n'
                         '    s32 cells = grid->cellsOffset;\n'),
                        ('    if (header == 0) {\n    }\n',
                         '    DEBUG_PRINT("%d %d", prims / (s32)sizeof(TerrainTriangle), cells / 2);\n')],
 'top+ifempty cells / 2': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                           ('    u32 header = grid->headerOffset;\n'
                            '    u32 prims = grid->primitivesOffset;\n'
                            '    u32 lists = grid->indexListsOffset;\n'
                            '    u32 cells = grid->cellsOffset;\n',
                            '    s32 header = grid->headerOffset;\n'
                            '    s32 prims = grid->primitivesOffset;\n'
                            '    s32 lists = grid->indexListsOffset;\n'
                            '    s32 cells = grid->cellsOffset;\n'),
                           ('    if (header == 0) {\n    }\n',
                            '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                           ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                            '    if (cells / 2) {\n    }\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+printend cells / 2': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                            ('    u32 header = grid->headerOffset;\n'
                             '    u32 prims = grid->primitivesOffset;\n'
                             '    u32 lists = grid->indexListsOffset;\n'
                             '    u32 cells = grid->cellsOffset;\n',
                             '    s32 header = grid->headerOffset;\n'
                             '    s32 prims = grid->primitivesOffset;\n'
                             '    s32 lists = grid->indexListsOffset;\n'
                             '    s32 cells = grid->cellsOffset;\n'),
                            ('    if (header == 0) {\n    }\n',
                             '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                            ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                             '    lbl_806908B8 = lbl_802C9968[CourseId];\n    DEBUG_PRINT("%d", cells / 2);\n')],
 'top+print cells % 4': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                         ('    u32 header = grid->headerOffset;\n'
                          '    u32 prims = grid->primitivesOffset;\n'
                          '    u32 lists = grid->indexListsOffset;\n'
                          '    u32 cells = grid->cellsOffset;\n',
                          '    s32 header = grid->headerOffset;\n'
                          '    s32 prims = grid->primitivesOffset;\n'
                          '    s32 lists = grid->indexListsOffset;\n'
                          '    s32 cells = grid->cellsOffset;\n'),
                         ('    if (header == 0) {\n    }\n',
                          '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                         ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                          '    DEBUG_PRINT("%d", cells % 4);\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top2args cells % 4': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                        ('    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n',
                         '    s32 header = grid->headerOffset;\n'
                         '    s32 prims = grid->primitivesOffset;\n'
                         '    s32 lists = grid->indexListsOffset;\n'
                         '    s32 cells = grid->cellsOffset;\n'),
                        ('    if (header == 0) {\n    }\n',
                         '    DEBUG_PRINT("%d %d", prims / (s32)sizeof(TerrainTriangle), cells % 4);\n')],
 'top+ifempty cells % 4': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                           ('    u32 header = grid->headerOffset;\n'
                            '    u32 prims = grid->primitivesOffset;\n'
                            '    u32 lists = grid->indexListsOffset;\n'
                            '    u32 cells = grid->cellsOffset;\n',
                            '    s32 header = grid->headerOffset;\n'
                            '    s32 prims = grid->primitivesOffset;\n'
                            '    s32 lists = grid->indexListsOffset;\n'
                            '    s32 cells = grid->cellsOffset;\n'),
                           ('    if (header == 0) {\n    }\n',
                            '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                           ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                            '    if (cells % 4) {\n    }\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+printend cells % 4': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                            ('    u32 header = grid->headerOffset;\n'
                             '    u32 prims = grid->primitivesOffset;\n'
                             '    u32 lists = grid->indexListsOffset;\n'
                             '    u32 cells = grid->cellsOffset;\n',
                             '    s32 header = grid->headerOffset;\n'
                             '    s32 prims = grid->primitivesOffset;\n'
                             '    s32 lists = grid->indexListsOffset;\n'
                             '    s32 cells = grid->cellsOffset;\n'),
                            ('    if (header == 0) {\n    }\n',
                             '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                            ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                             '    lbl_806908B8 = lbl_802C9968[CourseId];\n    DEBUG_PRINT("%d", cells % 4);\n')],
 'top+print cells / 68': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                          ('    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n',
                           '    s32 header = grid->headerOffset;\n'
                           '    s32 prims = grid->primitivesOffset;\n'
                           '    s32 lists = grid->indexListsOffset;\n'
                           '    s32 cells = grid->cellsOffset;\n'),
                          ('    if (header == 0) {\n    }\n',
                           '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                          ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                           '    DEBUG_PRINT("%d", cells / 68);\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top2args cells / 68': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                         ('    u32 header = grid->headerOffset;\n'
                          '    u32 prims = grid->primitivesOffset;\n'
                          '    u32 lists = grid->indexListsOffset;\n'
                          '    u32 cells = grid->cellsOffset;\n',
                          '    s32 header = grid->headerOffset;\n'
                          '    s32 prims = grid->primitivesOffset;\n'
                          '    s32 lists = grid->indexListsOffset;\n'
                          '    s32 cells = grid->cellsOffset;\n'),
                         ('    if (header == 0) {\n    }\n',
                          '    DEBUG_PRINT("%d %d", prims / (s32)sizeof(TerrainTriangle), cells / 68);\n')],
 'top+ifempty cells / 68': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                            ('    u32 header = grid->headerOffset;\n'
                             '    u32 prims = grid->primitivesOffset;\n'
                             '    u32 lists = grid->indexListsOffset;\n'
                             '    u32 cells = grid->cellsOffset;\n',
                             '    s32 header = grid->headerOffset;\n'
                             '    s32 prims = grid->primitivesOffset;\n'
                             '    s32 lists = grid->indexListsOffset;\n'
                             '    s32 cells = grid->cellsOffset;\n'),
                            ('    if (header == 0) {\n    }\n',
                             '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                            ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                             '    if (cells / 68) {\n    }\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+printend cells / 68': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                             ('    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n',
                              '    s32 header = grid->headerOffset;\n'
                              '    s32 prims = grid->primitivesOffset;\n'
                              '    s32 lists = grid->indexListsOffset;\n'
                              '    s32 cells = grid->cellsOffset;\n'),
                             ('    if (header == 0) {\n    }\n',
                              '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                             ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n    DEBUG_PRINT("%d", cells / 68);\n')],
 'top+print cells / 1000': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                            ('    u32 header = grid->headerOffset;\n'
                             '    u32 prims = grid->primitivesOffset;\n'
                             '    u32 lists = grid->indexListsOffset;\n'
                             '    u32 cells = grid->cellsOffset;\n',
                             '    s32 header = grid->headerOffset;\n'
                             '    s32 prims = grid->primitivesOffset;\n'
                             '    s32 lists = grid->indexListsOffset;\n'
                             '    s32 cells = grid->cellsOffset;\n'),
                            ('    if (header == 0) {\n    }\n',
                             '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                            ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                             '    DEBUG_PRINT("%d", cells / 1000);\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top2args cells / 1000': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                           ('    u32 header = grid->headerOffset;\n'
                            '    u32 prims = grid->primitivesOffset;\n'
                            '    u32 lists = grid->indexListsOffset;\n'
                            '    u32 cells = grid->cellsOffset;\n',
                            '    s32 header = grid->headerOffset;\n'
                            '    s32 prims = grid->primitivesOffset;\n'
                            '    s32 lists = grid->indexListsOffset;\n'
                            '    s32 cells = grid->cellsOffset;\n'),
                           ('    if (header == 0) {\n    }\n',
                            '    DEBUG_PRINT("%d %d", prims / (s32)sizeof(TerrainTriangle), cells / 1000);\n')],
 'top+ifempty cells / 1000': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                              ('    u32 header = grid->headerOffset;\n'
                               '    u32 prims = grid->primitivesOffset;\n'
                               '    u32 lists = grid->indexListsOffset;\n'
                               '    u32 cells = grid->cellsOffset;\n',
                               '    s32 header = grid->headerOffset;\n'
                               '    s32 prims = grid->primitivesOffset;\n'
                               '    s32 lists = grid->indexListsOffset;\n'
                               '    s32 cells = grid->cellsOffset;\n'),
                              ('    if (header == 0) {\n    }\n',
                               '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                              ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                               '    if (cells / 1000) {\n    }\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+printend cells / 1000': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                               ('    u32 header = grid->headerOffset;\n'
                                '    u32 prims = grid->primitivesOffset;\n'
                                '    u32 lists = grid->indexListsOffset;\n'
                                '    u32 cells = grid->cellsOffset;\n',
                                '    s32 header = grid->headerOffset;\n'
                                '    s32 prims = grid->primitivesOffset;\n'
                                '    s32 lists = grid->indexListsOffset;\n'
                                '    s32 cells = grid->cellsOffset;\n'),
                               ('    if (header == 0) {\n    }\n',
                                '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                               ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                '    lbl_806908B8 = lbl_802C9968[CourseId];\n    DEBUG_PRINT("%d", cells / 1000);\n')],
 'top+print cells >> 1': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                          ('    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n',
                           '    s32 header = grid->headerOffset;\n'
                           '    s32 prims = grid->primitivesOffset;\n'
                           '    s32 lists = grid->indexListsOffset;\n'
                           '    s32 cells = grid->cellsOffset;\n'),
                          ('    if (header == 0) {\n    }\n',
                           '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                          ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                           '    DEBUG_PRINT("%d", cells >> 1);\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top2args cells >> 1': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                         ('    u32 header = grid->headerOffset;\n'
                          '    u32 prims = grid->primitivesOffset;\n'
                          '    u32 lists = grid->indexListsOffset;\n'
                          '    u32 cells = grid->cellsOffset;\n',
                          '    s32 header = grid->headerOffset;\n'
                          '    s32 prims = grid->primitivesOffset;\n'
                          '    s32 lists = grid->indexListsOffset;\n'
                          '    s32 cells = grid->cellsOffset;\n'),
                         ('    if (header == 0) {\n    }\n',
                          '    DEBUG_PRINT("%d %d", prims / (s32)sizeof(TerrainTriangle), cells >> 1);\n')],
 'top+ifempty cells >> 1': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                            ('    u32 header = grid->headerOffset;\n'
                             '    u32 prims = grid->primitivesOffset;\n'
                             '    u32 lists = grid->indexListsOffset;\n'
                             '    u32 cells = grid->cellsOffset;\n',
                             '    s32 header = grid->headerOffset;\n'
                             '    s32 prims = grid->primitivesOffset;\n'
                             '    s32 lists = grid->indexListsOffset;\n'
                             '    s32 cells = grid->cellsOffset;\n'),
                            ('    if (header == 0) {\n    }\n',
                             '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                            ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                             '    if (cells >> 1) {\n    }\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+printend cells >> 1': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                             ('    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n',
                              '    s32 header = grid->headerOffset;\n'
                              '    s32 prims = grid->primitivesOffset;\n'
                              '    s32 lists = grid->indexListsOffset;\n'
                              '    s32 cells = grid->cellsOffset;\n'),
                             ('    if (header == 0) {\n    }\n',
                              '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                             ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n    DEBUG_PRINT("%d", cells >> 1);\n')],
 'top+print cells % 4 != 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                              ('    u32 header = grid->headerOffset;\n'
                               '    u32 prims = grid->primitivesOffset;\n'
                               '    u32 lists = grid->indexListsOffset;\n'
                               '    u32 cells = grid->cellsOffset;\n',
                               '    s32 header = grid->headerOffset;\n'
                               '    s32 prims = grid->primitivesOffset;\n'
                               '    s32 lists = grid->indexListsOffset;\n'
                               '    s32 cells = grid->cellsOffset;\n'),
                              ('    if (header == 0) {\n    }\n',
                               '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                              ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                               '    DEBUG_PRINT("%d", cells % 4 != 0);\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top2args cells % 4 != 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                             ('    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n',
                              '    s32 header = grid->headerOffset;\n'
                              '    s32 prims = grid->primitivesOffset;\n'
                              '    s32 lists = grid->indexListsOffset;\n'
                              '    s32 cells = grid->cellsOffset;\n'),
                             ('    if (header == 0) {\n    }\n',
                              '    DEBUG_PRINT("%d %d", prims / (s32)sizeof(TerrainTriangle), cells % 4 != 0);\n')],
 'top+ifempty cells % 4 != 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                ('    u32 header = grid->headerOffset;\n'
                                 '    u32 prims = grid->primitivesOffset;\n'
                                 '    u32 lists = grid->indexListsOffset;\n'
                                 '    u32 cells = grid->cellsOffset;\n',
                                 '    s32 header = grid->headerOffset;\n'
                                 '    s32 prims = grid->primitivesOffset;\n'
                                 '    s32 lists = grid->indexListsOffset;\n'
                                 '    s32 cells = grid->cellsOffset;\n'),
                                ('    if (header == 0) {\n    }\n',
                                 '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                                ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                 '    if (cells % 4 != 0) {\n    }\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+printend cells % 4 != 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                 ('    u32 header = grid->headerOffset;\n'
                                  '    u32 prims = grid->primitivesOffset;\n'
                                  '    u32 lists = grid->indexListsOffset;\n'
                                  '    u32 cells = grid->cellsOffset;\n',
                                  '    s32 header = grid->headerOffset;\n'
                                  '    s32 prims = grid->primitivesOffset;\n'
                                  '    s32 lists = grid->indexListsOffset;\n'
                                  '    s32 cells = grid->cellsOffset;\n'),
                                 ('    if (header == 0) {\n    }\n',
                                  '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                                 ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                  '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                                  '    DEBUG_PRINT("%d", cells % 4 != 0);\n')],
 'top+print cells % 4 == 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                              ('    u32 header = grid->headerOffset;\n'
                               '    u32 prims = grid->primitivesOffset;\n'
                               '    u32 lists = grid->indexListsOffset;\n'
                               '    u32 cells = grid->cellsOffset;\n',
                               '    s32 header = grid->headerOffset;\n'
                               '    s32 prims = grid->primitivesOffset;\n'
                               '    s32 lists = grid->indexListsOffset;\n'
                               '    s32 cells = grid->cellsOffset;\n'),
                              ('    if (header == 0) {\n    }\n',
                               '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                              ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                               '    DEBUG_PRINT("%d", cells % 4 == 0);\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top2args cells % 4 == 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                             ('    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n',
                              '    s32 header = grid->headerOffset;\n'
                              '    s32 prims = grid->primitivesOffset;\n'
                              '    s32 lists = grid->indexListsOffset;\n'
                              '    s32 cells = grid->cellsOffset;\n'),
                             ('    if (header == 0) {\n    }\n',
                              '    DEBUG_PRINT("%d %d", prims / (s32)sizeof(TerrainTriangle), cells % 4 == 0);\n')],
 'top+ifempty cells % 4 == 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                ('    u32 header = grid->headerOffset;\n'
                                 '    u32 prims = grid->primitivesOffset;\n'
                                 '    u32 lists = grid->indexListsOffset;\n'
                                 '    u32 cells = grid->cellsOffset;\n',
                                 '    s32 header = grid->headerOffset;\n'
                                 '    s32 prims = grid->primitivesOffset;\n'
                                 '    s32 lists = grid->indexListsOffset;\n'
                                 '    s32 cells = grid->cellsOffset;\n'),
                                ('    if (header == 0) {\n    }\n',
                                 '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                                ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                 '    if (cells % 4 == 0) {\n    }\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+printend cells % 4 == 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                 ('    u32 header = grid->headerOffset;\n'
                                  '    u32 prims = grid->primitivesOffset;\n'
                                  '    u32 lists = grid->indexListsOffset;\n'
                                  '    u32 cells = grid->cellsOffset;\n',
                                  '    s32 header = grid->headerOffset;\n'
                                  '    s32 prims = grid->primitivesOffset;\n'
                                  '    s32 lists = grid->indexListsOffset;\n'
                                  '    s32 cells = grid->cellsOffset;\n'),
                                 ('    if (header == 0) {\n    }\n',
                                  '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                                 ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                  '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                                  '    DEBUG_PRINT("%d", cells % 4 == 0);\n')],
 'top+print lists / 2': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                         ('    u32 header = grid->headerOffset;\n'
                          '    u32 prims = grid->primitivesOffset;\n'
                          '    u32 lists = grid->indexListsOffset;\n'
                          '    u32 cells = grid->cellsOffset;\n',
                          '    s32 header = grid->headerOffset;\n'
                          '    s32 prims = grid->primitivesOffset;\n'
                          '    s32 lists = grid->indexListsOffset;\n'
                          '    s32 cells = grid->cellsOffset;\n'),
                         ('    if (header == 0) {\n    }\n',
                          '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                         ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                          '    DEBUG_PRINT("%d", lists / 2);\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top2args lists / 2': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                        ('    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n',
                         '    s32 header = grid->headerOffset;\n'
                         '    s32 prims = grid->primitivesOffset;\n'
                         '    s32 lists = grid->indexListsOffset;\n'
                         '    s32 cells = grid->cellsOffset;\n'),
                        ('    if (header == 0) {\n    }\n',
                         '    DEBUG_PRINT("%d %d", prims / (s32)sizeof(TerrainTriangle), lists / 2);\n')],
 'top+ifempty lists / 2': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                           ('    u32 header = grid->headerOffset;\n'
                            '    u32 prims = grid->primitivesOffset;\n'
                            '    u32 lists = grid->indexListsOffset;\n'
                            '    u32 cells = grid->cellsOffset;\n',
                            '    s32 header = grid->headerOffset;\n'
                            '    s32 prims = grid->primitivesOffset;\n'
                            '    s32 lists = grid->indexListsOffset;\n'
                            '    s32 cells = grid->cellsOffset;\n'),
                           ('    if (header == 0) {\n    }\n',
                            '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                           ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                            '    if (lists / 2) {\n    }\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+printend lists / 2': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                            ('    u32 header = grid->headerOffset;\n'
                             '    u32 prims = grid->primitivesOffset;\n'
                             '    u32 lists = grid->indexListsOffset;\n'
                             '    u32 cells = grid->cellsOffset;\n',
                             '    s32 header = grid->headerOffset;\n'
                             '    s32 prims = grid->primitivesOffset;\n'
                             '    s32 lists = grid->indexListsOffset;\n'
                             '    s32 cells = grid->cellsOffset;\n'),
                            ('    if (header == 0) {\n    }\n',
                             '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                            ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                             '    lbl_806908B8 = lbl_802C9968[CourseId];\n    DEBUG_PRINT("%d", lists / 2);\n')],
 'top+print lists % 4': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                         ('    u32 header = grid->headerOffset;\n'
                          '    u32 prims = grid->primitivesOffset;\n'
                          '    u32 lists = grid->indexListsOffset;\n'
                          '    u32 cells = grid->cellsOffset;\n',
                          '    s32 header = grid->headerOffset;\n'
                          '    s32 prims = grid->primitivesOffset;\n'
                          '    s32 lists = grid->indexListsOffset;\n'
                          '    s32 cells = grid->cellsOffset;\n'),
                         ('    if (header == 0) {\n    }\n',
                          '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                         ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                          '    DEBUG_PRINT("%d", lists % 4);\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top2args lists % 4': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                        ('    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n',
                         '    s32 header = grid->headerOffset;\n'
                         '    s32 prims = grid->primitivesOffset;\n'
                         '    s32 lists = grid->indexListsOffset;\n'
                         '    s32 cells = grid->cellsOffset;\n'),
                        ('    if (header == 0) {\n    }\n',
                         '    DEBUG_PRINT("%d %d", prims / (s32)sizeof(TerrainTriangle), lists % 4);\n')],
 'top+ifempty lists % 4': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                           ('    u32 header = grid->headerOffset;\n'
                            '    u32 prims = grid->primitivesOffset;\n'
                            '    u32 lists = grid->indexListsOffset;\n'
                            '    u32 cells = grid->cellsOffset;\n',
                            '    s32 header = grid->headerOffset;\n'
                            '    s32 prims = grid->primitivesOffset;\n'
                            '    s32 lists = grid->indexListsOffset;\n'
                            '    s32 cells = grid->cellsOffset;\n'),
                           ('    if (header == 0) {\n    }\n',
                            '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                           ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                            '    if (lists % 4) {\n    }\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+printend lists % 4': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                            ('    u32 header = grid->headerOffset;\n'
                             '    u32 prims = grid->primitivesOffset;\n'
                             '    u32 lists = grid->indexListsOffset;\n'
                             '    u32 cells = grid->cellsOffset;\n',
                             '    s32 header = grid->headerOffset;\n'
                             '    s32 prims = grid->primitivesOffset;\n'
                             '    s32 lists = grid->indexListsOffset;\n'
                             '    s32 cells = grid->cellsOffset;\n'),
                            ('    if (header == 0) {\n    }\n',
                             '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                            ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                             '    lbl_806908B8 = lbl_802C9968[CourseId];\n    DEBUG_PRINT("%d", lists % 4);\n')],
 'top+print lists / 68': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                          ('    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n',
                           '    s32 header = grid->headerOffset;\n'
                           '    s32 prims = grid->primitivesOffset;\n'
                           '    s32 lists = grid->indexListsOffset;\n'
                           '    s32 cells = grid->cellsOffset;\n'),
                          ('    if (header == 0) {\n    }\n',
                           '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                          ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                           '    DEBUG_PRINT("%d", lists / 68);\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top2args lists / 68': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                         ('    u32 header = grid->headerOffset;\n'
                          '    u32 prims = grid->primitivesOffset;\n'
                          '    u32 lists = grid->indexListsOffset;\n'
                          '    u32 cells = grid->cellsOffset;\n',
                          '    s32 header = grid->headerOffset;\n'
                          '    s32 prims = grid->primitivesOffset;\n'
                          '    s32 lists = grid->indexListsOffset;\n'
                          '    s32 cells = grid->cellsOffset;\n'),
                         ('    if (header == 0) {\n    }\n',
                          '    DEBUG_PRINT("%d %d", prims / (s32)sizeof(TerrainTriangle), lists / 68);\n')],
 'top+ifempty lists / 68': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                            ('    u32 header = grid->headerOffset;\n'
                             '    u32 prims = grid->primitivesOffset;\n'
                             '    u32 lists = grid->indexListsOffset;\n'
                             '    u32 cells = grid->cellsOffset;\n',
                             '    s32 header = grid->headerOffset;\n'
                             '    s32 prims = grid->primitivesOffset;\n'
                             '    s32 lists = grid->indexListsOffset;\n'
                             '    s32 cells = grid->cellsOffset;\n'),
                            ('    if (header == 0) {\n    }\n',
                             '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                            ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                             '    if (lists / 68) {\n    }\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+printend lists / 68': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                             ('    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n',
                              '    s32 header = grid->headerOffset;\n'
                              '    s32 prims = grid->primitivesOffset;\n'
                              '    s32 lists = grid->indexListsOffset;\n'
                              '    s32 cells = grid->cellsOffset;\n'),
                             ('    if (header == 0) {\n    }\n',
                              '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                             ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n    DEBUG_PRINT("%d", lists / 68);\n')],
 'top+print lists / 1000': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                            ('    u32 header = grid->headerOffset;\n'
                             '    u32 prims = grid->primitivesOffset;\n'
                             '    u32 lists = grid->indexListsOffset;\n'
                             '    u32 cells = grid->cellsOffset;\n',
                             '    s32 header = grid->headerOffset;\n'
                             '    s32 prims = grid->primitivesOffset;\n'
                             '    s32 lists = grid->indexListsOffset;\n'
                             '    s32 cells = grid->cellsOffset;\n'),
                            ('    if (header == 0) {\n    }\n',
                             '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                            ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                             '    DEBUG_PRINT("%d", lists / 1000);\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top2args lists / 1000': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                           ('    u32 header = grid->headerOffset;\n'
                            '    u32 prims = grid->primitivesOffset;\n'
                            '    u32 lists = grid->indexListsOffset;\n'
                            '    u32 cells = grid->cellsOffset;\n',
                            '    s32 header = grid->headerOffset;\n'
                            '    s32 prims = grid->primitivesOffset;\n'
                            '    s32 lists = grid->indexListsOffset;\n'
                            '    s32 cells = grid->cellsOffset;\n'),
                           ('    if (header == 0) {\n    }\n',
                            '    DEBUG_PRINT("%d %d", prims / (s32)sizeof(TerrainTriangle), lists / 1000);\n')],
 'top+ifempty lists / 1000': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                              ('    u32 header = grid->headerOffset;\n'
                               '    u32 prims = grid->primitivesOffset;\n'
                               '    u32 lists = grid->indexListsOffset;\n'
                               '    u32 cells = grid->cellsOffset;\n',
                               '    s32 header = grid->headerOffset;\n'
                               '    s32 prims = grid->primitivesOffset;\n'
                               '    s32 lists = grid->indexListsOffset;\n'
                               '    s32 cells = grid->cellsOffset;\n'),
                              ('    if (header == 0) {\n    }\n',
                               '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                              ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                               '    if (lists / 1000) {\n    }\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+printend lists / 1000': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                               ('    u32 header = grid->headerOffset;\n'
                                '    u32 prims = grid->primitivesOffset;\n'
                                '    u32 lists = grid->indexListsOffset;\n'
                                '    u32 cells = grid->cellsOffset;\n',
                                '    s32 header = grid->headerOffset;\n'
                                '    s32 prims = grid->primitivesOffset;\n'
                                '    s32 lists = grid->indexListsOffset;\n'
                                '    s32 cells = grid->cellsOffset;\n'),
                               ('    if (header == 0) {\n    }\n',
                                '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                               ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                '    lbl_806908B8 = lbl_802C9968[CourseId];\n    DEBUG_PRINT("%d", lists / 1000);\n')],
 'top+print lists >> 1': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                          ('    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n',
                           '    s32 header = grid->headerOffset;\n'
                           '    s32 prims = grid->primitivesOffset;\n'
                           '    s32 lists = grid->indexListsOffset;\n'
                           '    s32 cells = grid->cellsOffset;\n'),
                          ('    if (header == 0) {\n    }\n',
                           '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                          ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                           '    DEBUG_PRINT("%d", lists >> 1);\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top2args lists >> 1': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                         ('    u32 header = grid->headerOffset;\n'
                          '    u32 prims = grid->primitivesOffset;\n'
                          '    u32 lists = grid->indexListsOffset;\n'
                          '    u32 cells = grid->cellsOffset;\n',
                          '    s32 header = grid->headerOffset;\n'
                          '    s32 prims = grid->primitivesOffset;\n'
                          '    s32 lists = grid->indexListsOffset;\n'
                          '    s32 cells = grid->cellsOffset;\n'),
                         ('    if (header == 0) {\n    }\n',
                          '    DEBUG_PRINT("%d %d", prims / (s32)sizeof(TerrainTriangle), lists >> 1);\n')],
 'top+ifempty lists >> 1': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                            ('    u32 header = grid->headerOffset;\n'
                             '    u32 prims = grid->primitivesOffset;\n'
                             '    u32 lists = grid->indexListsOffset;\n'
                             '    u32 cells = grid->cellsOffset;\n',
                             '    s32 header = grid->headerOffset;\n'
                             '    s32 prims = grid->primitivesOffset;\n'
                             '    s32 lists = grid->indexListsOffset;\n'
                             '    s32 cells = grid->cellsOffset;\n'),
                            ('    if (header == 0) {\n    }\n',
                             '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                            ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                             '    if (lists >> 1) {\n    }\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+printend lists >> 1': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                             ('    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n',
                              '    s32 header = grid->headerOffset;\n'
                              '    s32 prims = grid->primitivesOffset;\n'
                              '    s32 lists = grid->indexListsOffset;\n'
                              '    s32 cells = grid->cellsOffset;\n'),
                             ('    if (header == 0) {\n    }\n',
                              '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                             ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n    DEBUG_PRINT("%d", lists >> 1);\n')],
 'top+print lists % 4 != 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                              ('    u32 header = grid->headerOffset;\n'
                               '    u32 prims = grid->primitivesOffset;\n'
                               '    u32 lists = grid->indexListsOffset;\n'
                               '    u32 cells = grid->cellsOffset;\n',
                               '    s32 header = grid->headerOffset;\n'
                               '    s32 prims = grid->primitivesOffset;\n'
                               '    s32 lists = grid->indexListsOffset;\n'
                               '    s32 cells = grid->cellsOffset;\n'),
                              ('    if (header == 0) {\n    }\n',
                               '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                              ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                               '    DEBUG_PRINT("%d", lists % 4 != 0);\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top2args lists % 4 != 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                             ('    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n',
                              '    s32 header = grid->headerOffset;\n'
                              '    s32 prims = grid->primitivesOffset;\n'
                              '    s32 lists = grid->indexListsOffset;\n'
                              '    s32 cells = grid->cellsOffset;\n'),
                             ('    if (header == 0) {\n    }\n',
                              '    DEBUG_PRINT("%d %d", prims / (s32)sizeof(TerrainTriangle), lists % 4 != 0);\n')],
 'top+ifempty lists % 4 != 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                ('    u32 header = grid->headerOffset;\n'
                                 '    u32 prims = grid->primitivesOffset;\n'
                                 '    u32 lists = grid->indexListsOffset;\n'
                                 '    u32 cells = grid->cellsOffset;\n',
                                 '    s32 header = grid->headerOffset;\n'
                                 '    s32 prims = grid->primitivesOffset;\n'
                                 '    s32 lists = grid->indexListsOffset;\n'
                                 '    s32 cells = grid->cellsOffset;\n'),
                                ('    if (header == 0) {\n    }\n',
                                 '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                                ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                 '    if (lists % 4 != 0) {\n    }\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+printend lists % 4 != 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                 ('    u32 header = grid->headerOffset;\n'
                                  '    u32 prims = grid->primitivesOffset;\n'
                                  '    u32 lists = grid->indexListsOffset;\n'
                                  '    u32 cells = grid->cellsOffset;\n',
                                  '    s32 header = grid->headerOffset;\n'
                                  '    s32 prims = grid->primitivesOffset;\n'
                                  '    s32 lists = grid->indexListsOffset;\n'
                                  '    s32 cells = grid->cellsOffset;\n'),
                                 ('    if (header == 0) {\n    }\n',
                                  '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                                 ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                  '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                                  '    DEBUG_PRINT("%d", lists % 4 != 0);\n')],
 'top+print lists % 4 == 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                              ('    u32 header = grid->headerOffset;\n'
                               '    u32 prims = grid->primitivesOffset;\n'
                               '    u32 lists = grid->indexListsOffset;\n'
                               '    u32 cells = grid->cellsOffset;\n',
                               '    s32 header = grid->headerOffset;\n'
                               '    s32 prims = grid->primitivesOffset;\n'
                               '    s32 lists = grid->indexListsOffset;\n'
                               '    s32 cells = grid->cellsOffset;\n'),
                              ('    if (header == 0) {\n    }\n',
                               '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                              ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                               '    DEBUG_PRINT("%d", lists % 4 == 0);\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top2args lists % 4 == 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                             ('    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n',
                              '    s32 header = grid->headerOffset;\n'
                              '    s32 prims = grid->primitivesOffset;\n'
                              '    s32 lists = grid->indexListsOffset;\n'
                              '    s32 cells = grid->cellsOffset;\n'),
                             ('    if (header == 0) {\n    }\n',
                              '    DEBUG_PRINT("%d %d", prims / (s32)sizeof(TerrainTriangle), lists % 4 == 0);\n')],
 'top+ifempty lists % 4 == 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                ('    u32 header = grid->headerOffset;\n'
                                 '    u32 prims = grid->primitivesOffset;\n'
                                 '    u32 lists = grid->indexListsOffset;\n'
                                 '    u32 cells = grid->cellsOffset;\n',
                                 '    s32 header = grid->headerOffset;\n'
                                 '    s32 prims = grid->primitivesOffset;\n'
                                 '    s32 lists = grid->indexListsOffset;\n'
                                 '    s32 cells = grid->cellsOffset;\n'),
                                ('    if (header == 0) {\n    }\n',
                                 '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                                ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                 '    if (lists % 4 == 0) {\n    }\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+printend lists % 4 == 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                 ('    u32 header = grid->headerOffset;\n'
                                  '    u32 prims = grid->primitivesOffset;\n'
                                  '    u32 lists = grid->indexListsOffset;\n'
                                  '    u32 cells = grid->cellsOffset;\n',
                                  '    s32 header = grid->headerOffset;\n'
                                  '    s32 prims = grid->primitivesOffset;\n'
                                  '    s32 lists = grid->indexListsOffset;\n'
                                  '    s32 cells = grid->cellsOffset;\n'),
                                 ('    if (header == 0) {\n    }\n',
                                  '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                                 ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                  '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                                  '    DEBUG_PRINT("%d", lists % 4 == 0);\n')],
 'top+print header / 2': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                          ('    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n',
                           '    s32 header = grid->headerOffset;\n'
                           '    s32 prims = grid->primitivesOffset;\n'
                           '    s32 lists = grid->indexListsOffset;\n'
                           '    s32 cells = grid->cellsOffset;\n'),
                          ('    if (header == 0) {\n    }\n',
                           '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                          ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                           '    DEBUG_PRINT("%d", header / 2);\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top2args header / 2': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                         ('    u32 header = grid->headerOffset;\n'
                          '    u32 prims = grid->primitivesOffset;\n'
                          '    u32 lists = grid->indexListsOffset;\n'
                          '    u32 cells = grid->cellsOffset;\n',
                          '    s32 header = grid->headerOffset;\n'
                          '    s32 prims = grid->primitivesOffset;\n'
                          '    s32 lists = grid->indexListsOffset;\n'
                          '    s32 cells = grid->cellsOffset;\n'),
                         ('    if (header == 0) {\n    }\n',
                          '    DEBUG_PRINT("%d %d", prims / (s32)sizeof(TerrainTriangle), header / 2);\n')],
 'top+ifempty header / 2': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                            ('    u32 header = grid->headerOffset;\n'
                             '    u32 prims = grid->primitivesOffset;\n'
                             '    u32 lists = grid->indexListsOffset;\n'
                             '    u32 cells = grid->cellsOffset;\n',
                             '    s32 header = grid->headerOffset;\n'
                             '    s32 prims = grid->primitivesOffset;\n'
                             '    s32 lists = grid->indexListsOffset;\n'
                             '    s32 cells = grid->cellsOffset;\n'),
                            ('    if (header == 0) {\n    }\n',
                             '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                            ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                             '    if (header / 2) {\n    }\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+printend header / 2': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                             ('    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n',
                              '    s32 header = grid->headerOffset;\n'
                              '    s32 prims = grid->primitivesOffset;\n'
                              '    s32 lists = grid->indexListsOffset;\n'
                              '    s32 cells = grid->cellsOffset;\n'),
                             ('    if (header == 0) {\n    }\n',
                              '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                             ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n    DEBUG_PRINT("%d", header / 2);\n')],
 'top+print header % 4': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                          ('    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n',
                           '    s32 header = grid->headerOffset;\n'
                           '    s32 prims = grid->primitivesOffset;\n'
                           '    s32 lists = grid->indexListsOffset;\n'
                           '    s32 cells = grid->cellsOffset;\n'),
                          ('    if (header == 0) {\n    }\n',
                           '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                          ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                           '    DEBUG_PRINT("%d", header % 4);\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top2args header % 4': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                         ('    u32 header = grid->headerOffset;\n'
                          '    u32 prims = grid->primitivesOffset;\n'
                          '    u32 lists = grid->indexListsOffset;\n'
                          '    u32 cells = grid->cellsOffset;\n',
                          '    s32 header = grid->headerOffset;\n'
                          '    s32 prims = grid->primitivesOffset;\n'
                          '    s32 lists = grid->indexListsOffset;\n'
                          '    s32 cells = grid->cellsOffset;\n'),
                         ('    if (header == 0) {\n    }\n',
                          '    DEBUG_PRINT("%d %d", prims / (s32)sizeof(TerrainTriangle), header % 4);\n')],
 'top+ifempty header % 4': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                            ('    u32 header = grid->headerOffset;\n'
                             '    u32 prims = grid->primitivesOffset;\n'
                             '    u32 lists = grid->indexListsOffset;\n'
                             '    u32 cells = grid->cellsOffset;\n',
                             '    s32 header = grid->headerOffset;\n'
                             '    s32 prims = grid->primitivesOffset;\n'
                             '    s32 lists = grid->indexListsOffset;\n'
                             '    s32 cells = grid->cellsOffset;\n'),
                            ('    if (header == 0) {\n    }\n',
                             '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                            ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                             '    if (header % 4) {\n    }\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+printend header % 4': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                             ('    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n',
                              '    s32 header = grid->headerOffset;\n'
                              '    s32 prims = grid->primitivesOffset;\n'
                              '    s32 lists = grid->indexListsOffset;\n'
                              '    s32 cells = grid->cellsOffset;\n'),
                             ('    if (header == 0) {\n    }\n',
                              '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                             ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n    DEBUG_PRINT("%d", header % 4);\n')],
 'top+print header / 68': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                           ('    u32 header = grid->headerOffset;\n'
                            '    u32 prims = grid->primitivesOffset;\n'
                            '    u32 lists = grid->indexListsOffset;\n'
                            '    u32 cells = grid->cellsOffset;\n',
                            '    s32 header = grid->headerOffset;\n'
                            '    s32 prims = grid->primitivesOffset;\n'
                            '    s32 lists = grid->indexListsOffset;\n'
                            '    s32 cells = grid->cellsOffset;\n'),
                           ('    if (header == 0) {\n    }\n',
                            '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                           ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                            '    DEBUG_PRINT("%d", header / 68);\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top2args header / 68': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                          ('    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n',
                           '    s32 header = grid->headerOffset;\n'
                           '    s32 prims = grid->primitivesOffset;\n'
                           '    s32 lists = grid->indexListsOffset;\n'
                           '    s32 cells = grid->cellsOffset;\n'),
                          ('    if (header == 0) {\n    }\n',
                           '    DEBUG_PRINT("%d %d", prims / (s32)sizeof(TerrainTriangle), header / 68);\n')],
 'top+ifempty header / 68': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                             ('    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n',
                              '    s32 header = grid->headerOffset;\n'
                              '    s32 prims = grid->primitivesOffset;\n'
                              '    s32 lists = grid->indexListsOffset;\n'
                              '    s32 cells = grid->cellsOffset;\n'),
                             ('    if (header == 0) {\n    }\n',
                              '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                             ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                              '    if (header / 68) {\n    }\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+printend header / 68': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                              ('    u32 header = grid->headerOffset;\n'
                               '    u32 prims = grid->primitivesOffset;\n'
                               '    u32 lists = grid->indexListsOffset;\n'
                               '    u32 cells = grid->cellsOffset;\n',
                               '    s32 header = grid->headerOffset;\n'
                               '    s32 prims = grid->primitivesOffset;\n'
                               '    s32 lists = grid->indexListsOffset;\n'
                               '    s32 cells = grid->cellsOffset;\n'),
                              ('    if (header == 0) {\n    }\n',
                               '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                              ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                               '    lbl_806908B8 = lbl_802C9968[CourseId];\n    DEBUG_PRINT("%d", header / 68);\n')],
 'top+print header / 1000': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                             ('    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n',
                              '    s32 header = grid->headerOffset;\n'
                              '    s32 prims = grid->primitivesOffset;\n'
                              '    s32 lists = grid->indexListsOffset;\n'
                              '    s32 cells = grid->cellsOffset;\n'),
                             ('    if (header == 0) {\n    }\n',
                              '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                             ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                              '    DEBUG_PRINT("%d", header / 1000);\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top2args header / 1000': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                            ('    u32 header = grid->headerOffset;\n'
                             '    u32 prims = grid->primitivesOffset;\n'
                             '    u32 lists = grid->indexListsOffset;\n'
                             '    u32 cells = grid->cellsOffset;\n',
                             '    s32 header = grid->headerOffset;\n'
                             '    s32 prims = grid->primitivesOffset;\n'
                             '    s32 lists = grid->indexListsOffset;\n'
                             '    s32 cells = grid->cellsOffset;\n'),
                            ('    if (header == 0) {\n    }\n',
                             '    DEBUG_PRINT("%d %d", prims / (s32)sizeof(TerrainTriangle), header / 1000);\n')],
 'top+ifempty header / 1000': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                               ('    u32 header = grid->headerOffset;\n'
                                '    u32 prims = grid->primitivesOffset;\n'
                                '    u32 lists = grid->indexListsOffset;\n'
                                '    u32 cells = grid->cellsOffset;\n',
                                '    s32 header = grid->headerOffset;\n'
                                '    s32 prims = grid->primitivesOffset;\n'
                                '    s32 lists = grid->indexListsOffset;\n'
                                '    s32 cells = grid->cellsOffset;\n'),
                               ('    if (header == 0) {\n    }\n',
                                '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                               ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                '    if (header / 1000) {\n    }\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+printend header / 1000': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                ('    u32 header = grid->headerOffset;\n'
                                 '    u32 prims = grid->primitivesOffset;\n'
                                 '    u32 lists = grid->indexListsOffset;\n'
                                 '    u32 cells = grid->cellsOffset;\n',
                                 '    s32 header = grid->headerOffset;\n'
                                 '    s32 prims = grid->primitivesOffset;\n'
                                 '    s32 lists = grid->indexListsOffset;\n'
                                 '    s32 cells = grid->cellsOffset;\n'),
                                ('    if (header == 0) {\n    }\n',
                                 '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                                ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                 '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                                 '    DEBUG_PRINT("%d", header / 1000);\n')],
 'top+print header >> 1': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                           ('    u32 header = grid->headerOffset;\n'
                            '    u32 prims = grid->primitivesOffset;\n'
                            '    u32 lists = grid->indexListsOffset;\n'
                            '    u32 cells = grid->cellsOffset;\n',
                            '    s32 header = grid->headerOffset;\n'
                            '    s32 prims = grid->primitivesOffset;\n'
                            '    s32 lists = grid->indexListsOffset;\n'
                            '    s32 cells = grid->cellsOffset;\n'),
                           ('    if (header == 0) {\n    }\n',
                            '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                           ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                            '    DEBUG_PRINT("%d", header >> 1);\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top2args header >> 1': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                          ('    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n',
                           '    s32 header = grid->headerOffset;\n'
                           '    s32 prims = grid->primitivesOffset;\n'
                           '    s32 lists = grid->indexListsOffset;\n'
                           '    s32 cells = grid->cellsOffset;\n'),
                          ('    if (header == 0) {\n    }\n',
                           '    DEBUG_PRINT("%d %d", prims / (s32)sizeof(TerrainTriangle), header >> 1);\n')],
 'top+ifempty header >> 1': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                             ('    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n',
                              '    s32 header = grid->headerOffset;\n'
                              '    s32 prims = grid->primitivesOffset;\n'
                              '    s32 lists = grid->indexListsOffset;\n'
                              '    s32 cells = grid->cellsOffset;\n'),
                             ('    if (header == 0) {\n    }\n',
                              '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                             ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                              '    if (header >> 1) {\n    }\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+printend header >> 1': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                              ('    u32 header = grid->headerOffset;\n'
                               '    u32 prims = grid->primitivesOffset;\n'
                               '    u32 lists = grid->indexListsOffset;\n'
                               '    u32 cells = grid->cellsOffset;\n',
                               '    s32 header = grid->headerOffset;\n'
                               '    s32 prims = grid->primitivesOffset;\n'
                               '    s32 lists = grid->indexListsOffset;\n'
                               '    s32 cells = grid->cellsOffset;\n'),
                              ('    if (header == 0) {\n    }\n',
                               '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                              ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                               '    lbl_806908B8 = lbl_802C9968[CourseId];\n    DEBUG_PRINT("%d", header >> 1);\n')],
 'top+print header % 4 != 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                               ('    u32 header = grid->headerOffset;\n'
                                '    u32 prims = grid->primitivesOffset;\n'
                                '    u32 lists = grid->indexListsOffset;\n'
                                '    u32 cells = grid->cellsOffset;\n',
                                '    s32 header = grid->headerOffset;\n'
                                '    s32 prims = grid->primitivesOffset;\n'
                                '    s32 lists = grid->indexListsOffset;\n'
                                '    s32 cells = grid->cellsOffset;\n'),
                               ('    if (header == 0) {\n    }\n',
                                '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                               ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                '    DEBUG_PRINT("%d", header % 4 != 0);\n'
                                '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top2args header % 4 != 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                              ('    u32 header = grid->headerOffset;\n'
                               '    u32 prims = grid->primitivesOffset;\n'
                               '    u32 lists = grid->indexListsOffset;\n'
                               '    u32 cells = grid->cellsOffset;\n',
                               '    s32 header = grid->headerOffset;\n'
                               '    s32 prims = grid->primitivesOffset;\n'
                               '    s32 lists = grid->indexListsOffset;\n'
                               '    s32 cells = grid->cellsOffset;\n'),
                              ('    if (header == 0) {\n    }\n',
                               '    DEBUG_PRINT("%d %d", prims / (s32)sizeof(TerrainTriangle), header % 4 != 0);\n')],
 'top+ifempty header % 4 != 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                 ('    u32 header = grid->headerOffset;\n'
                                  '    u32 prims = grid->primitivesOffset;\n'
                                  '    u32 lists = grid->indexListsOffset;\n'
                                  '    u32 cells = grid->cellsOffset;\n',
                                  '    s32 header = grid->headerOffset;\n'
                                  '    s32 prims = grid->primitivesOffset;\n'
                                  '    s32 lists = grid->indexListsOffset;\n'
                                  '    s32 cells = grid->cellsOffset;\n'),
                                 ('    if (header == 0) {\n    }\n',
                                  '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                                 ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                  '    if (header % 4 != 0) {\n    }\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+printend header % 4 != 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                  ('    u32 header = grid->headerOffset;\n'
                                   '    u32 prims = grid->primitivesOffset;\n'
                                   '    u32 lists = grid->indexListsOffset;\n'
                                   '    u32 cells = grid->cellsOffset;\n',
                                   '    s32 header = grid->headerOffset;\n'
                                   '    s32 prims = grid->primitivesOffset;\n'
                                   '    s32 lists = grid->indexListsOffset;\n'
                                   '    s32 cells = grid->cellsOffset;\n'),
                                  ('    if (header == 0) {\n    }\n',
                                   '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                                  ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                                   '    DEBUG_PRINT("%d", header % 4 != 0);\n')],
 'top+print header % 4 == 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                               ('    u32 header = grid->headerOffset;\n'
                                '    u32 prims = grid->primitivesOffset;\n'
                                '    u32 lists = grid->indexListsOffset;\n'
                                '    u32 cells = grid->cellsOffset;\n',
                                '    s32 header = grid->headerOffset;\n'
                                '    s32 prims = grid->primitivesOffset;\n'
                                '    s32 lists = grid->indexListsOffset;\n'
                                '    s32 cells = grid->cellsOffset;\n'),
                               ('    if (header == 0) {\n    }\n',
                                '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                               ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                '    DEBUG_PRINT("%d", header % 4 == 0);\n'
                                '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top2args header % 4 == 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                              ('    u32 header = grid->headerOffset;\n'
                               '    u32 prims = grid->primitivesOffset;\n'
                               '    u32 lists = grid->indexListsOffset;\n'
                               '    u32 cells = grid->cellsOffset;\n',
                               '    s32 header = grid->headerOffset;\n'
                               '    s32 prims = grid->primitivesOffset;\n'
                               '    s32 lists = grid->indexListsOffset;\n'
                               '    s32 cells = grid->cellsOffset;\n'),
                              ('    if (header == 0) {\n    }\n',
                               '    DEBUG_PRINT("%d %d", prims / (s32)sizeof(TerrainTriangle), header % 4 == 0);\n')],
 'top+ifempty header % 4 == 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                 ('    u32 header = grid->headerOffset;\n'
                                  '    u32 prims = grid->primitivesOffset;\n'
                                  '    u32 lists = grid->indexListsOffset;\n'
                                  '    u32 cells = grid->cellsOffset;\n',
                                  '    s32 header = grid->headerOffset;\n'
                                  '    s32 prims = grid->primitivesOffset;\n'
                                  '    s32 lists = grid->indexListsOffset;\n'
                                  '    s32 cells = grid->cellsOffset;\n'),
                                 ('    if (header == 0) {\n    }\n',
                                  '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                                 ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                  '    if (header % 4 == 0) {\n    }\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+printend header % 4 == 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                  ('    u32 header = grid->headerOffset;\n'
                                   '    u32 prims = grid->primitivesOffset;\n'
                                   '    u32 lists = grid->indexListsOffset;\n'
                                   '    u32 cells = grid->cellsOffset;\n',
                                   '    s32 header = grid->headerOffset;\n'
                                   '    s32 prims = grid->primitivesOffset;\n'
                                   '    s32 lists = grid->indexListsOffset;\n'
                                   '    s32 cells = grid->cellsOffset;\n'),
                                  ('    if (header == 0) {\n    }\n',
                                   '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                                  ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                                   '    DEBUG_PRINT("%d", header % 4 == 0);\n')],
 'top+print CourseId / 2': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                            ('    u32 header = grid->headerOffset;\n'
                             '    u32 prims = grid->primitivesOffset;\n'
                             '    u32 lists = grid->indexListsOffset;\n'
                             '    u32 cells = grid->cellsOffset;\n',
                             '    s32 header = grid->headerOffset;\n'
                             '    s32 prims = grid->primitivesOffset;\n'
                             '    s32 lists = grid->indexListsOffset;\n'
                             '    s32 cells = grid->cellsOffset;\n'),
                            ('    if (header == 0) {\n    }\n',
                             '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                            ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                             '    DEBUG_PRINT("%d", CourseId / 2);\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top2args CourseId / 2': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                           ('    u32 header = grid->headerOffset;\n'
                            '    u32 prims = grid->primitivesOffset;\n'
                            '    u32 lists = grid->indexListsOffset;\n'
                            '    u32 cells = grid->cellsOffset;\n',
                            '    s32 header = grid->headerOffset;\n'
                            '    s32 prims = grid->primitivesOffset;\n'
                            '    s32 lists = grid->indexListsOffset;\n'
                            '    s32 cells = grid->cellsOffset;\n'),
                           ('    if (header == 0) {\n    }\n',
                            '    DEBUG_PRINT("%d %d", prims / (s32)sizeof(TerrainTriangle), CourseId / 2);\n')],
 'top+ifempty CourseId / 2': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                              ('    u32 header = grid->headerOffset;\n'
                               '    u32 prims = grid->primitivesOffset;\n'
                               '    u32 lists = grid->indexListsOffset;\n'
                               '    u32 cells = grid->cellsOffset;\n',
                               '    s32 header = grid->headerOffset;\n'
                               '    s32 prims = grid->primitivesOffset;\n'
                               '    s32 lists = grid->indexListsOffset;\n'
                               '    s32 cells = grid->cellsOffset;\n'),
                              ('    if (header == 0) {\n    }\n',
                               '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                              ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                               '    if (CourseId / 2) {\n    }\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+printend CourseId / 2': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                               ('    u32 header = grid->headerOffset;\n'
                                '    u32 prims = grid->primitivesOffset;\n'
                                '    u32 lists = grid->indexListsOffset;\n'
                                '    u32 cells = grid->cellsOffset;\n',
                                '    s32 header = grid->headerOffset;\n'
                                '    s32 prims = grid->primitivesOffset;\n'
                                '    s32 lists = grid->indexListsOffset;\n'
                                '    s32 cells = grid->cellsOffset;\n'),
                               ('    if (header == 0) {\n    }\n',
                                '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                               ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                '    lbl_806908B8 = lbl_802C9968[CourseId];\n    DEBUG_PRINT("%d", CourseId / 2);\n')],
 'top+print CourseId % 4': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                            ('    u32 header = grid->headerOffset;\n'
                             '    u32 prims = grid->primitivesOffset;\n'
                             '    u32 lists = grid->indexListsOffset;\n'
                             '    u32 cells = grid->cellsOffset;\n',
                             '    s32 header = grid->headerOffset;\n'
                             '    s32 prims = grid->primitivesOffset;\n'
                             '    s32 lists = grid->indexListsOffset;\n'
                             '    s32 cells = grid->cellsOffset;\n'),
                            ('    if (header == 0) {\n    }\n',
                             '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                            ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                             '    DEBUG_PRINT("%d", CourseId % 4);\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top2args CourseId % 4': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                           ('    u32 header = grid->headerOffset;\n'
                            '    u32 prims = grid->primitivesOffset;\n'
                            '    u32 lists = grid->indexListsOffset;\n'
                            '    u32 cells = grid->cellsOffset;\n',
                            '    s32 header = grid->headerOffset;\n'
                            '    s32 prims = grid->primitivesOffset;\n'
                            '    s32 lists = grid->indexListsOffset;\n'
                            '    s32 cells = grid->cellsOffset;\n'),
                           ('    if (header == 0) {\n    }\n',
                            '    DEBUG_PRINT("%d %d", prims / (s32)sizeof(TerrainTriangle), CourseId % 4);\n')],
 'top+ifempty CourseId % 4': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                              ('    u32 header = grid->headerOffset;\n'
                               '    u32 prims = grid->primitivesOffset;\n'
                               '    u32 lists = grid->indexListsOffset;\n'
                               '    u32 cells = grid->cellsOffset;\n',
                               '    s32 header = grid->headerOffset;\n'
                               '    s32 prims = grid->primitivesOffset;\n'
                               '    s32 lists = grid->indexListsOffset;\n'
                               '    s32 cells = grid->cellsOffset;\n'),
                              ('    if (header == 0) {\n    }\n',
                               '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                              ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                               '    if (CourseId % 4) {\n    }\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+printend CourseId % 4': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                               ('    u32 header = grid->headerOffset;\n'
                                '    u32 prims = grid->primitivesOffset;\n'
                                '    u32 lists = grid->indexListsOffset;\n'
                                '    u32 cells = grid->cellsOffset;\n',
                                '    s32 header = grid->headerOffset;\n'
                                '    s32 prims = grid->primitivesOffset;\n'
                                '    s32 lists = grid->indexListsOffset;\n'
                                '    s32 cells = grid->cellsOffset;\n'),
                               ('    if (header == 0) {\n    }\n',
                                '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                               ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                '    lbl_806908B8 = lbl_802C9968[CourseId];\n    DEBUG_PRINT("%d", CourseId % 4);\n')],
 'top+print CourseId / 68': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                             ('    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n',
                              '    s32 header = grid->headerOffset;\n'
                              '    s32 prims = grid->primitivesOffset;\n'
                              '    s32 lists = grid->indexListsOffset;\n'
                              '    s32 cells = grid->cellsOffset;\n'),
                             ('    if (header == 0) {\n    }\n',
                              '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                             ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                              '    DEBUG_PRINT("%d", CourseId / 68);\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top2args CourseId / 68': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                            ('    u32 header = grid->headerOffset;\n'
                             '    u32 prims = grid->primitivesOffset;\n'
                             '    u32 lists = grid->indexListsOffset;\n'
                             '    u32 cells = grid->cellsOffset;\n',
                             '    s32 header = grid->headerOffset;\n'
                             '    s32 prims = grid->primitivesOffset;\n'
                             '    s32 lists = grid->indexListsOffset;\n'
                             '    s32 cells = grid->cellsOffset;\n'),
                            ('    if (header == 0) {\n    }\n',
                             '    DEBUG_PRINT("%d %d", prims / (s32)sizeof(TerrainTriangle), CourseId / 68);\n')],
 'top+ifempty CourseId / 68': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                               ('    u32 header = grid->headerOffset;\n'
                                '    u32 prims = grid->primitivesOffset;\n'
                                '    u32 lists = grid->indexListsOffset;\n'
                                '    u32 cells = grid->cellsOffset;\n',
                                '    s32 header = grid->headerOffset;\n'
                                '    s32 prims = grid->primitivesOffset;\n'
                                '    s32 lists = grid->indexListsOffset;\n'
                                '    s32 cells = grid->cellsOffset;\n'),
                               ('    if (header == 0) {\n    }\n',
                                '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                               ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                '    if (CourseId / 68) {\n    }\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+printend CourseId / 68': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                ('    u32 header = grid->headerOffset;\n'
                                 '    u32 prims = grid->primitivesOffset;\n'
                                 '    u32 lists = grid->indexListsOffset;\n'
                                 '    u32 cells = grid->cellsOffset;\n',
                                 '    s32 header = grid->headerOffset;\n'
                                 '    s32 prims = grid->primitivesOffset;\n'
                                 '    s32 lists = grid->indexListsOffset;\n'
                                 '    s32 cells = grid->cellsOffset;\n'),
                                ('    if (header == 0) {\n    }\n',
                                 '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                                ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                 '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                                 '    DEBUG_PRINT("%d", CourseId / 68);\n')],
 'top+print CourseId / 1000': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                               ('    u32 header = grid->headerOffset;\n'
                                '    u32 prims = grid->primitivesOffset;\n'
                                '    u32 lists = grid->indexListsOffset;\n'
                                '    u32 cells = grid->cellsOffset;\n',
                                '    s32 header = grid->headerOffset;\n'
                                '    s32 prims = grid->primitivesOffset;\n'
                                '    s32 lists = grid->indexListsOffset;\n'
                                '    s32 cells = grid->cellsOffset;\n'),
                               ('    if (header == 0) {\n    }\n',
                                '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                               ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                '    DEBUG_PRINT("%d", CourseId / 1000);\n'
                                '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top2args CourseId / 1000': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                              ('    u32 header = grid->headerOffset;\n'
                               '    u32 prims = grid->primitivesOffset;\n'
                               '    u32 lists = grid->indexListsOffset;\n'
                               '    u32 cells = grid->cellsOffset;\n',
                               '    s32 header = grid->headerOffset;\n'
                               '    s32 prims = grid->primitivesOffset;\n'
                               '    s32 lists = grid->indexListsOffset;\n'
                               '    s32 cells = grid->cellsOffset;\n'),
                              ('    if (header == 0) {\n    }\n',
                               '    DEBUG_PRINT("%d %d", prims / (s32)sizeof(TerrainTriangle), CourseId / 1000);\n')],
 'top+ifempty CourseId / 1000': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                 ('    u32 header = grid->headerOffset;\n'
                                  '    u32 prims = grid->primitivesOffset;\n'
                                  '    u32 lists = grid->indexListsOffset;\n'
                                  '    u32 cells = grid->cellsOffset;\n',
                                  '    s32 header = grid->headerOffset;\n'
                                  '    s32 prims = grid->primitivesOffset;\n'
                                  '    s32 lists = grid->indexListsOffset;\n'
                                  '    s32 cells = grid->cellsOffset;\n'),
                                 ('    if (header == 0) {\n    }\n',
                                  '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                                 ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                  '    if (CourseId / 1000) {\n    }\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+printend CourseId / 1000': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                  ('    u32 header = grid->headerOffset;\n'
                                   '    u32 prims = grid->primitivesOffset;\n'
                                   '    u32 lists = grid->indexListsOffset;\n'
                                   '    u32 cells = grid->cellsOffset;\n',
                                   '    s32 header = grid->headerOffset;\n'
                                   '    s32 prims = grid->primitivesOffset;\n'
                                   '    s32 lists = grid->indexListsOffset;\n'
                                   '    s32 cells = grid->cellsOffset;\n'),
                                  ('    if (header == 0) {\n    }\n',
                                   '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                                  ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                                   '    DEBUG_PRINT("%d", CourseId / 1000);\n')],
 'top+print CourseId >> 1': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                             ('    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n',
                              '    s32 header = grid->headerOffset;\n'
                              '    s32 prims = grid->primitivesOffset;\n'
                              '    s32 lists = grid->indexListsOffset;\n'
                              '    s32 cells = grid->cellsOffset;\n'),
                             ('    if (header == 0) {\n    }\n',
                              '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                             ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                              '    DEBUG_PRINT("%d", CourseId >> 1);\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top2args CourseId >> 1': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                            ('    u32 header = grid->headerOffset;\n'
                             '    u32 prims = grid->primitivesOffset;\n'
                             '    u32 lists = grid->indexListsOffset;\n'
                             '    u32 cells = grid->cellsOffset;\n',
                             '    s32 header = grid->headerOffset;\n'
                             '    s32 prims = grid->primitivesOffset;\n'
                             '    s32 lists = grid->indexListsOffset;\n'
                             '    s32 cells = grid->cellsOffset;\n'),
                            ('    if (header == 0) {\n    }\n',
                             '    DEBUG_PRINT("%d %d", prims / (s32)sizeof(TerrainTriangle), CourseId >> 1);\n')],
 'top+ifempty CourseId >> 1': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                               ('    u32 header = grid->headerOffset;\n'
                                '    u32 prims = grid->primitivesOffset;\n'
                                '    u32 lists = grid->indexListsOffset;\n'
                                '    u32 cells = grid->cellsOffset;\n',
                                '    s32 header = grid->headerOffset;\n'
                                '    s32 prims = grid->primitivesOffset;\n'
                                '    s32 lists = grid->indexListsOffset;\n'
                                '    s32 cells = grid->cellsOffset;\n'),
                               ('    if (header == 0) {\n    }\n',
                                '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                               ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                '    if (CourseId >> 1) {\n    }\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+printend CourseId >> 1': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                ('    u32 header = grid->headerOffset;\n'
                                 '    u32 prims = grid->primitivesOffset;\n'
                                 '    u32 lists = grid->indexListsOffset;\n'
                                 '    u32 cells = grid->cellsOffset;\n',
                                 '    s32 header = grid->headerOffset;\n'
                                 '    s32 prims = grid->primitivesOffset;\n'
                                 '    s32 lists = grid->indexListsOffset;\n'
                                 '    s32 cells = grid->cellsOffset;\n'),
                                ('    if (header == 0) {\n    }\n',
                                 '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                                ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                 '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                                 '    DEBUG_PRINT("%d", CourseId >> 1);\n')],
 'top+print CourseId % 4 != 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                 ('    u32 header = grid->headerOffset;\n'
                                  '    u32 prims = grid->primitivesOffset;\n'
                                  '    u32 lists = grid->indexListsOffset;\n'
                                  '    u32 cells = grid->cellsOffset;\n',
                                  '    s32 header = grid->headerOffset;\n'
                                  '    s32 prims = grid->primitivesOffset;\n'
                                  '    s32 lists = grid->indexListsOffset;\n'
                                  '    s32 cells = grid->cellsOffset;\n'),
                                 ('    if (header == 0) {\n    }\n',
                                  '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                                 ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                  '    DEBUG_PRINT("%d", CourseId % 4 != 0);\n'
                                  '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top2args CourseId % 4 != 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                ('    u32 header = grid->headerOffset;\n'
                                 '    u32 prims = grid->primitivesOffset;\n'
                                 '    u32 lists = grid->indexListsOffset;\n'
                                 '    u32 cells = grid->cellsOffset;\n',
                                 '    s32 header = grid->headerOffset;\n'
                                 '    s32 prims = grid->primitivesOffset;\n'
                                 '    s32 lists = grid->indexListsOffset;\n'
                                 '    s32 cells = grid->cellsOffset;\n'),
                                ('    if (header == 0) {\n    }\n',
                                 '    DEBUG_PRINT("%d %d", prims / (s32)sizeof(TerrainTriangle), CourseId % 4 != '
                                 '0);\n')],
 'top+ifempty CourseId % 4 != 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                   ('    u32 header = grid->headerOffset;\n'
                                    '    u32 prims = grid->primitivesOffset;\n'
                                    '    u32 lists = grid->indexListsOffset;\n'
                                    '    u32 cells = grid->cellsOffset;\n',
                                    '    s32 header = grid->headerOffset;\n'
                                    '    s32 prims = grid->primitivesOffset;\n'
                                    '    s32 lists = grid->indexListsOffset;\n'
                                    '    s32 cells = grid->cellsOffset;\n'),
                                   ('    if (header == 0) {\n    }\n',
                                    '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                                   ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                    '    if (CourseId % 4 != 0) {\n'
                                    '    }\n'
                                    '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+printend CourseId % 4 != 0': [('#include <wr/macros.h>\n',
                                     '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                    ('    u32 header = grid->headerOffset;\n'
                                     '    u32 prims = grid->primitivesOffset;\n'
                                     '    u32 lists = grid->indexListsOffset;\n'
                                     '    u32 cells = grid->cellsOffset;\n',
                                     '    s32 header = grid->headerOffset;\n'
                                     '    s32 prims = grid->primitivesOffset;\n'
                                     '    s32 lists = grid->indexListsOffset;\n'
                                     '    s32 cells = grid->cellsOffset;\n'),
                                    ('    if (header == 0) {\n    }\n',
                                     '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                                    ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                     '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                                     '    DEBUG_PRINT("%d", CourseId % 4 != 0);\n')],
 'top+print CourseId % 4 == 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                 ('    u32 header = grid->headerOffset;\n'
                                  '    u32 prims = grid->primitivesOffset;\n'
                                  '    u32 lists = grid->indexListsOffset;\n'
                                  '    u32 cells = grid->cellsOffset;\n',
                                  '    s32 header = grid->headerOffset;\n'
                                  '    s32 prims = grid->primitivesOffset;\n'
                                  '    s32 lists = grid->indexListsOffset;\n'
                                  '    s32 cells = grid->cellsOffset;\n'),
                                 ('    if (header == 0) {\n    }\n',
                                  '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                                 ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                  '    DEBUG_PRINT("%d", CourseId % 4 == 0);\n'
                                  '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top2args CourseId % 4 == 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                ('    u32 header = grid->headerOffset;\n'
                                 '    u32 prims = grid->primitivesOffset;\n'
                                 '    u32 lists = grid->indexListsOffset;\n'
                                 '    u32 cells = grid->cellsOffset;\n',
                                 '    s32 header = grid->headerOffset;\n'
                                 '    s32 prims = grid->primitivesOffset;\n'
                                 '    s32 lists = grid->indexListsOffset;\n'
                                 '    s32 cells = grid->cellsOffset;\n'),
                                ('    if (header == 0) {\n    }\n',
                                 '    DEBUG_PRINT("%d %d", prims / (s32)sizeof(TerrainTriangle), CourseId % 4 == '
                                 '0);\n')],
 'top+ifempty CourseId % 4 == 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                   ('    u32 header = grid->headerOffset;\n'
                                    '    u32 prims = grid->primitivesOffset;\n'
                                    '    u32 lists = grid->indexListsOffset;\n'
                                    '    u32 cells = grid->cellsOffset;\n',
                                    '    s32 header = grid->headerOffset;\n'
                                    '    s32 prims = grid->primitivesOffset;\n'
                                    '    s32 lists = grid->indexListsOffset;\n'
                                    '    s32 cells = grid->cellsOffset;\n'),
                                   ('    if (header == 0) {\n    }\n',
                                    '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                                   ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                    '    if (CourseId % 4 == 0) {\n'
                                    '    }\n'
                                    '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+printend CourseId % 4 == 0': [('#include <wr/macros.h>\n',
                                     '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                    ('    u32 header = grid->headerOffset;\n'
                                     '    u32 prims = grid->primitivesOffset;\n'
                                     '    u32 lists = grid->indexListsOffset;\n'
                                     '    u32 cells = grid->cellsOffset;\n',
                                     '    s32 header = grid->headerOffset;\n'
                                     '    s32 prims = grid->primitivesOffset;\n'
                                     '    s32 lists = grid->indexListsOffset;\n'
                                     '    s32 cells = grid->cellsOffset;\n'),
                                    ('    if (header == 0) {\n    }\n',
                                     '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                                    ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                     '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                                     '    DEBUG_PRINT("%d", CourseId % 4 == 0);\n')],
 'top+print (lists - prims) / (s32)sizeof(TerrainTriangle)': [('#include <wr/macros.h>\n',
                                                               '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                                              ('    u32 header = grid->headerOffset;\n'
                                                               '    u32 prims = grid->primitivesOffset;\n'
                                                               '    u32 lists = grid->indexListsOffset;\n'
                                                               '    u32 cells = grid->cellsOffset;\n',
                                                               '    s32 header = grid->headerOffset;\n'
                                                               '    s32 prims = grid->primitivesOffset;\n'
                                                               '    s32 lists = grid->indexListsOffset;\n'
                                                               '    s32 cells = grid->cellsOffset;\n'),
                                                              ('    if (header == 0) {\n    }\n',
                                                               '    DEBUG_PRINT("%d triangles", prims / '
                                                               '(s32)sizeof(TerrainTriangle));\n'),
                                                              ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                                               '    DEBUG_PRINT("%d", (lists - prims) / '
                                                               '(s32)sizeof(TerrainTriangle));\n'
                                                               '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top2args (lists - prims) / (s32)sizeof(TerrainTriangle)': [('#include <wr/macros.h>\n',
                                                              '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                                             ('    u32 header = grid->headerOffset;\n'
                                                              '    u32 prims = grid->primitivesOffset;\n'
                                                              '    u32 lists = grid->indexListsOffset;\n'
                                                              '    u32 cells = grid->cellsOffset;\n',
                                                              '    s32 header = grid->headerOffset;\n'
                                                              '    s32 prims = grid->primitivesOffset;\n'
                                                              '    s32 lists = grid->indexListsOffset;\n'
                                                              '    s32 cells = grid->cellsOffset;\n'),
                                                             ('    if (header == 0) {\n    }\n',
                                                              '    DEBUG_PRINT("%d %d", prims / '
                                                              '(s32)sizeof(TerrainTriangle), (lists - prims) / '
                                                              '(s32)sizeof(TerrainTriangle));\n')],
 'top+ifempty (lists - prims) / (s32)sizeof(TerrainTriangle)': [('#include <wr/macros.h>\n',
                                                                 '#include <wr/macros.h>\n'
                                                                 '#include <wr/debugprint.h>\n'),
                                                                ('    u32 header = grid->headerOffset;\n'
                                                                 '    u32 prims = grid->primitivesOffset;\n'
                                                                 '    u32 lists = grid->indexListsOffset;\n'
                                                                 '    u32 cells = grid->cellsOffset;\n',
                                                                 '    s32 header = grid->headerOffset;\n'
                                                                 '    s32 prims = grid->primitivesOffset;\n'
                                                                 '    s32 lists = grid->indexListsOffset;\n'
                                                                 '    s32 cells = grid->cellsOffset;\n'),
                                                                ('    if (header == 0) {\n    }\n',
                                                                 '    DEBUG_PRINT("%d triangles", prims / '
                                                                 '(s32)sizeof(TerrainTriangle));\n'),
                                                                ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                                                 '    if ((lists - prims) / '
                                                                 '(s32)sizeof(TerrainTriangle)) {\n'
                                                                 '    }\n'
                                                                 '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+printend (lists - prims) / (s32)sizeof(TerrainTriangle)': [('#include <wr/macros.h>\n',
                                                                  '#include <wr/macros.h>\n'
                                                                  '#include <wr/debugprint.h>\n'),
                                                                 ('    u32 header = grid->headerOffset;\n'
                                                                  '    u32 prims = grid->primitivesOffset;\n'
                                                                  '    u32 lists = grid->indexListsOffset;\n'
                                                                  '    u32 cells = grid->cellsOffset;\n',
                                                                  '    s32 header = grid->headerOffset;\n'
                                                                  '    s32 prims = grid->primitivesOffset;\n'
                                                                  '    s32 lists = grid->indexListsOffset;\n'
                                                                  '    s32 cells = grid->cellsOffset;\n'),
                                                                 ('    if (header == 0) {\n    }\n',
                                                                  '    DEBUG_PRINT("%d triangles", prims / '
                                                                  '(s32)sizeof(TerrainTriangle));\n'),
                                                                 ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                                                  '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                                                                  '    DEBUG_PRINT("%d", (lists - prims) / '
                                                                  '(s32)sizeof(TerrainTriangle));\n')],
 'top+print (cells - lists) / 2': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                   ('    u32 header = grid->headerOffset;\n'
                                    '    u32 prims = grid->primitivesOffset;\n'
                                    '    u32 lists = grid->indexListsOffset;\n'
                                    '    u32 cells = grid->cellsOffset;\n',
                                    '    s32 header = grid->headerOffset;\n'
                                    '    s32 prims = grid->primitivesOffset;\n'
                                    '    s32 lists = grid->indexListsOffset;\n'
                                    '    s32 cells = grid->cellsOffset;\n'),
                                   ('    if (header == 0) {\n    }\n',
                                    '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                                   ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                    '    DEBUG_PRINT("%d", (cells - lists) / 2);\n'
                                    '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top2args (cells - lists) / 2': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                  ('    u32 header = grid->headerOffset;\n'
                                   '    u32 prims = grid->primitivesOffset;\n'
                                   '    u32 lists = grid->indexListsOffset;\n'
                                   '    u32 cells = grid->cellsOffset;\n',
                                   '    s32 header = grid->headerOffset;\n'
                                   '    s32 prims = grid->primitivesOffset;\n'
                                   '    s32 lists = grid->indexListsOffset;\n'
                                   '    s32 cells = grid->cellsOffset;\n'),
                                  ('    if (header == 0) {\n    }\n',
                                   '    DEBUG_PRINT("%d %d", prims / (s32)sizeof(TerrainTriangle), (cells - lists) / '
                                   '2);\n')],
 'top+ifempty (cells - lists) / 2': [('#include <wr/macros.h>\n',
                                      '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                     ('    u32 header = grid->headerOffset;\n'
                                      '    u32 prims = grid->primitivesOffset;\n'
                                      '    u32 lists = grid->indexListsOffset;\n'
                                      '    u32 cells = grid->cellsOffset;\n',
                                      '    s32 header = grid->headerOffset;\n'
                                      '    s32 prims = grid->primitivesOffset;\n'
                                      '    s32 lists = grid->indexListsOffset;\n'
                                      '    s32 cells = grid->cellsOffset;\n'),
                                     ('    if (header == 0) {\n    }\n',
                                      '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                                     ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                      '    if ((cells - lists) / 2) {\n'
                                      '    }\n'
                                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+printend (cells - lists) / 2': [('#include <wr/macros.h>\n',
                                       '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                      ('    u32 header = grid->headerOffset;\n'
                                       '    u32 prims = grid->primitivesOffset;\n'
                                       '    u32 lists = grid->indexListsOffset;\n'
                                       '    u32 cells = grid->cellsOffset;\n',
                                       '    s32 header = grid->headerOffset;\n'
                                       '    s32 prims = grid->primitivesOffset;\n'
                                       '    s32 lists = grid->indexListsOffset;\n'
                                       '    s32 cells = grid->cellsOffset;\n'),
                                      ('    if (header == 0) {\n    }\n',
                                       '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                                      ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                       '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                                       '    DEBUG_PRINT("%d", (cells - lists) / 2);\n')],
 'top+print (cells - lists) / (s32)sizeof(u16)': [('#include <wr/macros.h>\n',
                                                   '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                                  ('    u32 header = grid->headerOffset;\n'
                                                   '    u32 prims = grid->primitivesOffset;\n'
                                                   '    u32 lists = grid->indexListsOffset;\n'
                                                   '    u32 cells = grid->cellsOffset;\n',
                                                   '    s32 header = grid->headerOffset;\n'
                                                   '    s32 prims = grid->primitivesOffset;\n'
                                                   '    s32 lists = grid->indexListsOffset;\n'
                                                   '    s32 cells = grid->cellsOffset;\n'),
                                                  ('    if (header == 0) {\n    }\n',
                                                   '    DEBUG_PRINT("%d triangles", prims / '
                                                   '(s32)sizeof(TerrainTriangle));\n'),
                                                  ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                                   '    DEBUG_PRINT("%d", (cells - lists) / (s32)sizeof(u16));\n'
                                                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top2args (cells - lists) / (s32)sizeof(u16)': [('#include <wr/macros.h>\n',
                                                  '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                                 ('    u32 header = grid->headerOffset;\n'
                                                  '    u32 prims = grid->primitivesOffset;\n'
                                                  '    u32 lists = grid->indexListsOffset;\n'
                                                  '    u32 cells = grid->cellsOffset;\n',
                                                  '    s32 header = grid->headerOffset;\n'
                                                  '    s32 prims = grid->primitivesOffset;\n'
                                                  '    s32 lists = grid->indexListsOffset;\n'
                                                  '    s32 cells = grid->cellsOffset;\n'),
                                                 ('    if (header == 0) {\n    }\n',
                                                  '    DEBUG_PRINT("%d %d", prims / (s32)sizeof(TerrainTriangle), '
                                                  '(cells - lists) / (s32)sizeof(u16));\n')],
 'top+ifempty (cells - lists) / (s32)sizeof(u16)': [('#include <wr/macros.h>\n',
                                                     '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                                    ('    u32 header = grid->headerOffset;\n'
                                                     '    u32 prims = grid->primitivesOffset;\n'
                                                     '    u32 lists = grid->indexListsOffset;\n'
                                                     '    u32 cells = grid->cellsOffset;\n',
                                                     '    s32 header = grid->headerOffset;\n'
                                                     '    s32 prims = grid->primitivesOffset;\n'
                                                     '    s32 lists = grid->indexListsOffset;\n'
                                                     '    s32 cells = grid->cellsOffset;\n'),
                                                    ('    if (header == 0) {\n    }\n',
                                                     '    DEBUG_PRINT("%d triangles", prims / '
                                                     '(s32)sizeof(TerrainTriangle));\n'),
                                                    ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                                     '    if ((cells - lists) / (s32)sizeof(u16)) {\n'
                                                     '    }\n'
                                                     '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+printend (cells - lists) / (s32)sizeof(u16)': [('#include <wr/macros.h>\n',
                                                      '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                                     ('    u32 header = grid->headerOffset;\n'
                                                      '    u32 prims = grid->primitivesOffset;\n'
                                                      '    u32 lists = grid->indexListsOffset;\n'
                                                      '    u32 cells = grid->cellsOffset;\n',
                                                      '    s32 header = grid->headerOffset;\n'
                                                      '    s32 prims = grid->primitivesOffset;\n'
                                                      '    s32 lists = grid->indexListsOffset;\n'
                                                      '    s32 cells = grid->cellsOffset;\n'),
                                                     ('    if (header == 0) {\n    }\n',
                                                      '    DEBUG_PRINT("%d triangles", prims / '
                                                      '(s32)sizeof(TerrainTriangle));\n'),
                                                     ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                                                      '    DEBUG_PRINT("%d", (cells - lists) / (s32)sizeof(u16));\n')],
 'top+print TerrainGrid->cellsX / 2': [('#include <wr/macros.h>\n',
                                        '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                       ('    u32 header = grid->headerOffset;\n'
                                        '    u32 prims = grid->primitivesOffset;\n'
                                        '    u32 lists = grid->indexListsOffset;\n'
                                        '    u32 cells = grid->cellsOffset;\n',
                                        '    s32 header = grid->headerOffset;\n'
                                        '    s32 prims = grid->primitivesOffset;\n'
                                        '    s32 lists = grid->indexListsOffset;\n'
                                        '    s32 cells = grid->cellsOffset;\n'),
                                       ('    if (header == 0) {\n    }\n',
                                        '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                                       ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                        '    DEBUG_PRINT("%d", TerrainGrid->cellsX / 2);\n'
                                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top2args TerrainGrid->cellsX / 2': [('#include <wr/macros.h>\n',
                                       '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                      ('    u32 header = grid->headerOffset;\n'
                                       '    u32 prims = grid->primitivesOffset;\n'
                                       '    u32 lists = grid->indexListsOffset;\n'
                                       '    u32 cells = grid->cellsOffset;\n',
                                       '    s32 header = grid->headerOffset;\n'
                                       '    s32 prims = grid->primitivesOffset;\n'
                                       '    s32 lists = grid->indexListsOffset;\n'
                                       '    s32 cells = grid->cellsOffset;\n'),
                                      ('    if (header == 0) {\n    }\n',
                                       '    DEBUG_PRINT("%d %d", prims / (s32)sizeof(TerrainTriangle), '
                                       'TerrainGrid->cellsX / 2);\n')],
 'top+ifempty TerrainGrid->cellsX / 2': [('#include <wr/macros.h>\n',
                                          '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                         ('    u32 header = grid->headerOffset;\n'
                                          '    u32 prims = grid->primitivesOffset;\n'
                                          '    u32 lists = grid->indexListsOffset;\n'
                                          '    u32 cells = grid->cellsOffset;\n',
                                          '    s32 header = grid->headerOffset;\n'
                                          '    s32 prims = grid->primitivesOffset;\n'
                                          '    s32 lists = grid->indexListsOffset;\n'
                                          '    s32 cells = grid->cellsOffset;\n'),
                                         ('    if (header == 0) {\n    }\n',
                                          '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                                         ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                          '    if (TerrainGrid->cellsX / 2) {\n'
                                          '    }\n'
                                          '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+printend TerrainGrid->cellsX / 2': [('#include <wr/macros.h>\n',
                                           '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                          ('    u32 header = grid->headerOffset;\n'
                                           '    u32 prims = grid->primitivesOffset;\n'
                                           '    u32 lists = grid->indexListsOffset;\n'
                                           '    u32 cells = grid->cellsOffset;\n',
                                           '    s32 header = grid->headerOffset;\n'
                                           '    s32 prims = grid->primitivesOffset;\n'
                                           '    s32 lists = grid->indexListsOffset;\n'
                                           '    s32 cells = grid->cellsOffset;\n'),
                                          ('    if (header == 0) {\n    }\n',
                                           '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                                          ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                                           '    DEBUG_PRINT("%d", TerrainGrid->cellsX / 2);\n')],
 'top+print TerrainGrid->cellsX * TerrainGrid->cellsZ / 2': [('#include <wr/macros.h>\n',
                                                              '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                                             ('    u32 header = grid->headerOffset;\n'
                                                              '    u32 prims = grid->primitivesOffset;\n'
                                                              '    u32 lists = grid->indexListsOffset;\n'
                                                              '    u32 cells = grid->cellsOffset;\n',
                                                              '    s32 header = grid->headerOffset;\n'
                                                              '    s32 prims = grid->primitivesOffset;\n'
                                                              '    s32 lists = grid->indexListsOffset;\n'
                                                              '    s32 cells = grid->cellsOffset;\n'),
                                                             ('    if (header == 0) {\n    }\n',
                                                              '    DEBUG_PRINT("%d triangles", prims / '
                                                              '(s32)sizeof(TerrainTriangle));\n'),
                                                             ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                                              '    DEBUG_PRINT("%d", TerrainGrid->cellsX * '
                                                              'TerrainGrid->cellsZ / 2);\n'
                                                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top2args TerrainGrid->cellsX * TerrainGrid->cellsZ / 2': [('#include <wr/macros.h>\n',
                                                             '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                                            ('    u32 header = grid->headerOffset;\n'
                                                             '    u32 prims = grid->primitivesOffset;\n'
                                                             '    u32 lists = grid->indexListsOffset;\n'
                                                             '    u32 cells = grid->cellsOffset;\n',
                                                             '    s32 header = grid->headerOffset;\n'
                                                             '    s32 prims = grid->primitivesOffset;\n'
                                                             '    s32 lists = grid->indexListsOffset;\n'
                                                             '    s32 cells = grid->cellsOffset;\n'),
                                                            ('    if (header == 0) {\n    }\n',
                                                             '    DEBUG_PRINT("%d %d", prims / '
                                                             '(s32)sizeof(TerrainTriangle), TerrainGrid->cellsX * '
                                                             'TerrainGrid->cellsZ / 2);\n')],
 'top+ifempty TerrainGrid->cellsX * TerrainGrid->cellsZ / 2': [('#include <wr/macros.h>\n',
                                                                '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                                               ('    u32 header = grid->headerOffset;\n'
                                                                '    u32 prims = grid->primitivesOffset;\n'
                                                                '    u32 lists = grid->indexListsOffset;\n'
                                                                '    u32 cells = grid->cellsOffset;\n',
                                                                '    s32 header = grid->headerOffset;\n'
                                                                '    s32 prims = grid->primitivesOffset;\n'
                                                                '    s32 lists = grid->indexListsOffset;\n'
                                                                '    s32 cells = grid->cellsOffset;\n'),
                                                               ('    if (header == 0) {\n    }\n',
                                                                '    DEBUG_PRINT("%d triangles", prims / '
                                                                '(s32)sizeof(TerrainTriangle));\n'),
                                                               ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                                                '    if (TerrainGrid->cellsX * TerrainGrid->cellsZ / '
                                                                '2) {\n'
                                                                '    }\n'
                                                                '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+printend TerrainGrid->cellsX * TerrainGrid->cellsZ / 2': [('#include <wr/macros.h>\n',
                                                                 '#include <wr/macros.h>\n'
                                                                 '#include <wr/debugprint.h>\n'),
                                                                ('    u32 header = grid->headerOffset;\n'
                                                                 '    u32 prims = grid->primitivesOffset;\n'
                                                                 '    u32 lists = grid->indexListsOffset;\n'
                                                                 '    u32 cells = grid->cellsOffset;\n',
                                                                 '    s32 header = grid->headerOffset;\n'
                                                                 '    s32 prims = grid->primitivesOffset;\n'
                                                                 '    s32 lists = grid->indexListsOffset;\n'
                                                                 '    s32 cells = grid->cellsOffset;\n'),
                                                                ('    if (header == 0) {\n    }\n',
                                                                 '    DEBUG_PRINT("%d triangles", prims / '
                                                                 '(s32)sizeof(TerrainTriangle));\n'),
                                                                ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                                                 '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                                                                 '    DEBUG_PRINT("%d", TerrainGrid->cellsX * '
                                                                 'TerrainGrid->cellsZ / 2);\n')],
 'top+print(u32) lists / 2': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                              ('    if (header == 0) {\n    }\n',
                               '    DEBUG_PRINT("%d triangles", (s32)prims / (s32)sizeof(TerrainTriangle));\n'),
                              ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                               '    DEBUG_PRINT("%d", (s32)lists / 2);\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 '2print lists / 2': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                      ('    u32 header = grid->headerOffset;\n'
                       '    u32 prims = grid->primitivesOffset;\n'
                       '    u32 lists = grid->indexListsOffset;\n'
                       '    u32 cells = grid->cellsOffset;\n',
                       '    s32 header = grid->headerOffset;\n'
                       '    s32 prims = grid->primitivesOffset;\n'
                       '    s32 lists = grid->indexListsOffset;\n'
                       '    s32 cells = grid->cellsOffset;\n'),
                      ('    if (header == 0) {\n    }\n',
                       '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'
                       '    DEBUG_PRINT("%d", lists / 2);\n')],
 'nohdr top+print lists / 2': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                               ('    u32 header = grid->headerOffset;\n'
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
                                '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                               ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                '    DEBUG_PRINT("%d", lists / 2);\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+print(u32) cells / 2': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                              ('    if (header == 0) {\n    }\n',
                               '    DEBUG_PRINT("%d triangles", (s32)prims / (s32)sizeof(TerrainTriangle));\n'),
                              ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                               '    DEBUG_PRINT("%d", (s32)cells / 2);\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 '2print cells / 2': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                      ('    u32 header = grid->headerOffset;\n'
                       '    u32 prims = grid->primitivesOffset;\n'
                       '    u32 lists = grid->indexListsOffset;\n'
                       '    u32 cells = grid->cellsOffset;\n',
                       '    s32 header = grid->headerOffset;\n'
                       '    s32 prims = grid->primitivesOffset;\n'
                       '    s32 lists = grid->indexListsOffset;\n'
                       '    s32 cells = grid->cellsOffset;\n'),
                      ('    if (header == 0) {\n    }\n',
                       '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'
                       '    DEBUG_PRINT("%d", cells / 2);\n')],
 'nohdr top+print cells / 2': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                               ('    u32 header = grid->headerOffset;\n'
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
                                '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                               ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                '    DEBUG_PRINT("%d", cells / 2);\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+print lists / (s32)sizeof(u16)': [('#include <wr/macros.h>\n',
                                         '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                        ('    u32 header = grid->headerOffset;\n'
                                         '    u32 prims = grid->primitivesOffset;\n'
                                         '    u32 lists = grid->indexListsOffset;\n'
                                         '    u32 cells = grid->cellsOffset;\n',
                                         '    s32 header = grid->headerOffset;\n'
                                         '    s32 prims = grid->primitivesOffset;\n'
                                         '    s32 lists = grid->indexListsOffset;\n'
                                         '    s32 cells = grid->cellsOffset;\n'),
                                        ('    if (header == 0) {\n    }\n',
                                         '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                                        ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                         '    DEBUG_PRINT("%d", lists / (s32)sizeof(u16));\n'
                                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+print(u32) lists / (s32)sizeof(u16)': [('#include <wr/macros.h>\n',
                                              '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                             ('    if (header == 0) {\n    }\n',
                                              '    DEBUG_PRINT("%d triangles", (s32)prims / '
                                              '(s32)sizeof(TerrainTriangle));\n'),
                                             ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                              '    DEBUG_PRINT("%d", (s32)lists / (s32)sizeof(u16));\n'
                                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 '2print lists / (s32)sizeof(u16)': [('#include <wr/macros.h>\n',
                                      '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                     ('    u32 header = grid->headerOffset;\n'
                                      '    u32 prims = grid->primitivesOffset;\n'
                                      '    u32 lists = grid->indexListsOffset;\n'
                                      '    u32 cells = grid->cellsOffset;\n',
                                      '    s32 header = grid->headerOffset;\n'
                                      '    s32 prims = grid->primitivesOffset;\n'
                                      '    s32 lists = grid->indexListsOffset;\n'
                                      '    s32 cells = grid->cellsOffset;\n'),
                                     ('    if (header == 0) {\n    }\n',
                                      '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'
                                      '    DEBUG_PRINT("%d", lists / (s32)sizeof(u16));\n')],
 'nohdr top+print lists / (s32)sizeof(u16)': [('#include <wr/macros.h>\n',
                                               '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                              ('    u32 header = grid->headerOffset;\n'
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
                                               '    DEBUG_PRINT("%d triangles", prims / '
                                               '(s32)sizeof(TerrainTriangle));\n'),
                                              ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                               '    DEBUG_PRINT("%d", lists / (s32)sizeof(u16));\n'
                                               '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+print cells / (s32)sizeof(u16)': [('#include <wr/macros.h>\n',
                                         '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                        ('    u32 header = grid->headerOffset;\n'
                                         '    u32 prims = grid->primitivesOffset;\n'
                                         '    u32 lists = grid->indexListsOffset;\n'
                                         '    u32 cells = grid->cellsOffset;\n',
                                         '    s32 header = grid->headerOffset;\n'
                                         '    s32 prims = grid->primitivesOffset;\n'
                                         '    s32 lists = grid->indexListsOffset;\n'
                                         '    s32 cells = grid->cellsOffset;\n'),
                                        ('    if (header == 0) {\n    }\n',
                                         '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                                        ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                         '    DEBUG_PRINT("%d", cells / (s32)sizeof(u16));\n'
                                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+print(u32) cells / (s32)sizeof(u16)': [('#include <wr/macros.h>\n',
                                              '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                             ('    if (header == 0) {\n    }\n',
                                              '    DEBUG_PRINT("%d triangles", (s32)prims / '
                                              '(s32)sizeof(TerrainTriangle));\n'),
                                             ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                              '    DEBUG_PRINT("%d", (s32)cells / (s32)sizeof(u16));\n'
                                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 '2print cells / (s32)sizeof(u16)': [('#include <wr/macros.h>\n',
                                      '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                     ('    u32 header = grid->headerOffset;\n'
                                      '    u32 prims = grid->primitivesOffset;\n'
                                      '    u32 lists = grid->indexListsOffset;\n'
                                      '    u32 cells = grid->cellsOffset;\n',
                                      '    s32 header = grid->headerOffset;\n'
                                      '    s32 prims = grid->primitivesOffset;\n'
                                      '    s32 lists = grid->indexListsOffset;\n'
                                      '    s32 cells = grid->cellsOffset;\n'),
                                     ('    if (header == 0) {\n    }\n',
                                      '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'
                                      '    DEBUG_PRINT("%d", cells / (s32)sizeof(u16));\n')],
 'nohdr top+print cells / (s32)sizeof(u16)': [('#include <wr/macros.h>\n',
                                               '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                              ('    u32 header = grid->headerOffset;\n'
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
                                               '    DEBUG_PRINT("%d triangles", prims / '
                                               '(s32)sizeof(TerrainTriangle));\n'),
                                              ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                               '    DEBUG_PRINT("%d", cells / (s32)sizeof(u16));\n'
                                               '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+print lists / 4': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                         ('    u32 header = grid->headerOffset;\n'
                          '    u32 prims = grid->primitivesOffset;\n'
                          '    u32 lists = grid->indexListsOffset;\n'
                          '    u32 cells = grid->cellsOffset;\n',
                          '    s32 header = grid->headerOffset;\n'
                          '    s32 prims = grid->primitivesOffset;\n'
                          '    s32 lists = grid->indexListsOffset;\n'
                          '    s32 cells = grid->cellsOffset;\n'),
                         ('    if (header == 0) {\n    }\n',
                          '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                         ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                          '    DEBUG_PRINT("%d", lists / 4);\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+print(u32) lists / 4': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                              ('    if (header == 0) {\n    }\n',
                               '    DEBUG_PRINT("%d triangles", (s32)prims / (s32)sizeof(TerrainTriangle));\n'),
                              ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                               '    DEBUG_PRINT("%d", (s32)lists / 4);\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 '2print lists / 4': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                      ('    u32 header = grid->headerOffset;\n'
                       '    u32 prims = grid->primitivesOffset;\n'
                       '    u32 lists = grid->indexListsOffset;\n'
                       '    u32 cells = grid->cellsOffset;\n',
                       '    s32 header = grid->headerOffset;\n'
                       '    s32 prims = grid->primitivesOffset;\n'
                       '    s32 lists = grid->indexListsOffset;\n'
                       '    s32 cells = grid->cellsOffset;\n'),
                      ('    if (header == 0) {\n    }\n',
                       '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'
                       '    DEBUG_PRINT("%d", lists / 4);\n')],
 'nohdr top+print lists / 4': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                               ('    u32 header = grid->headerOffset;\n'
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
                                '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                               ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                '    DEBUG_PRINT("%d", lists / 4);\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+print cells / 4': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                         ('    u32 header = grid->headerOffset;\n'
                          '    u32 prims = grid->primitivesOffset;\n'
                          '    u32 lists = grid->indexListsOffset;\n'
                          '    u32 cells = grid->cellsOffset;\n',
                          '    s32 header = grid->headerOffset;\n'
                          '    s32 prims = grid->primitivesOffset;\n'
                          '    s32 lists = grid->indexListsOffset;\n'
                          '    s32 cells = grid->cellsOffset;\n'),
                         ('    if (header == 0) {\n    }\n',
                          '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                         ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                          '    DEBUG_PRINT("%d", cells / 4);\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+print(u32) cells / 4': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                              ('    if (header == 0) {\n    }\n',
                               '    DEBUG_PRINT("%d triangles", (s32)prims / (s32)sizeof(TerrainTriangle));\n'),
                              ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                               '    DEBUG_PRINT("%d", (s32)cells / 4);\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 '2print cells / 4': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                      ('    u32 header = grid->headerOffset;\n'
                       '    u32 prims = grid->primitivesOffset;\n'
                       '    u32 lists = grid->indexListsOffset;\n'
                       '    u32 cells = grid->cellsOffset;\n',
                       '    s32 header = grid->headerOffset;\n'
                       '    s32 prims = grid->primitivesOffset;\n'
                       '    s32 lists = grid->indexListsOffset;\n'
                       '    s32 cells = grid->cellsOffset;\n'),
                      ('    if (header == 0) {\n    }\n',
                       '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'
                       '    DEBUG_PRINT("%d", cells / 4);\n')],
 'nohdr top+print cells / 4': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                               ('    u32 header = grid->headerOffset;\n'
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
                                '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                               ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                '    DEBUG_PRINT("%d", cells / 4);\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+print(u32) lists % 4 == 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                   ('    if (header == 0) {\n    }\n',
                                    '    DEBUG_PRINT("%d triangles", (s32)prims / (s32)sizeof(TerrainTriangle));\n'),
                                   ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                    '    DEBUG_PRINT("%d", (s32)lists % 4 == 0);\n'
                                    '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 '2print lists % 4 == 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                           ('    u32 header = grid->headerOffset;\n'
                            '    u32 prims = grid->primitivesOffset;\n'
                            '    u32 lists = grid->indexListsOffset;\n'
                            '    u32 cells = grid->cellsOffset;\n',
                            '    s32 header = grid->headerOffset;\n'
                            '    s32 prims = grid->primitivesOffset;\n'
                            '    s32 lists = grid->indexListsOffset;\n'
                            '    s32 cells = grid->cellsOffset;\n'),
                           ('    if (header == 0) {\n    }\n',
                            '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'
                            '    DEBUG_PRINT("%d", lists % 4 == 0);\n')],
 'nohdr top+print lists % 4 == 0': [('#include <wr/macros.h>\n',
                                     '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                    ('    u32 header = grid->headerOffset;\n'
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
                                     '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                                    ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                     '    DEBUG_PRINT("%d", lists % 4 == 0);\n'
                                     '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+print lists % 2 == 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                              ('    u32 header = grid->headerOffset;\n'
                               '    u32 prims = grid->primitivesOffset;\n'
                               '    u32 lists = grid->indexListsOffset;\n'
                               '    u32 cells = grid->cellsOffset;\n',
                               '    s32 header = grid->headerOffset;\n'
                               '    s32 prims = grid->primitivesOffset;\n'
                               '    s32 lists = grid->indexListsOffset;\n'
                               '    s32 cells = grid->cellsOffset;\n'),
                              ('    if (header == 0) {\n    }\n',
                               '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                              ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                               '    DEBUG_PRINT("%d", lists % 2 == 0);\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+print(u32) lists % 2 == 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                   ('    if (header == 0) {\n    }\n',
                                    '    DEBUG_PRINT("%d triangles", (s32)prims / (s32)sizeof(TerrainTriangle));\n'),
                                   ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                    '    DEBUG_PRINT("%d", (s32)lists % 2 == 0);\n'
                                    '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 '2print lists % 2 == 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                           ('    u32 header = grid->headerOffset;\n'
                            '    u32 prims = grid->primitivesOffset;\n'
                            '    u32 lists = grid->indexListsOffset;\n'
                            '    u32 cells = grid->cellsOffset;\n',
                            '    s32 header = grid->headerOffset;\n'
                            '    s32 prims = grid->primitivesOffset;\n'
                            '    s32 lists = grid->indexListsOffset;\n'
                            '    s32 cells = grid->cellsOffset;\n'),
                           ('    if (header == 0) {\n    }\n',
                            '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'
                            '    DEBUG_PRINT("%d", lists % 2 == 0);\n')],
 'nohdr top+print lists % 2 == 0': [('#include <wr/macros.h>\n',
                                     '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                    ('    u32 header = grid->headerOffset;\n'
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
                                     '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                                    ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                     '    DEBUG_PRINT("%d", lists % 2 == 0);\n'
                                     '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+print lists % 32 == 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                               ('    u32 header = grid->headerOffset;\n'
                                '    u32 prims = grid->primitivesOffset;\n'
                                '    u32 lists = grid->indexListsOffset;\n'
                                '    u32 cells = grid->cellsOffset;\n',
                                '    s32 header = grid->headerOffset;\n'
                                '    s32 prims = grid->primitivesOffset;\n'
                                '    s32 lists = grid->indexListsOffset;\n'
                                '    s32 cells = grid->cellsOffset;\n'),
                               ('    if (header == 0) {\n    }\n',
                                '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                               ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                '    DEBUG_PRINT("%d", lists % 32 == 0);\n'
                                '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+print(u32) lists % 32 == 0': [('#include <wr/macros.h>\n',
                                     '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                    ('    if (header == 0) {\n    }\n',
                                     '    DEBUG_PRINT("%d triangles", (s32)prims / (s32)sizeof(TerrainTriangle));\n'),
                                    ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                     '    DEBUG_PRINT("%d", (s32)lists % 32 == 0);\n'
                                     '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 '2print lists % 32 == 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                            ('    u32 header = grid->headerOffset;\n'
                             '    u32 prims = grid->primitivesOffset;\n'
                             '    u32 lists = grid->indexListsOffset;\n'
                             '    u32 cells = grid->cellsOffset;\n',
                             '    s32 header = grid->headerOffset;\n'
                             '    s32 prims = grid->primitivesOffset;\n'
                             '    s32 lists = grid->indexListsOffset;\n'
                             '    s32 cells = grid->cellsOffset;\n'),
                            ('    if (header == 0) {\n    }\n',
                             '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'
                             '    DEBUG_PRINT("%d", lists % 32 == 0);\n')],
 'nohdr top+print lists % 32 == 0': [('#include <wr/macros.h>\n',
                                      '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                     ('    u32 header = grid->headerOffset;\n'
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
                                      '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                                     ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                      '    DEBUG_PRINT("%d", lists % 32 == 0);\n'
                                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+print cells % 2 == 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                              ('    u32 header = grid->headerOffset;\n'
                               '    u32 prims = grid->primitivesOffset;\n'
                               '    u32 lists = grid->indexListsOffset;\n'
                               '    u32 cells = grid->cellsOffset;\n',
                               '    s32 header = grid->headerOffset;\n'
                               '    s32 prims = grid->primitivesOffset;\n'
                               '    s32 lists = grid->indexListsOffset;\n'
                               '    s32 cells = grid->cellsOffset;\n'),
                              ('    if (header == 0) {\n    }\n',
                               '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                              ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                               '    DEBUG_PRINT("%d", cells % 2 == 0);\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+print(u32) cells % 2 == 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                   ('    if (header == 0) {\n    }\n',
                                    '    DEBUG_PRINT("%d triangles", (s32)prims / (s32)sizeof(TerrainTriangle));\n'),
                                   ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                    '    DEBUG_PRINT("%d", (s32)cells % 2 == 0);\n'
                                    '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 '2print cells % 2 == 0': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                           ('    u32 header = grid->headerOffset;\n'
                            '    u32 prims = grid->primitivesOffset;\n'
                            '    u32 lists = grid->indexListsOffset;\n'
                            '    u32 cells = grid->cellsOffset;\n',
                            '    s32 header = grid->headerOffset;\n'
                            '    s32 prims = grid->primitivesOffset;\n'
                            '    s32 lists = grid->indexListsOffset;\n'
                            '    s32 cells = grid->cellsOffset;\n'),
                           ('    if (header == 0) {\n    }\n',
                            '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'
                            '    DEBUG_PRINT("%d", cells % 2 == 0);\n')],
 'nohdr top+print cells % 2 == 0': [('#include <wr/macros.h>\n',
                                     '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                    ('    u32 header = grid->headerOffset;\n'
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
                                     '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                                    ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                     '    DEBUG_PRINT("%d", cells % 2 == 0);\n'
                                     '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+print(u32) lists / 68': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                               ('    if (header == 0) {\n    }\n',
                                '    DEBUG_PRINT("%d triangles", (s32)prims / (s32)sizeof(TerrainTriangle));\n'),
                               ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                '    DEBUG_PRINT("%d", (s32)lists / 68);\n'
                                '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 '2print lists / 68': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                       ('    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n',
                        '    s32 header = grid->headerOffset;\n'
                        '    s32 prims = grid->primitivesOffset;\n'
                        '    s32 lists = grid->indexListsOffset;\n'
                        '    s32 cells = grid->cellsOffset;\n'),
                       ('    if (header == 0) {\n    }\n',
                        '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'
                        '    DEBUG_PRINT("%d", lists / 68);\n')],
 'nohdr top+print lists / 68': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                ('    u32 header = grid->headerOffset;\n'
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
                                 '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                                ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                 '    DEBUG_PRINT("%d", lists / 68);\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+print(u32) cells / 68': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                               ('    if (header == 0) {\n    }\n',
                                '    DEBUG_PRINT("%d triangles", (s32)prims / (s32)sizeof(TerrainTriangle));\n'),
                               ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                '    DEBUG_PRINT("%d", (s32)cells / 68);\n'
                                '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 '2print cells / 68': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                       ('    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n',
                        '    s32 header = grid->headerOffset;\n'
                        '    s32 prims = grid->primitivesOffset;\n'
                        '    s32 lists = grid->indexListsOffset;\n'
                        '    s32 cells = grid->cellsOffset;\n'),
                       ('    if (header == 0) {\n    }\n',
                        '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'
                        '    DEBUG_PRINT("%d", cells / 68);\n')],
 'nohdr top+print cells / 68': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                ('    u32 header = grid->headerOffset;\n'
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
                                 '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                                ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                 '    DEBUG_PRINT("%d", cells / 68);\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+print lists / (s32)sizeof(TerrainTriangle)': [('#include <wr/macros.h>\n',
                                                     '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                                    ('    u32 header = grid->headerOffset;\n'
                                                     '    u32 prims = grid->primitivesOffset;\n'
                                                     '    u32 lists = grid->indexListsOffset;\n'
                                                     '    u32 cells = grid->cellsOffset;\n',
                                                     '    s32 header = grid->headerOffset;\n'
                                                     '    s32 prims = grid->primitivesOffset;\n'
                                                     '    s32 lists = grid->indexListsOffset;\n'
                                                     '    s32 cells = grid->cellsOffset;\n'),
                                                    ('    if (header == 0) {\n    }\n',
                                                     '    DEBUG_PRINT("%d triangles", prims / '
                                                     '(s32)sizeof(TerrainTriangle));\n'),
                                                    ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                                     '    DEBUG_PRINT("%d", lists / (s32)sizeof(TerrainTriangle));\n'
                                                     '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+print(u32) lists / (s32)sizeof(TerrainTriangle)': [('#include <wr/macros.h>\n',
                                                          '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                                         ('    if (header == 0) {\n    }\n',
                                                          '    DEBUG_PRINT("%d triangles", (s32)prims / '
                                                          '(s32)sizeof(TerrainTriangle));\n'),
                                                         ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                                          '    DEBUG_PRINT("%d", (s32)lists / '
                                                          '(s32)sizeof(TerrainTriangle));\n'
                                                          '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 '2print lists / (s32)sizeof(TerrainTriangle)': [('#include <wr/macros.h>\n',
                                                  '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                                 ('    u32 header = grid->headerOffset;\n'
                                                  '    u32 prims = grid->primitivesOffset;\n'
                                                  '    u32 lists = grid->indexListsOffset;\n'
                                                  '    u32 cells = grid->cellsOffset;\n',
                                                  '    s32 header = grid->headerOffset;\n'
                                                  '    s32 prims = grid->primitivesOffset;\n'
                                                  '    s32 lists = grid->indexListsOffset;\n'
                                                  '    s32 cells = grid->cellsOffset;\n'),
                                                 ('    if (header == 0) {\n    }\n',
                                                  '    DEBUG_PRINT("%d triangles", prims / '
                                                  '(s32)sizeof(TerrainTriangle));\n'
                                                  '    DEBUG_PRINT("%d", lists / (s32)sizeof(TerrainTriangle));\n')],
 'nohdr top+print lists / (s32)sizeof(TerrainTriangle)': [('#include <wr/macros.h>\n',
                                                           '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                                          ('    u32 header = grid->headerOffset;\n'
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
                                                           '    DEBUG_PRINT("%d triangles", prims / '
                                                           '(s32)sizeof(TerrainTriangle));\n'),
                                                          ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                                           '    DEBUG_PRINT("%d", lists / '
                                                           '(s32)sizeof(TerrainTriangle));\n'
                                                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+print(u32) (lists - prims) / (s32)sizeof(TerrainTriangle)': [('#include <wr/macros.h>\n',
                                                                    '#include <wr/macros.h>\n'
                                                                    '#include <wr/debugprint.h>\n'),
                                                                   ('    if (header == 0) {\n    }\n',
                                                                    '    DEBUG_PRINT("%d triangles", (s32)prims / '
                                                                    '(s32)sizeof(TerrainTriangle));\n'),
                                                                   ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                                                    '    DEBUG_PRINT("%d", ((s32)(lists - prims)) / '
                                                                    '(s32)sizeof(TerrainTriangle));\n'
                                                                    '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 '2print (lists - prims) / (s32)sizeof(TerrainTriangle)': [('#include <wr/macros.h>\n',
                                                            '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                                           ('    u32 header = grid->headerOffset;\n'
                                                            '    u32 prims = grid->primitivesOffset;\n'
                                                            '    u32 lists = grid->indexListsOffset;\n'
                                                            '    u32 cells = grid->cellsOffset;\n',
                                                            '    s32 header = grid->headerOffset;\n'
                                                            '    s32 prims = grid->primitivesOffset;\n'
                                                            '    s32 lists = grid->indexListsOffset;\n'
                                                            '    s32 cells = grid->cellsOffset;\n'),
                                                           ('    if (header == 0) {\n    }\n',
                                                            '    DEBUG_PRINT("%d triangles", prims / '
                                                            '(s32)sizeof(TerrainTriangle));\n'
                                                            '    DEBUG_PRINT("%d", (lists - prims) / '
                                                            '(s32)sizeof(TerrainTriangle));\n')],
 'nohdr top+print (lists - prims) / (s32)sizeof(TerrainTriangle)': [('#include <wr/macros.h>\n',
                                                                     '#include <wr/macros.h>\n'
                                                                     '#include <wr/debugprint.h>\n'),
                                                                    ('    u32 header = grid->headerOffset;\n'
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
                                                                     '    DEBUG_PRINT("%d triangles", prims / '
                                                                     '(s32)sizeof(TerrainTriangle));\n'),
                                                                    ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                                                     '    DEBUG_PRINT("%d", (lists - prims) / '
                                                                     '(s32)sizeof(TerrainTriangle));\n'
                                                                     '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+print lists - prims': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                             ('    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n',
                              '    s32 header = grid->headerOffset;\n'
                              '    s32 prims = grid->primitivesOffset;\n'
                              '    s32 lists = grid->indexListsOffset;\n'
                              '    s32 cells = grid->cellsOffset;\n'),
                             ('    if (header == 0) {\n    }\n',
                              '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                             ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                              '    DEBUG_PRINT("%d", lists - prims);\n    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+print(u32) lists - prims': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                  ('    if (header == 0) {\n    }\n',
                                   '    DEBUG_PRINT("%d triangles", (s32)prims / (s32)sizeof(TerrainTriangle));\n'),
                                  ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                   '    DEBUG_PRINT("%d", (s32)(lists - prims));\n'
                                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 '2print lists - prims': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                          ('    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n',
                           '    s32 header = grid->headerOffset;\n'
                           '    s32 prims = grid->primitivesOffset;\n'
                           '    s32 lists = grid->indexListsOffset;\n'
                           '    s32 cells = grid->cellsOffset;\n'),
                          ('    if (header == 0) {\n    }\n',
                           '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'
                           '    DEBUG_PRINT("%d", lists - prims);\n')],
 'nohdr top+print lists - prims': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                   ('    u32 header = grid->headerOffset;\n'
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
                                    '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                                   ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                    '    DEBUG_PRINT("%d", lists - prims);\n'
                                    '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+print TerrainGrid->cellsX * TerrainGrid->cellsZ': [('#include <wr/macros.h>\n',
                                                          '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                                         ('    u32 header = grid->headerOffset;\n'
                                                          '    u32 prims = grid->primitivesOffset;\n'
                                                          '    u32 lists = grid->indexListsOffset;\n'
                                                          '    u32 cells = grid->cellsOffset;\n',
                                                          '    s32 header = grid->headerOffset;\n'
                                                          '    s32 prims = grid->primitivesOffset;\n'
                                                          '    s32 lists = grid->indexListsOffset;\n'
                                                          '    s32 cells = grid->cellsOffset;\n'),
                                                         ('    if (header == 0) {\n    }\n',
                                                          '    DEBUG_PRINT("%d triangles", prims / '
                                                          '(s32)sizeof(TerrainTriangle));\n'),
                                                         ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                                          '    DEBUG_PRINT("%d", TerrainGrid->cellsX * '
                                                          'TerrainGrid->cellsZ);\n'
                                                          '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+print(u32) TerrainGrid->cellsX * TerrainGrid->cellsZ': [('#include <wr/macros.h>\n',
                                                               '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                                              ('    if (header == 0) {\n    }\n',
                                                               '    DEBUG_PRINT("%d triangles", (s32)prims / '
                                                               '(s32)sizeof(TerrainTriangle));\n'),
                                                              ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                                               '    DEBUG_PRINT("%d", TerrainGrid->(s32)cellsX * '
                                                               'TerrainGrid->(s32)cellsZ);\n'
                                                               '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 '2print TerrainGrid->cellsX * TerrainGrid->cellsZ': [('#include <wr/macros.h>\n',
                                                       '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                                      ('    u32 header = grid->headerOffset;\n'
                                                       '    u32 prims = grid->primitivesOffset;\n'
                                                       '    u32 lists = grid->indexListsOffset;\n'
                                                       '    u32 cells = grid->cellsOffset;\n',
                                                       '    s32 header = grid->headerOffset;\n'
                                                       '    s32 prims = grid->primitivesOffset;\n'
                                                       '    s32 lists = grid->indexListsOffset;\n'
                                                       '    s32 cells = grid->cellsOffset;\n'),
                                                      ('    if (header == 0) {\n    }\n',
                                                       '    DEBUG_PRINT("%d triangles", prims / '
                                                       '(s32)sizeof(TerrainTriangle));\n'
                                                       '    DEBUG_PRINT("%d", TerrainGrid->cellsX * '
                                                       'TerrainGrid->cellsZ);\n')],
 'nohdr top+print TerrainGrid->cellsX * TerrainGrid->cellsZ': [('#include <wr/macros.h>\n',
                                                                '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                                               ('    u32 header = grid->headerOffset;\n'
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
                                                                '    DEBUG_PRINT("%d triangles", prims / '
                                                                '(s32)sizeof(TerrainTriangle));\n'),
                                                               ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                                                '    DEBUG_PRINT("%d", TerrainGrid->cellsX * '
                                                                'TerrainGrid->cellsZ);\n'
                                                                '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+print(u32) lists / 1000': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                 ('    if (header == 0) {\n    }\n',
                                  '    DEBUG_PRINT("%d triangles", (s32)prims / (s32)sizeof(TerrainTriangle));\n'),
                                 ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                  '    DEBUG_PRINT("%d", (s32)lists / 1000);\n'
                                  '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 '2print lists / 1000': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                         ('    u32 header = grid->headerOffset;\n'
                          '    u32 prims = grid->primitivesOffset;\n'
                          '    u32 lists = grid->indexListsOffset;\n'
                          '    u32 cells = grid->cellsOffset;\n',
                          '    s32 header = grid->headerOffset;\n'
                          '    s32 prims = grid->primitivesOffset;\n'
                          '    s32 lists = grid->indexListsOffset;\n'
                          '    s32 cells = grid->cellsOffset;\n'),
                         ('    if (header == 0) {\n    }\n',
                          '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'
                          '    DEBUG_PRINT("%d", lists / 1000);\n')],
 'nohdr top+print lists / 1000': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                  ('    u32 header = grid->headerOffset;\n'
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
                                   '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                                  ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                   '    DEBUG_PRINT("%d", lists / 1000);\n'
                                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'top+print(u32) cells / 1000': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                 ('    if (header == 0) {\n    }\n',
                                  '    DEBUG_PRINT("%d triangles", (s32)prims / (s32)sizeof(TerrainTriangle));\n'),
                                 ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                  '    DEBUG_PRINT("%d", (s32)cells / 1000);\n'
                                  '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 '2print cells / 1000': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                         ('    u32 header = grid->headerOffset;\n'
                          '    u32 prims = grid->primitivesOffset;\n'
                          '    u32 lists = grid->indexListsOffset;\n'
                          '    u32 cells = grid->cellsOffset;\n',
                          '    s32 header = grid->headerOffset;\n'
                          '    s32 prims = grid->primitivesOffset;\n'
                          '    s32 lists = grid->indexListsOffset;\n'
                          '    s32 cells = grid->cellsOffset;\n'),
                         ('    if (header == 0) {\n    }\n',
                          '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'
                          '    DEBUG_PRINT("%d", cells / 1000);\n')],
 'nohdr top+print cells / 1000': [('#include <wr/macros.h>\n', '#include <wr/macros.h>\n#include <wr/debugprint.h>\n'),
                                  ('    u32 header = grid->headerOffset;\n'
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
                                   '    DEBUG_PRINT("%d triangles", prims / (s32)sizeof(TerrainTriangle));\n'),
                                  ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                   '    DEBUG_PRINT("%d", cells / 1000);\n'
                                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+none @None': [('    u32 header = grid->headerOffset;\n'
                    '    u32 prims = grid->primitivesOffset;\n'
                    '    u32 lists = grid->indexListsOffset;\n'
                    '    u32 cells = grid->cellsOffset;\n'
                    '\n'
                    '    if (header == 0) {\n'
                    '    }\n'
                    '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                    '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                    '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                    '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                    '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                    '    u32 header = grid->headerOffset;\n'
                    '    u32 prims = grid->primitivesOffset;\n'
                    '    u32 lists = grid->indexListsOffset;\n'
                    '    u32 cells = grid->cellsOffset;\n'
                    '\n'
                    '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                    '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                    '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                    '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                    '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                    '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+none @None check': [('    u32 header = grid->headerOffset;\n'
                          '    u32 prims = grid->primitivesOffset;\n'
                          '    u32 lists = grid->indexListsOffset;\n'
                          '    u32 cells = grid->cellsOffset;\n'
                          '\n'
                          '    if (header == 0) {\n'
                          '    }\n'
                          '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                          '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                          '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                          '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                          '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                          '    u32 header = grid->headerOffset;\n'
                          '    u32 prims = grid->primitivesOffset;\n'
                          '    u32 lists = grid->indexListsOffset;\n'
                          '    u32 cells = grid->cellsOffset;\n'
                          '\n'
                          '    if (header == 0) {\n'
                          '    }\n'
                          '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                          '1000);\n'
                          '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                          '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                          '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                          '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                          '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris s @0': [('    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    if (header == 0) {\n'
                   '    }\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                   '    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                   '    DEBUG_PRINT("terrain: %d\\n", (s32)(lists - prims) / (s32)sizeof(TerrainTriangle));\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris s @0 check': [('    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                         '    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                         '1000);\n'
                         '    DEBUG_PRINT("terrain: %d\\n", (s32)(lists - prims) / (s32)sizeof(TerrainTriangle));\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris s @1': [('    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    if (header == 0) {\n'
                   '    }\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                   '    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    DEBUG_PRINT("terrain: %d\\n", (s32)(lists - prims) / (s32)sizeof(TerrainTriangle));\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris s @1 check': [('    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                         '    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                         '1000);\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    DEBUG_PRINT("terrain: %d\\n", (s32)(lists - prims) / (s32)sizeof(TerrainTriangle));\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris s @2': [('    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    if (header == 0) {\n'
                   '    }\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                   '    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    DEBUG_PRINT("terrain: %d\\n", (s32)(lists - prims) / (s32)sizeof(TerrainTriangle));\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris s @2 check': [('    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                         '    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                         '1000);\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    DEBUG_PRINT("terrain: %d\\n", (s32)(lists - prims) / (s32)sizeof(TerrainTriangle));\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris s @3': [('    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    if (header == 0) {\n'
                   '    }\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                   '    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    DEBUG_PRINT("terrain: %d\\n", (s32)(lists - prims) / (s32)sizeof(TerrainTriangle));\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris s @3 check': [('    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                         '    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                         '1000);\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    DEBUG_PRINT("terrain: %d\\n", (s32)(lists - prims) / (s32)sizeof(TerrainTriangle));\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris s @4': [('    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    if (header == 0) {\n'
                   '    }\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                   '    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    DEBUG_PRINT("terrain: %d\\n", (s32)(lists - prims) / (s32)sizeof(TerrainTriangle));\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris s @4 check': [('    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                         '    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                         '1000);\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    DEBUG_PRINT("terrain: %d\\n", (s32)(lists - prims) / (s32)sizeof(TerrainTriangle));\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris s @5': [('    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    if (header == 0) {\n'
                   '    }\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                   '    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                   '    DEBUG_PRINT("terrain: %d\\n", (s32)(lists - prims) / (s32)sizeof(TerrainTriangle));\n')],
 'KB+tris s @5 check': [('    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                         '    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                         '1000);\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                         '    DEBUG_PRINT("terrain: %d\\n", (s32)(lists - prims) / (s32)sizeof(TerrainTriangle));\n')],
 'KB+tris u @0': [('    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    if (header == 0) {\n'
                   '    }\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                   '    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                   '    DEBUG_PRINT("terrain: %d\\n", (lists - prims) / sizeof(TerrainTriangle));\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris u @0 check': [('    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                         '    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                         '1000);\n'
                         '    DEBUG_PRINT("terrain: %d\\n", (lists - prims) / sizeof(TerrainTriangle));\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris u @1': [('    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    if (header == 0) {\n'
                   '    }\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                   '    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    DEBUG_PRINT("terrain: %d\\n", (lists - prims) / sizeof(TerrainTriangle));\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris u @1 check': [('    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                         '    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                         '1000);\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    DEBUG_PRINT("terrain: %d\\n", (lists - prims) / sizeof(TerrainTriangle));\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris u @2': [('    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    if (header == 0) {\n'
                   '    }\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                   '    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    DEBUG_PRINT("terrain: %d\\n", (lists - prims) / sizeof(TerrainTriangle));\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris u @2 check': [('    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                         '    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                         '1000);\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    DEBUG_PRINT("terrain: %d\\n", (lists - prims) / sizeof(TerrainTriangle));\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris u @3': [('    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    if (header == 0) {\n'
                   '    }\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                   '    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    DEBUG_PRINT("terrain: %d\\n", (lists - prims) / sizeof(TerrainTriangle));\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris u @3 check': [('    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                         '    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                         '1000);\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    DEBUG_PRINT("terrain: %d\\n", (lists - prims) / sizeof(TerrainTriangle));\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris u @4': [('    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    if (header == 0) {\n'
                   '    }\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                   '    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    DEBUG_PRINT("terrain: %d\\n", (lists - prims) / sizeof(TerrainTriangle));\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris u @4 check': [('    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                         '    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                         '1000);\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    DEBUG_PRINT("terrain: %d\\n", (lists - prims) / sizeof(TerrainTriangle));\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris u @5': [('    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    if (header == 0) {\n'
                   '    }\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                   '    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                   '    DEBUG_PRINT("terrain: %d\\n", (lists - prims) / sizeof(TerrainTriangle));\n')],
 'KB+tris u @5 check': [('    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                         '    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                         '1000);\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                         '    DEBUG_PRINT("terrain: %d\\n", (lists - prims) / sizeof(TerrainTriangle));\n')],
 'KB+tris ptr @0': [('    u32 header = grid->headerOffset;\n'
                     '    u32 prims = grid->primitivesOffset;\n'
                     '    u32 lists = grid->indexListsOffset;\n'
                     '    u32 cells = grid->cellsOffset;\n'
                     '\n'
                     '    if (header == 0) {\n'
                     '    }\n'
                     '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                     '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                     '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                     '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                     '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                     '    u32 header = grid->headerOffset;\n'
                     '    u32 prims = grid->primitivesOffset;\n'
                     '    u32 lists = grid->indexListsOffset;\n'
                     '    u32 cells = grid->cellsOffset;\n'
                     '\n'
                     '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                     '    DEBUG_PRINT("terrain: %d\\n", (TerrainTriangle*)TerrainGridIndexList - TerrainTriangles);\n'
                     '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                     '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                     '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                     '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                     '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris ptr @0 check': [('    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                           '    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                           '1000);\n'
                           '    DEBUG_PRINT("terrain: %d\\n", (TerrainTriangle*)TerrainGridIndexList - '
                           'TerrainTriangles);\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris ptr @1': [('    u32 header = grid->headerOffset;\n'
                     '    u32 prims = grid->primitivesOffset;\n'
                     '    u32 lists = grid->indexListsOffset;\n'
                     '    u32 cells = grid->cellsOffset;\n'
                     '\n'
                     '    if (header == 0) {\n'
                     '    }\n'
                     '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                     '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                     '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                     '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                     '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                     '    u32 header = grid->headerOffset;\n'
                     '    u32 prims = grid->primitivesOffset;\n'
                     '    u32 lists = grid->indexListsOffset;\n'
                     '    u32 cells = grid->cellsOffset;\n'
                     '\n'
                     '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                     '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                     '    DEBUG_PRINT("terrain: %d\\n", (TerrainTriangle*)TerrainGridIndexList - TerrainTriangles);\n'
                     '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                     '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                     '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                     '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris ptr @1 check': [('    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                           '    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                           '1000);\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    DEBUG_PRINT("terrain: %d\\n", (TerrainTriangle*)TerrainGridIndexList - '
                           'TerrainTriangles);\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris ptr @2': [('    u32 header = grid->headerOffset;\n'
                     '    u32 prims = grid->primitivesOffset;\n'
                     '    u32 lists = grid->indexListsOffset;\n'
                     '    u32 cells = grid->cellsOffset;\n'
                     '\n'
                     '    if (header == 0) {\n'
                     '    }\n'
                     '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                     '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                     '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                     '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                     '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                     '    u32 header = grid->headerOffset;\n'
                     '    u32 prims = grid->primitivesOffset;\n'
                     '    u32 lists = grid->indexListsOffset;\n'
                     '    u32 cells = grid->cellsOffset;\n'
                     '\n'
                     '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                     '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                     '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                     '    DEBUG_PRINT("terrain: %d\\n", (TerrainTriangle*)TerrainGridIndexList - TerrainTriangles);\n'
                     '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                     '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                     '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris ptr @2 check': [('    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                           '    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                           '1000);\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    DEBUG_PRINT("terrain: %d\\n", (TerrainTriangle*)TerrainGridIndexList - '
                           'TerrainTriangles);\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris ptr @3': [('    u32 header = grid->headerOffset;\n'
                     '    u32 prims = grid->primitivesOffset;\n'
                     '    u32 lists = grid->indexListsOffset;\n'
                     '    u32 cells = grid->cellsOffset;\n'
                     '\n'
                     '    if (header == 0) {\n'
                     '    }\n'
                     '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                     '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                     '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                     '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                     '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                     '    u32 header = grid->headerOffset;\n'
                     '    u32 prims = grid->primitivesOffset;\n'
                     '    u32 lists = grid->indexListsOffset;\n'
                     '    u32 cells = grid->cellsOffset;\n'
                     '\n'
                     '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                     '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                     '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                     '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                     '    DEBUG_PRINT("terrain: %d\\n", (TerrainTriangle*)TerrainGridIndexList - TerrainTriangles);\n'
                     '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                     '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris ptr @3 check': [('    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                           '    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                           '1000);\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    DEBUG_PRINT("terrain: %d\\n", (TerrainTriangle*)TerrainGridIndexList - '
                           'TerrainTriangles);\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris ptr @4': [('    u32 header = grid->headerOffset;\n'
                     '    u32 prims = grid->primitivesOffset;\n'
                     '    u32 lists = grid->indexListsOffset;\n'
                     '    u32 cells = grid->cellsOffset;\n'
                     '\n'
                     '    if (header == 0) {\n'
                     '    }\n'
                     '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                     '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                     '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                     '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                     '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                     '    u32 header = grid->headerOffset;\n'
                     '    u32 prims = grid->primitivesOffset;\n'
                     '    u32 lists = grid->indexListsOffset;\n'
                     '    u32 cells = grid->cellsOffset;\n'
                     '\n'
                     '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                     '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                     '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                     '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                     '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                     '    DEBUG_PRINT("terrain: %d\\n", (TerrainTriangle*)TerrainGridIndexList - TerrainTriangles);\n'
                     '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris ptr @4 check': [('    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                           '    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                           '1000);\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    DEBUG_PRINT("terrain: %d\\n", (TerrainTriangle*)TerrainGridIndexList - '
                           'TerrainTriangles);\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris ptr @5': [('    u32 header = grid->headerOffset;\n'
                     '    u32 prims = grid->primitivesOffset;\n'
                     '    u32 lists = grid->indexListsOffset;\n'
                     '    u32 cells = grid->cellsOffset;\n'
                     '\n'
                     '    if (header == 0) {\n'
                     '    }\n'
                     '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                     '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                     '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                     '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                     '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                     '    u32 header = grid->headerOffset;\n'
                     '    u32 prims = grid->primitivesOffset;\n'
                     '    u32 lists = grid->indexListsOffset;\n'
                     '    u32 cells = grid->cellsOffset;\n'
                     '\n'
                     '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                     '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                     '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                     '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                     '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                     '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                     '    DEBUG_PRINT("terrain: %d\\n", (TerrainTriangle*)TerrainGridIndexList - '
                     'TerrainTriangles);\n')],
 'KB+tris ptr @5 check': [('    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                           '    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                           '1000);\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                           '    DEBUG_PRINT("terrain: %d\\n", (TerrainTriangle*)TerrainGridIndexList - '
                           'TerrainTriangles);\n')],
 'KB+tris field @0': [('    u32 header = grid->headerOffset;\n'
                       '    u32 prims = grid->primitivesOffset;\n'
                       '    u32 lists = grid->indexListsOffset;\n'
                       '    u32 cells = grid->cellsOffset;\n'
                       '\n'
                       '    if (header == 0) {\n'
                       '    }\n'
                       '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                       '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                       '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                       '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                       '    u32 header = grid->headerOffset;\n'
                       '    u32 prims = grid->primitivesOffset;\n'
                       '    u32 lists = grid->indexListsOffset;\n'
                       '    u32 cells = grid->cellsOffset;\n'
                       '\n'
                       '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                       '    DEBUG_PRINT("terrain: %d\\n", grid->numPrimitives);\n'
                       '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                       '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                       '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                       '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris field @0 check': [('    u32 header = grid->headerOffset;\n'
                             '    u32 prims = grid->primitivesOffset;\n'
                             '    u32 lists = grid->indexListsOffset;\n'
                             '    u32 cells = grid->cellsOffset;\n'
                             '\n'
                             '    if (header == 0) {\n'
                             '    }\n'
                             '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                             '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                             '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                             '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                             '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                             '    u32 header = grid->headerOffset;\n'
                             '    u32 prims = grid->primitivesOffset;\n'
                             '    u32 lists = grid->indexListsOffset;\n'
                             '    u32 cells = grid->cellsOffset;\n'
                             '\n'
                             '    if (header == 0) {\n'
                             '    }\n'
                             '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                             '1000);\n'
                             '    DEBUG_PRINT("terrain: %d\\n", grid->numPrimitives);\n'
                             '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                             '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                             '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                             '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                             '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris field @1': [('    u32 header = grid->headerOffset;\n'
                       '    u32 prims = grid->primitivesOffset;\n'
                       '    u32 lists = grid->indexListsOffset;\n'
                       '    u32 cells = grid->cellsOffset;\n'
                       '\n'
                       '    if (header == 0) {\n'
                       '    }\n'
                       '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                       '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                       '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                       '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                       '    u32 header = grid->headerOffset;\n'
                       '    u32 prims = grid->primitivesOffset;\n'
                       '    u32 lists = grid->indexListsOffset;\n'
                       '    u32 cells = grid->cellsOffset;\n'
                       '\n'
                       '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                       '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                       '    DEBUG_PRINT("terrain: %d\\n", grid->numPrimitives);\n'
                       '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                       '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                       '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris field @1 check': [('    u32 header = grid->headerOffset;\n'
                             '    u32 prims = grid->primitivesOffset;\n'
                             '    u32 lists = grid->indexListsOffset;\n'
                             '    u32 cells = grid->cellsOffset;\n'
                             '\n'
                             '    if (header == 0) {\n'
                             '    }\n'
                             '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                             '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                             '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                             '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                             '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                             '    u32 header = grid->headerOffset;\n'
                             '    u32 prims = grid->primitivesOffset;\n'
                             '    u32 lists = grid->indexListsOffset;\n'
                             '    u32 cells = grid->cellsOffset;\n'
                             '\n'
                             '    if (header == 0) {\n'
                             '    }\n'
                             '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                             '1000);\n'
                             '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                             '    DEBUG_PRINT("terrain: %d\\n", grid->numPrimitives);\n'
                             '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                             '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                             '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                             '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris field @2': [('    u32 header = grid->headerOffset;\n'
                       '    u32 prims = grid->primitivesOffset;\n'
                       '    u32 lists = grid->indexListsOffset;\n'
                       '    u32 cells = grid->cellsOffset;\n'
                       '\n'
                       '    if (header == 0) {\n'
                       '    }\n'
                       '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                       '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                       '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                       '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                       '    u32 header = grid->headerOffset;\n'
                       '    u32 prims = grid->primitivesOffset;\n'
                       '    u32 lists = grid->indexListsOffset;\n'
                       '    u32 cells = grid->cellsOffset;\n'
                       '\n'
                       '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                       '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                       '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                       '    DEBUG_PRINT("terrain: %d\\n", grid->numPrimitives);\n'
                       '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                       '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris field @2 check': [('    u32 header = grid->headerOffset;\n'
                             '    u32 prims = grid->primitivesOffset;\n'
                             '    u32 lists = grid->indexListsOffset;\n'
                             '    u32 cells = grid->cellsOffset;\n'
                             '\n'
                             '    if (header == 0) {\n'
                             '    }\n'
                             '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                             '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                             '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                             '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                             '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                             '    u32 header = grid->headerOffset;\n'
                             '    u32 prims = grid->primitivesOffset;\n'
                             '    u32 lists = grid->indexListsOffset;\n'
                             '    u32 cells = grid->cellsOffset;\n'
                             '\n'
                             '    if (header == 0) {\n'
                             '    }\n'
                             '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                             '1000);\n'
                             '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                             '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                             '    DEBUG_PRINT("terrain: %d\\n", grid->numPrimitives);\n'
                             '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                             '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                             '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris field @3': [('    u32 header = grid->headerOffset;\n'
                       '    u32 prims = grid->primitivesOffset;\n'
                       '    u32 lists = grid->indexListsOffset;\n'
                       '    u32 cells = grid->cellsOffset;\n'
                       '\n'
                       '    if (header == 0) {\n'
                       '    }\n'
                       '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                       '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                       '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                       '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                       '    u32 header = grid->headerOffset;\n'
                       '    u32 prims = grid->primitivesOffset;\n'
                       '    u32 lists = grid->indexListsOffset;\n'
                       '    u32 cells = grid->cellsOffset;\n'
                       '\n'
                       '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                       '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                       '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                       '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    DEBUG_PRINT("terrain: %d\\n", grid->numPrimitives);\n'
                       '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                       '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris field @3 check': [('    u32 header = grid->headerOffset;\n'
                             '    u32 prims = grid->primitivesOffset;\n'
                             '    u32 lists = grid->indexListsOffset;\n'
                             '    u32 cells = grid->cellsOffset;\n'
                             '\n'
                             '    if (header == 0) {\n'
                             '    }\n'
                             '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                             '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                             '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                             '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                             '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                             '    u32 header = grid->headerOffset;\n'
                             '    u32 prims = grid->primitivesOffset;\n'
                             '    u32 lists = grid->indexListsOffset;\n'
                             '    u32 cells = grid->cellsOffset;\n'
                             '\n'
                             '    if (header == 0) {\n'
                             '    }\n'
                             '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                             '1000);\n'
                             '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                             '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                             '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                             '    DEBUG_PRINT("terrain: %d\\n", grid->numPrimitives);\n'
                             '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                             '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris field @4': [('    u32 header = grid->headerOffset;\n'
                       '    u32 prims = grid->primitivesOffset;\n'
                       '    u32 lists = grid->indexListsOffset;\n'
                       '    u32 cells = grid->cellsOffset;\n'
                       '\n'
                       '    if (header == 0) {\n'
                       '    }\n'
                       '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                       '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                       '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                       '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                       '    u32 header = grid->headerOffset;\n'
                       '    u32 prims = grid->primitivesOffset;\n'
                       '    u32 lists = grid->indexListsOffset;\n'
                       '    u32 cells = grid->cellsOffset;\n'
                       '\n'
                       '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                       '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                       '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                       '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                       '    DEBUG_PRINT("terrain: %d\\n", grid->numPrimitives);\n'
                       '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris field @4 check': [('    u32 header = grid->headerOffset;\n'
                             '    u32 prims = grid->primitivesOffset;\n'
                             '    u32 lists = grid->indexListsOffset;\n'
                             '    u32 cells = grid->cellsOffset;\n'
                             '\n'
                             '    if (header == 0) {\n'
                             '    }\n'
                             '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                             '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                             '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                             '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                             '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                             '    u32 header = grid->headerOffset;\n'
                             '    u32 prims = grid->primitivesOffset;\n'
                             '    u32 lists = grid->indexListsOffset;\n'
                             '    u32 cells = grid->cellsOffset;\n'
                             '\n'
                             '    if (header == 0) {\n'
                             '    }\n'
                             '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                             '1000);\n'
                             '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                             '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                             '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                             '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                             '    DEBUG_PRINT("terrain: %d\\n", grid->numPrimitives);\n'
                             '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris field @5': [('    u32 header = grid->headerOffset;\n'
                       '    u32 prims = grid->primitivesOffset;\n'
                       '    u32 lists = grid->indexListsOffset;\n'
                       '    u32 cells = grid->cellsOffset;\n'
                       '\n'
                       '    if (header == 0) {\n'
                       '    }\n'
                       '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                       '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                       '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                       '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                       '    u32 header = grid->headerOffset;\n'
                       '    u32 prims = grid->primitivesOffset;\n'
                       '    u32 lists = grid->indexListsOffset;\n'
                       '    u32 cells = grid->cellsOffset;\n'
                       '\n'
                       '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                       '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                       '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                       '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                       '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                       '    DEBUG_PRINT("terrain: %d\\n", grid->numPrimitives);\n')],
 'KB+tris field @5 check': [('    u32 header = grid->headerOffset;\n'
                             '    u32 prims = grid->primitivesOffset;\n'
                             '    u32 lists = grid->indexListsOffset;\n'
                             '    u32 cells = grid->cellsOffset;\n'
                             '\n'
                             '    if (header == 0) {\n'
                             '    }\n'
                             '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                             '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                             '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                             '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                             '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                             '    u32 header = grid->headerOffset;\n'
                             '    u32 prims = grid->primitivesOffset;\n'
                             '    u32 lists = grid->indexListsOffset;\n'
                             '    u32 cells = grid->cellsOffset;\n'
                             '\n'
                             '    if (header == 0) {\n'
                             '    }\n'
                             '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                             '1000);\n'
                             '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                             '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                             '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                             '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                             '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                             '    DEBUG_PRINT("terrain: %d\\n", grid->numPrimitives);\n')],
 'KB+tris field int @0': [('    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                           '    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                           '1000);\n'
                           '    DEBUG_PRINT("terrain: %d\\n", (int)grid->numPrimitives);\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris field int @0 check': [('    u32 header = grid->headerOffset;\n'
                                 '    u32 prims = grid->primitivesOffset;\n'
                                 '    u32 lists = grid->indexListsOffset;\n'
                                 '    u32 cells = grid->cellsOffset;\n'
                                 '\n'
                                 '    if (header == 0) {\n'
                                 '    }\n'
                                 '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                                 '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                                 '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                                 '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                                 '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                 '    u32 header = grid->headerOffset;\n'
                                 '    u32 prims = grid->primitivesOffset;\n'
                                 '    u32 lists = grid->indexListsOffset;\n'
                                 '    u32 cells = grid->cellsOffset;\n'
                                 '\n'
                                 '    if (header == 0) {\n'
                                 '    }\n'
                                 '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) '
                                 '/ 1000);\n'
                                 '    DEBUG_PRINT("terrain: %d\\n", (int)grid->numPrimitives);\n'
                                 '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                                 '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                                 '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                                 '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                                 '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris field int @1': [('    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                           '    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                           '1000);\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    DEBUG_PRINT("terrain: %d\\n", (int)grid->numPrimitives);\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris field int @1 check': [('    u32 header = grid->headerOffset;\n'
                                 '    u32 prims = grid->primitivesOffset;\n'
                                 '    u32 lists = grid->indexListsOffset;\n'
                                 '    u32 cells = grid->cellsOffset;\n'
                                 '\n'
                                 '    if (header == 0) {\n'
                                 '    }\n'
                                 '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                                 '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                                 '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                                 '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                                 '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                 '    u32 header = grid->headerOffset;\n'
                                 '    u32 prims = grid->primitivesOffset;\n'
                                 '    u32 lists = grid->indexListsOffset;\n'
                                 '    u32 cells = grid->cellsOffset;\n'
                                 '\n'
                                 '    if (header == 0) {\n'
                                 '    }\n'
                                 '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) '
                                 '/ 1000);\n'
                                 '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                                 '    DEBUG_PRINT("terrain: %d\\n", (int)grid->numPrimitives);\n'
                                 '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                                 '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                                 '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                                 '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris field int @2': [('    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                           '    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                           '1000);\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    DEBUG_PRINT("terrain: %d\\n", (int)grid->numPrimitives);\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris field int @2 check': [('    u32 header = grid->headerOffset;\n'
                                 '    u32 prims = grid->primitivesOffset;\n'
                                 '    u32 lists = grid->indexListsOffset;\n'
                                 '    u32 cells = grid->cellsOffset;\n'
                                 '\n'
                                 '    if (header == 0) {\n'
                                 '    }\n'
                                 '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                                 '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                                 '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                                 '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                                 '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                 '    u32 header = grid->headerOffset;\n'
                                 '    u32 prims = grid->primitivesOffset;\n'
                                 '    u32 lists = grid->indexListsOffset;\n'
                                 '    u32 cells = grid->cellsOffset;\n'
                                 '\n'
                                 '    if (header == 0) {\n'
                                 '    }\n'
                                 '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) '
                                 '/ 1000);\n'
                                 '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                                 '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                                 '    DEBUG_PRINT("terrain: %d\\n", (int)grid->numPrimitives);\n'
                                 '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                                 '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                                 '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris field int @3': [('    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                           '    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                           '1000);\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    DEBUG_PRINT("terrain: %d\\n", (int)grid->numPrimitives);\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris field int @3 check': [('    u32 header = grid->headerOffset;\n'
                                 '    u32 prims = grid->primitivesOffset;\n'
                                 '    u32 lists = grid->indexListsOffset;\n'
                                 '    u32 cells = grid->cellsOffset;\n'
                                 '\n'
                                 '    if (header == 0) {\n'
                                 '    }\n'
                                 '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                                 '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                                 '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                                 '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                                 '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                 '    u32 header = grid->headerOffset;\n'
                                 '    u32 prims = grid->primitivesOffset;\n'
                                 '    u32 lists = grid->indexListsOffset;\n'
                                 '    u32 cells = grid->cellsOffset;\n'
                                 '\n'
                                 '    if (header == 0) {\n'
                                 '    }\n'
                                 '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) '
                                 '/ 1000);\n'
                                 '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                                 '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                                 '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                                 '    DEBUG_PRINT("terrain: %d\\n", (int)grid->numPrimitives);\n'
                                 '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                                 '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris field int @4': [('    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                           '    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                           '1000);\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    DEBUG_PRINT("terrain: %d\\n", (int)grid->numPrimitives);\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris field int @4 check': [('    u32 header = grid->headerOffset;\n'
                                 '    u32 prims = grid->primitivesOffset;\n'
                                 '    u32 lists = grid->indexListsOffset;\n'
                                 '    u32 cells = grid->cellsOffset;\n'
                                 '\n'
                                 '    if (header == 0) {\n'
                                 '    }\n'
                                 '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                                 '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                                 '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                                 '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                                 '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                 '    u32 header = grid->headerOffset;\n'
                                 '    u32 prims = grid->primitivesOffset;\n'
                                 '    u32 lists = grid->indexListsOffset;\n'
                                 '    u32 cells = grid->cellsOffset;\n'
                                 '\n'
                                 '    if (header == 0) {\n'
                                 '    }\n'
                                 '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) '
                                 '/ 1000);\n'
                                 '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                                 '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                                 '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                                 '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                                 '    DEBUG_PRINT("terrain: %d\\n", (int)grid->numPrimitives);\n'
                                 '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+tris field int @5': [('    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                           '    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                           '1000);\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                           '    DEBUG_PRINT("terrain: %d\\n", (int)grid->numPrimitives);\n')],
 'KB+tris field int @5 check': [('    u32 header = grid->headerOffset;\n'
                                 '    u32 prims = grid->primitivesOffset;\n'
                                 '    u32 lists = grid->indexListsOffset;\n'
                                 '    u32 cells = grid->cellsOffset;\n'
                                 '\n'
                                 '    if (header == 0) {\n'
                                 '    }\n'
                                 '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                                 '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                                 '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                                 '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                                 '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                 '    u32 header = grid->headerOffset;\n'
                                 '    u32 prims = grid->primitivesOffset;\n'
                                 '    u32 lists = grid->indexListsOffset;\n'
                                 '    u32 cells = grid->cellsOffset;\n'
                                 '\n'
                                 '    if (header == 0) {\n'
                                 '    }\n'
                                 '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) '
                                 '/ 1000);\n'
                                 '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                                 '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                                 '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                                 '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                                 '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                                 '    DEBUG_PRINT("terrain: %d\\n", (int)grid->numPrimitives);\n')],
 'KB+indices s @0': [('    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                      '    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                      '    DEBUG_PRINT("terrain: %d\\n", (s32)(cells - lists) / (s32)sizeof(u16));\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+indices s @0 check': [('    u32 header = grid->headerOffset;\n'
                            '    u32 prims = grid->primitivesOffset;\n'
                            '    u32 lists = grid->indexListsOffset;\n'
                            '    u32 cells = grid->cellsOffset;\n'
                            '\n'
                            '    if (header == 0) {\n'
                            '    }\n'
                            '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                            '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                            '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                            '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                            '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                            '    u32 header = grid->headerOffset;\n'
                            '    u32 prims = grid->primitivesOffset;\n'
                            '    u32 lists = grid->indexListsOffset;\n'
                            '    u32 cells = grid->cellsOffset;\n'
                            '\n'
                            '    if (header == 0) {\n'
                            '    }\n'
                            '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                            '1000);\n'
                            '    DEBUG_PRINT("terrain: %d\\n", (s32)(cells - lists) / (s32)sizeof(u16));\n'
                            '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                            '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                            '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                            '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                            '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+indices s @1': [('    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                      '    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    DEBUG_PRINT("terrain: %d\\n", (s32)(cells - lists) / (s32)sizeof(u16));\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+indices s @1 check': [('    u32 header = grid->headerOffset;\n'
                            '    u32 prims = grid->primitivesOffset;\n'
                            '    u32 lists = grid->indexListsOffset;\n'
                            '    u32 cells = grid->cellsOffset;\n'
                            '\n'
                            '    if (header == 0) {\n'
                            '    }\n'
                            '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                            '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                            '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                            '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                            '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                            '    u32 header = grid->headerOffset;\n'
                            '    u32 prims = grid->primitivesOffset;\n'
                            '    u32 lists = grid->indexListsOffset;\n'
                            '    u32 cells = grid->cellsOffset;\n'
                            '\n'
                            '    if (header == 0) {\n'
                            '    }\n'
                            '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                            '1000);\n'
                            '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                            '    DEBUG_PRINT("terrain: %d\\n", (s32)(cells - lists) / (s32)sizeof(u16));\n'
                            '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                            '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                            '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                            '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+indices s @2': [('    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                      '    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    DEBUG_PRINT("terrain: %d\\n", (s32)(cells - lists) / (s32)sizeof(u16));\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+indices s @2 check': [('    u32 header = grid->headerOffset;\n'
                            '    u32 prims = grid->primitivesOffset;\n'
                            '    u32 lists = grid->indexListsOffset;\n'
                            '    u32 cells = grid->cellsOffset;\n'
                            '\n'
                            '    if (header == 0) {\n'
                            '    }\n'
                            '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                            '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                            '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                            '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                            '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                            '    u32 header = grid->headerOffset;\n'
                            '    u32 prims = grid->primitivesOffset;\n'
                            '    u32 lists = grid->indexListsOffset;\n'
                            '    u32 cells = grid->cellsOffset;\n'
                            '\n'
                            '    if (header == 0) {\n'
                            '    }\n'
                            '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                            '1000);\n'
                            '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                            '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                            '    DEBUG_PRINT("terrain: %d\\n", (s32)(cells - lists) / (s32)sizeof(u16));\n'
                            '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                            '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                            '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+indices s @3': [('    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                      '    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    DEBUG_PRINT("terrain: %d\\n", (s32)(cells - lists) / (s32)sizeof(u16));\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+indices s @3 check': [('    u32 header = grid->headerOffset;\n'
                            '    u32 prims = grid->primitivesOffset;\n'
                            '    u32 lists = grid->indexListsOffset;\n'
                            '    u32 cells = grid->cellsOffset;\n'
                            '\n'
                            '    if (header == 0) {\n'
                            '    }\n'
                            '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                            '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                            '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                            '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                            '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                            '    u32 header = grid->headerOffset;\n'
                            '    u32 prims = grid->primitivesOffset;\n'
                            '    u32 lists = grid->indexListsOffset;\n'
                            '    u32 cells = grid->cellsOffset;\n'
                            '\n'
                            '    if (header == 0) {\n'
                            '    }\n'
                            '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                            '1000);\n'
                            '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                            '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                            '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                            '    DEBUG_PRINT("terrain: %d\\n", (s32)(cells - lists) / (s32)sizeof(u16));\n'
                            '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                            '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+indices s @4': [('    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                      '    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    DEBUG_PRINT("terrain: %d\\n", (s32)(cells - lists) / (s32)sizeof(u16));\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+indices s @4 check': [('    u32 header = grid->headerOffset;\n'
                            '    u32 prims = grid->primitivesOffset;\n'
                            '    u32 lists = grid->indexListsOffset;\n'
                            '    u32 cells = grid->cellsOffset;\n'
                            '\n'
                            '    if (header == 0) {\n'
                            '    }\n'
                            '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                            '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                            '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                            '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                            '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                            '    u32 header = grid->headerOffset;\n'
                            '    u32 prims = grid->primitivesOffset;\n'
                            '    u32 lists = grid->indexListsOffset;\n'
                            '    u32 cells = grid->cellsOffset;\n'
                            '\n'
                            '    if (header == 0) {\n'
                            '    }\n'
                            '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                            '1000);\n'
                            '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                            '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                            '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                            '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                            '    DEBUG_PRINT("terrain: %d\\n", (s32)(cells - lists) / (s32)sizeof(u16));\n'
                            '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+indices s @5': [('    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                      '    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                      '    DEBUG_PRINT("terrain: %d\\n", (s32)(cells - lists) / (s32)sizeof(u16));\n')],
 'KB+indices s @5 check': [('    u32 header = grid->headerOffset;\n'
                            '    u32 prims = grid->primitivesOffset;\n'
                            '    u32 lists = grid->indexListsOffset;\n'
                            '    u32 cells = grid->cellsOffset;\n'
                            '\n'
                            '    if (header == 0) {\n'
                            '    }\n'
                            '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                            '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                            '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                            '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                            '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                            '    u32 header = grid->headerOffset;\n'
                            '    u32 prims = grid->primitivesOffset;\n'
                            '    u32 lists = grid->indexListsOffset;\n'
                            '    u32 cells = grid->cellsOffset;\n'
                            '\n'
                            '    if (header == 0) {\n'
                            '    }\n'
                            '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                            '1000);\n'
                            '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                            '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                            '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                            '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                            '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                            '    DEBUG_PRINT("terrain: %d\\n", (s32)(cells - lists) / (s32)sizeof(u16));\n')],
 'KB+indices ptr @0': [('    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    if (header == 0) {\n'
                        '    }\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                        '    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                        '1000);\n'
                        '    DEBUG_PRINT("terrain: %d\\n", TerrainGridCells - TerrainGridIndexList);\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+indices ptr @0 check': [('    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n'
                              '\n'
                              '    if (header == 0) {\n'
                              '    }\n'
                              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                              '    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n'
                              '\n'
                              '    if (header == 0) {\n'
                              '    }\n'
                              '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                              '1000);\n'
                              '    DEBUG_PRINT("terrain: %d\\n", TerrainGridCells - TerrainGridIndexList);\n'
                              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+indices ptr @1': [('    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    if (header == 0) {\n'
                        '    }\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                        '    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                        '1000);\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    DEBUG_PRINT("terrain: %d\\n", TerrainGridCells - TerrainGridIndexList);\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+indices ptr @1 check': [('    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n'
                              '\n'
                              '    if (header == 0) {\n'
                              '    }\n'
                              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                              '    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n'
                              '\n'
                              '    if (header == 0) {\n'
                              '    }\n'
                              '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                              '1000);\n'
                              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                              '    DEBUG_PRINT("terrain: %d\\n", TerrainGridCells - TerrainGridIndexList);\n'
                              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+indices ptr @2': [('    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    if (header == 0) {\n'
                        '    }\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                        '    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                        '1000);\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    DEBUG_PRINT("terrain: %d\\n", TerrainGridCells - TerrainGridIndexList);\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+indices ptr @2 check': [('    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n'
                              '\n'
                              '    if (header == 0) {\n'
                              '    }\n'
                              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                              '    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n'
                              '\n'
                              '    if (header == 0) {\n'
                              '    }\n'
                              '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                              '1000);\n'
                              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                              '    DEBUG_PRINT("terrain: %d\\n", TerrainGridCells - TerrainGridIndexList);\n'
                              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+indices ptr @3': [('    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    if (header == 0) {\n'
                        '    }\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                        '    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                        '1000);\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    DEBUG_PRINT("terrain: %d\\n", TerrainGridCells - TerrainGridIndexList);\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+indices ptr @3 check': [('    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n'
                              '\n'
                              '    if (header == 0) {\n'
                              '    }\n'
                              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                              '    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n'
                              '\n'
                              '    if (header == 0) {\n'
                              '    }\n'
                              '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                              '1000);\n'
                              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                              '    DEBUG_PRINT("terrain: %d\\n", TerrainGridCells - TerrainGridIndexList);\n'
                              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+indices ptr @4': [('    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    if (header == 0) {\n'
                        '    }\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                        '    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                        '1000);\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    DEBUG_PRINT("terrain: %d\\n", TerrainGridCells - TerrainGridIndexList);\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+indices ptr @4 check': [('    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n'
                              '\n'
                              '    if (header == 0) {\n'
                              '    }\n'
                              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                              '    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n'
                              '\n'
                              '    if (header == 0) {\n'
                              '    }\n'
                              '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                              '1000);\n'
                              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                              '    DEBUG_PRINT("terrain: %d\\n", TerrainGridCells - TerrainGridIndexList);\n'
                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+indices ptr @5': [('    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    if (header == 0) {\n'
                        '    }\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                        '    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                        '1000);\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                        '    DEBUG_PRINT("terrain: %d\\n", TerrainGridCells - TerrainGridIndexList);\n')],
 'KB+indices ptr @5 check': [('    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n'
                              '\n'
                              '    if (header == 0) {\n'
                              '    }\n'
                              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                              '    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n'
                              '\n'
                              '    if (header == 0) {\n'
                              '    }\n'
                              '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                              '1000);\n'
                              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                              '    DEBUG_PRINT("terrain: %d\\n", TerrainGridCells - TerrainGridIndexList);\n')],
 'KB+dims @0': [('    u32 header = grid->headerOffset;\n'
                 '    u32 prims = grid->primitivesOffset;\n'
                 '    u32 lists = grid->indexListsOffset;\n'
                 '    u32 cells = grid->cellsOffset;\n'
                 '\n'
                 '    if (header == 0) {\n'
                 '    }\n'
                 '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                 '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                 '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                 '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                 '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                 '    u32 header = grid->headerOffset;\n'
                 '    u32 prims = grid->primitivesOffset;\n'
                 '    u32 lists = grid->indexListsOffset;\n'
                 '    u32 cells = grid->cellsOffset;\n'
                 '\n'
                 '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                 '    DEBUG_PRINT("terrain: %d\\n", TerrainGrid->cellsX, TerrainGrid->cellsZ);\n'
                 '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                 '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                 '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                 '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                 '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+dims @0 check': [('    u32 header = grid->headerOffset;\n'
                       '    u32 prims = grid->primitivesOffset;\n'
                       '    u32 lists = grid->indexListsOffset;\n'
                       '    u32 cells = grid->cellsOffset;\n'
                       '\n'
                       '    if (header == 0) {\n'
                       '    }\n'
                       '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                       '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                       '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                       '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                       '    u32 header = grid->headerOffset;\n'
                       '    u32 prims = grid->primitivesOffset;\n'
                       '    u32 lists = grid->indexListsOffset;\n'
                       '    u32 cells = grid->cellsOffset;\n'
                       '\n'
                       '    if (header == 0) {\n'
                       '    }\n'
                       '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                       '    DEBUG_PRINT("terrain: %d\\n", TerrainGrid->cellsX, TerrainGrid->cellsZ);\n'
                       '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                       '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                       '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                       '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+dims @1': [('    u32 header = grid->headerOffset;\n'
                 '    u32 prims = grid->primitivesOffset;\n'
                 '    u32 lists = grid->indexListsOffset;\n'
                 '    u32 cells = grid->cellsOffset;\n'
                 '\n'
                 '    if (header == 0) {\n'
                 '    }\n'
                 '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                 '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                 '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                 '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                 '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                 '    u32 header = grid->headerOffset;\n'
                 '    u32 prims = grid->primitivesOffset;\n'
                 '    u32 lists = grid->indexListsOffset;\n'
                 '    u32 cells = grid->cellsOffset;\n'
                 '\n'
                 '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                 '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                 '    DEBUG_PRINT("terrain: %d\\n", TerrainGrid->cellsX, TerrainGrid->cellsZ);\n'
                 '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                 '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                 '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                 '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+dims @1 check': [('    u32 header = grid->headerOffset;\n'
                       '    u32 prims = grid->primitivesOffset;\n'
                       '    u32 lists = grid->indexListsOffset;\n'
                       '    u32 cells = grid->cellsOffset;\n'
                       '\n'
                       '    if (header == 0) {\n'
                       '    }\n'
                       '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                       '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                       '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                       '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                       '    u32 header = grid->headerOffset;\n'
                       '    u32 prims = grid->primitivesOffset;\n'
                       '    u32 lists = grid->indexListsOffset;\n'
                       '    u32 cells = grid->cellsOffset;\n'
                       '\n'
                       '    if (header == 0) {\n'
                       '    }\n'
                       '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                       '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                       '    DEBUG_PRINT("terrain: %d\\n", TerrainGrid->cellsX, TerrainGrid->cellsZ);\n'
                       '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                       '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                       '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+dims @2': [('    u32 header = grid->headerOffset;\n'
                 '    u32 prims = grid->primitivesOffset;\n'
                 '    u32 lists = grid->indexListsOffset;\n'
                 '    u32 cells = grid->cellsOffset;\n'
                 '\n'
                 '    if (header == 0) {\n'
                 '    }\n'
                 '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                 '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                 '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                 '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                 '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                 '    u32 header = grid->headerOffset;\n'
                 '    u32 prims = grid->primitivesOffset;\n'
                 '    u32 lists = grid->indexListsOffset;\n'
                 '    u32 cells = grid->cellsOffset;\n'
                 '\n'
                 '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                 '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                 '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                 '    DEBUG_PRINT("terrain: %d\\n", TerrainGrid->cellsX, TerrainGrid->cellsZ);\n'
                 '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                 '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                 '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+dims @2 check': [('    u32 header = grid->headerOffset;\n'
                       '    u32 prims = grid->primitivesOffset;\n'
                       '    u32 lists = grid->indexListsOffset;\n'
                       '    u32 cells = grid->cellsOffset;\n'
                       '\n'
                       '    if (header == 0) {\n'
                       '    }\n'
                       '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                       '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                       '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                       '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                       '    u32 header = grid->headerOffset;\n'
                       '    u32 prims = grid->primitivesOffset;\n'
                       '    u32 lists = grid->indexListsOffset;\n'
                       '    u32 cells = grid->cellsOffset;\n'
                       '\n'
                       '    if (header == 0) {\n'
                       '    }\n'
                       '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                       '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                       '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                       '    DEBUG_PRINT("terrain: %d\\n", TerrainGrid->cellsX, TerrainGrid->cellsZ);\n'
                       '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                       '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+dims @3': [('    u32 header = grid->headerOffset;\n'
                 '    u32 prims = grid->primitivesOffset;\n'
                 '    u32 lists = grid->indexListsOffset;\n'
                 '    u32 cells = grid->cellsOffset;\n'
                 '\n'
                 '    if (header == 0) {\n'
                 '    }\n'
                 '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                 '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                 '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                 '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                 '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                 '    u32 header = grid->headerOffset;\n'
                 '    u32 prims = grid->primitivesOffset;\n'
                 '    u32 lists = grid->indexListsOffset;\n'
                 '    u32 cells = grid->cellsOffset;\n'
                 '\n'
                 '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                 '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                 '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                 '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                 '    DEBUG_PRINT("terrain: %d\\n", TerrainGrid->cellsX, TerrainGrid->cellsZ);\n'
                 '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                 '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+dims @3 check': [('    u32 header = grid->headerOffset;\n'
                       '    u32 prims = grid->primitivesOffset;\n'
                       '    u32 lists = grid->indexListsOffset;\n'
                       '    u32 cells = grid->cellsOffset;\n'
                       '\n'
                       '    if (header == 0) {\n'
                       '    }\n'
                       '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                       '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                       '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                       '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                       '    u32 header = grid->headerOffset;\n'
                       '    u32 prims = grid->primitivesOffset;\n'
                       '    u32 lists = grid->indexListsOffset;\n'
                       '    u32 cells = grid->cellsOffset;\n'
                       '\n'
                       '    if (header == 0) {\n'
                       '    }\n'
                       '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                       '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                       '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                       '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    DEBUG_PRINT("terrain: %d\\n", TerrainGrid->cellsX, TerrainGrid->cellsZ);\n'
                       '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                       '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+dims @4': [('    u32 header = grid->headerOffset;\n'
                 '    u32 prims = grid->primitivesOffset;\n'
                 '    u32 lists = grid->indexListsOffset;\n'
                 '    u32 cells = grid->cellsOffset;\n'
                 '\n'
                 '    if (header == 0) {\n'
                 '    }\n'
                 '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                 '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                 '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                 '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                 '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                 '    u32 header = grid->headerOffset;\n'
                 '    u32 prims = grid->primitivesOffset;\n'
                 '    u32 lists = grid->indexListsOffset;\n'
                 '    u32 cells = grid->cellsOffset;\n'
                 '\n'
                 '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                 '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                 '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                 '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                 '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                 '    DEBUG_PRINT("terrain: %d\\n", TerrainGrid->cellsX, TerrainGrid->cellsZ);\n'
                 '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+dims @4 check': [('    u32 header = grid->headerOffset;\n'
                       '    u32 prims = grid->primitivesOffset;\n'
                       '    u32 lists = grid->indexListsOffset;\n'
                       '    u32 cells = grid->cellsOffset;\n'
                       '\n'
                       '    if (header == 0) {\n'
                       '    }\n'
                       '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                       '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                       '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                       '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                       '    u32 header = grid->headerOffset;\n'
                       '    u32 prims = grid->primitivesOffset;\n'
                       '    u32 lists = grid->indexListsOffset;\n'
                       '    u32 cells = grid->cellsOffset;\n'
                       '\n'
                       '    if (header == 0) {\n'
                       '    }\n'
                       '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                       '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                       '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                       '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                       '    DEBUG_PRINT("terrain: %d\\n", TerrainGrid->cellsX, TerrainGrid->cellsZ);\n'
                       '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+dims @5': [('    u32 header = grid->headerOffset;\n'
                 '    u32 prims = grid->primitivesOffset;\n'
                 '    u32 lists = grid->indexListsOffset;\n'
                 '    u32 cells = grid->cellsOffset;\n'
                 '\n'
                 '    if (header == 0) {\n'
                 '    }\n'
                 '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                 '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                 '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                 '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                 '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                 '    u32 header = grid->headerOffset;\n'
                 '    u32 prims = grid->primitivesOffset;\n'
                 '    u32 lists = grid->indexListsOffset;\n'
                 '    u32 cells = grid->cellsOffset;\n'
                 '\n'
                 '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                 '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                 '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                 '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                 '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                 '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                 '    DEBUG_PRINT("terrain: %d\\n", TerrainGrid->cellsX, TerrainGrid->cellsZ);\n')],
 'KB+dims @5 check': [('    u32 header = grid->headerOffset;\n'
                       '    u32 prims = grid->primitivesOffset;\n'
                       '    u32 lists = grid->indexListsOffset;\n'
                       '    u32 cells = grid->cellsOffset;\n'
                       '\n'
                       '    if (header == 0) {\n'
                       '    }\n'
                       '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                       '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                       '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                       '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                       '    u32 header = grid->headerOffset;\n'
                       '    u32 prims = grid->primitivesOffset;\n'
                       '    u32 lists = grid->indexListsOffset;\n'
                       '    u32 cells = grid->cellsOffset;\n'
                       '\n'
                       '    if (header == 0) {\n'
                       '    }\n'
                       '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                       '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                       '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                       '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                       '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                       '    DEBUG_PRINT("terrain: %d\\n", TerrainGrid->cellsX, TerrainGrid->cellsZ);\n')],
 'KB+course @0': [('    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    if (header == 0) {\n'
                   '    }\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                   '    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                   '    DEBUG_PRINT("terrain: %d\\n", CourseId);\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+course @0 check': [('    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                         '    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                         '1000);\n'
                         '    DEBUG_PRINT("terrain: %d\\n", CourseId);\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+course @1': [('    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    if (header == 0) {\n'
                   '    }\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                   '    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    DEBUG_PRINT("terrain: %d\\n", CourseId);\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+course @1 check': [('    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                         '    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                         '1000);\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    DEBUG_PRINT("terrain: %d\\n", CourseId);\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+course @2': [('    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    if (header == 0) {\n'
                   '    }\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                   '    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    DEBUG_PRINT("terrain: %d\\n", CourseId);\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+course @2 check': [('    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                         '    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                         '1000);\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    DEBUG_PRINT("terrain: %d\\n", CourseId);\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+course @3': [('    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    if (header == 0) {\n'
                   '    }\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                   '    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    DEBUG_PRINT("terrain: %d\\n", CourseId);\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+course @3 check': [('    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                         '    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                         '1000);\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    DEBUG_PRINT("terrain: %d\\n", CourseId);\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+course @4': [('    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    if (header == 0) {\n'
                   '    }\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                   '    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    DEBUG_PRINT("terrain: %d\\n", CourseId);\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+course @4 check': [('    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                         '    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                         '1000);\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    DEBUG_PRINT("terrain: %d\\n", CourseId);\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+course @5': [('    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    if (header == 0) {\n'
                   '    }\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                   '    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                   '    DEBUG_PRINT("terrain: %d\\n", CourseId);\n')],
 'KB+course @5 check': [('    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                         '    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                         '1000);\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                         '    DEBUG_PRINT("terrain: %d\\n", CourseId);\n')],
 'KB+course int @0': [('    u32 header = grid->headerOffset;\n'
                       '    u32 prims = grid->primitivesOffset;\n'
                       '    u32 lists = grid->indexListsOffset;\n'
                       '    u32 cells = grid->cellsOffset;\n'
                       '\n'
                       '    if (header == 0) {\n'
                       '    }\n'
                       '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                       '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                       '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                       '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                       '    u32 header = grid->headerOffset;\n'
                       '    u32 prims = grid->primitivesOffset;\n'
                       '    u32 lists = grid->indexListsOffset;\n'
                       '    u32 cells = grid->cellsOffset;\n'
                       '\n'
                       '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                       '    DEBUG_PRINT("terrain: %d\\n", (int)CourseId);\n'
                       '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                       '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                       '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                       '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+course int @0 check': [('    u32 header = grid->headerOffset;\n'
                             '    u32 prims = grid->primitivesOffset;\n'
                             '    u32 lists = grid->indexListsOffset;\n'
                             '    u32 cells = grid->cellsOffset;\n'
                             '\n'
                             '    if (header == 0) {\n'
                             '    }\n'
                             '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                             '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                             '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                             '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                             '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                             '    u32 header = grid->headerOffset;\n'
                             '    u32 prims = grid->primitivesOffset;\n'
                             '    u32 lists = grid->indexListsOffset;\n'
                             '    u32 cells = grid->cellsOffset;\n'
                             '\n'
                             '    if (header == 0) {\n'
                             '    }\n'
                             '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                             '1000);\n'
                             '    DEBUG_PRINT("terrain: %d\\n", (int)CourseId);\n'
                             '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                             '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                             '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                             '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                             '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+course int @1': [('    u32 header = grid->headerOffset;\n'
                       '    u32 prims = grid->primitivesOffset;\n'
                       '    u32 lists = grid->indexListsOffset;\n'
                       '    u32 cells = grid->cellsOffset;\n'
                       '\n'
                       '    if (header == 0) {\n'
                       '    }\n'
                       '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                       '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                       '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                       '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                       '    u32 header = grid->headerOffset;\n'
                       '    u32 prims = grid->primitivesOffset;\n'
                       '    u32 lists = grid->indexListsOffset;\n'
                       '    u32 cells = grid->cellsOffset;\n'
                       '\n'
                       '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                       '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                       '    DEBUG_PRINT("terrain: %d\\n", (int)CourseId);\n'
                       '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                       '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                       '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+course int @1 check': [('    u32 header = grid->headerOffset;\n'
                             '    u32 prims = grid->primitivesOffset;\n'
                             '    u32 lists = grid->indexListsOffset;\n'
                             '    u32 cells = grid->cellsOffset;\n'
                             '\n'
                             '    if (header == 0) {\n'
                             '    }\n'
                             '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                             '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                             '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                             '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                             '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                             '    u32 header = grid->headerOffset;\n'
                             '    u32 prims = grid->primitivesOffset;\n'
                             '    u32 lists = grid->indexListsOffset;\n'
                             '    u32 cells = grid->cellsOffset;\n'
                             '\n'
                             '    if (header == 0) {\n'
                             '    }\n'
                             '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                             '1000);\n'
                             '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                             '    DEBUG_PRINT("terrain: %d\\n", (int)CourseId);\n'
                             '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                             '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                             '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                             '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+course int @2': [('    u32 header = grid->headerOffset;\n'
                       '    u32 prims = grid->primitivesOffset;\n'
                       '    u32 lists = grid->indexListsOffset;\n'
                       '    u32 cells = grid->cellsOffset;\n'
                       '\n'
                       '    if (header == 0) {\n'
                       '    }\n'
                       '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                       '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                       '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                       '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                       '    u32 header = grid->headerOffset;\n'
                       '    u32 prims = grid->primitivesOffset;\n'
                       '    u32 lists = grid->indexListsOffset;\n'
                       '    u32 cells = grid->cellsOffset;\n'
                       '\n'
                       '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                       '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                       '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                       '    DEBUG_PRINT("terrain: %d\\n", (int)CourseId);\n'
                       '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                       '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+course int @2 check': [('    u32 header = grid->headerOffset;\n'
                             '    u32 prims = grid->primitivesOffset;\n'
                             '    u32 lists = grid->indexListsOffset;\n'
                             '    u32 cells = grid->cellsOffset;\n'
                             '\n'
                             '    if (header == 0) {\n'
                             '    }\n'
                             '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                             '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                             '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                             '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                             '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                             '    u32 header = grid->headerOffset;\n'
                             '    u32 prims = grid->primitivesOffset;\n'
                             '    u32 lists = grid->indexListsOffset;\n'
                             '    u32 cells = grid->cellsOffset;\n'
                             '\n'
                             '    if (header == 0) {\n'
                             '    }\n'
                             '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                             '1000);\n'
                             '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                             '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                             '    DEBUG_PRINT("terrain: %d\\n", (int)CourseId);\n'
                             '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                             '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                             '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+course int @3': [('    u32 header = grid->headerOffset;\n'
                       '    u32 prims = grid->primitivesOffset;\n'
                       '    u32 lists = grid->indexListsOffset;\n'
                       '    u32 cells = grid->cellsOffset;\n'
                       '\n'
                       '    if (header == 0) {\n'
                       '    }\n'
                       '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                       '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                       '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                       '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                       '    u32 header = grid->headerOffset;\n'
                       '    u32 prims = grid->primitivesOffset;\n'
                       '    u32 lists = grid->indexListsOffset;\n'
                       '    u32 cells = grid->cellsOffset;\n'
                       '\n'
                       '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                       '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                       '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                       '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    DEBUG_PRINT("terrain: %d\\n", (int)CourseId);\n'
                       '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                       '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+course int @3 check': [('    u32 header = grid->headerOffset;\n'
                             '    u32 prims = grid->primitivesOffset;\n'
                             '    u32 lists = grid->indexListsOffset;\n'
                             '    u32 cells = grid->cellsOffset;\n'
                             '\n'
                             '    if (header == 0) {\n'
                             '    }\n'
                             '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                             '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                             '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                             '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                             '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                             '    u32 header = grid->headerOffset;\n'
                             '    u32 prims = grid->primitivesOffset;\n'
                             '    u32 lists = grid->indexListsOffset;\n'
                             '    u32 cells = grid->cellsOffset;\n'
                             '\n'
                             '    if (header == 0) {\n'
                             '    }\n'
                             '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                             '1000);\n'
                             '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                             '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                             '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                             '    DEBUG_PRINT("terrain: %d\\n", (int)CourseId);\n'
                             '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                             '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+course int @4': [('    u32 header = grid->headerOffset;\n'
                       '    u32 prims = grid->primitivesOffset;\n'
                       '    u32 lists = grid->indexListsOffset;\n'
                       '    u32 cells = grid->cellsOffset;\n'
                       '\n'
                       '    if (header == 0) {\n'
                       '    }\n'
                       '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                       '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                       '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                       '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                       '    u32 header = grid->headerOffset;\n'
                       '    u32 prims = grid->primitivesOffset;\n'
                       '    u32 lists = grid->indexListsOffset;\n'
                       '    u32 cells = grid->cellsOffset;\n'
                       '\n'
                       '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                       '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                       '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                       '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                       '    DEBUG_PRINT("terrain: %d\\n", (int)CourseId);\n'
                       '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+course int @4 check': [('    u32 header = grid->headerOffset;\n'
                             '    u32 prims = grid->primitivesOffset;\n'
                             '    u32 lists = grid->indexListsOffset;\n'
                             '    u32 cells = grid->cellsOffset;\n'
                             '\n'
                             '    if (header == 0) {\n'
                             '    }\n'
                             '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                             '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                             '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                             '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                             '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                             '    u32 header = grid->headerOffset;\n'
                             '    u32 prims = grid->primitivesOffset;\n'
                             '    u32 lists = grid->indexListsOffset;\n'
                             '    u32 cells = grid->cellsOffset;\n'
                             '\n'
                             '    if (header == 0) {\n'
                             '    }\n'
                             '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                             '1000);\n'
                             '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                             '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                             '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                             '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                             '    DEBUG_PRINT("terrain: %d\\n", (int)CourseId);\n'
                             '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+course int @5': [('    u32 header = grid->headerOffset;\n'
                       '    u32 prims = grid->primitivesOffset;\n'
                       '    u32 lists = grid->indexListsOffset;\n'
                       '    u32 cells = grid->cellsOffset;\n'
                       '\n'
                       '    if (header == 0) {\n'
                       '    }\n'
                       '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                       '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                       '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                       '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                       '    u32 header = grid->headerOffset;\n'
                       '    u32 prims = grid->primitivesOffset;\n'
                       '    u32 lists = grid->indexListsOffset;\n'
                       '    u32 cells = grid->cellsOffset;\n'
                       '\n'
                       '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / 1000);\n'
                       '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                       '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                       '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                       '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                       '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                       '    DEBUG_PRINT("terrain: %d\\n", (int)CourseId);\n')],
 'KB+course int @5 check': [('    u32 header = grid->headerOffset;\n'
                             '    u32 prims = grid->primitivesOffset;\n'
                             '    u32 lists = grid->indexListsOffset;\n'
                             '    u32 cells = grid->cellsOffset;\n'
                             '\n'
                             '    if (header == 0) {\n'
                             '    }\n'
                             '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                             '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                             '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                             '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                             '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                             '    u32 header = grid->headerOffset;\n'
                             '    u32 prims = grid->primitivesOffset;\n'
                             '    u32 lists = grid->indexListsOffset;\n'
                             '    u32 cells = grid->cellsOffset;\n'
                             '\n'
                             '    if (header == 0) {\n'
                             '    }\n'
                             '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                             '1000);\n'
                             '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                             '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                             '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                             '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                             '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                             '    DEBUG_PRINT("terrain: %d\\n", (int)CourseId);\n')],
 'KB+course+tris @0': [('    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    if (header == 0) {\n'
                        '    }\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                        '    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                        '1000);\n'
                        '    DEBUG_PRINT("terrain: %d\\n", CourseId, (s32)(lists - prims) / '
                        '(s32)sizeof(TerrainTriangle));\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+course+tris @0 check': [('    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n'
                              '\n'
                              '    if (header == 0) {\n'
                              '    }\n'
                              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                              '    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n'
                              '\n'
                              '    if (header == 0) {\n'
                              '    }\n'
                              '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                              '1000);\n'
                              '    DEBUG_PRINT("terrain: %d\\n", CourseId, (s32)(lists - prims) / '
                              '(s32)sizeof(TerrainTriangle));\n'
                              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+course+tris @1': [('    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    if (header == 0) {\n'
                        '    }\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                        '    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                        '1000);\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    DEBUG_PRINT("terrain: %d\\n", CourseId, (s32)(lists - prims) / '
                        '(s32)sizeof(TerrainTriangle));\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+course+tris @1 check': [('    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n'
                              '\n'
                              '    if (header == 0) {\n'
                              '    }\n'
                              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                              '    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n'
                              '\n'
                              '    if (header == 0) {\n'
                              '    }\n'
                              '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                              '1000);\n'
                              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                              '    DEBUG_PRINT("terrain: %d\\n", CourseId, (s32)(lists - prims) / '
                              '(s32)sizeof(TerrainTriangle));\n'
                              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+course+tris @2': [('    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    if (header == 0) {\n'
                        '    }\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                        '    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                        '1000);\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    DEBUG_PRINT("terrain: %d\\n", CourseId, (s32)(lists - prims) / '
                        '(s32)sizeof(TerrainTriangle));\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+course+tris @2 check': [('    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n'
                              '\n'
                              '    if (header == 0) {\n'
                              '    }\n'
                              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                              '    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n'
                              '\n'
                              '    if (header == 0) {\n'
                              '    }\n'
                              '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                              '1000);\n'
                              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                              '    DEBUG_PRINT("terrain: %d\\n", CourseId, (s32)(lists - prims) / '
                              '(s32)sizeof(TerrainTriangle));\n'
                              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+course+tris @3': [('    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    if (header == 0) {\n'
                        '    }\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                        '    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                        '1000);\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    DEBUG_PRINT("terrain: %d\\n", CourseId, (s32)(lists - prims) / '
                        '(s32)sizeof(TerrainTriangle));\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+course+tris @3 check': [('    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n'
                              '\n'
                              '    if (header == 0) {\n'
                              '    }\n'
                              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                              '    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n'
                              '\n'
                              '    if (header == 0) {\n'
                              '    }\n'
                              '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                              '1000);\n'
                              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                              '    DEBUG_PRINT("terrain: %d\\n", CourseId, (s32)(lists - prims) / '
                              '(s32)sizeof(TerrainTriangle));\n'
                              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+course+tris @4': [('    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    if (header == 0) {\n'
                        '    }\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                        '    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                        '1000);\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    DEBUG_PRINT("terrain: %d\\n", CourseId, (s32)(lists - prims) / '
                        '(s32)sizeof(TerrainTriangle));\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+course+tris @4 check': [('    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n'
                              '\n'
                              '    if (header == 0) {\n'
                              '    }\n'
                              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                              '    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n'
                              '\n'
                              '    if (header == 0) {\n'
                              '    }\n'
                              '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                              '1000);\n'
                              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                              '    DEBUG_PRINT("terrain: %d\\n", CourseId, (s32)(lists - prims) / '
                              '(s32)sizeof(TerrainTriangle));\n'
                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB+course+tris @5': [('    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    if (header == 0) {\n'
                        '    }\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                        '    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                        '1000);\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                        '    DEBUG_PRINT("terrain: %d\\n", CourseId, (s32)(lists - prims) / '
                        '(s32)sizeof(TerrainTriangle));\n')],
 'KB+course+tris @5 check': [('    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n'
                              '\n'
                              '    if (header == 0) {\n'
                              '    }\n'
                              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                              '    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n'
                              '\n'
                              '    if (header == 0) {\n'
                              '    }\n'
                              '    DEBUG_PRINT("terrain grid %d KB\\n", (s32)(cells + grid->numCells * sizeof(u16)) / '
                              '1000);\n'
                              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                              '    DEBUG_PRINT("terrain: %d\\n", CourseId, (s32)(lists - prims) / '
                              '(s32)sizeof(TerrainTriangle));\n')],
 'tris s @0': [('    u32 header = grid->headerOffset;\n'
                '    u32 prims = grid->primitivesOffset;\n'
                '    u32 lists = grid->indexListsOffset;\n'
                '    u32 cells = grid->cellsOffset;\n'
                '\n'
                '    if (header == 0) {\n'
                '    }\n'
                '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                '    u32 header = grid->headerOffset;\n'
                '    u32 prims = grid->primitivesOffset;\n'
                '    u32 lists = grid->indexListsOffset;\n'
                '    u32 cells = grid->cellsOffset;\n'
                '\n'
                '    DEBUG_PRINT("terrain: %d\\n", (s32)(lists - prims) / (s32)sizeof(TerrainTriangle));\n'
                '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris s @0 check': [('    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                      '    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    DEBUG_PRINT("terrain: %d\\n", (s32)(lists - prims) / (s32)sizeof(TerrainTriangle));\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris s @1': [('    u32 header = grid->headerOffset;\n'
                '    u32 prims = grid->primitivesOffset;\n'
                '    u32 lists = grid->indexListsOffset;\n'
                '    u32 cells = grid->cellsOffset;\n'
                '\n'
                '    if (header == 0) {\n'
                '    }\n'
                '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                '    u32 header = grid->headerOffset;\n'
                '    u32 prims = grid->primitivesOffset;\n'
                '    u32 lists = grid->indexListsOffset;\n'
                '    u32 cells = grid->cellsOffset;\n'
                '\n'
                '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                '    DEBUG_PRINT("terrain: %d\\n", (s32)(lists - prims) / (s32)sizeof(TerrainTriangle));\n'
                '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris s @1 check': [('    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                      '    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    DEBUG_PRINT("terrain: %d\\n", (s32)(lists - prims) / (s32)sizeof(TerrainTriangle));\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris s @2': [('    u32 header = grid->headerOffset;\n'
                '    u32 prims = grid->primitivesOffset;\n'
                '    u32 lists = grid->indexListsOffset;\n'
                '    u32 cells = grid->cellsOffset;\n'
                '\n'
                '    if (header == 0) {\n'
                '    }\n'
                '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                '    u32 header = grid->headerOffset;\n'
                '    u32 prims = grid->primitivesOffset;\n'
                '    u32 lists = grid->indexListsOffset;\n'
                '    u32 cells = grid->cellsOffset;\n'
                '\n'
                '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                '    DEBUG_PRINT("terrain: %d\\n", (s32)(lists - prims) / (s32)sizeof(TerrainTriangle));\n'
                '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris s @2 check': [('    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                      '    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    DEBUG_PRINT("terrain: %d\\n", (s32)(lists - prims) / (s32)sizeof(TerrainTriangle));\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris s @3': [('    u32 header = grid->headerOffset;\n'
                '    u32 prims = grid->primitivesOffset;\n'
                '    u32 lists = grid->indexListsOffset;\n'
                '    u32 cells = grid->cellsOffset;\n'
                '\n'
                '    if (header == 0) {\n'
                '    }\n'
                '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                '    u32 header = grid->headerOffset;\n'
                '    u32 prims = grid->primitivesOffset;\n'
                '    u32 lists = grid->indexListsOffset;\n'
                '    u32 cells = grid->cellsOffset;\n'
                '\n'
                '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                '    DEBUG_PRINT("terrain: %d\\n", (s32)(lists - prims) / (s32)sizeof(TerrainTriangle));\n'
                '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris s @3 check': [('    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                      '    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    DEBUG_PRINT("terrain: %d\\n", (s32)(lists - prims) / (s32)sizeof(TerrainTriangle));\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris s @4': [('    u32 header = grid->headerOffset;\n'
                '    u32 prims = grid->primitivesOffset;\n'
                '    u32 lists = grid->indexListsOffset;\n'
                '    u32 cells = grid->cellsOffset;\n'
                '\n'
                '    if (header == 0) {\n'
                '    }\n'
                '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                '    u32 header = grid->headerOffset;\n'
                '    u32 prims = grid->primitivesOffset;\n'
                '    u32 lists = grid->indexListsOffset;\n'
                '    u32 cells = grid->cellsOffset;\n'
                '\n'
                '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                '    DEBUG_PRINT("terrain: %d\\n", (s32)(lists - prims) / (s32)sizeof(TerrainTriangle));\n'
                '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris s @4 check': [('    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                      '    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    DEBUG_PRINT("terrain: %d\\n", (s32)(lists - prims) / (s32)sizeof(TerrainTriangle));\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris s @5': [('    u32 header = grid->headerOffset;\n'
                '    u32 prims = grid->primitivesOffset;\n'
                '    u32 lists = grid->indexListsOffset;\n'
                '    u32 cells = grid->cellsOffset;\n'
                '\n'
                '    if (header == 0) {\n'
                '    }\n'
                '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                '    u32 header = grid->headerOffset;\n'
                '    u32 prims = grid->primitivesOffset;\n'
                '    u32 lists = grid->indexListsOffset;\n'
                '    u32 cells = grid->cellsOffset;\n'
                '\n'
                '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                '    DEBUG_PRINT("terrain: %d\\n", (s32)(lists - prims) / (s32)sizeof(TerrainTriangle));\n')],
 'tris s @5 check': [('    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                      '    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                      '    DEBUG_PRINT("terrain: %d\\n", (s32)(lists - prims) / (s32)sizeof(TerrainTriangle));\n')],
 'tris u @0': [('    u32 header = grid->headerOffset;\n'
                '    u32 prims = grid->primitivesOffset;\n'
                '    u32 lists = grid->indexListsOffset;\n'
                '    u32 cells = grid->cellsOffset;\n'
                '\n'
                '    if (header == 0) {\n'
                '    }\n'
                '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                '    u32 header = grid->headerOffset;\n'
                '    u32 prims = grid->primitivesOffset;\n'
                '    u32 lists = grid->indexListsOffset;\n'
                '    u32 cells = grid->cellsOffset;\n'
                '\n'
                '    DEBUG_PRINT("terrain: %d\\n", (lists - prims) / sizeof(TerrainTriangle));\n'
                '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris u @0 check': [('    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                      '    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    DEBUG_PRINT("terrain: %d\\n", (lists - prims) / sizeof(TerrainTriangle));\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris u @1': [('    u32 header = grid->headerOffset;\n'
                '    u32 prims = grid->primitivesOffset;\n'
                '    u32 lists = grid->indexListsOffset;\n'
                '    u32 cells = grid->cellsOffset;\n'
                '\n'
                '    if (header == 0) {\n'
                '    }\n'
                '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                '    u32 header = grid->headerOffset;\n'
                '    u32 prims = grid->primitivesOffset;\n'
                '    u32 lists = grid->indexListsOffset;\n'
                '    u32 cells = grid->cellsOffset;\n'
                '\n'
                '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                '    DEBUG_PRINT("terrain: %d\\n", (lists - prims) / sizeof(TerrainTriangle));\n'
                '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris u @1 check': [('    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                      '    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    DEBUG_PRINT("terrain: %d\\n", (lists - prims) / sizeof(TerrainTriangle));\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris u @2': [('    u32 header = grid->headerOffset;\n'
                '    u32 prims = grid->primitivesOffset;\n'
                '    u32 lists = grid->indexListsOffset;\n'
                '    u32 cells = grid->cellsOffset;\n'
                '\n'
                '    if (header == 0) {\n'
                '    }\n'
                '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                '    u32 header = grid->headerOffset;\n'
                '    u32 prims = grid->primitivesOffset;\n'
                '    u32 lists = grid->indexListsOffset;\n'
                '    u32 cells = grid->cellsOffset;\n'
                '\n'
                '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                '    DEBUG_PRINT("terrain: %d\\n", (lists - prims) / sizeof(TerrainTriangle));\n'
                '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris u @2 check': [('    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                      '    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    DEBUG_PRINT("terrain: %d\\n", (lists - prims) / sizeof(TerrainTriangle));\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris u @3': [('    u32 header = grid->headerOffset;\n'
                '    u32 prims = grid->primitivesOffset;\n'
                '    u32 lists = grid->indexListsOffset;\n'
                '    u32 cells = grid->cellsOffset;\n'
                '\n'
                '    if (header == 0) {\n'
                '    }\n'
                '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                '    u32 header = grid->headerOffset;\n'
                '    u32 prims = grid->primitivesOffset;\n'
                '    u32 lists = grid->indexListsOffset;\n'
                '    u32 cells = grid->cellsOffset;\n'
                '\n'
                '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                '    DEBUG_PRINT("terrain: %d\\n", (lists - prims) / sizeof(TerrainTriangle));\n'
                '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris u @3 check': [('    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                      '    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    DEBUG_PRINT("terrain: %d\\n", (lists - prims) / sizeof(TerrainTriangle));\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris u @4': [('    u32 header = grid->headerOffset;\n'
                '    u32 prims = grid->primitivesOffset;\n'
                '    u32 lists = grid->indexListsOffset;\n'
                '    u32 cells = grid->cellsOffset;\n'
                '\n'
                '    if (header == 0) {\n'
                '    }\n'
                '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                '    u32 header = grid->headerOffset;\n'
                '    u32 prims = grid->primitivesOffset;\n'
                '    u32 lists = grid->indexListsOffset;\n'
                '    u32 cells = grid->cellsOffset;\n'
                '\n'
                '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                '    DEBUG_PRINT("terrain: %d\\n", (lists - prims) / sizeof(TerrainTriangle));\n'
                '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris u @4 check': [('    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                      '    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    DEBUG_PRINT("terrain: %d\\n", (lists - prims) / sizeof(TerrainTriangle));\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris u @5': [('    u32 header = grid->headerOffset;\n'
                '    u32 prims = grid->primitivesOffset;\n'
                '    u32 lists = grid->indexListsOffset;\n'
                '    u32 cells = grid->cellsOffset;\n'
                '\n'
                '    if (header == 0) {\n'
                '    }\n'
                '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                '    u32 header = grid->headerOffset;\n'
                '    u32 prims = grid->primitivesOffset;\n'
                '    u32 lists = grid->indexListsOffset;\n'
                '    u32 cells = grid->cellsOffset;\n'
                '\n'
                '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                '    DEBUG_PRINT("terrain: %d\\n", (lists - prims) / sizeof(TerrainTriangle));\n')],
 'tris u @5 check': [('    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                      '    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                      '    DEBUG_PRINT("terrain: %d\\n", (lists - prims) / sizeof(TerrainTriangle));\n')],
 'tris ptr @0': [('    u32 header = grid->headerOffset;\n'
                  '    u32 prims = grid->primitivesOffset;\n'
                  '    u32 lists = grid->indexListsOffset;\n'
                  '    u32 cells = grid->cellsOffset;\n'
                  '\n'
                  '    if (header == 0) {\n'
                  '    }\n'
                  '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                  '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                  '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                  '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                  '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                  '    u32 header = grid->headerOffset;\n'
                  '    u32 prims = grid->primitivesOffset;\n'
                  '    u32 lists = grid->indexListsOffset;\n'
                  '    u32 cells = grid->cellsOffset;\n'
                  '\n'
                  '    DEBUG_PRINT("terrain: %d\\n", (TerrainTriangle*)TerrainGridIndexList - TerrainTriangles);\n'
                  '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                  '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                  '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                  '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                  '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris ptr @0 check': [('    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    if (header == 0) {\n'
                        '    }\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                        '    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    if (header == 0) {\n'
                        '    }\n'
                        '    DEBUG_PRINT("terrain: %d\\n", (TerrainTriangle*)TerrainGridIndexList - '
                        'TerrainTriangles);\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris ptr @1': [('    u32 header = grid->headerOffset;\n'
                  '    u32 prims = grid->primitivesOffset;\n'
                  '    u32 lists = grid->indexListsOffset;\n'
                  '    u32 cells = grid->cellsOffset;\n'
                  '\n'
                  '    if (header == 0) {\n'
                  '    }\n'
                  '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                  '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                  '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                  '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                  '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                  '    u32 header = grid->headerOffset;\n'
                  '    u32 prims = grid->primitivesOffset;\n'
                  '    u32 lists = grid->indexListsOffset;\n'
                  '    u32 cells = grid->cellsOffset;\n'
                  '\n'
                  '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                  '    DEBUG_PRINT("terrain: %d\\n", (TerrainTriangle*)TerrainGridIndexList - TerrainTriangles);\n'
                  '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                  '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                  '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                  '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris ptr @1 check': [('    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    if (header == 0) {\n'
                        '    }\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                        '    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    if (header == 0) {\n'
                        '    }\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    DEBUG_PRINT("terrain: %d\\n", (TerrainTriangle*)TerrainGridIndexList - '
                        'TerrainTriangles);\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris ptr @2': [('    u32 header = grid->headerOffset;\n'
                  '    u32 prims = grid->primitivesOffset;\n'
                  '    u32 lists = grid->indexListsOffset;\n'
                  '    u32 cells = grid->cellsOffset;\n'
                  '\n'
                  '    if (header == 0) {\n'
                  '    }\n'
                  '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                  '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                  '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                  '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                  '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                  '    u32 header = grid->headerOffset;\n'
                  '    u32 prims = grid->primitivesOffset;\n'
                  '    u32 lists = grid->indexListsOffset;\n'
                  '    u32 cells = grid->cellsOffset;\n'
                  '\n'
                  '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                  '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                  '    DEBUG_PRINT("terrain: %d\\n", (TerrainTriangle*)TerrainGridIndexList - TerrainTriangles);\n'
                  '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                  '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                  '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris ptr @2 check': [('    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    if (header == 0) {\n'
                        '    }\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                        '    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    if (header == 0) {\n'
                        '    }\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    DEBUG_PRINT("terrain: %d\\n", (TerrainTriangle*)TerrainGridIndexList - '
                        'TerrainTriangles);\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris ptr @3': [('    u32 header = grid->headerOffset;\n'
                  '    u32 prims = grid->primitivesOffset;\n'
                  '    u32 lists = grid->indexListsOffset;\n'
                  '    u32 cells = grid->cellsOffset;\n'
                  '\n'
                  '    if (header == 0) {\n'
                  '    }\n'
                  '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                  '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                  '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                  '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                  '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                  '    u32 header = grid->headerOffset;\n'
                  '    u32 prims = grid->primitivesOffset;\n'
                  '    u32 lists = grid->indexListsOffset;\n'
                  '    u32 cells = grid->cellsOffset;\n'
                  '\n'
                  '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                  '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                  '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                  '    DEBUG_PRINT("terrain: %d\\n", (TerrainTriangle*)TerrainGridIndexList - TerrainTriangles);\n'
                  '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                  '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris ptr @3 check': [('    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    if (header == 0) {\n'
                        '    }\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                        '    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    if (header == 0) {\n'
                        '    }\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    DEBUG_PRINT("terrain: %d\\n", (TerrainTriangle*)TerrainGridIndexList - '
                        'TerrainTriangles);\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris ptr @4': [('    u32 header = grid->headerOffset;\n'
                  '    u32 prims = grid->primitivesOffset;\n'
                  '    u32 lists = grid->indexListsOffset;\n'
                  '    u32 cells = grid->cellsOffset;\n'
                  '\n'
                  '    if (header == 0) {\n'
                  '    }\n'
                  '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                  '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                  '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                  '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                  '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                  '    u32 header = grid->headerOffset;\n'
                  '    u32 prims = grid->primitivesOffset;\n'
                  '    u32 lists = grid->indexListsOffset;\n'
                  '    u32 cells = grid->cellsOffset;\n'
                  '\n'
                  '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                  '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                  '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                  '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                  '    DEBUG_PRINT("terrain: %d\\n", (TerrainTriangle*)TerrainGridIndexList - TerrainTriangles);\n'
                  '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris ptr @4 check': [('    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    if (header == 0) {\n'
                        '    }\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                        '    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    if (header == 0) {\n'
                        '    }\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    DEBUG_PRINT("terrain: %d\\n", (TerrainTriangle*)TerrainGridIndexList - '
                        'TerrainTriangles);\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris ptr @5': [('    u32 header = grid->headerOffset;\n'
                  '    u32 prims = grid->primitivesOffset;\n'
                  '    u32 lists = grid->indexListsOffset;\n'
                  '    u32 cells = grid->cellsOffset;\n'
                  '\n'
                  '    if (header == 0) {\n'
                  '    }\n'
                  '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                  '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                  '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                  '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                  '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                  '    u32 header = grid->headerOffset;\n'
                  '    u32 prims = grid->primitivesOffset;\n'
                  '    u32 lists = grid->indexListsOffset;\n'
                  '    u32 cells = grid->cellsOffset;\n'
                  '\n'
                  '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                  '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                  '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                  '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                  '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                  '    DEBUG_PRINT("terrain: %d\\n", (TerrainTriangle*)TerrainGridIndexList - TerrainTriangles);\n')],
 'tris ptr @5 check': [('    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    if (header == 0) {\n'
                        '    }\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                        '    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    if (header == 0) {\n'
                        '    }\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                        '    DEBUG_PRINT("terrain: %d\\n", (TerrainTriangle*)TerrainGridIndexList - '
                        'TerrainTriangles);\n')],
 'tris field @0': [('    u32 header = grid->headerOffset;\n'
                    '    u32 prims = grid->primitivesOffset;\n'
                    '    u32 lists = grid->indexListsOffset;\n'
                    '    u32 cells = grid->cellsOffset;\n'
                    '\n'
                    '    if (header == 0) {\n'
                    '    }\n'
                    '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                    '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                    '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                    '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                    '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                    '    u32 header = grid->headerOffset;\n'
                    '    u32 prims = grid->primitivesOffset;\n'
                    '    u32 lists = grid->indexListsOffset;\n'
                    '    u32 cells = grid->cellsOffset;\n'
                    '\n'
                    '    DEBUG_PRINT("terrain: %d\\n", grid->numPrimitives);\n'
                    '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                    '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                    '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                    '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                    '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris field @0 check': [('    u32 header = grid->headerOffset;\n'
                          '    u32 prims = grid->primitivesOffset;\n'
                          '    u32 lists = grid->indexListsOffset;\n'
                          '    u32 cells = grid->cellsOffset;\n'
                          '\n'
                          '    if (header == 0) {\n'
                          '    }\n'
                          '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                          '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                          '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                          '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                          '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                          '    u32 header = grid->headerOffset;\n'
                          '    u32 prims = grid->primitivesOffset;\n'
                          '    u32 lists = grid->indexListsOffset;\n'
                          '    u32 cells = grid->cellsOffset;\n'
                          '\n'
                          '    if (header == 0) {\n'
                          '    }\n'
                          '    DEBUG_PRINT("terrain: %d\\n", grid->numPrimitives);\n'
                          '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                          '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                          '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                          '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                          '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris field @1': [('    u32 header = grid->headerOffset;\n'
                    '    u32 prims = grid->primitivesOffset;\n'
                    '    u32 lists = grid->indexListsOffset;\n'
                    '    u32 cells = grid->cellsOffset;\n'
                    '\n'
                    '    if (header == 0) {\n'
                    '    }\n'
                    '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                    '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                    '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                    '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                    '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                    '    u32 header = grid->headerOffset;\n'
                    '    u32 prims = grid->primitivesOffset;\n'
                    '    u32 lists = grid->indexListsOffset;\n'
                    '    u32 cells = grid->cellsOffset;\n'
                    '\n'
                    '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                    '    DEBUG_PRINT("terrain: %d\\n", grid->numPrimitives);\n'
                    '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                    '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                    '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                    '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris field @1 check': [('    u32 header = grid->headerOffset;\n'
                          '    u32 prims = grid->primitivesOffset;\n'
                          '    u32 lists = grid->indexListsOffset;\n'
                          '    u32 cells = grid->cellsOffset;\n'
                          '\n'
                          '    if (header == 0) {\n'
                          '    }\n'
                          '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                          '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                          '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                          '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                          '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                          '    u32 header = grid->headerOffset;\n'
                          '    u32 prims = grid->primitivesOffset;\n'
                          '    u32 lists = grid->indexListsOffset;\n'
                          '    u32 cells = grid->cellsOffset;\n'
                          '\n'
                          '    if (header == 0) {\n'
                          '    }\n'
                          '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                          '    DEBUG_PRINT("terrain: %d\\n", grid->numPrimitives);\n'
                          '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                          '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                          '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                          '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris field @2': [('    u32 header = grid->headerOffset;\n'
                    '    u32 prims = grid->primitivesOffset;\n'
                    '    u32 lists = grid->indexListsOffset;\n'
                    '    u32 cells = grid->cellsOffset;\n'
                    '\n'
                    '    if (header == 0) {\n'
                    '    }\n'
                    '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                    '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                    '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                    '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                    '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                    '    u32 header = grid->headerOffset;\n'
                    '    u32 prims = grid->primitivesOffset;\n'
                    '    u32 lists = grid->indexListsOffset;\n'
                    '    u32 cells = grid->cellsOffset;\n'
                    '\n'
                    '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                    '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                    '    DEBUG_PRINT("terrain: %d\\n", grid->numPrimitives);\n'
                    '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                    '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                    '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris field @2 check': [('    u32 header = grid->headerOffset;\n'
                          '    u32 prims = grid->primitivesOffset;\n'
                          '    u32 lists = grid->indexListsOffset;\n'
                          '    u32 cells = grid->cellsOffset;\n'
                          '\n'
                          '    if (header == 0) {\n'
                          '    }\n'
                          '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                          '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                          '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                          '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                          '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                          '    u32 header = grid->headerOffset;\n'
                          '    u32 prims = grid->primitivesOffset;\n'
                          '    u32 lists = grid->indexListsOffset;\n'
                          '    u32 cells = grid->cellsOffset;\n'
                          '\n'
                          '    if (header == 0) {\n'
                          '    }\n'
                          '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                          '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                          '    DEBUG_PRINT("terrain: %d\\n", grid->numPrimitives);\n'
                          '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                          '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                          '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris field @3': [('    u32 header = grid->headerOffset;\n'
                    '    u32 prims = grid->primitivesOffset;\n'
                    '    u32 lists = grid->indexListsOffset;\n'
                    '    u32 cells = grid->cellsOffset;\n'
                    '\n'
                    '    if (header == 0) {\n'
                    '    }\n'
                    '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                    '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                    '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                    '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                    '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                    '    u32 header = grid->headerOffset;\n'
                    '    u32 prims = grid->primitivesOffset;\n'
                    '    u32 lists = grid->indexListsOffset;\n'
                    '    u32 cells = grid->cellsOffset;\n'
                    '\n'
                    '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                    '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                    '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                    '    DEBUG_PRINT("terrain: %d\\n", grid->numPrimitives);\n'
                    '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                    '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris field @3 check': [('    u32 header = grid->headerOffset;\n'
                          '    u32 prims = grid->primitivesOffset;\n'
                          '    u32 lists = grid->indexListsOffset;\n'
                          '    u32 cells = grid->cellsOffset;\n'
                          '\n'
                          '    if (header == 0) {\n'
                          '    }\n'
                          '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                          '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                          '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                          '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                          '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                          '    u32 header = grid->headerOffset;\n'
                          '    u32 prims = grid->primitivesOffset;\n'
                          '    u32 lists = grid->indexListsOffset;\n'
                          '    u32 cells = grid->cellsOffset;\n'
                          '\n'
                          '    if (header == 0) {\n'
                          '    }\n'
                          '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                          '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                          '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                          '    DEBUG_PRINT("terrain: %d\\n", grid->numPrimitives);\n'
                          '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                          '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris field @4': [('    u32 header = grid->headerOffset;\n'
                    '    u32 prims = grid->primitivesOffset;\n'
                    '    u32 lists = grid->indexListsOffset;\n'
                    '    u32 cells = grid->cellsOffset;\n'
                    '\n'
                    '    if (header == 0) {\n'
                    '    }\n'
                    '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                    '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                    '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                    '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                    '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                    '    u32 header = grid->headerOffset;\n'
                    '    u32 prims = grid->primitivesOffset;\n'
                    '    u32 lists = grid->indexListsOffset;\n'
                    '    u32 cells = grid->cellsOffset;\n'
                    '\n'
                    '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                    '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                    '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                    '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                    '    DEBUG_PRINT("terrain: %d\\n", grid->numPrimitives);\n'
                    '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris field @4 check': [('    u32 header = grid->headerOffset;\n'
                          '    u32 prims = grid->primitivesOffset;\n'
                          '    u32 lists = grid->indexListsOffset;\n'
                          '    u32 cells = grid->cellsOffset;\n'
                          '\n'
                          '    if (header == 0) {\n'
                          '    }\n'
                          '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                          '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                          '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                          '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                          '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                          '    u32 header = grid->headerOffset;\n'
                          '    u32 prims = grid->primitivesOffset;\n'
                          '    u32 lists = grid->indexListsOffset;\n'
                          '    u32 cells = grid->cellsOffset;\n'
                          '\n'
                          '    if (header == 0) {\n'
                          '    }\n'
                          '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                          '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                          '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                          '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                          '    DEBUG_PRINT("terrain: %d\\n", grid->numPrimitives);\n'
                          '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris field @5': [('    u32 header = grid->headerOffset;\n'
                    '    u32 prims = grid->primitivesOffset;\n'
                    '    u32 lists = grid->indexListsOffset;\n'
                    '    u32 cells = grid->cellsOffset;\n'
                    '\n'
                    '    if (header == 0) {\n'
                    '    }\n'
                    '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                    '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                    '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                    '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                    '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                    '    u32 header = grid->headerOffset;\n'
                    '    u32 prims = grid->primitivesOffset;\n'
                    '    u32 lists = grid->indexListsOffset;\n'
                    '    u32 cells = grid->cellsOffset;\n'
                    '\n'
                    '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                    '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                    '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                    '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                    '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                    '    DEBUG_PRINT("terrain: %d\\n", grid->numPrimitives);\n')],
 'tris field @5 check': [('    u32 header = grid->headerOffset;\n'
                          '    u32 prims = grid->primitivesOffset;\n'
                          '    u32 lists = grid->indexListsOffset;\n'
                          '    u32 cells = grid->cellsOffset;\n'
                          '\n'
                          '    if (header == 0) {\n'
                          '    }\n'
                          '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                          '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                          '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                          '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                          '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                          '    u32 header = grid->headerOffset;\n'
                          '    u32 prims = grid->primitivesOffset;\n'
                          '    u32 lists = grid->indexListsOffset;\n'
                          '    u32 cells = grid->cellsOffset;\n'
                          '\n'
                          '    if (header == 0) {\n'
                          '    }\n'
                          '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                          '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                          '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                          '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                          '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                          '    DEBUG_PRINT("terrain: %d\\n", grid->numPrimitives);\n')],
 'tris field int @0': [('    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    if (header == 0) {\n'
                        '    }\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                        '    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    DEBUG_PRINT("terrain: %d\\n", (int)grid->numPrimitives);\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris field int @0 check': [('    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n'
                              '\n'
                              '    if (header == 0) {\n'
                              '    }\n'
                              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                              '    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n'
                              '\n'
                              '    if (header == 0) {\n'
                              '    }\n'
                              '    DEBUG_PRINT("terrain: %d\\n", (int)grid->numPrimitives);\n'
                              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris field int @1': [('    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    if (header == 0) {\n'
                        '    }\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                        '    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    DEBUG_PRINT("terrain: %d\\n", (int)grid->numPrimitives);\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris field int @1 check': [('    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n'
                              '\n'
                              '    if (header == 0) {\n'
                              '    }\n'
                              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                              '    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n'
                              '\n'
                              '    if (header == 0) {\n'
                              '    }\n'
                              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                              '    DEBUG_PRINT("terrain: %d\\n", (int)grid->numPrimitives);\n'
                              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris field int @2': [('    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    if (header == 0) {\n'
                        '    }\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                        '    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    DEBUG_PRINT("terrain: %d\\n", (int)grid->numPrimitives);\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris field int @2 check': [('    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n'
                              '\n'
                              '    if (header == 0) {\n'
                              '    }\n'
                              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                              '    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n'
                              '\n'
                              '    if (header == 0) {\n'
                              '    }\n'
                              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                              '    DEBUG_PRINT("terrain: %d\\n", (int)grid->numPrimitives);\n'
                              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris field int @3': [('    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    if (header == 0) {\n'
                        '    }\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                        '    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    DEBUG_PRINT("terrain: %d\\n", (int)grid->numPrimitives);\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris field int @3 check': [('    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n'
                              '\n'
                              '    if (header == 0) {\n'
                              '    }\n'
                              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                              '    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n'
                              '\n'
                              '    if (header == 0) {\n'
                              '    }\n'
                              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                              '    DEBUG_PRINT("terrain: %d\\n", (int)grid->numPrimitives);\n'
                              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris field int @4': [('    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    if (header == 0) {\n'
                        '    }\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                        '    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    DEBUG_PRINT("terrain: %d\\n", (int)grid->numPrimitives);\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris field int @4 check': [('    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n'
                              '\n'
                              '    if (header == 0) {\n'
                              '    }\n'
                              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                              '    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n'
                              '\n'
                              '    if (header == 0) {\n'
                              '    }\n'
                              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                              '    DEBUG_PRINT("terrain: %d\\n", (int)grid->numPrimitives);\n'
                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris field int @5': [('    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    if (header == 0) {\n'
                        '    }\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                        '    u32 header = grid->headerOffset;\n'
                        '    u32 prims = grid->primitivesOffset;\n'
                        '    u32 lists = grid->indexListsOffset;\n'
                        '    u32 cells = grid->cellsOffset;\n'
                        '\n'
                        '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                        '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                        '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                        '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                        '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                        '    DEBUG_PRINT("terrain: %d\\n", (int)grid->numPrimitives);\n')],
 'tris field int @5 check': [('    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n'
                              '\n'
                              '    if (header == 0) {\n'
                              '    }\n'
                              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                              '    u32 header = grid->headerOffset;\n'
                              '    u32 prims = grid->primitivesOffset;\n'
                              '    u32 lists = grid->indexListsOffset;\n'
                              '    u32 cells = grid->cellsOffset;\n'
                              '\n'
                              '    if (header == 0) {\n'
                              '    }\n'
                              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                              '    DEBUG_PRINT("terrain: %d\\n", (int)grid->numPrimitives);\n')],
 'indices s @0': [('    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    if (header == 0) {\n'
                   '    }\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                   '    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    DEBUG_PRINT("terrain: %d\\n", (s32)(cells - lists) / (s32)sizeof(u16));\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'indices s @0 check': [('    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                         '    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    DEBUG_PRINT("terrain: %d\\n", (s32)(cells - lists) / (s32)sizeof(u16));\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'indices s @1': [('    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    if (header == 0) {\n'
                   '    }\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                   '    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    DEBUG_PRINT("terrain: %d\\n", (s32)(cells - lists) / (s32)sizeof(u16));\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'indices s @1 check': [('    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                         '    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    DEBUG_PRINT("terrain: %d\\n", (s32)(cells - lists) / (s32)sizeof(u16));\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'indices s @2': [('    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    if (header == 0) {\n'
                   '    }\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                   '    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    DEBUG_PRINT("terrain: %d\\n", (s32)(cells - lists) / (s32)sizeof(u16));\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'indices s @2 check': [('    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                         '    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    DEBUG_PRINT("terrain: %d\\n", (s32)(cells - lists) / (s32)sizeof(u16));\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'indices s @3': [('    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    if (header == 0) {\n'
                   '    }\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                   '    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    DEBUG_PRINT("terrain: %d\\n", (s32)(cells - lists) / (s32)sizeof(u16));\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'indices s @3 check': [('    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                         '    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    DEBUG_PRINT("terrain: %d\\n", (s32)(cells - lists) / (s32)sizeof(u16));\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'indices s @4': [('    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    if (header == 0) {\n'
                   '    }\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                   '    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    DEBUG_PRINT("terrain: %d\\n", (s32)(cells - lists) / (s32)sizeof(u16));\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'indices s @4 check': [('    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                         '    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    DEBUG_PRINT("terrain: %d\\n", (s32)(cells - lists) / (s32)sizeof(u16));\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'indices s @5': [('    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    if (header == 0) {\n'
                   '    }\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                   '    u32 header = grid->headerOffset;\n'
                   '    u32 prims = grid->primitivesOffset;\n'
                   '    u32 lists = grid->indexListsOffset;\n'
                   '    u32 cells = grid->cellsOffset;\n'
                   '\n'
                   '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                   '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                   '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                   '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                   '    DEBUG_PRINT("terrain: %d\\n", (s32)(cells - lists) / (s32)sizeof(u16));\n')],
 'indices s @5 check': [('    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                         '    u32 header = grid->headerOffset;\n'
                         '    u32 prims = grid->primitivesOffset;\n'
                         '    u32 lists = grid->indexListsOffset;\n'
                         '    u32 cells = grid->cellsOffset;\n'
                         '\n'
                         '    if (header == 0) {\n'
                         '    }\n'
                         '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                         '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                         '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                         '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                         '    DEBUG_PRINT("terrain: %d\\n", (s32)(cells - lists) / (s32)sizeof(u16));\n')],
 'indices ptr @0': [('    u32 header = grid->headerOffset;\n'
                     '    u32 prims = grid->primitivesOffset;\n'
                     '    u32 lists = grid->indexListsOffset;\n'
                     '    u32 cells = grid->cellsOffset;\n'
                     '\n'
                     '    if (header == 0) {\n'
                     '    }\n'
                     '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                     '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                     '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                     '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                     '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                     '    u32 header = grid->headerOffset;\n'
                     '    u32 prims = grid->primitivesOffset;\n'
                     '    u32 lists = grid->indexListsOffset;\n'
                     '    u32 cells = grid->cellsOffset;\n'
                     '\n'
                     '    DEBUG_PRINT("terrain: %d\\n", TerrainGridCells - TerrainGridIndexList);\n'
                     '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                     '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                     '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                     '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                     '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'indices ptr @0 check': [('    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                           '    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    DEBUG_PRINT("terrain: %d\\n", TerrainGridCells - TerrainGridIndexList);\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'indices ptr @1': [('    u32 header = grid->headerOffset;\n'
                     '    u32 prims = grid->primitivesOffset;\n'
                     '    u32 lists = grid->indexListsOffset;\n'
                     '    u32 cells = grid->cellsOffset;\n'
                     '\n'
                     '    if (header == 0) {\n'
                     '    }\n'
                     '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                     '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                     '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                     '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                     '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                     '    u32 header = grid->headerOffset;\n'
                     '    u32 prims = grid->primitivesOffset;\n'
                     '    u32 lists = grid->indexListsOffset;\n'
                     '    u32 cells = grid->cellsOffset;\n'
                     '\n'
                     '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                     '    DEBUG_PRINT("terrain: %d\\n", TerrainGridCells - TerrainGridIndexList);\n'
                     '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                     '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                     '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                     '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'indices ptr @1 check': [('    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                           '    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    DEBUG_PRINT("terrain: %d\\n", TerrainGridCells - TerrainGridIndexList);\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'indices ptr @2': [('    u32 header = grid->headerOffset;\n'
                     '    u32 prims = grid->primitivesOffset;\n'
                     '    u32 lists = grid->indexListsOffset;\n'
                     '    u32 cells = grid->cellsOffset;\n'
                     '\n'
                     '    if (header == 0) {\n'
                     '    }\n'
                     '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                     '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                     '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                     '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                     '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                     '    u32 header = grid->headerOffset;\n'
                     '    u32 prims = grid->primitivesOffset;\n'
                     '    u32 lists = grid->indexListsOffset;\n'
                     '    u32 cells = grid->cellsOffset;\n'
                     '\n'
                     '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                     '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                     '    DEBUG_PRINT("terrain: %d\\n", TerrainGridCells - TerrainGridIndexList);\n'
                     '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                     '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                     '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'indices ptr @2 check': [('    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                           '    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    DEBUG_PRINT("terrain: %d\\n", TerrainGridCells - TerrainGridIndexList);\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'indices ptr @3': [('    u32 header = grid->headerOffset;\n'
                     '    u32 prims = grid->primitivesOffset;\n'
                     '    u32 lists = grid->indexListsOffset;\n'
                     '    u32 cells = grid->cellsOffset;\n'
                     '\n'
                     '    if (header == 0) {\n'
                     '    }\n'
                     '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                     '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                     '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                     '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                     '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                     '    u32 header = grid->headerOffset;\n'
                     '    u32 prims = grid->primitivesOffset;\n'
                     '    u32 lists = grid->indexListsOffset;\n'
                     '    u32 cells = grid->cellsOffset;\n'
                     '\n'
                     '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                     '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                     '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                     '    DEBUG_PRINT("terrain: %d\\n", TerrainGridCells - TerrainGridIndexList);\n'
                     '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                     '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'indices ptr @3 check': [('    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                           '    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    DEBUG_PRINT("terrain: %d\\n", TerrainGridCells - TerrainGridIndexList);\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'indices ptr @4': [('    u32 header = grid->headerOffset;\n'
                     '    u32 prims = grid->primitivesOffset;\n'
                     '    u32 lists = grid->indexListsOffset;\n'
                     '    u32 cells = grid->cellsOffset;\n'
                     '\n'
                     '    if (header == 0) {\n'
                     '    }\n'
                     '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                     '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                     '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                     '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                     '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                     '    u32 header = grid->headerOffset;\n'
                     '    u32 prims = grid->primitivesOffset;\n'
                     '    u32 lists = grid->indexListsOffset;\n'
                     '    u32 cells = grid->cellsOffset;\n'
                     '\n'
                     '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                     '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                     '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                     '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                     '    DEBUG_PRINT("terrain: %d\\n", TerrainGridCells - TerrainGridIndexList);\n'
                     '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'indices ptr @4 check': [('    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                           '    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    DEBUG_PRINT("terrain: %d\\n", TerrainGridCells - TerrainGridIndexList);\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'indices ptr @5': [('    u32 header = grid->headerOffset;\n'
                     '    u32 prims = grid->primitivesOffset;\n'
                     '    u32 lists = grid->indexListsOffset;\n'
                     '    u32 cells = grid->cellsOffset;\n'
                     '\n'
                     '    if (header == 0) {\n'
                     '    }\n'
                     '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                     '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                     '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                     '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                     '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                     '    u32 header = grid->headerOffset;\n'
                     '    u32 prims = grid->primitivesOffset;\n'
                     '    u32 lists = grid->indexListsOffset;\n'
                     '    u32 cells = grid->cellsOffset;\n'
                     '\n'
                     '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                     '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                     '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                     '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                     '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                     '    DEBUG_PRINT("terrain: %d\\n", TerrainGridCells - TerrainGridIndexList);\n')],
 'indices ptr @5 check': [('    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                           '    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                           '    DEBUG_PRINT("terrain: %d\\n", TerrainGridCells - TerrainGridIndexList);\n')],
 'dims @0': [('    u32 header = grid->headerOffset;\n'
              '    u32 prims = grid->primitivesOffset;\n'
              '    u32 lists = grid->indexListsOffset;\n'
              '    u32 cells = grid->cellsOffset;\n'
              '\n'
              '    if (header == 0) {\n'
              '    }\n'
              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
              '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
              '    u32 header = grid->headerOffset;\n'
              '    u32 prims = grid->primitivesOffset;\n'
              '    u32 lists = grid->indexListsOffset;\n'
              '    u32 cells = grid->cellsOffset;\n'
              '\n'
              '    DEBUG_PRINT("terrain: %d\\n", TerrainGrid->cellsX, TerrainGrid->cellsZ);\n'
              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
              '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'dims @0 check': [('    u32 header = grid->headerOffset;\n'
                    '    u32 prims = grid->primitivesOffset;\n'
                    '    u32 lists = grid->indexListsOffset;\n'
                    '    u32 cells = grid->cellsOffset;\n'
                    '\n'
                    '    if (header == 0) {\n'
                    '    }\n'
                    '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                    '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                    '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                    '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                    '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                    '    u32 header = grid->headerOffset;\n'
                    '    u32 prims = grid->primitivesOffset;\n'
                    '    u32 lists = grid->indexListsOffset;\n'
                    '    u32 cells = grid->cellsOffset;\n'
                    '\n'
                    '    if (header == 0) {\n'
                    '    }\n'
                    '    DEBUG_PRINT("terrain: %d\\n", TerrainGrid->cellsX, TerrainGrid->cellsZ);\n'
                    '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                    '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                    '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                    '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                    '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'dims @1': [('    u32 header = grid->headerOffset;\n'
              '    u32 prims = grid->primitivesOffset;\n'
              '    u32 lists = grid->indexListsOffset;\n'
              '    u32 cells = grid->cellsOffset;\n'
              '\n'
              '    if (header == 0) {\n'
              '    }\n'
              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
              '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
              '    u32 header = grid->headerOffset;\n'
              '    u32 prims = grid->primitivesOffset;\n'
              '    u32 lists = grid->indexListsOffset;\n'
              '    u32 cells = grid->cellsOffset;\n'
              '\n'
              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
              '    DEBUG_PRINT("terrain: %d\\n", TerrainGrid->cellsX, TerrainGrid->cellsZ);\n'
              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
              '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'dims @1 check': [('    u32 header = grid->headerOffset;\n'
                    '    u32 prims = grid->primitivesOffset;\n'
                    '    u32 lists = grid->indexListsOffset;\n'
                    '    u32 cells = grid->cellsOffset;\n'
                    '\n'
                    '    if (header == 0) {\n'
                    '    }\n'
                    '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                    '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                    '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                    '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                    '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                    '    u32 header = grid->headerOffset;\n'
                    '    u32 prims = grid->primitivesOffset;\n'
                    '    u32 lists = grid->indexListsOffset;\n'
                    '    u32 cells = grid->cellsOffset;\n'
                    '\n'
                    '    if (header == 0) {\n'
                    '    }\n'
                    '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                    '    DEBUG_PRINT("terrain: %d\\n", TerrainGrid->cellsX, TerrainGrid->cellsZ);\n'
                    '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                    '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                    '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                    '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'dims @2': [('    u32 header = grid->headerOffset;\n'
              '    u32 prims = grid->primitivesOffset;\n'
              '    u32 lists = grid->indexListsOffset;\n'
              '    u32 cells = grid->cellsOffset;\n'
              '\n'
              '    if (header == 0) {\n'
              '    }\n'
              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
              '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
              '    u32 header = grid->headerOffset;\n'
              '    u32 prims = grid->primitivesOffset;\n'
              '    u32 lists = grid->indexListsOffset;\n'
              '    u32 cells = grid->cellsOffset;\n'
              '\n'
              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
              '    DEBUG_PRINT("terrain: %d\\n", TerrainGrid->cellsX, TerrainGrid->cellsZ);\n'
              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
              '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'dims @2 check': [('    u32 header = grid->headerOffset;\n'
                    '    u32 prims = grid->primitivesOffset;\n'
                    '    u32 lists = grid->indexListsOffset;\n'
                    '    u32 cells = grid->cellsOffset;\n'
                    '\n'
                    '    if (header == 0) {\n'
                    '    }\n'
                    '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                    '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                    '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                    '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                    '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                    '    u32 header = grid->headerOffset;\n'
                    '    u32 prims = grid->primitivesOffset;\n'
                    '    u32 lists = grid->indexListsOffset;\n'
                    '    u32 cells = grid->cellsOffset;\n'
                    '\n'
                    '    if (header == 0) {\n'
                    '    }\n'
                    '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                    '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                    '    DEBUG_PRINT("terrain: %d\\n", TerrainGrid->cellsX, TerrainGrid->cellsZ);\n'
                    '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                    '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                    '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'dims @3': [('    u32 header = grid->headerOffset;\n'
              '    u32 prims = grid->primitivesOffset;\n'
              '    u32 lists = grid->indexListsOffset;\n'
              '    u32 cells = grid->cellsOffset;\n'
              '\n'
              '    if (header == 0) {\n'
              '    }\n'
              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
              '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
              '    u32 header = grid->headerOffset;\n'
              '    u32 prims = grid->primitivesOffset;\n'
              '    u32 lists = grid->indexListsOffset;\n'
              '    u32 cells = grid->cellsOffset;\n'
              '\n'
              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
              '    DEBUG_PRINT("terrain: %d\\n", TerrainGrid->cellsX, TerrainGrid->cellsZ);\n'
              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
              '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'dims @3 check': [('    u32 header = grid->headerOffset;\n'
                    '    u32 prims = grid->primitivesOffset;\n'
                    '    u32 lists = grid->indexListsOffset;\n'
                    '    u32 cells = grid->cellsOffset;\n'
                    '\n'
                    '    if (header == 0) {\n'
                    '    }\n'
                    '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                    '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                    '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                    '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                    '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                    '    u32 header = grid->headerOffset;\n'
                    '    u32 prims = grid->primitivesOffset;\n'
                    '    u32 lists = grid->indexListsOffset;\n'
                    '    u32 cells = grid->cellsOffset;\n'
                    '\n'
                    '    if (header == 0) {\n'
                    '    }\n'
                    '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                    '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                    '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                    '    DEBUG_PRINT("terrain: %d\\n", TerrainGrid->cellsX, TerrainGrid->cellsZ);\n'
                    '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                    '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'dims @4': [('    u32 header = grid->headerOffset;\n'
              '    u32 prims = grid->primitivesOffset;\n'
              '    u32 lists = grid->indexListsOffset;\n'
              '    u32 cells = grid->cellsOffset;\n'
              '\n'
              '    if (header == 0) {\n'
              '    }\n'
              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
              '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
              '    u32 header = grid->headerOffset;\n'
              '    u32 prims = grid->primitivesOffset;\n'
              '    u32 lists = grid->indexListsOffset;\n'
              '    u32 cells = grid->cellsOffset;\n'
              '\n'
              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
              '    DEBUG_PRINT("terrain: %d\\n", TerrainGrid->cellsX, TerrainGrid->cellsZ);\n'
              '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'dims @4 check': [('    u32 header = grid->headerOffset;\n'
                    '    u32 prims = grid->primitivesOffset;\n'
                    '    u32 lists = grid->indexListsOffset;\n'
                    '    u32 cells = grid->cellsOffset;\n'
                    '\n'
                    '    if (header == 0) {\n'
                    '    }\n'
                    '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                    '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                    '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                    '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                    '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                    '    u32 header = grid->headerOffset;\n'
                    '    u32 prims = grid->primitivesOffset;\n'
                    '    u32 lists = grid->indexListsOffset;\n'
                    '    u32 cells = grid->cellsOffset;\n'
                    '\n'
                    '    if (header == 0) {\n'
                    '    }\n'
                    '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                    '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                    '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                    '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                    '    DEBUG_PRINT("terrain: %d\\n", TerrainGrid->cellsX, TerrainGrid->cellsZ);\n'
                    '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'dims @5': [('    u32 header = grid->headerOffset;\n'
              '    u32 prims = grid->primitivesOffset;\n'
              '    u32 lists = grid->indexListsOffset;\n'
              '    u32 cells = grid->cellsOffset;\n'
              '\n'
              '    if (header == 0) {\n'
              '    }\n'
              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
              '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
              '    u32 header = grid->headerOffset;\n'
              '    u32 prims = grid->primitivesOffset;\n'
              '    u32 lists = grid->indexListsOffset;\n'
              '    u32 cells = grid->cellsOffset;\n'
              '\n'
              '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
              '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
              '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
              '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
              '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
              '    DEBUG_PRINT("terrain: %d\\n", TerrainGrid->cellsX, TerrainGrid->cellsZ);\n')],
 'dims @5 check': [('    u32 header = grid->headerOffset;\n'
                    '    u32 prims = grid->primitivesOffset;\n'
                    '    u32 lists = grid->indexListsOffset;\n'
                    '    u32 cells = grid->cellsOffset;\n'
                    '\n'
                    '    if (header == 0) {\n'
                    '    }\n'
                    '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                    '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                    '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                    '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                    '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                    '    u32 header = grid->headerOffset;\n'
                    '    u32 prims = grid->primitivesOffset;\n'
                    '    u32 lists = grid->indexListsOffset;\n'
                    '    u32 cells = grid->cellsOffset;\n'
                    '\n'
                    '    if (header == 0) {\n'
                    '    }\n'
                    '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                    '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                    '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                    '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                    '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                    '    DEBUG_PRINT("terrain: %d\\n", TerrainGrid->cellsX, TerrainGrid->cellsZ);\n')],
 'course @0': [('    u32 header = grid->headerOffset;\n'
                '    u32 prims = grid->primitivesOffset;\n'
                '    u32 lists = grid->indexListsOffset;\n'
                '    u32 cells = grid->cellsOffset;\n'
                '\n'
                '    if (header == 0) {\n'
                '    }\n'
                '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                '    u32 header = grid->headerOffset;\n'
                '    u32 prims = grid->primitivesOffset;\n'
                '    u32 lists = grid->indexListsOffset;\n'
                '    u32 cells = grid->cellsOffset;\n'
                '\n'
                '    DEBUG_PRINT("terrain: %d\\n", CourseId);\n'
                '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'course @0 check': [('    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                      '    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    DEBUG_PRINT("terrain: %d\\n", CourseId);\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'course @1': [('    u32 header = grid->headerOffset;\n'
                '    u32 prims = grid->primitivesOffset;\n'
                '    u32 lists = grid->indexListsOffset;\n'
                '    u32 cells = grid->cellsOffset;\n'
                '\n'
                '    if (header == 0) {\n'
                '    }\n'
                '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                '    u32 header = grid->headerOffset;\n'
                '    u32 prims = grid->primitivesOffset;\n'
                '    u32 lists = grid->indexListsOffset;\n'
                '    u32 cells = grid->cellsOffset;\n'
                '\n'
                '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                '    DEBUG_PRINT("terrain: %d\\n", CourseId);\n'
                '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'course @1 check': [('    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                      '    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    DEBUG_PRINT("terrain: %d\\n", CourseId);\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'course @2': [('    u32 header = grid->headerOffset;\n'
                '    u32 prims = grid->primitivesOffset;\n'
                '    u32 lists = grid->indexListsOffset;\n'
                '    u32 cells = grid->cellsOffset;\n'
                '\n'
                '    if (header == 0) {\n'
                '    }\n'
                '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                '    u32 header = grid->headerOffset;\n'
                '    u32 prims = grid->primitivesOffset;\n'
                '    u32 lists = grid->indexListsOffset;\n'
                '    u32 cells = grid->cellsOffset;\n'
                '\n'
                '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                '    DEBUG_PRINT("terrain: %d\\n", CourseId);\n'
                '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'course @2 check': [('    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                      '    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    DEBUG_PRINT("terrain: %d\\n", CourseId);\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'course @3': [('    u32 header = grid->headerOffset;\n'
                '    u32 prims = grid->primitivesOffset;\n'
                '    u32 lists = grid->indexListsOffset;\n'
                '    u32 cells = grid->cellsOffset;\n'
                '\n'
                '    if (header == 0) {\n'
                '    }\n'
                '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                '    u32 header = grid->headerOffset;\n'
                '    u32 prims = grid->primitivesOffset;\n'
                '    u32 lists = grid->indexListsOffset;\n'
                '    u32 cells = grid->cellsOffset;\n'
                '\n'
                '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                '    DEBUG_PRINT("terrain: %d\\n", CourseId);\n'
                '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'course @3 check': [('    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                      '    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    DEBUG_PRINT("terrain: %d\\n", CourseId);\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'course @4': [('    u32 header = grid->headerOffset;\n'
                '    u32 prims = grid->primitivesOffset;\n'
                '    u32 lists = grid->indexListsOffset;\n'
                '    u32 cells = grid->cellsOffset;\n'
                '\n'
                '    if (header == 0) {\n'
                '    }\n'
                '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                '    u32 header = grid->headerOffset;\n'
                '    u32 prims = grid->primitivesOffset;\n'
                '    u32 lists = grid->indexListsOffset;\n'
                '    u32 cells = grid->cellsOffset;\n'
                '\n'
                '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                '    DEBUG_PRINT("terrain: %d\\n", CourseId);\n'
                '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'course @4 check': [('    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                      '    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    DEBUG_PRINT("terrain: %d\\n", CourseId);\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'course @5': [('    u32 header = grid->headerOffset;\n'
                '    u32 prims = grid->primitivesOffset;\n'
                '    u32 lists = grid->indexListsOffset;\n'
                '    u32 cells = grid->cellsOffset;\n'
                '\n'
                '    if (header == 0) {\n'
                '    }\n'
                '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                '    u32 header = grid->headerOffset;\n'
                '    u32 prims = grid->primitivesOffset;\n'
                '    u32 lists = grid->indexListsOffset;\n'
                '    u32 cells = grid->cellsOffset;\n'
                '\n'
                '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                '    DEBUG_PRINT("terrain: %d\\n", CourseId);\n')],
 'course @5 check': [('    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                      '    u32 header = grid->headerOffset;\n'
                      '    u32 prims = grid->primitivesOffset;\n'
                      '    u32 lists = grid->indexListsOffset;\n'
                      '    u32 cells = grid->cellsOffset;\n'
                      '\n'
                      '    if (header == 0) {\n'
                      '    }\n'
                      '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                      '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                      '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                      '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                      '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                      '    DEBUG_PRINT("terrain: %d\\n", CourseId);\n')],
 'course int @0': [('    u32 header = grid->headerOffset;\n'
                    '    u32 prims = grid->primitivesOffset;\n'
                    '    u32 lists = grid->indexListsOffset;\n'
                    '    u32 cells = grid->cellsOffset;\n'
                    '\n'
                    '    if (header == 0) {\n'
                    '    }\n'
                    '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                    '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                    '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                    '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                    '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                    '    u32 header = grid->headerOffset;\n'
                    '    u32 prims = grid->primitivesOffset;\n'
                    '    u32 lists = grid->indexListsOffset;\n'
                    '    u32 cells = grid->cellsOffset;\n'
                    '\n'
                    '    DEBUG_PRINT("terrain: %d\\n", (int)CourseId);\n'
                    '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                    '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                    '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                    '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                    '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'course int @0 check': [('    u32 header = grid->headerOffset;\n'
                          '    u32 prims = grid->primitivesOffset;\n'
                          '    u32 lists = grid->indexListsOffset;\n'
                          '    u32 cells = grid->cellsOffset;\n'
                          '\n'
                          '    if (header == 0) {\n'
                          '    }\n'
                          '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                          '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                          '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                          '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                          '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                          '    u32 header = grid->headerOffset;\n'
                          '    u32 prims = grid->primitivesOffset;\n'
                          '    u32 lists = grid->indexListsOffset;\n'
                          '    u32 cells = grid->cellsOffset;\n'
                          '\n'
                          '    if (header == 0) {\n'
                          '    }\n'
                          '    DEBUG_PRINT("terrain: %d\\n", (int)CourseId);\n'
                          '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                          '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                          '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                          '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                          '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'course int @1': [('    u32 header = grid->headerOffset;\n'
                    '    u32 prims = grid->primitivesOffset;\n'
                    '    u32 lists = grid->indexListsOffset;\n'
                    '    u32 cells = grid->cellsOffset;\n'
                    '\n'
                    '    if (header == 0) {\n'
                    '    }\n'
                    '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                    '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                    '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                    '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                    '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                    '    u32 header = grid->headerOffset;\n'
                    '    u32 prims = grid->primitivesOffset;\n'
                    '    u32 lists = grid->indexListsOffset;\n'
                    '    u32 cells = grid->cellsOffset;\n'
                    '\n'
                    '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                    '    DEBUG_PRINT("terrain: %d\\n", (int)CourseId);\n'
                    '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                    '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                    '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                    '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'course int @1 check': [('    u32 header = grid->headerOffset;\n'
                          '    u32 prims = grid->primitivesOffset;\n'
                          '    u32 lists = grid->indexListsOffset;\n'
                          '    u32 cells = grid->cellsOffset;\n'
                          '\n'
                          '    if (header == 0) {\n'
                          '    }\n'
                          '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                          '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                          '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                          '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                          '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                          '    u32 header = grid->headerOffset;\n'
                          '    u32 prims = grid->primitivesOffset;\n'
                          '    u32 lists = grid->indexListsOffset;\n'
                          '    u32 cells = grid->cellsOffset;\n'
                          '\n'
                          '    if (header == 0) {\n'
                          '    }\n'
                          '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                          '    DEBUG_PRINT("terrain: %d\\n", (int)CourseId);\n'
                          '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                          '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                          '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                          '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'course int @2': [('    u32 header = grid->headerOffset;\n'
                    '    u32 prims = grid->primitivesOffset;\n'
                    '    u32 lists = grid->indexListsOffset;\n'
                    '    u32 cells = grid->cellsOffset;\n'
                    '\n'
                    '    if (header == 0) {\n'
                    '    }\n'
                    '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                    '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                    '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                    '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                    '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                    '    u32 header = grid->headerOffset;\n'
                    '    u32 prims = grid->primitivesOffset;\n'
                    '    u32 lists = grid->indexListsOffset;\n'
                    '    u32 cells = grid->cellsOffset;\n'
                    '\n'
                    '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                    '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                    '    DEBUG_PRINT("terrain: %d\\n", (int)CourseId);\n'
                    '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                    '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                    '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'course int @2 check': [('    u32 header = grid->headerOffset;\n'
                          '    u32 prims = grid->primitivesOffset;\n'
                          '    u32 lists = grid->indexListsOffset;\n'
                          '    u32 cells = grid->cellsOffset;\n'
                          '\n'
                          '    if (header == 0) {\n'
                          '    }\n'
                          '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                          '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                          '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                          '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                          '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                          '    u32 header = grid->headerOffset;\n'
                          '    u32 prims = grid->primitivesOffset;\n'
                          '    u32 lists = grid->indexListsOffset;\n'
                          '    u32 cells = grid->cellsOffset;\n'
                          '\n'
                          '    if (header == 0) {\n'
                          '    }\n'
                          '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                          '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                          '    DEBUG_PRINT("terrain: %d\\n", (int)CourseId);\n'
                          '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                          '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                          '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'course int @3': [('    u32 header = grid->headerOffset;\n'
                    '    u32 prims = grid->primitivesOffset;\n'
                    '    u32 lists = grid->indexListsOffset;\n'
                    '    u32 cells = grid->cellsOffset;\n'
                    '\n'
                    '    if (header == 0) {\n'
                    '    }\n'
                    '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                    '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                    '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                    '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                    '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                    '    u32 header = grid->headerOffset;\n'
                    '    u32 prims = grid->primitivesOffset;\n'
                    '    u32 lists = grid->indexListsOffset;\n'
                    '    u32 cells = grid->cellsOffset;\n'
                    '\n'
                    '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                    '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                    '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                    '    DEBUG_PRINT("terrain: %d\\n", (int)CourseId);\n'
                    '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                    '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'course int @3 check': [('    u32 header = grid->headerOffset;\n'
                          '    u32 prims = grid->primitivesOffset;\n'
                          '    u32 lists = grid->indexListsOffset;\n'
                          '    u32 cells = grid->cellsOffset;\n'
                          '\n'
                          '    if (header == 0) {\n'
                          '    }\n'
                          '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                          '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                          '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                          '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                          '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                          '    u32 header = grid->headerOffset;\n'
                          '    u32 prims = grid->primitivesOffset;\n'
                          '    u32 lists = grid->indexListsOffset;\n'
                          '    u32 cells = grid->cellsOffset;\n'
                          '\n'
                          '    if (header == 0) {\n'
                          '    }\n'
                          '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                          '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                          '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                          '    DEBUG_PRINT("terrain: %d\\n", (int)CourseId);\n'
                          '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                          '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'course int @4': [('    u32 header = grid->headerOffset;\n'
                    '    u32 prims = grid->primitivesOffset;\n'
                    '    u32 lists = grid->indexListsOffset;\n'
                    '    u32 cells = grid->cellsOffset;\n'
                    '\n'
                    '    if (header == 0) {\n'
                    '    }\n'
                    '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                    '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                    '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                    '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                    '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                    '    u32 header = grid->headerOffset;\n'
                    '    u32 prims = grid->primitivesOffset;\n'
                    '    u32 lists = grid->indexListsOffset;\n'
                    '    u32 cells = grid->cellsOffset;\n'
                    '\n'
                    '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                    '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                    '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                    '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                    '    DEBUG_PRINT("terrain: %d\\n", (int)CourseId);\n'
                    '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'course int @4 check': [('    u32 header = grid->headerOffset;\n'
                          '    u32 prims = grid->primitivesOffset;\n'
                          '    u32 lists = grid->indexListsOffset;\n'
                          '    u32 cells = grid->cellsOffset;\n'
                          '\n'
                          '    if (header == 0) {\n'
                          '    }\n'
                          '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                          '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                          '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                          '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                          '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                          '    u32 header = grid->headerOffset;\n'
                          '    u32 prims = grid->primitivesOffset;\n'
                          '    u32 lists = grid->indexListsOffset;\n'
                          '    u32 cells = grid->cellsOffset;\n'
                          '\n'
                          '    if (header == 0) {\n'
                          '    }\n'
                          '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                          '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                          '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                          '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                          '    DEBUG_PRINT("terrain: %d\\n", (int)CourseId);\n'
                          '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'course int @5': [('    u32 header = grid->headerOffset;\n'
                    '    u32 prims = grid->primitivesOffset;\n'
                    '    u32 lists = grid->indexListsOffset;\n'
                    '    u32 cells = grid->cellsOffset;\n'
                    '\n'
                    '    if (header == 0) {\n'
                    '    }\n'
                    '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                    '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                    '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                    '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                    '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                    '    u32 header = grid->headerOffset;\n'
                    '    u32 prims = grid->primitivesOffset;\n'
                    '    u32 lists = grid->indexListsOffset;\n'
                    '    u32 cells = grid->cellsOffset;\n'
                    '\n'
                    '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                    '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                    '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                    '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                    '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                    '    DEBUG_PRINT("terrain: %d\\n", (int)CourseId);\n')],
 'course int @5 check': [('    u32 header = grid->headerOffset;\n'
                          '    u32 prims = grid->primitivesOffset;\n'
                          '    u32 lists = grid->indexListsOffset;\n'
                          '    u32 cells = grid->cellsOffset;\n'
                          '\n'
                          '    if (header == 0) {\n'
                          '    }\n'
                          '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                          '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                          '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                          '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                          '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                          '    u32 header = grid->headerOffset;\n'
                          '    u32 prims = grid->primitivesOffset;\n'
                          '    u32 lists = grid->indexListsOffset;\n'
                          '    u32 cells = grid->cellsOffset;\n'
                          '\n'
                          '    if (header == 0) {\n'
                          '    }\n'
                          '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                          '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                          '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                          '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                          '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                          '    DEBUG_PRINT("terrain: %d\\n", (int)CourseId);\n')],
 'course+tris @0': [('    u32 header = grid->headerOffset;\n'
                     '    u32 prims = grid->primitivesOffset;\n'
                     '    u32 lists = grid->indexListsOffset;\n'
                     '    u32 cells = grid->cellsOffset;\n'
                     '\n'
                     '    if (header == 0) {\n'
                     '    }\n'
                     '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                     '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                     '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                     '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                     '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                     '    u32 header = grid->headerOffset;\n'
                     '    u32 prims = grid->primitivesOffset;\n'
                     '    u32 lists = grid->indexListsOffset;\n'
                     '    u32 cells = grid->cellsOffset;\n'
                     '\n'
                     '    DEBUG_PRINT("terrain: %d\\n", CourseId, (s32)(lists - prims) / '
                     '(s32)sizeof(TerrainTriangle));\n'
                     '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                     '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                     '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                     '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                     '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'course+tris @0 check': [('    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                           '    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    DEBUG_PRINT("terrain: %d\\n", CourseId, (s32)(lists - prims) / '
                           '(s32)sizeof(TerrainTriangle));\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'course+tris @1': [('    u32 header = grid->headerOffset;\n'
                     '    u32 prims = grid->primitivesOffset;\n'
                     '    u32 lists = grid->indexListsOffset;\n'
                     '    u32 cells = grid->cellsOffset;\n'
                     '\n'
                     '    if (header == 0) {\n'
                     '    }\n'
                     '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                     '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                     '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                     '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                     '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                     '    u32 header = grid->headerOffset;\n'
                     '    u32 prims = grid->primitivesOffset;\n'
                     '    u32 lists = grid->indexListsOffset;\n'
                     '    u32 cells = grid->cellsOffset;\n'
                     '\n'
                     '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                     '    DEBUG_PRINT("terrain: %d\\n", CourseId, (s32)(lists - prims) / '
                     '(s32)sizeof(TerrainTriangle));\n'
                     '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                     '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                     '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                     '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'course+tris @1 check': [('    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                           '    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    DEBUG_PRINT("terrain: %d\\n", CourseId, (s32)(lists - prims) / '
                           '(s32)sizeof(TerrainTriangle));\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'course+tris @2': [('    u32 header = grid->headerOffset;\n'
                     '    u32 prims = grid->primitivesOffset;\n'
                     '    u32 lists = grid->indexListsOffset;\n'
                     '    u32 cells = grid->cellsOffset;\n'
                     '\n'
                     '    if (header == 0) {\n'
                     '    }\n'
                     '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                     '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                     '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                     '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                     '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                     '    u32 header = grid->headerOffset;\n'
                     '    u32 prims = grid->primitivesOffset;\n'
                     '    u32 lists = grid->indexListsOffset;\n'
                     '    u32 cells = grid->cellsOffset;\n'
                     '\n'
                     '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                     '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                     '    DEBUG_PRINT("terrain: %d\\n", CourseId, (s32)(lists - prims) / '
                     '(s32)sizeof(TerrainTriangle));\n'
                     '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                     '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                     '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'course+tris @2 check': [('    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                           '    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    DEBUG_PRINT("terrain: %d\\n", CourseId, (s32)(lists - prims) / '
                           '(s32)sizeof(TerrainTriangle));\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'course+tris @3': [('    u32 header = grid->headerOffset;\n'
                     '    u32 prims = grid->primitivesOffset;\n'
                     '    u32 lists = grid->indexListsOffset;\n'
                     '    u32 cells = grid->cellsOffset;\n'
                     '\n'
                     '    if (header == 0) {\n'
                     '    }\n'
                     '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                     '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                     '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                     '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                     '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                     '    u32 header = grid->headerOffset;\n'
                     '    u32 prims = grid->primitivesOffset;\n'
                     '    u32 lists = grid->indexListsOffset;\n'
                     '    u32 cells = grid->cellsOffset;\n'
                     '\n'
                     '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                     '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                     '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                     '    DEBUG_PRINT("terrain: %d\\n", CourseId, (s32)(lists - prims) / '
                     '(s32)sizeof(TerrainTriangle));\n'
                     '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                     '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'course+tris @3 check': [('    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                           '    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    DEBUG_PRINT("terrain: %d\\n", CourseId, (s32)(lists - prims) / '
                           '(s32)sizeof(TerrainTriangle));\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'course+tris @4': [('    u32 header = grid->headerOffset;\n'
                     '    u32 prims = grid->primitivesOffset;\n'
                     '    u32 lists = grid->indexListsOffset;\n'
                     '    u32 cells = grid->cellsOffset;\n'
                     '\n'
                     '    if (header == 0) {\n'
                     '    }\n'
                     '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                     '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                     '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                     '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                     '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                     '    u32 header = grid->headerOffset;\n'
                     '    u32 prims = grid->primitivesOffset;\n'
                     '    u32 lists = grid->indexListsOffset;\n'
                     '    u32 cells = grid->cellsOffset;\n'
                     '\n'
                     '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                     '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                     '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                     '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                     '    DEBUG_PRINT("terrain: %d\\n", CourseId, (s32)(lists - prims) / '
                     '(s32)sizeof(TerrainTriangle));\n'
                     '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'course+tris @4 check': [('    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                           '    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    DEBUG_PRINT("terrain: %d\\n", CourseId, (s32)(lists - prims) / '
                           '(s32)sizeof(TerrainTriangle));\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'course+tris @5': [('    u32 header = grid->headerOffset;\n'
                     '    u32 prims = grid->primitivesOffset;\n'
                     '    u32 lists = grid->indexListsOffset;\n'
                     '    u32 cells = grid->cellsOffset;\n'
                     '\n'
                     '    if (header == 0) {\n'
                     '    }\n'
                     '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                     '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                     '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                     '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                     '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                     '    u32 header = grid->headerOffset;\n'
                     '    u32 prims = grid->primitivesOffset;\n'
                     '    u32 lists = grid->indexListsOffset;\n'
                     '    u32 cells = grid->cellsOffset;\n'
                     '\n'
                     '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                     '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                     '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                     '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                     '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                     '    DEBUG_PRINT("terrain: %d\\n", CourseId, (s32)(lists - prims) / '
                     '(s32)sizeof(TerrainTriangle));\n')],
 'course+tris @5 check': [('    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                           '    u32 header = grid->headerOffset;\n'
                           '    u32 prims = grid->primitivesOffset;\n'
                           '    u32 lists = grid->indexListsOffset;\n'
                           '    u32 cells = grid->cellsOffset;\n'
                           '\n'
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    TerrainGrid = (TerrainGridHeader*)((u8*)grid + header);\n'
                           '    TerrainTriangles = (TerrainTriangle*)((u8*)grid + prims);\n'
                           '    TerrainGridIndexList = (u16*)((u8*)grid + lists);\n'
                           '    TerrainGridCells = (u16*)((u8*)grid + cells);\n'
                           '    lbl_806908B8 = lbl_802C9968[CourseId];\n'
                           '    DEBUG_PRINT("terrain: %d\\n", CourseId, (s32)(lists - prims) / '
                           '(s32)sizeof(TerrainTriangle));\n')],
 'wall KB print': [('    if (header == 0) {\n    }\n',
                    '    DEBUG_PRINT("terrain %d\\n", (cells + grid->numCells * 2) / 1000);\n')],
 'tris+KB print': [('    if (header == 0) {\n    }\n',
                    '    DEBUG_PRINT("terrain %d\\n", (lists - prims) / (s32)sizeof(TerrainTriangle), (cells + '
                    'grid->numCells * 2) / 1000);\n')],
 'check, tris+KB print': [('    if (header == 0) {\n    }\n',
                           '    if (header == 0) {\n'
                           '    }\n'
                           '    DEBUG_PRINT("terrain %d\\n", (lists - prims) / (s32)sizeof(TerrainTriangle), (cells + '
                           'grid->numCells * 2) / 1000);\n')],
 'KB print, tris before lookup': [('    if (header == 0) {\n    }\n',
                                   '    DEBUG_PRINT("terrain %d\\n", (cells + grid->numCells * 2) / 1000);\n'),
                                  ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                                   '    DEBUG_PRINT("terrain %d\\n", (lists - prims) / (s32)sizeof(TerrainTriangle));\n'
                                   '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'prims/1000 twice': [('    if (header == 0) {\n    }\n', '    DEBUG_PRINT("terrain %d\\n", prims / 1000);\n'),
                      ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                       '    DEBUG_PRINT("terrain %d\\n", prims / 1000);\n'
                       '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'lists/1000 twice': [('    if (header == 0) {\n    }\n', '    DEBUG_PRINT("terrain %d\\n", lists / 1000);\n'),
                      ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                       '    DEBUG_PRINT("terrain %d\\n", lists / 1000);\n'
                       '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'KB twice': [('    if (header == 0) {\n    }\n',
               '    DEBUG_PRINT("terrain %d\\n", (cells + grid->numCells * 2) / 1000);\n'),
              ('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
               '    DEBUG_PRINT("terrain %d\\n", (cells + grid->numCells * 2) / 1000);\n'
               '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'course range check': [('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                         '    if (CourseId >= 10) {\n'
                         '        DEBUG_PRINT("bad course %d\\n", CourseId);\n'
                         '    }\n'
                         '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'tris count check': [('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                       '    if (grid->numPrimitives != (lists - prims) / (s32)sizeof(TerrainTriangle)) {\n'
                       '        DEBUG_PRINT("bad counts\\n");\n'
                       '    }\n'
                       '    lbl_806908B8 = lbl_802C9968[CourseId];\n')],
 'ptr counts after stores': [('    lbl_806908B8 = lbl_802C9968[CourseId];\n',
                              '    DEBUG_PRINT("terrain %d\\n", (TerrainTriangle*)TerrainGridIndexList - '
                              'TerrainTriangles, TerrainGridCells - TerrainGridIndexList);\n'
                              '    lbl_806908B8 = lbl_802C9968[CourseId];\n')]}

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
 'u end prims / 1000': "2026-12-06: 12/6 against the source's 15/13",
 'two dead: print prims / 1000 + if (lists % 4 != 0) after cells store': "2026-12-06: 0/0 against the source's 15/13; "
                                                                         'fakematch',
 'two dead: print prims / 68 + if (cells % 4 != 0) after cells store': "2026-12-06: 0/0 against the source's 15/13; "
                                                                       'fakematch',
 'two dead: if (prims / 3 == 0) + if (lists >> 1 != 0) after cells store': "2026-12-06: 7/4 against the source's "
                                                                           '15/13; fakematch',
 'print prims / 1000, (s32)grid / 4': "2026-12-06: 4/0 against the source's 15/13; fakematch",
 'print prims / 1000 + print lists % 4 after cells store': "2026-12-06: 12/6 against the source's 15/13; fakematch",
 'print prims / 1000, (s32)grid / 1000': "2026-12-06: 8/0 against the source's 15/13; fakematch",
 'print prims / 1000 + s32 course local': "2026-12-06: 11/6 against the source's 15/13; fakematch",
 'print header / 3, prims >> 1': "2026-12-06: 6/4 against the source's 15/13; fakematch",
 'alignment checks: grid % 32 at top, lists % 4 after cells store': "2026-12-06: 10/6 against the source's 15/13",
 'alignment checks: prims % 4 at top, lists % 4 after cells store': "2026-12-06: 20/9 against the source's 15/13",
 's16 course local at top': "2026-12-06: 15/13 against the source's 15/13",
 'after_gh0': "2026-12-07: 15/13 against the source's 15/13",
 'after_gnull': "2026-12-07: 16/10 against the source's 15/13",
 'after_gnum0': "2026-12-07: 14/16 against the source's 15/13",
 'after_none': "2026-12-07: 16/16 against the source's 15/13",
 'after2_gh0': "2026-12-07: 15/13 against the source's 15/13",
 'after2_gnull': "2026-12-07: 16/10 against the source's 15/13",
 'after2_gnum0': "2026-12-07: 14/16 against the source's 15/13",
 'after2_none': "2026-12-07: 16/16 against the source's 15/13",
 'orig_gh0': "2026-12-07: 15/13 against the source's 15/13",
 'orig_gnull': "2026-12-07: 16/10 against the source's 15/13",
 'orig_gnum0': "2026-12-07: 14/16 against the source's 15/13",
 'checkfirst_gh0': "2026-12-07: 15/13 against the source's 15/13",
 'checkfirst_plh_gh0': "2026-12-07: 15/13 against the source's 15/13",
 'top+print prims / 2': "2026-12-07: 10/6 against the source's 15/13; fakematch",
 'top2args prims / 2': "2026-12-07: 10/6 against the source's 15/13; fakematch",
 'top+ifempty prims / 2': "2026-12-07: 10/6 against the source's 15/13; fakematch",
 'top+printend prims / 2': "2026-12-07: 16/6 against the source's 15/13; fakematch",
 'top+print prims % 4': "2026-12-07: 14/6 against the source's 15/13; fakematch",
 'top2args prims % 4': "2026-12-07: 10/6 against the source's 15/13; fakematch",
 'top+ifempty prims % 4': "2026-12-07: 14/6 against the source's 15/13; fakematch",
 'top+printend prims % 4': "2026-12-07: 14/8 against the source's 15/13; fakematch",
 'top+print prims / 68': "2026-12-07: 4/0 against the source's 15/13; fakematch",
 'top2args prims / 68': "2026-12-07: 10/6 against the source's 15/13; fakematch",
 'top+ifempty prims / 68': "2026-12-07: 4/0 against the source's 15/13; fakematch",
 'top+printend prims / 68': "2026-12-07: 11/6 against the source's 15/13; fakematch",
 'top+print prims / 1000': "2026-12-07: 10/6 against the source's 15/13; fakematch",
 'top2args prims / 1000': "2026-12-07: 11/6 against the source's 15/13; fakematch",
 'top+ifempty prims / 1000': "2026-12-07: 10/6 against the source's 15/13; fakematch",
 'top+printend prims / 1000': "2026-12-07: 17/8 against the source's 15/13; fakematch",
 'top+print prims >> 1': "2026-12-07: 11/6 against the source's 15/13; fakematch",
 'top2args prims >> 1': "2026-12-07: 11/6 against the source's 15/13; fakematch",
 'top+ifempty prims >> 1': "2026-12-07: 11/6 against the source's 15/13; fakematch",
 'top+printend prims >> 1': "2026-12-07: 11/6 against the source's 15/13; fakematch",
 'top+print prims % 4 != 0': "2026-12-07: 9/6 against the source's 15/13; fakematch",
 'top2args prims % 4 != 0': "2026-12-07: 11/6 against the source's 15/13; fakematch",
 'top+ifempty prims % 4 != 0': "2026-12-07: 9/6 against the source's 15/13; fakematch",
 'top+printend prims % 4 != 0': "2026-12-07: 19/8 against the source's 15/13; fakematch",
 'top+print prims % 4 == 0': "2026-12-07: 9/6 against the source's 15/13; fakematch",
 'top2args prims % 4 == 0': "2026-12-07: 11/6 against the source's 15/13; fakematch",
 'top+ifempty prims % 4 == 0': "2026-12-07: 9/6 against the source's 15/13; fakematch",
 'top+printend prims % 4 == 0': "2026-12-07: 12/8 against the source's 15/13; fakematch",
 'top+print cells / 2': "2026-12-07: 9/6 against the source's 15/13; fakematch",
 'top2args cells / 2': "2026-12-07: 9/6 against the source's 15/13; fakematch",
 'top+ifempty cells / 2': "2026-12-07: 9/6 against the source's 15/13; fakematch",
 'top+printend cells / 2': "2026-12-07: 15/6 against the source's 15/13; fakematch",
 'top+print cells % 4': "2026-12-07: 12/6 against the source's 15/13; fakematch",
 'top2args cells % 4': "2026-12-07: 9/6 against the source's 15/13; fakematch",
 'top+ifempty cells % 4': "2026-12-07: 12/6 against the source's 15/13; fakematch",
 'top+printend cells % 4': "2026-12-07: 11/6 against the source's 15/13; fakematch",
 'top+print cells / 68': "2026-12-07: 11/6 against the source's 15/13; fakematch",
 'top2args cells / 68': "2026-12-07: 9/4 against the source's 15/13; fakematch",
 'top+ifempty cells / 68': "2026-12-07: 11/6 against the source's 15/13; fakematch",
 'top+printend cells / 68': "2026-12-07: 13/8 against the source's 15/13; fakematch",
 'top+print cells / 1000': "2026-12-07: 14/10 against the source's 15/13; fakematch",
 'top2args cells / 1000': "2026-12-07: 10/6 against the source's 15/13; fakematch",
 'top+ifempty cells / 1000': "2026-12-07: 14/10 against the source's 15/13; fakematch",
 'top+printend cells / 1000': "2026-12-07: 17/6 against the source's 15/13; fakematch",
 'top+print cells >> 1': "2026-12-07: 10/6 against the source's 15/13; fakematch",
 'top2args cells >> 1': "2026-12-07: 10/6 against the source's 15/13; fakematch",
 'top+ifempty cells >> 1': "2026-12-07: 10/6 against the source's 15/13; fakematch",
 'top+printend cells >> 1': "2026-12-07: 10/6 against the source's 15/13; fakematch",
 'top+print cells % 4 != 0': "2026-12-07: 0/0 against the source's 15/13; fakematch",
 'top2args cells % 4 != 0': "2026-12-07: 10/6 against the source's 15/13; fakematch",
 'top+ifempty cells % 4 != 0': "2026-12-07: 0/0 against the source's 15/13; fakematch",
 'top+printend cells % 4 != 0': "2026-12-07: 16/6 against the source's 15/13; fakematch",
 'top+print cells % 4 == 0': "2026-12-07: 0/0 against the source's 15/13; fakematch",
 'top2args cells % 4 == 0': "2026-12-07: 10/6 against the source's 15/13; fakematch",
 'top+ifempty cells % 4 == 0': "2026-12-07: 0/0 against the source's 15/13; fakematch",
 'top+printend cells % 4 == 0': "2026-12-07: 9/6 against the source's 15/13; fakematch",
 'top+print lists / 2': "2026-12-07: 9/6 against the source's 15/13; fakematch",
 'top2args lists / 2': "2026-12-07: 9/6 against the source's 15/13; fakematch",
 'top+ifempty lists / 2': "2026-12-07: 9/6 against the source's 15/13; fakematch",
 'top+printend lists / 2': "2026-12-07: 15/6 against the source's 15/13; fakematch",
 'top+print lists % 4': "2026-12-07: 12/6 against the source's 15/13; fakematch",
 'top2args lists % 4': "2026-12-07: 9/6 against the source's 15/13; fakematch",
 'top+ifempty lists % 4': "2026-12-07: 12/6 against the source's 15/13; fakematch",
 'top+printend lists % 4': "2026-12-07: 11/6 against the source's 15/13; fakematch",
 'top+print lists / 68': "2026-12-07: 9/4 against the source's 15/13; fakematch",
 'top2args lists / 68': "2026-12-07: 11/6 against the source's 15/13; fakematch",
 'top+ifempty lists / 68': "2026-12-07: 9/4 against the source's 15/13; fakematch",
 'top+printend lists / 68': "2026-12-07: 12/9 against the source's 15/13; fakematch",
 'top+print lists / 1000': "2026-12-07: 14/6 against the source's 15/13; fakematch",
 'top2args lists / 1000': "2026-12-07: 10/6 against the source's 15/13; fakematch",
 'top+ifempty lists / 1000': "2026-12-07: 14/6 against the source's 15/13; fakematch",
 'top+printend lists / 1000': "2026-12-07: 17/8 against the source's 15/13; fakematch",
 'top+print lists >> 1': "2026-12-07: 10/6 against the source's 15/13; fakematch",
 'top2args lists >> 1': "2026-12-07: 10/6 against the source's 15/13; fakematch",
 'top+ifempty lists >> 1': "2026-12-07: 10/6 against the source's 15/13; fakematch",
 'top+printend lists >> 1': "2026-12-07: 10/6 against the source's 15/13; fakematch",
 'top+print lists % 4 != 0': "2026-12-07: 0/0 against the source's 15/13; fakematch",
 'top2args lists % 4 != 0': "2026-12-07: 10/6 against the source's 15/13; fakematch",
 'top+ifempty lists % 4 != 0': "2026-12-07: 0/0 against the source's 15/13; fakematch",
 'top+printend lists % 4 != 0': "2026-12-07: 16/6 against the source's 15/13; fakematch",
 'top+print lists % 4 == 0': "2026-12-07: 0/0 against the source's 15/13; fakematch",
 'top2args lists % 4 == 0': "2026-12-07: 10/6 against the source's 15/13; fakematch",
 'top+ifempty lists % 4 == 0': "2026-12-07: 0/0 against the source's 15/13; fakematch",
 'top+printend lists % 4 == 0': "2026-12-07: 9/6 against the source's 15/13; fakematch",
 'top+print header / 2': "2026-12-07: 12/6 against the source's 15/13; fakematch",
 'top2args header / 2': "2026-12-07: 12/6 against the source's 15/13; fakematch",
 'top+ifempty header / 2': "2026-12-07: 12/6 against the source's 15/13; fakematch",
 'top+printend header / 2': "2026-12-07: 16/9 against the source's 15/13; fakematch",
 'top+print header % 4': "2026-12-07: 15/6 against the source's 15/13; fakematch",
 'top2args header % 4': "2026-12-07: 12/6 against the source's 15/13; fakematch",
 'top+ifempty header % 4': "2026-12-07: 15/6 against the source's 15/13; fakematch",
 'top+printend header % 4': "2026-12-07: 13/6 against the source's 15/13; fakematch",
 'top+print header / 68': "2026-12-07: 10/4 against the source's 15/13; fakematch",
 'top2args header / 68': "2026-12-07: 12/6 against the source's 15/13; fakematch",
 'top+ifempty header / 68': "2026-12-07: 10/4 against the source's 15/13; fakematch",
 'top+printend header / 68': "2026-12-07: 12/9 against the source's 15/13; fakematch",
 'top+print header / 1000': "2026-12-07: 14/6 against the source's 15/13; fakematch",
 'top2args header / 1000': "2026-12-07: 12/6 against the source's 15/13; fakematch",
 'top+ifempty header / 1000': "2026-12-07: 14/6 against the source's 15/13; fakematch",
 'top+printend header / 1000': "2026-12-07: 17/8 against the source's 15/13; fakematch",
 'top+print header >> 1': "2026-12-07: 10/4 against the source's 15/13; fakematch",
 'top2args header >> 1': "2026-12-07: 10/4 against the source's 15/13; fakematch",
 'top+ifempty header >> 1': "2026-12-07: 10/4 against the source's 15/13; fakematch",
 'top+printend header >> 1': "2026-12-07: 10/4 against the source's 15/13; fakematch",
 'top+print header % 4 != 0': "2026-12-07: 10/6 against the source's 15/13; fakematch",
 'top2args header % 4 != 0': "2026-12-07: 12/6 against the source's 15/13; fakematch",
 'top+ifempty header % 4 != 0': "2026-12-07: 10/6 against the source's 15/13; fakematch",
 'top+printend header % 4 != 0': "2026-12-07: 17/6 against the source's 15/13; fakematch",
 'top+print header % 4 == 0': "2026-12-07: 10/6 against the source's 15/13; fakematch",
 'top2args header % 4 == 0': "2026-12-07: 12/6 against the source's 15/13; fakematch",
 'top+ifempty header % 4 == 0': "2026-12-07: 10/6 against the source's 15/13; fakematch",
 'top+printend header % 4 == 0': "2026-12-07: 11/6 against the source's 15/13; fakematch",
 'top+print CourseId / 2': "2026-12-07: 13/8 against the source's 15/13; fakematch",
 'top2args CourseId / 2': "2026-12-07: 13/8 against the source's 15/13; fakematch",
 'top+ifempty CourseId / 2': "2026-12-07: 13/8 against the source's 15/13; fakematch",
 'top+printend CourseId / 2': "2026-12-07: 21/8 against the source's 15/13; fakematch",
 'top+print CourseId % 4': "2026-12-07: 13/8 against the source's 15/13; fakematch",
 'top2args CourseId % 4': "2026-12-07: 13/8 against the source's 15/13; fakematch",
 'top+ifempty CourseId % 4': "2026-12-07: 13/8 against the source's 15/13; fakematch",
 'top+printend CourseId % 4': "2026-12-07: 14/2 against the source's 15/13; fakematch",
 'top+print CourseId / 68': "2026-12-07: 13/6 against the source's 15/13; fakematch",
 'top2args CourseId / 68': "2026-12-07: 14/8 against the source's 15/13; fakematch",
 'top+ifempty CourseId / 68': "2026-12-07: 13/6 against the source's 15/13; fakematch",
 'top+printend CourseId / 68': "2026-12-07: 13/6 against the source's 15/13; fakematch",
 'top+print CourseId / 1000': "2026-12-07: 13/8 against the source's 15/13; fakematch",
 'top2args CourseId / 1000': "2026-12-07: 14/8 against the source's 15/13; fakematch",
 'top+ifempty CourseId / 1000': "2026-12-07: 13/8 against the source's 15/13; fakematch",
 'top+printend CourseId / 1000': "2026-12-07: 13/8 against the source's 15/13; fakematch",
 'top+print CourseId >> 1': "2026-12-07: 11/6 against the source's 15/13; fakematch",
 'top2args CourseId >> 1': "2026-12-07: 11/6 against the source's 15/13; fakematch",
 'top+ifempty CourseId >> 1': "2026-12-07: 11/6 against the source's 15/13; fakematch",
 'top+printend CourseId >> 1': "2026-12-07: 11/6 against the source's 15/13; fakematch",
 'top+print CourseId % 4 != 0': "2026-12-07: 12/2 against the source's 15/13; fakematch",
 'top2args CourseId % 4 != 0': "2026-12-07: 14/8 against the source's 15/13; fakematch",
 'top+ifempty CourseId % 4 != 0': "2026-12-07: 12/2 against the source's 15/13; fakematch",
 'top+printend CourseId % 4 != 0': "2026-12-07: 18/2 against the source's 15/13; fakematch",
 'top+print CourseId % 4 == 0': "2026-12-07: 11/2 against the source's 15/13; fakematch",
 'top2args CourseId % 4 == 0': "2026-12-07: 14/8 against the source's 15/13; fakematch",
 'top+ifempty CourseId % 4 == 0': "2026-12-07: 11/2 against the source's 15/13; fakematch",
 'top+printend CourseId % 4 == 0': "2026-12-07: 11/2 against the source's 15/13; fakematch",
 'top+print (lists - prims) / (s32)sizeof(TerrainTriangle)': "2026-12-07: 14/6 against the source's 15/13; fakematch",
 'top2args (lists - prims) / (s32)sizeof(TerrainTriangle)': "2026-12-07: 11/6 against the source's 15/13; fakematch",
 'top+ifempty (lists - prims) / (s32)sizeof(TerrainTriangle)': "2026-12-07: 14/6 against the source's 15/13; fakematch",
 'top+printend (lists - prims) / (s32)sizeof(TerrainTriangle)': "2026-12-07: 11/6 against the source's 15/13; "
                                                                'fakematch',
 'top+print (cells - lists) / 2': "2026-12-07: 9/4 against the source's 15/13; fakematch",
 'top2args (cells - lists) / 2': "2026-12-07: 11/6 against the source's 15/13; fakematch",
 'top+ifempty (cells - lists) / 2': "2026-12-07: 9/4 against the source's 15/13; fakematch",
 'top+printend (cells - lists) / 2': "2026-12-07: 16/9 against the source's 15/13; fakematch",
 'top+print (cells - lists) / (s32)sizeof(u16)': "2026-12-07: 9/4 against the source's 15/13; fakematch",
 'top2args (cells - lists) / (s32)sizeof(u16)': "2026-12-07: 11/6 against the source's 15/13; fakematch",
 'top+ifempty (cells - lists) / (s32)sizeof(u16)': "2026-12-07: 9/4 against the source's 15/13; fakematch",
 'top+printend (cells - lists) / (s32)sizeof(u16)': "2026-12-07: 16/9 against the source's 15/13; fakematch",
 'top+print TerrainGrid->cellsX / 2': "2026-12-07: 13/6 against the source's 15/13; fakematch",
 'top2args TerrainGrid->cellsX / 2': "2026-12-07: 11/6 against the source's 15/13; fakematch",
 'top+ifempty TerrainGrid->cellsX / 2': "2026-12-07: 13/6 against the source's 15/13; fakematch",
 'top+printend TerrainGrid->cellsX / 2': "2026-12-07: 17/10 against the source's 15/13; fakematch",
 'top+print TerrainGrid->cellsX * TerrainGrid->cellsZ / 2': "2026-12-07: 15/4 against the source's 15/13; fakematch",
 'top2args TerrainGrid->cellsX * TerrainGrid->cellsZ / 2': "2026-12-07: 10/6 against the source's 15/13; fakematch",
 'top+ifempty TerrainGrid->cellsX * TerrainGrid->cellsZ / 2': "2026-12-07: 15/4 against the source's 15/13; fakematch",
 'top+printend TerrainGrid->cellsX * TerrainGrid->cellsZ / 2': "2026-12-07: 16/10 against the source's 15/13; "
                                                               'fakematch',
 'top+print(u32) lists / 2': "2026-12-07: 9/6 against the source's 15/13; fakematch",
 '2print lists / 2': "2026-12-07: 9/6 against the source's 15/13; fakematch",
 'nohdr top+print lists / 2': "2026-12-07: 10/6 against the source's 15/13; fakematch",
 'top+print(u32) cells / 2': "2026-12-07: 9/6 against the source's 15/13; fakematch",
 '2print cells / 2': "2026-12-07: 9/6 against the source's 15/13; fakematch",
 'nohdr top+print cells / 2': "2026-12-07: 10/6 against the source's 15/13; fakematch",
 'top+print lists / (s32)sizeof(u16)': "2026-12-07: 9/6 against the source's 15/13; fakematch",
 'top+print(u32) lists / (s32)sizeof(u16)': "2026-12-07: 9/6 against the source's 15/13; fakematch",
 '2print lists / (s32)sizeof(u16)': "2026-12-07: 9/6 against the source's 15/13; fakematch",
 'nohdr top+print lists / (s32)sizeof(u16)': "2026-12-07: 10/6 against the source's 15/13; fakematch",
 'top+print cells / (s32)sizeof(u16)': "2026-12-07: 9/6 against the source's 15/13; fakematch",
 'top+print(u32) cells / (s32)sizeof(u16)': "2026-12-07: 9/6 against the source's 15/13; fakematch",
 '2print cells / (s32)sizeof(u16)': "2026-12-07: 9/6 against the source's 15/13; fakematch",
 'nohdr top+print cells / (s32)sizeof(u16)': "2026-12-07: 10/6 against the source's 15/13; fakematch",
 'top+print lists / 4': "2026-12-07: 9/6 against the source's 15/13; fakematch",
 'top+print(u32) lists / 4': "2026-12-07: 9/6 against the source's 15/13; fakematch",
 '2print lists / 4': "2026-12-07: 9/6 against the source's 15/13; fakematch",
 'nohdr top+print lists / 4': "2026-12-07: 10/6 against the source's 15/13; fakematch",
 'top+print cells / 4': "2026-12-07: 9/6 against the source's 15/13; fakematch",
 'top+print(u32) cells / 4': "2026-12-07: 9/6 against the source's 15/13; fakematch",
 '2print cells / 4': "2026-12-07: 9/6 against the source's 15/13; fakematch",
 'nohdr top+print cells / 4': "2026-12-07: 10/6 against the source's 15/13; fakematch",
 'top+print(u32) lists % 4 == 0': "2026-12-07: 0/0 against the source's 15/13; fakematch",
 '2print lists % 4 == 0': "2026-12-07: 10/6 against the source's 15/13; fakematch",
 'nohdr top+print lists % 4 == 0': "2026-12-07: 7/6 against the source's 15/13; fakematch",
 'top+print lists % 2 == 0': "2026-12-07: 0/0 against the source's 15/13; fakematch",
 'top+print(u32) lists % 2 == 0': "2026-12-07: 0/0 against the source's 15/13; fakematch",
 '2print lists % 2 == 0': "2026-12-07: 10/6 against the source's 15/13; fakematch",
 'nohdr top+print lists % 2 == 0': "2026-12-07: 7/6 against the source's 15/13; fakematch",
 'top+print lists % 32 == 0': "2026-12-07: 0/0 against the source's 15/13; fakematch",
 'top+print(u32) lists % 32 == 0': "2026-12-07: 0/0 against the source's 15/13; fakematch",
 '2print lists % 32 == 0': "2026-12-07: 10/6 against the source's 15/13; fakematch",
 'nohdr top+print lists % 32 == 0': "2026-12-07: 7/6 against the source's 15/13; fakematch",
 'top+print cells % 2 == 0': "2026-12-07: 0/0 against the source's 15/13; fakematch",
 'top+print(u32) cells % 2 == 0': "2026-12-07: 0/0 against the source's 15/13; fakematch",
 '2print cells % 2 == 0': "2026-12-07: 10/6 against the source's 15/13; fakematch",
 'nohdr top+print cells % 2 == 0': "2026-12-07: 7/6 against the source's 15/13; fakematch",
 'top+print(u32) lists / 68': "2026-12-07: 9/4 against the source's 15/13; fakematch",
 '2print lists / 68': "2026-12-07: 11/6 against the source's 15/13; fakematch",
 'nohdr top+print lists / 68': "2026-12-07: 9/4 against the source's 15/13; fakematch",
 'top+print(u32) cells / 68': "2026-12-07: 11/6 against the source's 15/13; fakematch",
 '2print cells / 68': "2026-12-07: 9/4 against the source's 15/13; fakematch",
 'nohdr top+print cells / 68': "2026-12-07: 11/6 against the source's 15/13; fakematch",
 'top+print lists / (s32)sizeof(TerrainTriangle)': "2026-12-07: 9/4 against the source's 15/13; fakematch",
 'top+print(u32) lists / (s32)sizeof(TerrainTriangle)': "2026-12-07: 9/4 against the source's 15/13; fakematch",
 '2print lists / (s32)sizeof(TerrainTriangle)': "2026-12-07: 11/6 against the source's 15/13; fakematch",
 'nohdr top+print lists / (s32)sizeof(TerrainTriangle)': "2026-12-07: 9/4 against the source's 15/13; fakematch",
 'top+print(u32) (lists - prims) / (s32)sizeof(TerrainTriangle)': "2026-12-07: 14/6 against the source's 15/13; "
                                                                  'fakematch',
 '2print (lists - prims) / (s32)sizeof(TerrainTriangle)': "2026-12-07: 11/6 against the source's 15/13; fakematch",
 'nohdr top+print (lists - prims) / (s32)sizeof(TerrainTriangle)': "2026-12-07: 14/6 against the source's 15/13; "
                                                                   'fakematch',
 'top+print lists - prims': "2026-12-07: 11/6 against the source's 15/13; fakematch",
 'top+print(u32) lists - prims': "2026-12-07: 11/6 against the source's 15/13; fakematch",
 '2print lists - prims': "2026-12-07: 11/6 against the source's 15/13; fakematch",
 'nohdr top+print lists - prims': "2026-12-07: 11/6 against the source's 15/13; fakematch",
 'top+print TerrainGrid->cellsX * TerrainGrid->cellsZ': "2026-12-07: 15/4 against the source's 15/13; fakematch",
 'top+print(u32) TerrainGrid->cellsX * TerrainGrid->cellsZ': "2026-12-07: did not compile against the source's 15/13; "
                                                             'fakematch',
 '2print TerrainGrid->cellsX * TerrainGrid->cellsZ': "2026-12-07: 11/6 against the source's 15/13; fakematch",
 'nohdr top+print TerrainGrid->cellsX * TerrainGrid->cellsZ': "2026-12-07: 15/4 against the source's 15/13; fakematch",
 'top+print(u32) lists / 1000': "2026-12-07: 14/6 against the source's 15/13; fakematch",
 '2print lists / 1000': "2026-12-07: 10/6 against the source's 15/13; fakematch",
 'nohdr top+print lists / 1000': "2026-12-07: 14/6 against the source's 15/13; fakematch",
 'top+print(u32) cells / 1000': "2026-12-07: 14/10 against the source's 15/13; fakematch",
 '2print cells / 1000': "2026-12-07: 10/6 against the source's 15/13; fakematch",
 'nohdr top+print cells / 1000': "2026-12-07: 14/10 against the source's 15/13; fakematch",
 'KB+none @None': "2026-12-08: 17/8 against the source's 15/13",
 'KB+none @None check': "2026-12-08: 13/6 against the source's 15/13",
 'KB+tris s @0': "2026-12-08: 11/6 against the source's 15/13",
 'KB+tris s @0 check': "2026-12-08: 10/4 against the source's 15/13",
 'KB+tris s @1': "2026-12-08: 11/6 against the source's 15/13",
 'KB+tris s @1 check': "2026-12-08: 10/4 against the source's 15/13",
 'KB+tris s @2': "2026-12-08: 12/6 against the source's 15/13",
 'KB+tris s @2 check': "2026-12-08: 11/4 against the source's 15/13",
 'KB+tris s @3': "2026-12-08: 15/6 against the source's 15/13",
 'KB+tris s @3 check': "2026-12-08: 14/4 against the source's 15/13",
 'KB+tris s @4': "2026-12-08: 15/6 against the source's 15/13",
 'KB+tris s @4 check': "2026-12-08: 15/6 against the source's 15/13",
 'KB+tris s @5': "2026-12-08: 18/8 against the source's 15/13",
 'KB+tris s @5 check': "2026-12-08: 18/7 against the source's 15/13",
 'KB+tris u @0': "2026-12-08: 10/6 against the source's 15/13",
 'KB+tris u @0 check': "2026-12-08: 8/4 against the source's 15/13",
 'KB+tris u @1': "2026-12-08: 10/6 against the source's 15/13",
 'KB+tris u @1 check': "2026-12-08: 8/4 against the source's 15/13",
 'KB+tris u @2': "2026-12-08: 10/6 against the source's 15/13",
 'KB+tris u @2 check': "2026-12-08: 8/4 against the source's 15/13",
 'KB+tris u @3': "2026-12-08: 10/6 against the source's 15/13",
 'KB+tris u @3 check': "2026-12-08: 8/4 against the source's 15/13",
 'KB+tris u @4': "2026-12-08: 10/6 against the source's 15/13",
 'KB+tris u @4 check': "2026-12-08: 8/4 against the source's 15/13",
 'KB+tris u @5': "2026-12-08: 10/6 against the source's 15/13",
 'KB+tris u @5 check': "2026-12-08: 8/4 against the source's 15/13",
 'KB+tris ptr @0': "2026-12-08: 9/4 against the source's 15/13",
 'KB+tris ptr @0 check': "2026-12-08: 9/4 against the source's 15/13",
 'KB+tris ptr @1': "2026-12-08: 9/4 against the source's 15/13",
 'KB+tris ptr @1 check': "2026-12-08: 9/4 against the source's 15/13",
 'KB+tris ptr @2': "2026-12-08: 14/8 against the source's 15/13",
 'KB+tris ptr @2 check': "2026-12-08: 13/7 against the source's 15/13",
 'KB+tris ptr @3': "2026-12-08: 14/8 against the source's 15/13",
 'KB+tris ptr @3 check': "2026-12-08: 13/8 against the source's 15/13",
 'KB+tris ptr @4': "2026-12-08: 15/8 against the source's 15/13",
 'KB+tris ptr @4 check': "2026-12-08: 16/7 against the source's 15/13",
 'KB+tris ptr @5': "2026-12-08: 21/7 against the source's 15/13",
 'KB+tris ptr @5 check': "2026-12-08: 20/8 against the source's 15/13",
 'KB+tris field @0': "2026-12-08: 17/8 against the source's 15/13",
 'KB+tris field @0 check': "2026-12-08: 13/6 against the source's 15/13",
 'KB+tris field @1': "2026-12-08: 17/8 against the source's 15/13",
 'KB+tris field @1 check': "2026-12-08: 13/6 against the source's 15/13",
 'KB+tris field @2': "2026-12-08: 17/8 against the source's 15/13",
 'KB+tris field @2 check': "2026-12-08: 13/6 against the source's 15/13",
 'KB+tris field @3': "2026-12-08: 17/8 against the source's 15/13",
 'KB+tris field @3 check': "2026-12-08: 13/6 against the source's 15/13",
 'KB+tris field @4': "2026-12-08: 17/8 against the source's 15/13",
 'KB+tris field @4 check': "2026-12-08: 13/6 against the source's 15/13",
 'KB+tris field @5': "2026-12-08: 17/8 against the source's 15/13",
 'KB+tris field @5 check': "2026-12-08: 13/6 against the source's 15/13",
 'KB+tris field int @0': "2026-12-08: 17/8 against the source's 15/13",
 'KB+tris field int @0 check': "2026-12-08: 13/6 against the source's 15/13",
 'KB+tris field int @1': "2026-12-08: 17/8 against the source's 15/13",
 'KB+tris field int @1 check': "2026-12-08: 13/6 against the source's 15/13",
 'KB+tris field int @2': "2026-12-08: 17/8 against the source's 15/13",
 'KB+tris field int @2 check': "2026-12-08: 13/6 against the source's 15/13",
 'KB+tris field int @3': "2026-12-08: 17/8 against the source's 15/13",
 'KB+tris field int @3 check': "2026-12-08: 13/6 against the source's 15/13",
 'KB+tris field int @4': "2026-12-08: 17/8 against the source's 15/13",
 'KB+tris field int @4 check': "2026-12-08: 13/6 against the source's 15/13",
 'KB+tris field int @5': "2026-12-08: 17/8 against the source's 15/13",
 'KB+tris field int @5 check': "2026-12-08: 13/6 against the source's 15/13",
 'KB+indices s @0': "2026-12-08: 13/6 against the source's 15/13",
 'KB+indices s @0 check': "2026-12-08: 17/11 against the source's 15/13",
 'KB+indices s @1': "2026-12-08: 13/6 against the source's 15/13",
 'KB+indices s @1 check': "2026-12-08: 17/11 against the source's 15/13",
 'KB+indices s @2': "2026-12-08: 13/6 against the source's 15/13",
 'KB+indices s @2 check': "2026-12-08: 17/11 against the source's 15/13",
 'KB+indices s @3': "2026-12-08: 18/11 against the source's 15/13",
 'KB+indices s @3 check': "2026-12-08: 17/11 against the source's 15/13",
 'KB+indices s @4': "2026-12-08: 20/8 against the source's 15/13",
 'KB+indices s @4 check': "2026-12-08: 13/8 against the source's 15/13",
 'KB+indices s @5': "2026-12-08: 21/15 against the source's 15/13",
 'KB+indices s @5 check': "2026-12-08: 17/15 against the source's 15/13",
 'KB+indices ptr @0': "2026-12-08: 13/6 against the source's 15/13",
 'KB+indices ptr @0 check': "2026-12-08: 13/6 against the source's 15/13",
 'KB+indices ptr @1': "2026-12-08: 13/6 against the source's 15/13",
 'KB+indices ptr @1 check': "2026-12-08: 13/6 against the source's 15/13",
 'KB+indices ptr @2': "2026-12-08: 14/6 against the source's 15/13",
 'KB+indices ptr @2 check': "2026-12-08: 14/6 against the source's 15/13",
 'KB+indices ptr @3': "2026-12-08: 20/9 against the source's 15/13",
 'KB+indices ptr @3 check': "2026-12-08: 20/5 against the source's 15/13",
 'KB+indices ptr @4': "2026-12-08: 17/10 against the source's 15/13",
 'KB+indices ptr @4 check': "2026-12-08: 17/10 against the source's 15/13",
 'KB+indices ptr @5': "2026-12-08: 22/10 against the source's 15/13",
 'KB+indices ptr @5 check': "2026-12-08: 22/10 against the source's 15/13",
 'KB+dims @0': "2026-12-08: 17/8 against the source's 15/13",
 'KB+dims @0 check': "2026-12-08: 13/6 against the source's 15/13",
 'KB+dims @1': "2026-12-08: 17/8 against the source's 15/13",
 'KB+dims @1 check': "2026-12-08: 13/6 against the source's 15/13",
 'KB+dims @2': "2026-12-08: 17/8 against the source's 15/13",
 'KB+dims @2 check': "2026-12-08: 13/6 against the source's 15/13",
 'KB+dims @3': "2026-12-08: 17/8 against the source's 15/13",
 'KB+dims @3 check': "2026-12-08: 13/6 against the source's 15/13",
 'KB+dims @4': "2026-12-08: 17/8 against the source's 15/13",
 'KB+dims @4 check': "2026-12-08: 13/6 against the source's 15/13",
 'KB+dims @5': "2026-12-08: 17/8 against the source's 15/13",
 'KB+dims @5 check': "2026-12-08: 13/6 against the source's 15/13",
 'KB+course @0': "2026-12-08: 17/8 against the source's 15/13",
 'KB+course @0 check': "2026-12-08: 13/6 against the source's 15/13",
 'KB+course @1': "2026-12-08: 17/8 against the source's 15/13",
 'KB+course @1 check': "2026-12-08: 13/6 against the source's 15/13",
 'KB+course @2': "2026-12-08: 17/8 against the source's 15/13",
 'KB+course @2 check': "2026-12-08: 13/6 against the source's 15/13",
 'KB+course @3': "2026-12-08: 17/8 against the source's 15/13",
 'KB+course @3 check': "2026-12-08: 13/6 against the source's 15/13",
 'KB+course @4': "2026-12-08: 17/8 against the source's 15/13",
 'KB+course @4 check': "2026-12-08: 13/6 against the source's 15/13",
 'KB+course @5': "2026-12-08: 17/8 against the source's 15/13",
 'KB+course @5 check': "2026-12-08: 13/6 against the source's 15/13",
 'KB+course int @0': "2026-12-08: 15/9 against the source's 15/13",
 'KB+course int @0 check': "2026-12-08: 15/5 against the source's 15/13",
 'KB+course int @1': "2026-12-08: 15/9 against the source's 15/13",
 'KB+course int @1 check': "2026-12-08: 15/5 against the source's 15/13",
 'KB+course int @2': "2026-12-08: 15/9 against the source's 15/13",
 'KB+course int @2 check': "2026-12-08: 15/5 against the source's 15/13",
 'KB+course int @3': "2026-12-08: 15/9 against the source's 15/13",
 'KB+course int @3 check': "2026-12-08: 15/5 against the source's 15/13",
 'KB+course int @4': "2026-12-08: 15/9 against the source's 15/13",
 'KB+course int @4 check': "2026-12-08: 15/5 against the source's 15/13",
 'KB+course int @5': "2026-12-08: 15/9 against the source's 15/13",
 'KB+course int @5 check': "2026-12-08: 15/5 against the source's 15/13",
 'KB+course+tris @0': "2026-12-08: 11/6 against the source's 15/13",
 'KB+course+tris @0 check': "2026-12-08: 10/4 against the source's 15/13",
 'KB+course+tris @1': "2026-12-08: 11/6 against the source's 15/13",
 'KB+course+tris @1 check': "2026-12-08: 10/4 against the source's 15/13",
 'KB+course+tris @2': "2026-12-08: 12/6 against the source's 15/13",
 'KB+course+tris @2 check': "2026-12-08: 11/4 against the source's 15/13",
 'KB+course+tris @3': "2026-12-08: 15/6 against the source's 15/13",
 'KB+course+tris @3 check': "2026-12-08: 14/4 against the source's 15/13",
 'KB+course+tris @4': "2026-12-08: 15/6 against the source's 15/13",
 'KB+course+tris @4 check': "2026-12-08: 15/6 against the source's 15/13",
 'KB+course+tris @5': "2026-12-08: 18/8 against the source's 15/13",
 'KB+course+tris @5 check': "2026-12-08: 18/7 against the source's 15/13",
 'tris s @0': "2026-12-08: 17/8 against the source's 15/13",
 'tris s @0 check': "2026-12-08: 13/6 against the source's 15/13",
 'tris s @1': "2026-12-08: 17/8 against the source's 15/13",
 'tris s @1 check': "2026-12-08: 13/6 against the source's 15/13",
 'tris s @2': "2026-12-08: 17/8 against the source's 15/13",
 'tris s @2 check': "2026-12-08: 14/4 against the source's 15/13",
 'tris s @3': "2026-12-08: 18/8 against the source's 15/13",
 'tris s @3 check': "2026-12-08: 23/4 against the source's 15/13",
 'tris s @4': "2026-12-08: 19/8 against the source's 15/13",
 'tris s @4 check': "2026-12-08: 19/8 against the source's 15/13",
 'tris s @5': "2026-12-08: 17/9 against the source's 15/13",
 'tris s @5 check': "2026-12-08: 17/9 against the source's 15/13",
 'tris u @0': "2026-12-08: 15/10 against the source's 15/13",
 'tris u @0 check': "2026-12-08: 15/4 against the source's 15/13",
 'tris u @1': "2026-12-08: 15/10 against the source's 15/13",
 'tris u @1 check': "2026-12-08: 15/4 against the source's 15/13",
 'tris u @2': "2026-12-08: 15/10 against the source's 15/13",
 'tris u @2 check': "2026-12-08: 15/4 against the source's 15/13",
 'tris u @3': "2026-12-08: 15/10 against the source's 15/13",
 'tris u @3 check': "2026-12-08: 15/4 against the source's 15/13",
 'tris u @4': "2026-12-08: 15/10 against the source's 15/13",
 'tris u @4 check': "2026-12-08: 15/4 against the source's 15/13",
 'tris u @5': "2026-12-08: 15/10 against the source's 15/13",
 'tris u @5 check': "2026-12-08: 15/4 against the source's 15/13",
 'tris ptr @0': "2026-12-08: 17/8 against the source's 15/13",
 'tris ptr @0 check': "2026-12-08: 13/6 against the source's 15/13",
 'tris ptr @1': "2026-12-08: 17/8 against the source's 15/13",
 'tris ptr @1 check': "2026-12-08: 13/6 against the source's 15/13",
 'tris ptr @2': "2026-12-08: 17/9 against the source's 15/13",
 'tris ptr @2 check': "2026-12-08: 13/6 against the source's 15/13",
 'tris ptr @3': "2026-12-08: 17/9 against the source's 15/13",
 'tris ptr @3 check': "2026-12-08: 17/9 against the source's 15/13",
 'tris ptr @4': "2026-12-08: 18/10 against the source's 15/13",
 'tris ptr @4 check': "2026-12-08: 18/9 against the source's 15/13",
 'tris ptr @5': "2026-12-08: 20/13 against the source's 15/13",
 'tris ptr @5 check': "2026-12-08: 20/13 against the source's 15/13",
 'tris field @0': "2026-12-08: 16/16 against the source's 15/13",
 'tris field @0 check': "2026-12-08: 15/13 against the source's 15/13",
 'tris field @1': "2026-12-08: 16/16 against the source's 15/13",
 'tris field @1 check': "2026-12-08: 15/13 against the source's 15/13",
 'tris field @2': "2026-12-08: 16/16 against the source's 15/13",
 'tris field @2 check': "2026-12-08: 15/13 against the source's 15/13",
 'tris field @3': "2026-12-08: 16/16 against the source's 15/13",
 'tris field @3 check': "2026-12-08: 15/13 against the source's 15/13",
 'tris field @4': "2026-12-08: 16/16 against the source's 15/13",
 'tris field @4 check': "2026-12-08: 15/13 against the source's 15/13",
 'tris field @5': "2026-12-08: 16/16 against the source's 15/13",
 'tris field @5 check': "2026-12-08: 15/13 against the source's 15/13",
 'tris field int @0': "2026-12-08: 16/16 against the source's 15/13",
 'tris field int @0 check': "2026-12-08: 15/13 against the source's 15/13",
 'tris field int @1': "2026-12-08: 16/16 against the source's 15/13",
 'tris field int @1 check': "2026-12-08: 15/13 against the source's 15/13",
 'tris field int @2': "2026-12-08: 16/16 against the source's 15/13",
 'tris field int @2 check': "2026-12-08: 15/13 against the source's 15/13",
 'tris field int @3': "2026-12-08: 16/16 against the source's 15/13",
 'tris field int @3 check': "2026-12-08: 15/13 against the source's 15/13",
 'tris field int @4': "2026-12-08: 16/16 against the source's 15/13",
 'tris field int @4 check': "2026-12-08: 15/13 against the source's 15/13",
 'tris field int @5': "2026-12-08: 16/16 against the source's 15/13",
 'tris field int @5 check': "2026-12-08: 15/13 against the source's 15/13",
 'indices s @0': "2026-12-08: 16/14 against the source's 15/13",
 'indices s @0 check': "2026-12-08: 15/13 against the source's 15/13",
 'indices s @1': "2026-12-08: 16/14 against the source's 15/13",
 'indices s @1 check': "2026-12-08: 15/13 against the source's 15/13",
 'indices s @2': "2026-12-08: 16/14 against the source's 15/13",
 'indices s @2 check': "2026-12-08: 15/13 against the source's 15/13",
 'indices s @3': "2026-12-08: 16/14 against the source's 15/13",
 'indices s @3 check': "2026-12-08: 15/13 against the source's 15/13",
 'indices s @4': "2026-12-08: 16/14 against the source's 15/13",
 'indices s @4 check': "2026-12-08: 15/13 against the source's 15/13",
 'indices s @5': "2026-12-08: 15/15 against the source's 15/13",
 'indices s @5 check': "2026-12-08: 15/13 against the source's 15/13",
 'indices ptr @0': "2026-12-08: 16/15 against the source's 15/13",
 'indices ptr @0 check': "2026-12-08: 15/13 against the source's 15/13",
 'indices ptr @1': "2026-12-08: 16/14 against the source's 15/13",
 'indices ptr @1 check': "2026-12-08: 15/13 against the source's 15/13",
 'indices ptr @2': "2026-12-08: 16/14 against the source's 15/13",
 'indices ptr @2 check': "2026-12-08: 15/13 against the source's 15/13",
 'indices ptr @3': "2026-12-08: 16/10 against the source's 15/13",
 'indices ptr @3 check': "2026-12-08: 16/8 against the source's 15/13",
 'indices ptr @4': "2026-12-08: 20/10 against the source's 15/13",
 'indices ptr @4 check': "2026-12-08: 19/12 against the source's 15/13",
 'indices ptr @5': "2026-12-08: 19/13 against the source's 15/13",
 'indices ptr @5 check': "2026-12-08: 18/10 against the source's 15/13",
 'dims @0': "2026-12-08: 16/14 against the source's 15/13",
 'dims @0 check': "2026-12-08: 16/19 against the source's 15/13",
 'dims @1': "2026-12-08: 16/15 against the source's 15/13",
 'dims @1 check': "2026-12-08: 15/13 against the source's 15/13",
 'dims @2': "2026-12-08: 16/15 against the source's 15/13",
 'dims @2 check': "2026-12-08: 15/13 against the source's 15/13",
 'dims @3': "2026-12-08: 16/15 against the source's 15/13",
 'dims @3 check': "2026-12-08: 15/13 against the source's 15/13",
 'dims @4': "2026-12-08: 16/15 against the source's 15/13",
 'dims @4 check': "2026-12-08: 15/13 against the source's 15/13",
 'dims @5': "2026-12-08: 16/15 against the source's 15/13",
 'dims @5 check': "2026-12-08: 15/13 against the source's 15/13",
 'course @0': "2026-12-08: 16/16 against the source's 15/13",
 'course @0 check': "2026-12-08: 15/13 against the source's 15/13",
 'course @1': "2026-12-08: 16/16 against the source's 15/13",
 'course @1 check': "2026-12-08: 15/13 against the source's 15/13",
 'course @2': "2026-12-08: 16/16 against the source's 15/13",
 'course @2 check': "2026-12-08: 15/13 against the source's 15/13",
 'course @3': "2026-12-08: 16/16 against the source's 15/13",
 'course @3 check': "2026-12-08: 15/13 against the source's 15/13",
 'course @4': "2026-12-08: 16/16 against the source's 15/13",
 'course @4 check': "2026-12-08: 15/13 against the source's 15/13",
 'course @5': "2026-12-08: 16/16 against the source's 15/13",
 'course @5 check': "2026-12-08: 15/13 against the source's 15/13",
 'course int @0': "2026-12-08: 21/16 against the source's 15/13",
 'course int @0 check': "2026-12-08: 20/13 against the source's 15/13",
 'course int @1': "2026-12-08: 21/16 against the source's 15/13",
 'course int @1 check': "2026-12-08: 20/13 against the source's 15/13",
 'course int @2': "2026-12-08: 21/16 against the source's 15/13",
 'course int @2 check': "2026-12-08: 20/13 against the source's 15/13",
 'course int @3': "2026-12-08: 21/16 against the source's 15/13",
 'course int @3 check': "2026-12-08: 20/13 against the source's 15/13",
 'course int @4': "2026-12-08: 21/16 against the source's 15/13",
 'course int @4 check': "2026-12-08: 20/13 against the source's 15/13",
 'course int @5': "2026-12-08: 21/16 against the source's 15/13",
 'course int @5 check': "2026-12-08: 20/13 against the source's 15/13",
 'course+tris @0': "2026-12-08: 17/8 against the source's 15/13",
 'course+tris @0 check': "2026-12-08: 13/6 against the source's 15/13",
 'course+tris @1': "2026-12-08: 17/8 against the source's 15/13",
 'course+tris @1 check': "2026-12-08: 13/6 against the source's 15/13",
 'course+tris @2': "2026-12-08: 17/8 against the source's 15/13",
 'course+tris @2 check': "2026-12-08: 14/4 against the source's 15/13",
 'course+tris @3': "2026-12-08: 18/8 against the source's 15/13",
 'course+tris @3 check': "2026-12-08: 23/4 against the source's 15/13",
 'course+tris @4': "2026-12-08: 19/8 against the source's 15/13",
 'course+tris @4 check': "2026-12-08: 19/8 against the source's 15/13",
 'course+tris @5': "2026-12-08: 17/9 against the source's 15/13",
 'course+tris @5 check': "2026-12-08: 17/9 against the source's 15/13",
 'wall KB print': "2026-12-08: 17/8 against the source's 15/13; 2026-12-08 data-fact prints, s32 fields",
 'tris+KB print': "2026-12-08: 11/6 against the source's 15/13; 2026-12-08 data-fact prints, s32 fields",
 'check, tris+KB print': "2026-12-08: 13/6 against the source's 15/13; 2026-12-08 data-fact prints, s32 fields",
 'KB print, tris before lookup': "2026-12-08: 15/6 against the source's 15/13; 2026-12-08 data-fact prints, s32 fields",
 'prims/1000 twice': "2026-12-08: 4/0 against the source's 15/13; 2026-12-08 data-fact prints, s32 fields",
 'lists/1000 twice': "2026-12-08: 6/4 against the source's 15/13; 2026-12-08 data-fact prints, s32 fields",
 'KB twice': "2026-12-08: 17/8 against the source's 15/13; 2026-12-08 data-fact prints, s32 fields",
 'course range check': "2026-12-08: 15/13 against the source's 15/13; 2026-12-08 data-fact prints, s32 fields",
 'tris count check': "2026-12-08: 15/13 against the source's 15/13; 2026-12-08 data-fact prints, s32 fields",
 'ptr counts after stores': "2026-12-08: 21/9 against the source's 15/13; 2026-12-08 data-fact prints, s32 fields"}
