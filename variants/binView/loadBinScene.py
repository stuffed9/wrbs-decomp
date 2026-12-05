# Spellings tried on binView:loadBinScene, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'j_first_after_i': [('    s32 i;\n', '    s32 i;\n    s32 j;\n'),
                     ('    for (i = 0; i < scene->numMaterials; i++) {\n'
                      '        if (scene->materialArray[i] != NULL) {\n'
                      '            scene->materialArray[i] = (Material*)((u32)scene + (u32)scene->materialArray[i]);\n'
                      '        }\n'
                      '    }',
                      '    for (j = 0; j < scene->numMaterials; j++) {\n'
                      '        if (scene->materialArray[j] != NULL) {\n'
                      '            scene->materialArray[j] = (Material*)((u32)scene + (u32)scene->materialArray[j]);\n'
                      '        }\n'
                      '    }')],
 'j_first_before_i': [('    s32 i;\n', '    s32 j;\n    s32 i;\n'),
                      ('    for (i = 0; i < scene->numMaterials; i++) {\n'
                       '        if (scene->materialArray[i] != NULL) {\n'
                       '            scene->materialArray[i] = (Material*)((u32)scene + (u32)scene->materialArray[i]);\n'
                       '        }\n'
                       '    }',
                       '    for (j = 0; j < scene->numMaterials; j++) {\n'
                       '        if (scene->materialArray[j] != NULL) {\n'
                       '            scene->materialArray[j] = (Material*)((u32)scene + (u32)scene->materialArray[j]);\n'
                       '        }\n'
                       '    }')],
 'j_first_top': [('    DVDFileInfo fileInfo;\n', '    DVDFileInfo fileInfo;\n    s32 j;\n'),
                 ('    for (i = 0; i < scene->numMaterials; i++) {\n'
                  '        if (scene->materialArray[i] != NULL) {\n'
                  '            scene->materialArray[i] = (Material*)((u32)scene + (u32)scene->materialArray[i]);\n'
                  '        }\n'
                  '    }',
                  '    for (j = 0; j < scene->numMaterials; j++) {\n'
                  '        if (scene->materialArray[j] != NULL) {\n'
                  '            scene->materialArray[j] = (Material*)((u32)scene + (u32)scene->materialArray[j]);\n'
                  '        }\n'
                  '    }')],
 'j_first_last': [('    BinObj* obj;\n', '    BinObj* obj;\n    s32 j;\n'),
                  ('    for (i = 0; i < scene->numMaterials; i++) {\n'
                   '        if (scene->materialArray[i] != NULL) {\n'
                   '            scene->materialArray[i] = (Material*)((u32)scene + (u32)scene->materialArray[i]);\n'
                   '        }\n'
                   '    }',
                   '    for (j = 0; j < scene->numMaterials; j++) {\n'
                   '        if (scene->materialArray[j] != NULL) {\n'
                   '            scene->materialArray[j] = (Material*)((u32)scene + (u32)scene->materialArray[j]);\n'
                   '        }\n'
                   '    }')],
 'i_ret_first': [('    for (i = 0; i < scene->numMaterials; i++) {\n'
                  '        if (scene->materialArray[i] != NULL) {\n'
                  '            scene->materialArray[i] = (Material*)((u32)scene + (u32)scene->materialArray[i]);\n'
                  '        }\n'
                  '    }',
                  '    for (ret = 0; ret < scene->numMaterials; ret++) {\n'
                  '        if (scene->materialArray[ret] != NULL) {\n'
                  '            scene->materialArray[ret] = (Material*)((u32)scene + (u32)scene->materialArray[ret]);\n'
                  '        }\n'
                  '    }')],
 'len_first': [('    for (i = 0; i < scene->numMaterials; i++) {\n'
                '        if (scene->materialArray[i] != NULL) {\n'
                '            scene->materialArray[i] = (Material*)((u32)scene + (u32)scene->materialArray[i]);\n'
                '        }\n'
                '    }',
                '    for (length = 0; length < scene->numMaterials; length++) {\n'
                '        if (scene->materialArray[length] != NULL) {\n'
                '            scene->materialArray[length] = (Material*)((u32)scene + '
                '(u32)scene->materialArray[length]);\n'
                '        }\n'
                '    }')],
 'size_copy_j_counter': [('s32 loadBinScene(char* filename, Scene* scene, s32 size) {',
                          's32 loadBinScene(char* filename, Scene* scene, s32 bufSize) {'),
                         ('    DVDFileInfo fileInfo;\n'
                          '    s32 length;\n'
                          '    s32 rounded;\n'
                          '    s32 i;\n'
                          '    s32 ret;\n'
                          '    BinObj* obj;\n',
                          '    DVDFileInfo fileInfo;\n'
                          '    s32 size = bufSize;\n'
                          '    s32 j;\n'
                          '    s32 length;\n'
                          '    s32 rounded;\n'
                          '    s32 i;\n'
                          '    s32 ret;\n'
                          '    BinObj* obj;\n'),
                         ('    for (i = 0; i < scene->numObjects; i++) {',
                          '    for (j = 0; j < scene->numObjects; j++) {'),
                         ('        if (scene->objectPtrArray[i] != NULL) {\n'
                          '            scene->objectPtrArray[i] = (BinObj*)((u32)scene + '
                          '(u32)scene->objectPtrArray[i]);\n'
                          '            obj = scene->objectPtrArray[i];',
                          '        if (scene->objectPtrArray[j] != NULL) {\n'
                          '            scene->objectPtrArray[j] = (BinObj*)((u32)scene + '
                          '(u32)scene->objectPtrArray[j]);\n'
                          '            obj = scene->objectPtrArray[j];'),
                         ('                    ret = EditMeshInit((GeomStruct*)scene->objectPtrArray[i], scene);\n'
                          '                    break;\n'
                          '                case 5:',
                          '                    ret = EditMeshInit((GeomStruct*)scene->objectPtrArray[j], scene);\n'
                          '                    break;\n'
                          '                case 5:'),
                         ('                case 6:\n'
                          '                    ret = EditMeshInit((GeomStruct*)scene->objectPtrArray[i], scene);',
                          '                case 6:\n'
                          '                    ret = EditMeshInit((GeomStruct*)scene->objectPtrArray[j], scene);'),
                         ('                scene->objectPtrArray[i] = NULL;',
                          '                scene->objectPtrArray[j] = NULL;')],
 'size_copy_only': [('s32 loadBinScene(char* filename, Scene* scene, s32 size) {',
                     's32 loadBinScene(char* filename, Scene* scene, s32 bufSize) {'),
                    ('    DVDFileInfo fileInfo;\n'
                     '    s32 length;\n'
                     '    s32 rounded;\n'
                     '    s32 i;\n'
                     '    s32 ret;\n'
                     '    BinObj* obj;\n',
                     '    DVDFileInfo fileInfo;\n'
                     '    s32 size = bufSize;\n'
                     '    s32 length;\n'
                     '    s32 rounded;\n'
                     '    s32 i;\n'
                     '    s32 ret;\n'
                     '    BinObj* obj;\n')],
 'size_copy_length_counter': [('s32 loadBinScene(char* filename, Scene* scene, s32 size) {',
                               's32 loadBinScene(char* filename, Scene* scene, s32 bufSize) {'),
                              ('    DVDFileInfo fileInfo;\n'
                               '    s32 length;\n'
                               '    s32 rounded;\n'
                               '    s32 i;\n'
                               '    s32 ret;\n'
                               '    BinObj* obj;\n',
                               '    DVDFileInfo fileInfo;\n'
                               '    s32 size = bufSize;\n'
                               '    s32 length;\n'
                               '    s32 rounded;\n'
                               '    s32 i;\n'
                               '    s32 ret;\n'
                               '    BinObj* obj;\n'),
                              ('    for (i = 0; i < scene->numObjects; i++) {',
                               '    for (length = 0; length < scene->numObjects; length++) {'),
                              ('        if (scene->objectPtrArray[i] != NULL) {\n'
                               '            scene->objectPtrArray[i] = (BinObj*)((u32)scene + '
                               '(u32)scene->objectPtrArray[i]);\n'
                               '            obj = scene->objectPtrArray[i];',
                               '        if (scene->objectPtrArray[length] != NULL) {\n'
                               '            scene->objectPtrArray[length] = (BinObj*)((u32)scene + '
                               '(u32)scene->objectPtrArray[length]);\n'
                               '            obj = scene->objectPtrArray[length];'),
                              ('                    ret = EditMeshInit((GeomStruct*)scene->objectPtrArray[i], scene);\n'
                               '                    break;\n'
                               '                case 5:',
                               '                    ret = EditMeshInit((GeomStruct*)scene->objectPtrArray[length], '
                               'scene);\n'
                               '                    break;\n'
                               '                case 5:'),
                              ('                case 6:\n'
                               '                    ret = EditMeshInit((GeomStruct*)scene->objectPtrArray[i], scene);',
                               '                case 6:\n'
                               '                    ret = EditMeshInit((GeomStruct*)scene->objectPtrArray[length], '
                               'scene);'),
                              ('                scene->objectPtrArray[i] = NULL;',
                               '                scene->objectPtrArray[length] = NULL;')],
 'div round': [('        rounded = OSRoundUp32B(length);\n', '        rounded = (length + 31) / 32 * 32;\n')]}

TRIED = {'j_first_after_i': "2026-12-04: 18/3 against the source's 18/2; seeded from an earlier agent's scratch file",
 'j_first_before_i': "2026-12-04: 18/3 against the source's 18/2; seeded from an earlier agent's scratch file",
 'j_first_top': "2026-12-04: 18/3 against the source's 18/2; seeded from an earlier agent's scratch file",
 'j_first_last': "2026-12-04: 18/3 against the source's 18/2; seeded from an earlier agent's scratch file",
 'i_ret_first': "2026-12-04: 18/3 against the source's 18/2; seeded from an earlier agent's scratch file",
 'len_first': "2026-12-04: 19/4 against the source's 18/2; seeded from an earlier agent's scratch file",
 'size_copy_j_counter': "2026-12-05: 1/1 against the source's 18/2; fakematch",
 'size_copy_only': "2026-12-05: 18/2 against the source's 18/2; fakematch",
 'size_copy_length_counter': "2026-12-05: 18/2 against the source's 18/2; fakematch",
 'div round': "2026-12-05: 22/7 against the source's 18/2"}
