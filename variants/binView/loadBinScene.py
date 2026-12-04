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
                '    }')]}

TRIED = {'j_first_after_i': "2026-12-04: 18/3 against the source's 18/2; seeded from an earlier agent's scratch file",
 'j_first_before_i': "2026-12-04: 18/3 against the source's 18/2; seeded from an earlier agent's scratch file",
 'j_first_top': "2026-12-04: 18/3 against the source's 18/2; seeded from an earlier agent's scratch file",
 'j_first_last': "2026-12-04: 18/3 against the source's 18/2; seeded from an earlier agent's scratch file",
 'i_ret_first': "2026-12-04: 18/3 against the source's 18/2; seeded from an earlier agent's scratch file",
 'len_first': "2026-12-04: 19/4 against the source's 18/2; seeded from an earlier agent's scratch file"}
