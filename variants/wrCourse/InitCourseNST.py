# Spellings tried on wrCourse:InitCourseNST, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'scene_first': [('        QvLoadMode = 0;\n        scene = CourseSceneQvStruct[k].scenePtr;\n',
                  '        scene = CourseSceneQvStruct[k].scenePtr;\n        QvLoadMode = 0;\n')],
 'while': [('    for (k = 0; k < 2; k++) {\n        QvLoadMode = k == 0',
            '    k = 0;\n    do {\n        QvLoadMode = k == 0'),
           ('    }\n    lbl_80691334 = 0;\n', '    } while (++k < 2);\n    lbl_80691334 = 0;\n')],
 'ifelse_k0': [('        QvLoadMode = k == 0 ? QV_MODE_FIXED_TEXGENS : QV_MODE_WATER_CLIP;\n',
                '        QvLoadMode = k != 0 ? QV_MODE_WATER_CLIP : QV_MODE_FIXED_TEXGENS;\n')],
 'int_k': [('    s32 k;\n    s32 m;\n', '    int k;\n    s32 m;\n')],
 's16_k': [('    s32 k;\n    s32 m;\n', '    s16 k;\n    s32 m;\n')],
 'locals_pad30': [('void InitCourseNST(u8 course) {',
                   'static inline s32 GetMaterialPass(Scene* scene, s32 idx) {\n'
                   '    s32 pass;\n'
                   '\n'
                   '    if (idx < 0) {\n'
                   '        pass = 0;\n'
                   '    } else {\n'
                   '        Material* mat = scene->materialArray[idx];\n'
                   '        s32 kind = MATERIAL_KIND(mat->header);\n'
                   '\n'
                   '        if (kind == 0) {\n'
                   '            pass = mat->flags & 0x3000000;\n'
                   '        } else if (kind == 1) {\n'
                   '            pass = ((AnimatedMaterial*)mat)->flags & 0x3000000;\n'
                   '        }\n'
                   '    }\n'
                   '    return pass;\n'
                   '}\n'
                   '\n'
                   'void InitCourseNST(u8 course) {'),
                  ('    PAD_STACK(0x48);\n', '    PAD_STACK(0x30);\n'),
                  ('                    GET_MATERIAL_PASS(passA, idxA);\n'
                   '                    GET_MATERIAL_PASS(passB, idxB);\n',
                   '                    passA = GetMaterialPass(scene, idxA);\n'
                   '                    passB = GetMaterialPass(scene, idxB);\n'),
                  ('                GET_MATERIAL_PASS(pass, idx);\n',
                   '                pass = GetMaterialPass(scene, idx);\n')],
 'expr_pad24': [('void InitCourseNST(u8 course) {',
                 'static inline s32 GetMaterialPass(Scene* scene, s32 idx) {\n'
                 '    s32 pass;\n'
                 '\n'
                 '    if (idx < 0) {\n'
                 '        pass = 0;\n'
                 '    } else {\n'
                 '        Material* mat = scene->materialArray[idx];\n'
                 '        s32 kind = MATERIAL_KIND(mat->header);\n'
                 '\n'
                 '        if (kind == 0) {\n'
                 '            pass = mat->flags & 0x3000000;\n'
                 '        } else if (kind == 1) {\n'
                 '            pass = ((AnimatedMaterial*)mat)->flags & 0x3000000;\n'
                 '        }\n'
                 '    }\n'
                 '    return pass;\n'
                 '}\n'
                 '\n'
                 'void InitCourseNST(u8 course) {'),
                ('    PAD_STACK(0x48);\n', '    PAD_STACK(0x24);\n'),
                ('                    s32 idxA = obj->subMeshes[j].materialIdx;\n'
                 '                    s32 idxB = obj->subMeshes[l].materialIdx;\n'
                 '\n'
                 '                    GET_MATERIAL_PASS(passA, idxA);\n'
                 '                    GET_MATERIAL_PASS(passB, idxB);\n',
                 '                    passA = GetMaterialPass(scene, obj->subMeshes[j].materialIdx);\n'
                 '                    passB = GetMaterialPass(scene, obj->subMeshes[l].materialIdx);\n'),
                ('                s32 idx = obj->subMeshes[j].materialIdx;\n'
                 '\n'
                 '                GET_MATERIAL_PASS(pass, idx);\n',
                 '                pass = GetMaterialPass(scene, obj->subMeshes[j].materialIdx);\n')],
 'cell_top': [('    s32 passA;\n', '    s32 cellX;\n    s32 cellZ;\n    s32 passA;\n'),
              ('            {\n'
               '                s32 cellX = (32768.0f + (obj->position.x - CourseCenterXZ)) / 2048.0f;\n'
               '                s32 cellZ = (32768.0f + (obj->position.z - CourseCenterZ)) / 2048.0f;\n'
               '\n'
               '                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
               '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
               '                }\n'
               '            }\n',
               '            cellX = (32768.0f + (obj->position.x - CourseCenterXZ)) / 2048.0f;\n'
               '            cellZ = (32768.0f + (obj->position.z - CourseCenterZ)) / 2048.0f;\n'
               '            if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
               '                CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
               '            }\n')],
 'k_ne0': [('        if (k == 1) {\n', '        if (k != 0) {\n')],
 'k_cond_ge': [('    for (k = 0; k < 2; k++) {\n', '    for (k = 0; 2 > k; k++) {\n')],
 'grid_index': [('                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                 '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n',
                 '                if (CourseSpatialGrid[k][cellX + cellZ * 32] == -1) {\n'
                 '                    CourseSpatialGrid[k][cellX + cellZ * 32] = i;\n')],
 'end_k_/ 1024': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                  ('                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                   '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                   '                }\n'
                   '            }\n'
                   '        }\n',
                   '                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                   '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                   '                }\n'
                   '            }\n'
                   '        }\n'
                   '        DEBUG_PRINT("%d", k / 1024);\n')],
 'end_k_/ 2': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
               ('                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                '                }\n'
                '            }\n'
                '        }\n',
                '                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                '                }\n'
                '            }\n'
                '        }\n'
                '        DEBUG_PRINT("%d", k / 2);\n')],
 'end_nmat_/ 1024': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                     ('                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                      '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                      '                }\n'
                      '            }\n'
                      '        }\n',
                      '                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                      '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                      '                }\n'
                      '            }\n'
                      '        }\n'
                      '        DEBUG_PRINT("%d", scene->numMaterials / 1024);\n')],
 'end_nmat_/ 2': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                  ('                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                   '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                   '                }\n'
                   '            }\n'
                   '        }\n',
                   '                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                   '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                   '                }\n'
                   '            }\n'
                   '        }\n'
                   '        DEBUG_PRINT("%d", scene->numMaterials / 2);\n')],
 'end_nmat_>> 1': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                   ('                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                    '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                    '                }\n'
                    '            }\n'
                    '        }\n',
                    '                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                    '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                    '                }\n'
                    '            }\n'
                    '        }\n'
                    '        DEBUG_PRINT("%d", scene->numMaterials >> 1);\n')],
 'end_nobj_/ 1024': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                     ('                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                      '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                      '                }\n'
                      '            }\n'
                      '        }\n',
                      '                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                      '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                      '                }\n'
                      '            }\n'
                      '        }\n'
                      '        DEBUG_PRINT("%d", scene->numObjects / 1024);\n')],
 'end_nobj_/ 2': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                  ('                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                   '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                   '                }\n'
                   '            }\n'
                   '        }\n',
                   '                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                   '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                   '                }\n'
                   '            }\n'
                   '        }\n'
                   '        DEBUG_PRINT("%d", scene->numObjects / 2);\n')],
 'end_nobj_>> 1': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                   ('                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                    '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                    '                }\n'
                    '            }\n'
                    '        }\n',
                    '                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                    '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                    '                }\n'
                    '            }\n'
                    '        }\n'
                    '        DEBUG_PRINT("%d", scene->numObjects >> 1);\n')],
 'end_ntex_/ 1024': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                     ('                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                      '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                      '                }\n'
                      '            }\n'
                      '        }\n',
                      '                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                      '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                      '                }\n'
                      '            }\n'
                      '        }\n'
                      '        DEBUG_PRINT("%d", scene->numTextureRefs / 1024);\n')],
 'end_ntex_/ 2': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                  ('                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                   '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                   '                }\n'
                   '            }\n'
                   '        }\n',
                   '                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                   '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                   '                }\n'
                   '            }\n'
                   '        }\n'
                   '        DEBUG_PRINT("%d", scene->numTextureRefs / 2);\n')],
 'end_ntex_>> 1': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                   ('                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                    '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                    '                }\n'
                    '            }\n'
                    '        }\n',
                    '                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                    '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                    '                }\n'
                    '            }\n'
                    '        }\n'
                    '        DEBUG_PRINT("%d", scene->numTextureRefs >> 1);\n')],
 'end nobj%2': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                ('                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                 '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                 '                }\n'
                 '            }\n'
                 '        }\n',
                 '                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                 '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                 '                }\n'
                 '            }\n'
                 '        }\n'
                 '        DEBUG_PRINT("%d", scene->numObjects % 2);\n')],
 'end nobj*16/1024': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                      ('                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                       '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                       '                }\n'
                       '            }\n'
                       '        }\n',
                       '                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                       '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                       '                }\n'
                       '            }\n'
                       '        }\n'
                       '        DEBUG_PRINT("%d", scene->numObjects * 16 / 1024);\n')],
 'end nobj*2/1024': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                     ('                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                      '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                      '                }\n'
                      '            }\n'
                      '        }\n',
                      '                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                      '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                      '                }\n'
                      '            }\n'
                      '        }\n'
                      '        DEBUG_PRINT("%d", scene->numObjects * 2 / 1024);\n')],
 'end nobj/4': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                ('                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                 '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                 '                }\n'
                 '            }\n'
                 '        }\n',
                 '                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                 '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                 '                }\n'
                 '            }\n'
                 '        }\n'
                 '        DEBUG_PRINT("%d", scene->numObjects / 4);\n')],
 'end pct': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
             ('                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
              '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
              '                }\n'
              '            }\n'
              '        }\n',
              '                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
              '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
              '                }\n'
              '            }\n'
              '        }\n'
              '        DEBUG_PRINT("%d", scene->numObjects * 100 / 0x400);\n')],
 '(0x800 + scene->numObjects * 34) / 1024': [('#include <string.h>\n',
                                              '#include <string.h>\n#include <wr/debugprint.h>\n'),
                                             ('                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) '
                                              '{\n'
                                              '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                                              '                }\n'
                                              '            }\n'
                                              '        }\n',
                                              '                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) '
                                              '{\n'
                                              '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                                              '                }\n'
                                              '            }\n'
                                              '        }\n'
                                              '        DEBUG_PRINT("%d", (0x800 + scene->numObjects * 34) / 1024);\n')],
 'k, scene->numObjects / 2': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                              ('                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                               '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                               '                }\n'
                               '            }\n'
                               '        }\n',
                               '                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                               '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                               '                }\n'
                               '            }\n'
                               '        }\n'
                               '        DEBUG_PRINT("%d", k, scene->numObjects / 2);\n')],
 'scene->numObjects * (s32)sizeof(ObjPassRanges) / 1024': [('#include <string.h>\n',
                                                            '#include <string.h>\n#include <wr/debugprint.h>\n'),
                                                           ('                if (CourseSpatialGrid[k][cellX + (cellZ '
                                                            '<< 5)] == -1) {\n'
                                                            '                    CourseSpatialGrid[k][cellX + (cellZ '
                                                            '<< 5)] = i;\n'
                                                            '                }\n'
                                                            '            }\n'
                                                            '        }\n',
                                                            '                if (CourseSpatialGrid[k][cellX + (cellZ '
                                                            '<< 5)] == -1) {\n'
                                                            '                    CourseSpatialGrid[k][cellX + (cellZ '
                                                            '<< 5)] = i;\n'
                                                            '                }\n'
                                                            '            }\n'
                                                            '        }\n'
                                                            '        DEBUG_PRINT("%d", scene->numObjects * '
                                                            '(s32)sizeof(ObjPassRanges) / 1024);\n')],
 'scene->numObjects * 100 / 1024': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                                    ('                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                                     '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                                     '                }\n'
                                     '            }\n'
                                     '        }\n',
                                     '                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                                     '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                                     '                }\n'
                                     '            }\n'
                                     '        }\n'
                                     '        DEBUG_PRINT("%d", scene->numObjects * 100 / 1024);\n')],
 'scene->numObjects * 34 / 1024': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                                   ('                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                                    '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                                    '                }\n'
                                    '            }\n'
                                    '        }\n',
                                    '                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                                    '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                                    '                }\n'
                                    '            }\n'
                                    '        }\n'
                                    '        DEBUG_PRINT("%d", scene->numObjects * 34 / 1024);\n')],
 'scene->numObjects / 2, scene->numMaterials': [('#include <string.h>\n',
                                                 '#include <string.h>\n#include <wr/debugprint.h>\n'),
                                                ('                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == '
                                                 '-1) {\n'
                                                 '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                                                 '                }\n'
                                                 '            }\n'
                                                 '        }\n',
                                                 '                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == '
                                                 '-1) {\n'
                                                 '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                                                 '                }\n'
                                                 '            }\n'
                                                 '        }\n'
                                                 '        DEBUG_PRINT("%d", scene->numObjects / 2, '
                                                 'scene->numMaterials);\n')],
 'scene->numObjects, scene->numObjects / 2': [('#include <string.h>\n',
                                               '#include <string.h>\n#include <wr/debugprint.h>\n'),
                                              ('                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) '
                                               '{\n'
                                               '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                                               '                }\n'
                                               '            }\n'
                                               '        }\n',
                                               '                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) '
                                               '{\n'
                                               '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                                               '                }\n'
                                               '            }\n'
                                               '        }\n'
                                               '        DEBUG_PRINT("%d", scene->numObjects, scene->numObjects / '
                                               '2);\n')],
 'end nobj%1000': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                   ('                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                    '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                    '                }\n'
                    '            }\n'
                    '        }\n',
                    '                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                    '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                    '                }\n'
                    '            }\n'
                    '        }\n'
                    '        DEBUG_PRINT("%d", scene->numObjects % 1000);\n')],
 'end nobj/10,nobj%10': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                         ('                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                          '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                          '                }\n'
                          '            }\n'
                          '        }\n',
                          '                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                          '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                          '                }\n'
                          '            }\n'
                          '        }\n'
                          '        DEBUG_PRINT("%d", scene->numObjects / 10, scene->numObjects % 10);\n')],
 'end nobj/100': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                  ('                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                   '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                   '                }\n'
                   '            }\n'
                   '        }\n',
                   '                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                   '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                   '                }\n'
                   '            }\n'
                   '        }\n'
                   '        DEBUG_PRINT("%d", scene->numObjects / 100);\n')],
 'end nobj/1000': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                   ('                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                    '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                    '                }\n'
                    '            }\n'
                    '        }\n',
                    '                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                    '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                    '                }\n'
                    '            }\n'
                    '        }\n'
                    '        DEBUG_PRINT("%d", scene->numObjects / 1000);\n')],
 'end nobj1*16/1024': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                       ('                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                        '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                        '                }\n'
                        '            }\n'
                        '        }\n',
                        '                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                        '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                        '                }\n'
                        '            }\n'
                        '        }\n'
                        '        DEBUG_PRINT("%d", (scene->numObjects + 1) * 16 / 1024);\n')],
 'grid nobj%1000': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                    ("        // Each mesh's submeshes get sorted by draw pass and put in the grid.\n",
                     '        DEBUG_PRINT("%d", scene->numObjects % 1000);\n'
                     '\n'
                     "        // Each mesh's submeshes get sorted by draw pass and put in the grid.\n")],
 'grid nobj%2': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                 ("        // Each mesh's submeshes get sorted by draw pass and put in the grid.\n",
                  '        DEBUG_PRINT("%d", scene->numObjects % 2);\n'
                  '\n'
                  "        // Each mesh's submeshes get sorted by draw pass and put in the grid.\n")],
 'grid nobj*16/1024': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                       ("        // Each mesh's submeshes get sorted by draw pass and put in the grid.\n",
                        '        DEBUG_PRINT("%d", scene->numObjects * 16 / 1024);\n'
                        '\n'
                        "        // Each mesh's submeshes get sorted by draw pass and put in the grid.\n")],
 'grid nobj*2/1024': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                      ("        // Each mesh's submeshes get sorted by draw pass and put in the grid.\n",
                       '        DEBUG_PRINT("%d", scene->numObjects * 2 / 1024);\n'
                       '\n'
                       "        // Each mesh's submeshes get sorted by draw pass and put in the grid.\n")],
 'grid nobj/10,nobj%10': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                          ("        // Each mesh's submeshes get sorted by draw pass and put in the grid.\n",
                           '        DEBUG_PRINT("%d", scene->numObjects / 10, scene->numObjects % 10);\n'
                           '\n'
                           "        // Each mesh's submeshes get sorted by draw pass and put in the grid.\n")],
 'grid nobj/100': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                   ("        // Each mesh's submeshes get sorted by draw pass and put in the grid.\n",
                    '        DEBUG_PRINT("%d", scene->numObjects / 100);\n'
                    '\n'
                    "        // Each mesh's submeshes get sorted by draw pass and put in the grid.\n")],
 'grid nobj/1000': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                    ("        // Each mesh's submeshes get sorted by draw pass and put in the grid.\n",
                     '        DEBUG_PRINT("%d", scene->numObjects / 1000);\n'
                     '\n'
                     "        // Each mesh's submeshes get sorted by draw pass and put in the grid.\n")],
 'grid nobj/2': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                 ("        // Each mesh's submeshes get sorted by draw pass and put in the grid.\n",
                  '        DEBUG_PRINT("%d", scene->numObjects / 2);\n'
                  '\n'
                  "        // Each mesh's submeshes get sorted by draw pass and put in the grid.\n")],
 'grid nobj/4': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                 ("        // Each mesh's submeshes get sorted by draw pass and put in the grid.\n",
                  '        DEBUG_PRINT("%d", scene->numObjects / 4);\n'
                  '\n'
                  "        // Each mesh's submeshes get sorted by draw pass and put in the grid.\n")],
 'grid nobj1*16/1024': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                        ("        // Each mesh's submeshes get sorted by draw pass and put in the grid.\n",
                         '        DEBUG_PRINT("%d", (scene->numObjects + 1) * 16 / 1024);\n'
                         '\n'
                         "        // Each mesh's submeshes get sorted by draw pass and put in the grid.\n")],
 'grid pct': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
              ("        // Each mesh's submeshes get sorted by draw pass and put in the grid.\n",
               '        DEBUG_PRINT("%d", scene->numObjects * 100 / 0x400);\n'
               '\n'
               "        // Each mesh's submeshes get sorted by draw pass and put in the grid.\n")],
 'meshes nobj%1000': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                      ('        // Meshes first.\n',
                       '        DEBUG_PRINT("%d", scene->numObjects % 1000);\n\n        // Meshes first.\n')],
 'meshes nobj%2': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                   ('        // Meshes first.\n',
                    '        DEBUG_PRINT("%d", scene->numObjects % 2);\n\n        // Meshes first.\n')],
 'meshes nobj*16/1024': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                         ('        // Meshes first.\n',
                          '        DEBUG_PRINT("%d", scene->numObjects * 16 / 1024);\n\n        // Meshes first.\n')],
 'meshes nobj*2/1024': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                        ('        // Meshes first.\n',
                         '        DEBUG_PRINT("%d", scene->numObjects * 2 / 1024);\n\n        // Meshes first.\n')],
 'meshes nobj/10,nobj%10': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                            ('        // Meshes first.\n',
                             '        DEBUG_PRINT("%d", scene->numObjects / 10, scene->numObjects % 10);\n'
                             '\n'
                             '        // Meshes first.\n')],
 'meshes nobj/100': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                     ('        // Meshes first.\n',
                      '        DEBUG_PRINT("%d", scene->numObjects / 100);\n\n        // Meshes first.\n')],
 'meshes nobj/1000': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                      ('        // Meshes first.\n',
                       '        DEBUG_PRINT("%d", scene->numObjects / 1000);\n\n        // Meshes first.\n')],
 'meshes nobj/2': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                   ('        // Meshes first.\n',
                    '        DEBUG_PRINT("%d", scene->numObjects / 2);\n\n        // Meshes first.\n')],
 'meshes nobj/4': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                   ('        // Meshes first.\n',
                    '        DEBUG_PRINT("%d", scene->numObjects / 4);\n\n        // Meshes first.\n')],
 'meshes nobj1*16/1024': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                          ('        // Meshes first.\n',
                           '        DEBUG_PRINT("%d", (scene->numObjects + 1) * 16 / 1024);\n'
                           '\n'
                           '        // Meshes first.\n')],
 'meshes pct': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                ('        // Meshes first.\n',
                 '        DEBUG_PRINT("%d", scene->numObjects * 100 / 0x400);\n\n        // Meshes first.\n')],
 'scene nobj%1000': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                     ('        scene = CourseSceneQvStruct[k].scenePtr;\n',
                      '        scene = CourseSceneQvStruct[k].scenePtr;\n'
                      '        DEBUG_PRINT("%d", scene->numObjects % 1000);\n')],
 'scene nobj%2': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                  ('        scene = CourseSceneQvStruct[k].scenePtr;\n',
                   '        scene = CourseSceneQvStruct[k].scenePtr;\n'
                   '        DEBUG_PRINT("%d", scene->numObjects % 2);\n')],
 'scene nobj*16/1024': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                        ('        scene = CourseSceneQvStruct[k].scenePtr;\n',
                         '        scene = CourseSceneQvStruct[k].scenePtr;\n'
                         '        DEBUG_PRINT("%d", scene->numObjects * 16 / 1024);\n')],
 'scene nobj*2/1024': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                       ('        scene = CourseSceneQvStruct[k].scenePtr;\n',
                        '        scene = CourseSceneQvStruct[k].scenePtr;\n'
                        '        DEBUG_PRINT("%d", scene->numObjects * 2 / 1024);\n')],
 'scene nobj/10,nobj%10': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                           ('        scene = CourseSceneQvStruct[k].scenePtr;\n',
                            '        scene = CourseSceneQvStruct[k].scenePtr;\n'
                            '        DEBUG_PRINT("%d", scene->numObjects / 10, scene->numObjects % 10);\n')],
 'scene nobj/100': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                    ('        scene = CourseSceneQvStruct[k].scenePtr;\n',
                     '        scene = CourseSceneQvStruct[k].scenePtr;\n'
                     '        DEBUG_PRINT("%d", scene->numObjects / 100);\n')],
 'scene nobj/1000': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                     ('        scene = CourseSceneQvStruct[k].scenePtr;\n',
                      '        scene = CourseSceneQvStruct[k].scenePtr;\n'
                      '        DEBUG_PRINT("%d", scene->numObjects / 1000);\n')],
 'scene nobj/2': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                  ('        scene = CourseSceneQvStruct[k].scenePtr;\n',
                   '        scene = CourseSceneQvStruct[k].scenePtr;\n'
                   '        DEBUG_PRINT("%d", scene->numObjects / 2);\n')],
 'scene nobj/4': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                  ('        scene = CourseSceneQvStruct[k].scenePtr;\n',
                   '        scene = CourseSceneQvStruct[k].scenePtr;\n'
                   '        DEBUG_PRINT("%d", scene->numObjects / 4);\n')],
 'scene nobj1*16/1024': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                         ('        scene = CourseSceneQvStruct[k].scenePtr;\n',
                          '        scene = CourseSceneQvStruct[k].scenePtr;\n'
                          '        DEBUG_PRINT("%d", (scene->numObjects + 1) * 16 / 1024);\n')],
 'scene pct': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
               ('        scene = CourseSceneQvStruct[k].scenePtr;\n',
                '        scene = CourseSceneQvStruct[k].scenePtr;\n'
                '        DEBUG_PRINT("%d", scene->numObjects * 100 / 0x400);\n')],
 '(scene->numObjects + 1) * sizeof(ObjPassRanges) / 1024': [('#include <string.h>\n',
                                                             '#include <string.h>\n#include <wr/debugprint.h>\n'),
                                                            ('                if (CourseSpatialGrid[k][cellX + (cellZ '
                                                             '<< 5)] == -1) {\n'
                                                             '                    CourseSpatialGrid[k][cellX + (cellZ '
                                                             '<< 5)] = i;\n'
                                                             '                }\n'
                                                             '            }\n'
                                                             '        }\n',
                                                             '                if (CourseSpatialGrid[k][cellX + (cellZ '
                                                             '<< 5)] == -1) {\n'
                                                             '                    CourseSpatialGrid[k][cellX + (cellZ '
                                                             '<< 5)] = i;\n'
                                                             '                }\n'
                                                             '            }\n'
                                                             '        }\n'
                                                             '        DEBUG_PRINT("%d", (scene->numObjects + 1) * '
                                                             'sizeof(ObjPassRanges) / 1024);\n')],
 '(scene->numObjects + 1) / 2': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                                 ('                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                                  '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                                  '                }\n'
                                  '            }\n'
                                  '        }\n',
                                  '                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                                  '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                                  '                }\n'
                                  '            }\n'
                                  '        }\n'
                                  '        DEBUG_PRINT("%d", (scene->numObjects + 1) / 2);\n')],
 'CourseObjPassRanges[k][scene->numObjects].pass[0].count / 2': [('#include <string.h>\n',
                                                                  '#include <string.h>\n#include <wr/debugprint.h>\n'),
                                                                 ('                if (CourseSpatialGrid[k][cellX + '
                                                                  '(cellZ << 5)] == -1) {\n'
                                                                  '                    CourseSpatialGrid[k][cellX + '
                                                                  '(cellZ << 5)] = i;\n'
                                                                  '                }\n'
                                                                  '            }\n'
                                                                  '        }\n',
                                                                  '                if (CourseSpatialGrid[k][cellX + '
                                                                  '(cellZ << 5)] == -1) {\n'
                                                                  '                    CourseSpatialGrid[k][cellX + '
                                                                  '(cellZ << 5)] = i;\n'
                                                                  '                }\n'
                                                                  '            }\n'
                                                                  '        }\n'
                                                                  '        DEBUG_PRINT("%d", '
                                                                  'CourseObjPassRanges[k][scene->numObjects].pass[0].count '
                                                                  '/ 2);\n')],
 'OSRoundUp32B(scene->numObjects * sizeof(s16)) / 1024': [('#include <string.h>\n',
                                                           '#include <string.h>\n#include <wr/debugprint.h>\n'),
                                                          ('                if (CourseSpatialGrid[k][cellX + (cellZ << '
                                                           '5)] == -1) {\n'
                                                           '                    CourseSpatialGrid[k][cellX + (cellZ << '
                                                           '5)] = i;\n'
                                                           '                }\n'
                                                           '            }\n'
                                                           '        }\n',
                                                           '                if (CourseSpatialGrid[k][cellX + (cellZ << '
                                                           '5)] == -1) {\n'
                                                           '                    CourseSpatialGrid[k][cellX + (cellZ << '
                                                           '5)] = i;\n'
                                                           '                }\n'
                                                           '            }\n'
                                                           '        }\n'
                                                           '        DEBUG_PRINT("%d", OSRoundUp32B(scene->numObjects * '
                                                           'sizeof(s16)) / 1024);\n')],
 'scene->numObjects * sizeof(ObjPassRanges) / 1024': [('#include <string.h>\n',
                                                       '#include <string.h>\n#include <wr/debugprint.h>\n'),
                                                      ('                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] '
                                                       '== -1) {\n'
                                                       '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] '
                                                       '= i;\n'
                                                       '                }\n'
                                                       '            }\n'
                                                       '        }\n',
                                                       '                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] '
                                                       '== -1) {\n'
                                                       '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] '
                                                       '= i;\n'
                                                       '                }\n'
                                                       '            }\n'
                                                       '        }\n'
                                                       '        DEBUG_PRINT("%d", scene->numObjects * '
                                                       'sizeof(ObjPassRanges) / 1024);\n')],
 'scene->numObjects * sizeof(s16) / 1024': [('#include <string.h>\n',
                                             '#include <string.h>\n#include <wr/debugprint.h>\n'),
                                            ('                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                                             '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                                             '                }\n'
                                             '            }\n'
                                             '        }\n',
                                             '                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                                             '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                                             '                }\n'
                                             '            }\n'
                                             '        }\n'
                                             '        DEBUG_PRINT("%d", scene->numObjects * sizeof(s16) / 1024);\n')],
 'scene->numObjects - 1 >> 1': [('#include <string.h>\n', '#include <string.h>\n#include <wr/debugprint.h>\n'),
                                ('                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                                 '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                                 '                }\n'
                                 '            }\n'
                                 '        }\n',
                                 '                if (CourseSpatialGrid[k][cellX + (cellZ << 5)] == -1) {\n'
                                 '                    CourseSpatialGrid[k][cellX + (cellZ << 5)] = i;\n'
                                 '                }\n'
                                 '            }\n'
                                 '        }\n'
                                 '        DEBUG_PRINT("%d", scene->numObjects - 1 >> 1);\n')]}

