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
                             '#pragma scheduling once\nvoid InitTerrainCollisionGrid(CollisionGridDesc* grid) {')]}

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
                           'sums then share r0, so the original did run the first scheduler; fakematch'}
