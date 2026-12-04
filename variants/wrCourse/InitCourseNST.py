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
                 '                pass = GetMaterialPass(scene, obj->subMeshes[j].materialIdx);\n')]}

TRIED = {'scene_first': "2026-12-04: 11/11 against the source's 4/4; seeded from an earlier agent's scratch file",
 'while': "2026-12-04: 6/6 against the source's 4/4; seeded from an earlier agent's scratch file",
 'ifelse_k0': "2026-12-04: 7/7 against the source's 4/4; seeded from an earlier agent's scratch file",
 'int_k': "2026-12-04: 4/4 against the source's 4/4; seeded from an earlier agent's scratch file",
 's16_k': "2026-12-04: 177/177 against the source's 4/4; seeded from an earlier agent's scratch file",
 'locals_pad30': "2026-12-04: 54/54 against the source's 4/4; seeded from an earlier agent's scratch file",
 'expr_pad24': "2026-12-04: 212/134 against the source's 4/4; seeded from an earlier agent's scratch file"}