TRIED = {'scene_first': "2026-12-04: 11/11 against the source's 4/4; seeded from an earlier agent's scratch file",
 'while': "2026-12-04: 6/6 against the source's 4/4; seeded from an earlier agent's scratch file",
 'ifelse_k0': "2026-12-04: 7/7 against the source's 4/4; seeded from an earlier agent's scratch file",
 'int_k': "2026-12-04: 4/4 against the source's 4/4; seeded from an earlier agent's scratch file",
 's16_k': "2026-12-04: 177/177 against the source's 4/4; seeded from an earlier agent's scratch file",
 'locals_pad30': "2026-12-04: 54/54 against the source's 4/4; seeded from an earlier agent's scratch file",
 'expr_pad24': "2026-12-04: 212/134 against the source's 4/4; seeded from an earlier agent's scratch file",
 'cell_top': "2026-12-06: 4/4 against the source's 4/4",
 'k_ne0': "2026-12-06: 6/6 against the source's 4/4",
 'k_cond_ge': "2026-12-06: 4/4 against the source's 4/4",
 'grid_index': "2026-12-06: 4/4 against the source's 4/4",
 'end_k_/ 1024': "2026-12-06: 0/0 against the source's 4/4; dead srawi print at end of k loop (this session); "
                 'fakematch',
 'end_k_/ 2': "2026-12-06: 0/0 against the source's 4/4; dead srawi print at end of k loop (this session); fakematch",
 'end_nmat_/ 1024': "2026-12-06: 0/0 against the source's 4/4; dead srawi print at end of k loop (this session); "
                    'fakematch',
 'end_nmat_/ 2': "2026-12-06: 0/0 against the source's 4/4; dead srawi print at end of k loop (this session); "
                 'fakematch',
 'end_nmat_>> 1': "2026-12-06: 0/0 against the source's 4/4; dead srawi print at end of k loop (this session); "
                  'fakematch',
 'end_nobj_/ 1024': "2026-12-06: 0/0 against the source's 4/4; dead srawi print at end of k loop (this session); "
                    'fakematch',
 'end_nobj_/ 2': "2026-12-06: 0/0 against the source's 4/4; dead srawi print at end of k loop (this session); "
                 'fakematch',
 'end_nobj_>> 1': "2026-12-06: 0/0 against the source's 4/4; dead srawi print at end of k loop (this session); "
                  'fakematch',
 'end_ntex_/ 1024': "2026-12-06: 0/0 against the source's 4/4; dead srawi print at end of k loop (this session); "
                    'fakematch',
 'end_ntex_/ 2': "2026-12-06: 0/0 against the source's 4/4; dead srawi print at end of k loop (this session); "
                 'fakematch',
 'end_ntex_>> 1': "2026-12-06: 0/0 against the source's 4/4; dead srawi print at end of k loop (this session); "
                  'fakematch',
 'end nobj%2': "2026-12-06: 0/0 against the source's 4/4; dead srawi print at end of k loop (this session); fakematch",
 'end nobj*16/1024': "2026-12-06: 0/0 against the source's 4/4; dead srawi print at end of k loop (this session); "
                     'fakematch',
 'end nobj*2/1024': "2026-12-06: 0/0 against the source's 4/4; dead srawi print at end of k loop (this session); "
                    'fakematch',
 'end nobj/4': "2026-12-06: 0/0 against the source's 4/4; dead srawi print at end of k loop (this session); fakematch",
 'end pct': "2026-12-06: 0/0 against the source's 4/4; dead srawi print at end of k loop (this session); fakematch",
 '(0x800 + scene->numObjects * 34) / 1024': "2026-12-06: 0/0 against the source's 4/4; dead srawi print at end of k "
                                            'loop (this session); fakematch',
 'k, scene->numObjects / 2': "2026-12-06: 0/0 against the source's 4/4; dead srawi print at end of k loop (this "
                             'session); fakematch',
 'scene->numObjects * (s32)sizeof(ObjPassRanges) / 1024': "2026-12-06: 0/0 against the source's 4/4; dead srawi print "
                                                          'at end of k loop (this session); fakematch',
 'scene->numObjects * 100 / 1024': "2026-12-06: 0/0 against the source's 4/4; dead srawi print at end of k loop (this "
                                   'session); fakematch',
 'scene->numObjects * 34 / 1024': "2026-12-06: 0/0 against the source's 4/4; dead srawi print at end of k loop (this "
                                  'session); fakematch',
 'scene->numObjects / 2, scene->numMaterials': "2026-12-06: 0/0 against the source's 4/4; dead srawi print at end of k "
                                               'loop (this session); fakematch',
 'scene->numObjects, scene->numObjects / 2': "2026-12-06: 0/0 against the source's 4/4; dead srawi print at end of k "
                                             'loop (this session); fakematch',
 'end nobj%1000': "2026-12-06: 25/26 against the source's 4/4",
 'end nobj/10,nobj%10': "2026-12-06: 25/26 against the source's 4/4",
 'end nobj/100': "2026-12-06: 25/26 against the source's 4/4",
 'end nobj/1000': "2026-12-06: 25/26 against the source's 4/4",
 'end nobj1*16/1024': "2026-12-06: 4/4 against the source's 4/4",
 'grid nobj%1000': "2026-12-06: 29/30 against the source's 4/4",
 'grid nobj%2': "2026-12-06: 4/4 against the source's 4/4",
 'grid nobj*16/1024': "2026-12-06: 4/4 against the source's 4/4",
 'grid nobj*2/1024': "2026-12-06: 4/4 against the source's 4/4",
 'grid nobj/10,nobj%10': "2026-12-06: 29/30 against the source's 4/4",
 'grid nobj/100': "2026-12-06: 29/30 against the source's 4/4",
 'grid nobj/1000': "2026-12-06: 29/30 against the source's 4/4",
 'grid nobj/2': "2026-12-06: 4/4 against the source's 4/4",
 'grid nobj/4': "2026-12-06: 4/4 against the source's 4/4",
 'grid nobj1*16/1024': "2026-12-06: 4/4 against the source's 4/4",
 'grid pct': "2026-12-06: 4/4 against the source's 4/4",
 'meshes nobj%1000': "2026-12-06: 29/30 against the source's 4/4",
 'meshes nobj%2': "2026-12-06: 4/4 against the source's 4/4",
 'meshes nobj*16/1024': "2026-12-06: 4/4 against the source's 4/4",
 'meshes nobj*2/1024': "2026-12-06: 4/4 against the source's 4/4",
 'meshes nobj/10,nobj%10': "2026-12-06: 29/30 against the source's 4/4",
 'meshes nobj/100': "2026-12-06: 29/30 against the source's 4/4",
 'meshes nobj/1000': "2026-12-06: 29/30 against the source's 4/4",
 'meshes nobj/2': "2026-12-06: 4/4 against the source's 4/4",
 'meshes nobj/4': "2026-12-06: 4/4 against the source's 4/4",
 'meshes nobj1*16/1024': "2026-12-06: 14/4 against the source's 4/4",
 'meshes pct': "2026-12-06: 4/4 against the source's 4/4",
 'scene nobj%1000': "2026-12-06: 29/30 against the source's 4/4",
 'scene nobj%2': "2026-12-06: 4/4 against the source's 4/4",
 'scene nobj*16/1024': "2026-12-06: 4/4 against the source's 4/4",
 'scene nobj*2/1024': "2026-12-06: 4/4 against the source's 4/4",
 'scene nobj/10,nobj%10': "2026-12-06: 29/30 against the source's 4/4",
 'scene nobj/100': "2026-12-06: 29/30 against the source's 4/4",
 'scene nobj/1000': "2026-12-06: 29/30 against the source's 4/4",
 'scene nobj/2': "2026-12-06: 4/4 against the source's 4/4",
 'scene nobj/4': "2026-12-06: 4/4 against the source's 4/4",
 'scene nobj1*16/1024': "2026-12-06: 4/4 against the source's 4/4",
 'scene pct': "2026-12-06: 4/4 against the source's 4/4",
 '(scene->numObjects + 1) * sizeof(ObjPassRanges) / 1024': "2026-12-06: 4/4 against the source's 4/4",
 '(scene->numObjects + 1) / 2': "2026-12-06: 4/4 against the source's 4/4",
 'CourseObjPassRanges[k][scene->numObjects].pass[0].count / 2': "2026-12-06: 16/6 against the source's 4/4",
 'OSRoundUp32B(scene->numObjects * sizeof(s16)) / 1024': "2026-12-06: 4/4 against the source's 4/4",
 'scene->numObjects * sizeof(ObjPassRanges) / 1024': "2026-12-06: 4/4 against the source's 4/4",
 'scene->numObjects * sizeof(s16) / 1024': "2026-12-06: 4/4 against the source's 4/4",
 'scene->numObjects - 1 >> 1': "2026-12-06: 4/4 against the source's 4/4"}
