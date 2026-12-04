# Spellings tried on binView:SetMaterialTevStages, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'inline_helper': [('void SetMaterialTevStages(s32 idx, s32 time) {\n    Material* mat;',
                    'static inline s32 HasEnvMap(s32 key) {\n'
                    '    return (key & 0x100000) != 0;\n'
                    '}\n'
                    '\n'
                    'void SetMaterialTevStages(s32 idx, s32 time) {\n'
                    '    Material* mat;'),
                   ('    env = (key & 0x100000) != 0;\n', '    env = HasEnvMap(key);\n')],
 'inline_helper_u32': [('void SetMaterialTevStages(s32 idx, s32 time) {\n    Material* mat;',
                        'static inline s32 HasEnvMap(u32 key) {\n'
                        '    return (key & 0x100000) != 0;\n'
                        '}\n'
                        '\n'
                        'void SetMaterialTevStages(s32 idx, s32 time) {\n'
                        '    Material* mat;'),
                       ('    env = (key & 0x100000) != 0;\n', '    env = HasEnvMap(key);\n')],
 'inline_helper_bool': [('void SetMaterialTevStages(s32 idx, s32 time) {\n    Material* mat;',
                         'static inline BOOL HasEnvMap(s32 key) {\n'
                         '    return (key & 0x100000) != 0;\n'
                         '}\n'
                         '\n'
                         'void SetMaterialTevStages(s32 idx, s32 time) {\n'
                         '    Material* mat;'),
                        ('    env = (key & 0x100000) != 0;\n', '    env = HasEnvMap(key);\n')],
 'macro_test': [('    env = (key & 0x100000) != 0;\n', '    env = ((key & 0x100000) != 0);\n')],
 'ternary': [('    env = (key & 0x100000) != 0;\n', '    env = (key & 0x100000) ? TRUE : FALSE;\n')],
 'notnot': [('    env = (key & 0x100000) != 0;\n', '    env = !!(key & 0x100000);\n')],
 'u32 mask': [('    env = (key & 0x100000) != 0;\n', '    env = (key & 0x100000U) != 0;\n')],
 'key = key & 0xFF': [('    key &= 0xFF;\n', '    key = key & 0xFF;\n')],
 'test via u8 cast': [('    if (key & 0x80) {\n        numBase', '    if ((u8)key & 0x80) {\n        numBase')],
 'numLayers first': [('    env = (key & 0x100000) != 0;\n'
                      '    key &= 0xFF;\n'
                      '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                      '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                      '    env = (key & 0x100000) != 0;\n'
                      '    key &= 0xFF;\n')],
 'numLayers mid': [('    env = (key & 0x100000) != 0;\n'
                    '    key &= 0xFF;\n'
                    '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                    '    env = (key & 0x100000) != 0;\n'
                    '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                    '    key &= 0xFF;\n')],
 'ternary (2)': [('    env = (key & 0x100000) != 0;\n'
                  '    key &= 0xFF;\n'
                  '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                  '    env = (key & 0x100000) ? 1 : 0;\n'
                  '    key &= 0xFF;\n'
                  '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n')],
 'test != 0': [('    if (key & 0x80) {\n        numBase', '    if ((key & 0x80) != 0) {\n        numBase')],
 'mat': [('    env = (key & 0x100000) != 0;\n'
          '    key &= 0xFF;\n'
          '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
          '    env = (key & 0x100000) != 0;\n    key &= 0xFF;\n    numLayers = MATERIAL_NUM_LAYERS(mat->header);\n')],
 'CurTevKey': [('    env = (key & 0x100000) != 0;\n'
                '    key &= 0xFF;\n'
                '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                '    env = (CurTevKey & 0x100000) != 0;\n'
                '    key &= 0xFF;\n'
                '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n')],
 'u32 env': [('    s32 env;\n    s32 numStages;', '    u32 env;\n    s32 numStages;')],
 'int env': [('    s32 env;\n    s32 numStages;', '    int env;\n    s32 numStages;')],
 'BOOL env': [('    s32 env;\n    s32 numStages;', '    BOOL env;\n    s32 numStages;')],
 'u8 env': [('    s32 env;\n    s32 numStages;', '    u8 env;\n    s32 numStages;')],
 'mask first, CurTevKey': [('    env = (key & 0x100000) != 0;\n'
                            '    key &= 0xFF;\n'
                            '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                            '    key &= 0xFF;\n'
                            '    env = (CurTevKey & 0x100000) != 0;\n'
                            '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n')],
 'mask, numLayers, env CurTevKey': [('    env = (key & 0x100000) != 0;\n'
                                     '    key &= 0xFF;\n'
                                     '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                                     '    key &= 0xFF;\n'
                                     '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                                     '    env = (CurTevKey & 0x100000) != 0;\n')]}

TRIED = {'inline_helper': "2026-12-04: 96/5 against the source's 2/0; seeded from an earlier agent's scratch file",
 'inline_helper_u32': "2026-12-04: 96/5 against the source's 2/0; seeded from an earlier agent's scratch file",
 'inline_helper_bool': "2026-12-04: 7/5 against the source's 2/0; seeded from an earlier agent's scratch file",
 'macro_test': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'ternary': "2026-12-04: 186/11 against the source's 2/0; seeded from an earlier agent's scratch file",
 'notnot': "2026-12-04: 91/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'u32 mask': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'key = key & 0xFF': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'test via u8 cast': "2026-12-04: 12/5 against the source's 2/0; seeded from an earlier agent's scratch file",
 'numLayers first': "2026-12-04: 7/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'numLayers mid': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'ternary (2)': "2026-12-04: 186/11 against the source's 2/0; seeded from an earlier agent's scratch file",
 'test != 0': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'mat': "2026-12-04: 22/4 against the source's 2/0; seeded from an earlier agent's scratch file",
 'CurTevKey': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'u32 env': "2026-12-04: 4/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'int env': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'BOOL env': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'u8 env': "2026-12-04: 6/5 against the source's 2/0; seeded from an earlier agent's scratch file",
 'mask first, CurTevKey': "2026-12-04: 15/11 against the source's 2/0; seeded from an earlier agent's scratch file",
 'mask, numLayers, env CurTevKey': "2026-12-04: 17/12 against the source's 2/0; seeded from an earlier agent's scratch "
                                   'file'}
