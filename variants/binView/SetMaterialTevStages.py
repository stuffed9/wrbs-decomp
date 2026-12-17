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
                                     '    env = (CurTevKey & 0x100000) != 0;\n')],
 's16 env': [('    s32 env;\n', '    s16 env;\n')],
 'u16 env': [('    s32 env;\n', '    u16 env;\n')],
 's8 env': [('    s32 env;\n', '    s8 env;\n')],
 'char env': [('    s32 env;\n', '    char env;\n')],
 'bool expr u8': [('    env = (key & 0x100000) != 0;', '    env = (u8)((key & 0x100000) != 0);')],
 'bool expr s16': [('    env = (key & 0x100000) != 0;', '    env = (s16)((key & 0x100000) != 0);')],
 'bool shift': [('    env = (key & 0x100000) != 0;', '    env = (key >> 20) & 1;')],
 'key u32': [('    s32 key;\n', '    u32 key;\n')],
 'gt0': [('    env = (key & 0x100000) != 0;', '    env = (key & 0x100000) > 0;')],
 'u gt0': [('    env = (key & 0x100000) != 0;', '    env = (u32)(key & 0x100000) > 0;')],
 'ne0 u': [('    env = (key & 0x100000) != 0;', '    env = (u32)(key & 0x100000) != 0;')],
 'lt': [('    env = (key & 0x100000) != 0;', '    env = 0 < (key & 0x100000);')],
 'ne mask': [('    env = (key & 0x100000) != 0;', '    env = (key & 0x100000) == 0x100000;')],
 'not eq0': [('    env = (key & 0x100000) != 0;', '    env = !((key & 0x100000) == 0);')],
 'env s16s32': [('    env = (key & 0x100000) != 0;', '    env = (s16)(s32)((key & 0x100000) != 0);')],
 'env s8s32': [('    env = (key & 0x100000) != 0;', '    env = (s8)(s32)((key & 0x100000) != 0);')],
 'env u8s32': [('    env = (key & 0x100000) != 0;', '    env = (u8)(s32)((key & 0x100000) != 0);')],
 'env s16 inner': [('    env = (key & 0x100000) != 0;', '    env = ((s16)(s32)(key & 0x100000)) != 0;')],
 'test s16s32': [('    if (key & 0x80) {', '    if ((s16)(s32)(key & 0x80)) {')],
 'test u8': [('    if (key & 0x80) {', '    if ((u8)(s32)(key & 0x80)) {')],
 'env plus0': [('    env = (key & 0x100000) != 0;', '    env = ((key & 0x100000) != 0) + 0;')],
 'env copy': [('    s32 env;\n', '    s32 env;\n    s32 envTmp;\n'),
              ('    env = (key & 0x100000) != 0;', '    envTmp = (key & 0x100000) != 0;\n    env = envTmp;')],
 'mode var': [('    s32 key;\n', '    s32 key;\n    s32 mode;\n'),
              ('    key &= 0xFF;', '    mode = key & 0xFF;'),
              ('    if (key & 0x80) {', '    if (mode & 0x80) {'),
              ('        numBase = key & 7;', '        numBase = mode & 7;'),
              ('    switch (key) {', '    switch (mode) {')],
 'test unmasked': [('    if (key & 0x80) {', '    if (CurTevKey & 0x80) {')],
 'mode var test key': [('    s32 key;\n', '    s32 key;\n    s32 mode;\n'),
                       ('    key &= 0xFF;', '    mode = key & 0xFF;'),
                       ('        numBase = key & 7;', '        numBase = mode & 7;'),
                       ('    switch (key) {', '    switch (mode) {')],
 'helper nopad': [('void SetMaterialTevStages(s32 idx, s32 time) {',
                   'static inline BOOL HasEnvMap(s32 key) {\n'
                   '    return (key & 0x100000) != 0;\n'
                   '}\n'
                   '\n'
                   'void SetMaterialTevStages(s32 idx, s32 time) {'),
                  ('    env = (key & 0x100000) != 0;', '    env = HasEnvMap(key);'),
                  ('    PAD_STACK(8);\n', '')],
 'helper if': [('void SetMaterialTevStages(s32 idx, s32 time) {',
                'static inline BOOL HasEnvMap(s32 key) {\n'
                '    if (key & 0x100000) {\n'
                '        return TRUE;\n'
                '    }\n'
                '    return FALSE;\n'
                '}\n'
                '\n'
                'void SetMaterialTevStages(s32 idx, s32 time) {'),
               ('    env = (key & 0x100000) != 0;', '    env = HasEnvMap(key);'),
               ('    PAD_STACK(8);\n', '')],
 'helper local': [('void SetMaterialTevStages(s32 idx, s32 time) {',
                   'static inline BOOL HasEnvMap(s32 key) {\n'
                   '    BOOL r = (key & 0x100000) != 0;\n'
                   '    return r;\n'
                   '}\n'
                   '\n'
                   'void SetMaterialTevStages(s32 idx, s32 time) {'),
                  ('    env = (key & 0x100000) != 0;', '    env = HasEnvMap(key);'),
                  ('    PAD_STACK(8);\n', '')],
 'helper u32': [('void SetMaterialTevStages(s32 idx, s32 time) {',
                 'static inline BOOL HasEnvMap(u32 key) {\n'
                 '    return (key & 0x100000) != 0;\n'
                 '}\n'
                 '\n'
                 'void SetMaterialTevStages(s32 idx, s32 time) {'),
                ('    env = (key & 0x100000) != 0;', '    env = HasEnvMap(key);'),
                ('    PAD_STACK(8);\n', '')],
 'helper mat': [('void SetMaterialTevStages(s32 idx, s32 time) {',
                 'static inline BOOL HasEnvMap(s32 key) {\n'
                 '    return (key & 0x100000) != 0;\n'
                 '}\n'
                 '\n'
                 'void SetMaterialTevStages(s32 idx, s32 time) {'),
                ('    env = (key & 0x100000) != 0;', '    env = HasEnvMap(CurTevKey);'),
                ('    PAD_STACK(8);\n', '')],
 'test helper': [('void SetMaterialTevStages(s32 idx, s32 time) {',
                  'static inline BOOL IsLayered(s32 key) {\n'
                  '    return (key & 0x80) != 0;\n'
                  '}\n'
                  '\n'
                  'void SetMaterialTevStages(s32 idx, s32 time) {'),
                 ('    if (key & 0x80) {', '    if (IsLayered(key)) {'),
                 ('    PAD_STACK(8);\n', '')],
 'test helper int': [('void SetMaterialTevStages(s32 idx, s32 time) {',
                      'static inline s32 IsLayered(s32 key) {\n'
                      '    return key & 0x80;\n'
                      '}\n'
                      '\n'
                      'void SetMaterialTevStages(s32 idx, s32 time) {'),
                     ('    if (key & 0x80) {', '    if (IsLayered(key)) {'),
                     ('    PAD_STACK(8);\n', '')],
 'shift and': [('    env = (key & 0x100000) != 0;\n', '    env = key >> 20 & 1;\n')],
 'shift and ne': [('    env = (key & 0x100000) != 0;\n', '    env = ((key >> 20) & 1) != 0;\n')],
 'andand': [('    env = (key & 0x100000) != 0;\n', '    env = (key & 0x100000) && 1;\n')],
 'div': [('    env = (key & 0x100000) != 0;\n', '    env = (key / 0x100000 & 1) != 0;\n')],
 'shift20 ne': [('    env = (key & 0x100000) != 0;\n', '    env = ((u32)key >> 20 & 1) != 0;\n')],
 'neq ne': [('    env = (key & 0x100000) != 0;\n', '    env = ((key & 0x100000) != 0) != 0;\n')],
 'oror': [('    env = (key & 0x100000) != 0;\n', '    env = (key & 0x100000) || 0;\n')],
 'key u8 cast': [('    key &= 0xFF;\n', '    key = (u8)key;\n')],
 'key shifts': [('    key &= 0xFF;\n', '    key = key << 24 >> 24;\n')],
 'env shifts': [('    env = (key & 0x100000) != 0;\n', '    env = ((key >> 20 << 20) & 0x100000) != 0;\n')],
 'env bit 1<<20': [('    env = (key & 0x100000) != 0;\n', '    env = (key & (1 << 20)) != 0;\n')],
 'zero first': [('    env = (key & 0x100000) != 0;\n', '    env = 0 != (key & 0x100000);\n')],
 'env if': [('    env = (key & 0x100000) != 0;\n',
             '    env = FALSE;\n    if (key & 0x100000) {\n        env = TRUE;\n    }\n')],
 'env shift u32': [('    env = (key & 0x100000) != 0;\n', '    env = (u32)(key & 0x100000) >> 20;\n')],
 'bit local both masks': [('    s32 env;\n', '    s32 env;\n    s32 bit;\n'),
                          ('    env = (key & 0x100000) != 0;\n', '    bit = key & 0x100000;\n    env = bit != 0;\n'),
                          ('    if (key & 0x80) {\n        numBase',
                           '    bit = key & 0x80;\n    if (bit) {\n        numBase')],
 'env bit then env != 0': [('    env = (key & 0x100000) != 0;\n', '    env = key & 0x100000;\n    env = env != 0;\n')],
 'numBase holds test': [('    if (key & 0x80) {\n        numBase',
                         '    numBase = key & 0x80;\n    if (numBase) {\n        numBase')],
 'print (u8)env after numLayers': [('#include <wr/wrWeather.h>\n',
                                    '#include <wr/wrWeather.h>\n#include <wr/debugprint.h>\n'),
                                   ('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                                    '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                                    '    DEBUG_PRINT("env %d\\n", (u8)env);\n')],
 'print (u8)env after mask': [('#include <wr/wrWeather.h>\n',
                               '#include <wr/wrWeather.h>\n#include <wr/debugprint.h>\n'),
                              ('    key &= 0xFF;\n', '    key &= 0xFF;\n    DEBUG_PRINT("env %d\\n", (u8)env);\n')],
 'print !env after numLayers': [('#include <wr/wrWeather.h>\n',
                                 '#include <wr/wrWeather.h>\n#include <wr/debugprint.h>\n'),
                                ('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                                 '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                                 '    DEBUG_PRINT("env %d\\n", !env);\n')],
 'print env / 2 after numLayers': [('#include <wr/wrWeather.h>\n',
                                    '#include <wr/wrWeather.h>\n#include <wr/debugprint.h>\n'),
                                   ('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                                    '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                                    '    DEBUG_PRINT("env %d\\n", env / 2);\n')],
 'print (u8)(env & numLayers)': [('#include <wr/wrWeather.h>\n',
                                  '#include <wr/wrWeather.h>\n#include <wr/debugprint.h>\n'),
                                 ('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                                  '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                                  '    DEBUG_PRINT("env %d\\n", (u8)(env & numLayers));\n')],
 'print (u8)env, (u8)numLayers after mask': [('#include <wr/wrWeather.h>\n',
                                              '#include <wr/wrWeather.h>\n#include <wr/debugprint.h>\n'),
                                             ('    key &= 0xFF;\n',
                                              '    key &= 0xFF;\n'
                                              '    DEBUG_PRINT("env %d\\n", (u8)env, (u8)numLayers);\n')],
 'tevkey helper returns per kind': [('void SetMaterialTevStages(s32 idx, s32 time) {\n    Material* mat;',
                                     'static inline s32 GetMaterialTevKey(Material* mat) {\n'
                                     '    s32 key;\n'
                                     '\n'
                                     '    if (MATERIAL_KIND(mat->header) == 0) {\n'
                                     '        key = mat->flags & 0xF000FF;\n'
                                     '    } else if (MATERIAL_KIND(mat->header) == 1) {\n'
                                     '        key = ((AnimatedMaterial*)mat)->flags & 0xF000FF;\n'
                                     '    }\n'
                                     '    return key;\n'
                                     '}\n'
                                     '\n'
                                     'void SetMaterialTevStages(s32 idx, s32 time) {\n'
                                     '    Material* mat;'),
                                    ('    s32 stage;\n    PAD_STACK(8);\n', '    s32 stage;\n'),
                                    ('    if (MATERIAL_KIND(mat->header) == 0) {\n'
                                     '        key = mat->flags & 0xF000FF;\n'
                                     '    } else if (MATERIAL_KIND(mat->header) == 1) {\n'
                                     '        key = ((AnimatedMaterial*)mat)->flags & 0xF000FF;\n'
                                     '    }\n',
                                     '    key = GetMaterialTevKey(mat);\n')],
 'tevkey helper, pad kept': [('void SetMaterialTevStages(s32 idx, s32 time) {\n    Material* mat;',
                              'static inline s32 GetMaterialTevKey(Material* mat) {\n'
                              '    s32 key;\n'
                              '\n'
                              '    if (MATERIAL_KIND(mat->header) == 0) {\n'
                              '        key = mat->flags & 0xF000FF;\n'
                              '    } else if (MATERIAL_KIND(mat->header) == 1) {\n'
                              '        key = ((AnimatedMaterial*)mat)->flags & 0xF000FF;\n'
                              '    }\n'
                              '    return key;\n'
                              '}\n'
                              '\n'
                              'void SetMaterialTevStages(s32 idx, s32 time) {\n'
                              '    Material* mat;'),
                             ('    if (MATERIAL_KIND(mat->header) == 0) {\n'
                              '        key = mat->flags & 0xF000FF;\n'
                              '    } else if (MATERIAL_KIND(mat->header) == 1) {\n'
                              '        key = ((AnimatedMaterial*)mat)->flags & 0xF000FF;\n'
                              '    }\n',
                              '    key = GetMaterialTevKey(mat);\n')],
 'flags helper with mask arg': [('void SetMaterialTevStages(s32 idx, s32 time) {\n    Material* mat;',
                                 'static inline s32 GetMaterialFlags(Material* mat, s32 mask) {\n'
                                 '    s32 flags;\n'
                                 '\n'
                                 '    if (MATERIAL_KIND(mat->header) == 0) {\n'
                                 '        flags = mat->flags & mask;\n'
                                 '    } else if (MATERIAL_KIND(mat->header) == 1) {\n'
                                 '        flags = ((AnimatedMaterial*)mat)->flags & mask;\n'
                                 '    }\n'
                                 '    return flags;\n'
                                 '}\n'
                                 '\n'
                                 'void SetMaterialTevStages(s32 idx, s32 time) {\n'
                                 '    Material* mat;'),
                                ('    s32 stage;\n    PAD_STACK(8);\n', '    s32 stage;\n'),
                                ('    if (MATERIAL_KIND(mat->header) == 0) {\n'
                                 '        key = mat->flags & 0xF000FF;\n'
                                 '    } else if (MATERIAL_KIND(mat->header) == 1) {\n'
                                 '        key = ((AnimatedMaterial*)mat)->flags & 0xF000FF;\n'
                                 '    }\n',
                                 '    key = GetMaterialFlags(mat, 0xF000FF);\n')],
 'numLayers helper by idx': [('void SetMaterialTevStages(s32 idx, s32 time) {\n    Material* mat;',
                              'static inline s32 GetMaterialNumLayers(s32 idx) {\n'
                              '    return MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                              '}\n'
                              '\n'
                              'void SetMaterialTevStages(s32 idx, s32 time) {\n'
                              '    Material* mat;'),
                             ('    s32 stage;\n    PAD_STACK(8);\n', '    s32 stage;\n'),
                             ('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                              '    numLayers = GetMaterialNumLayers(idx);\n')],
 'numLayers helper by idx, pad kept': [('void SetMaterialTevStages(s32 idx, s32 time) {\n    Material* mat;',
                                        'static inline s32 GetMaterialNumLayers(s32 idx) {\n'
                                        '    return MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                                        '}\n'
                                        '\n'
                                        'void SetMaterialTevStages(s32 idx, s32 time) {\n'
                                        '    Material* mat;'),
                                       ('    numLayers = '
                                        'MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                                        '    numLayers = GetMaterialNumLayers(idx);\n')],
 'material helper by idx': [('void SetMaterialTevStages(s32 idx, s32 time) {\n    Material* mat;',
                             'static inline Material* GetMaterial(s32 idx) {\n'
                             '    return CurScenePtr->materialArray[idx];\n'
                             '}\n'
                             '\n'
                             'void SetMaterialTevStages(s32 idx, s32 time) {\n'
                             '    Material* mat;'),
                            ('    s32 stage;\n    PAD_STACK(8);\n', '    s32 stage;\n'),
                            ('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                             '    numLayers = MATERIAL_NUM_LAYERS(GetMaterial(idx)->header);\n')],
 'numLayers helper by mat ptr': [('void SetMaterialTevStages(s32 idx, s32 time) {\n    Material* mat;',
                                  'static inline s32 GetNumLayers(Material* mat) {\n'
                                  '    return MATERIAL_NUM_LAYERS(mat->header);\n'
                                  '}\n'
                                  '\n'
                                  'void SetMaterialTevStages(s32 idx, s32 time) {\n'
                                  '    Material* mat;'),
                                 ('    s32 stage;\n    PAD_STACK(8);\n', '    s32 stage;\n'),
                                 ('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                                  '    numLayers = GetNumLayers(CurScenePtr->materialArray[idx]);\n')],
 'helper with local result, nopad': [('void SetMaterialTevStages(s32 idx, s32 time) {\n    Material* mat;',
                                      'static inline BOOL MaterialHasEnvMap(s32 key) {\n'
                                      '    BOOL env;\n'
                                      '\n'
                                      '    env = (key & 0x100000) != 0;\n'
                                      '    return env;\n'
                                      '}\n'
                                      '\n'
                                      'void SetMaterialTevStages(s32 idx, s32 time) {\n'
                                      '    Material* mat;'),
                                     ('    s32 stage;\n    PAD_STACK(8);\n', '    s32 stage;\n'),
                                     ('    env = (key & 0x100000) != 0;\n', '    env = MaterialHasEnvMap(key);\n')],
 'helper u8 return, nopad': [('void SetMaterialTevStages(s32 idx, s32 time) {\n    Material* mat;',
                              'static inline u8 MaterialHasEnvMap(s32 key) {\n'
                              '    return (key & 0x100000) != 0;\n'
                              '}\n'
                              '\n'
                              'void SetMaterialTevStages(s32 idx, s32 time) {\n'
                              '    Material* mat;'),
                             ('    s32 stage;\n    PAD_STACK(8);\n', '    s32 stage;\n'),
                             ('    env = (key & 0x100000) != 0;\n', '    env = MaterialHasEnvMap(key);\n')],
 'helper on CurTevKey global, nopad': [('void SetMaterialTevStages(s32 idx, s32 time) {\n    Material* mat;',
                                        'static inline BOOL TevKeyHasEnvMap(void) {\n'
                                        '    return (CurTevKey & 0x100000) != 0;\n'
                                        '}\n'
                                        '\n'
                                        'void SetMaterialTevStages(s32 idx, s32 time) {\n'
                                        '    Material* mat;'),
                                       ('    s32 stage;\n    PAD_STACK(8);\n', '    s32 stage;\n'),
                                       ('    env = (key & 0x100000) != 0;\n', '    env = TevKeyHasEnvMap();\n')],
 'env after numLayers, helper': [('void SetMaterialTevStages(s32 idx, s32 time) {\n    Material* mat;',
                                  'static inline BOOL MaterialHasEnvMap(s32 key) {\n'
                                  '    return (key & 0x100000) != 0;\n'
                                  '}\n'
                                  '\n'
                                  'void SetMaterialTevStages(s32 idx, s32 time) {\n'
                                  '    Material* mat;'),
                                 ('    s32 stage;\n    PAD_STACK(8);\n', '    s32 stage;\n'),
                                 ('    env = (key & 0x100000) != 0;\n'
                                  '    key &= 0xFF;\n'
                                  '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                                  '    key &= 0xFF;\n'
                                  '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                                  '    env = MaterialHasEnvMap(CurTevKey);\n')],
 'numLayers + env helper both': [('void SetMaterialTevStages(s32 idx, s32 time) {\n    Material* mat;',
                                  'static inline BOOL MaterialHasEnvMap(s32 key) {\n'
                                  '    return (key & 0x100000) != 0;\n'
                                  '}\n'
                                  'static inline s32 MaterialNumLayers(s32 idx) {\n'
                                  '    return MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                                  '}\n'
                                  '\n'
                                  'void SetMaterialTevStages(s32 idx, s32 time) {\n'
                                  '    Material* mat;'),
                                 ('    s32 stage;\n    PAD_STACK(8);\n', '    s32 stage;\n'),
                                 ('    env = (key & 0x100000) != 0;\n', '    env = MaterialHasEnvMap(key);\n'),
                                 ('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                                  '    numLayers = MaterialNumLayers(idx);\n')],
 'void nl <= 8': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                   '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                   '    (void)(numLayers <= 8);\n')],
 'void 0 <= nl && nl <= 8': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                              '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                              '    (void)((0 <= numLayers) && (numLayers <= 8));\n')],
 'void nl != 0': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                   '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                   '    (void)(numLayers != 0);\n')],
 'void nl < 8': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                  '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                  '    (void)(numLayers < 8);\n')],
 'void env + nl <= 8': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                         '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                         '    (void)(numLayers + env <= 8);\n')],
 'void (key & 7) <= nl': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                           '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                           '    (void)((key & 7) <= numLayers);\n')],
 'void nl >= (key & 7)': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                           '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                           '    (void)(numLayers >= (key & 7));\n')],
 'void env after env': [('    env = (key & 0x100000) != 0;\n',
                         '    env = (key & 0x100000) != 0;\n    (void)(env != 0);\n')],
 'void key < 0x100 after env': [('    env = (key & 0x100000) != 0;\n',
                                 '    env = (key & 0x100000) != 0;\n    (void)(key < 0x1000000);\n')],
 'void nl <= 8 before': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                          '    (void)(MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header) <= 8);\n'
                          '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n')],
 'env tern TF pad4': [('    env = (key & 0x100000) != 0;\n', '    env = (key & 0x100000) ? TRUE : FALSE;\n'),
                      ('    PAD_STACK(8);\n', '    PAD_STACK(4);\n')],
 'key tern pad4': [('    if (MATERIAL_KIND(mat->header) == 0) {\n'
                    '        key = mat->flags & 0xF000FF;\n'
                    '    } else if (MATERIAL_KIND(mat->header) == 1) {\n'
                    '        key = ((AnimatedMaterial*)mat)->flags & 0xF000FF;\n'
                    '    }\n',
                    '    key = MATERIAL_KIND(mat->header) == 0 ? mat->flags & 0xF000FF : '
                    '((AnimatedMaterial*)mat)->flags & 0xF000FF;\n'),
                   ('    PAD_STACK(8);\n', '    PAD_STACK(4);\n')],
 'numLayers in if pad4': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                           '\n'
                           '    if (key & 0x80) {\n',
                           '\n'
                           '    if (key & 0x80) {\n'
                           '        numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'),
                          ('    PAD_STACK(8);\n', '    PAD_STACK(4);\n')],
 'key tern nopad': [('    if (MATERIAL_KIND(mat->header) == 0) {\n'
                     '        key = mat->flags & 0xF000FF;\n'
                     '    } else if (MATERIAL_KIND(mat->header) == 1) {\n'
                     '        key = ((AnimatedMaterial*)mat)->flags & 0xF000FF;\n'
                     '    }\n',
                     '    key = MATERIAL_KIND(mat->header) == 0 ? mat->flags & 0xF000FF : '
                     '((AnimatedMaterial*)mat)->flags & 0xF000FF;\n'),
                    ('    PAD_STACK(8);\n', '')],
 'flags_helper': [('void SetMaterialTevStages(s32 idx, s32 time) {',
                   'static inline s32 GetMaterialFlags(Material* mat) {\n'
                   '    s32 flags;\n'
                   '\n'
                   '    if (MATERIAL_KIND(mat->header) == 0) {\n'
                   '        flags = mat->flags;\n'
                   '    } else if (MATERIAL_KIND(mat->header) == 1) {\n'
                   '        flags = ((AnimatedMaterial*)mat)->flags;\n'
                   '    }\n'
                   '    return flags;\n'
                   '}\n'
                   '\n'
                   'void SetMaterialTevStages(s32 idx, s32 time) {'),
                  ('    s32 stage;\n    PAD_STACK(8);\n', '    s32 stage;\n'),
                  ('    if (MATERIAL_KIND(mat->header) == 0) {\n'
                   '        key = mat->flags & 0xF000FF;\n'
                   '    } else if (MATERIAL_KIND(mat->header) == 1) {\n'
                   '        key = ((AnimatedMaterial*)mat)->flags & 0xF000FF;\n'
                   '    }\n'
                   '    if (key == CurTevKey) {',
                   '    key = GetMaterialFlags(mat) & 0xF000FF;\n    if (key == CurTevKey) {')],
 'tevkey_helper': [('void SetMaterialTevStages(s32 idx, s32 time) {',
                    'static inline s32 GetMaterialTevKey(Material* mat) {\n'
                    '    s32 key;\n'
                    '\n'
                    '    if (MATERIAL_KIND(mat->header) == 0) {\n'
                    '        key = mat->flags & 0xF000FF;\n'
                    '    } else if (MATERIAL_KIND(mat->header) == 1) {\n'
                    '        key = ((AnimatedMaterial*)mat)->flags & 0xF000FF;\n'
                    '    }\n'
                    '    return key;\n'
                    '}\n'
                    '\n'
                    'void SetMaterialTevStages(s32 idx, s32 time) {'),
                   ('    s32 stage;\n    PAD_STACK(8);\n', '    s32 stage;\n'),
                   ('    if (MATERIAL_KIND(mat->header) == 0) {\n'
                    '        key = mat->flags & 0xF000FF;\n'
                    '    } else if (MATERIAL_KIND(mat->header) == 1) {\n'
                    '        key = ((AnimatedMaterial*)mat)->flags & 0xF000FF;\n'
                    '    }\n'
                    '    if (key == CurTevKey) {',
                    '    key = GetMaterialTevKey(mat);\n    if (key == CurTevKey) {')],
 'layers_helper': [('void SetMaterialTevStages(s32 idx, s32 time) {',
                    'static inline s32 GetMaterialNumLayers(s32 idx) {\n'
                    '    Material* mat = CurScenePtr->materialArray[idx];\n'
                    '\n'
                    '    return MATERIAL_NUM_LAYERS(mat->header);\n'
                    '}\n'
                    '\n'
                    'void SetMaterialTevStages(s32 idx, s32 time) {'),
                   ('    s32 stage;\n    PAD_STACK(8);\n', '    s32 stage;\n'),
                   ('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);',
                    '    numLayers = GetMaterialNumLayers(idx);')],
 'env_helper_local': [('void SetMaterialTevStages(s32 idx, s32 time) {',
                       'static inline BOOL TevKeyHasEnvMap(s32 key) {\n'
                       '    BOOL env = (key & 0x100000) != 0;\n'
                       '\n'
                       '    return env;\n'
                       '}\n'
                       '\n'
                       'void SetMaterialTevStages(s32 idx, s32 time) {'),
                      ('    s32 stage;\n    PAD_STACK(8);\n', '    s32 stage;\n'),
                      ('    env = (key & 0x100000) != 0;', '    env = TevKeyHasEnvMap(key);')],
 'layersP': [('void SetMaterialTevStages(s32 idx, s32 time) {',
              'static inline s32 GetMaterialNumLayers(Material* mat) {\n'
              '    return MATERIAL_NUM_LAYERS(mat->header);\n'
              '}\n'
              '\n'
              'void SetMaterialTevStages(s32 idx, s32 time) {'),
             ('    s32 stage;\n    PAD_STACK(8);\n', '    s32 stage;\n'),
             ('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);',
              '    numLayers = GetMaterialNumLayers(CurScenePtr->materialArray[idx]);')],
 'layersI_retu8': [('void SetMaterialTevStages(s32 idx, s32 time) {',
                    'static inline u8 GetMaterialNumLayers(s32 idx) {\n'
                    '    Material* mat = CurScenePtr->materialArray[idx];\n'
                    '\n'
                    '    return MATERIAL_NUM_LAYERS(mat->header);\n'
                    '}\n'
                    '\n'
                    'void SetMaterialTevStages(s32 idx, s32 time) {'),
                   ('    s32 stage;\n    PAD_STACK(8);\n', '    s32 stage;\n'),
                   ('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);',
                    '    numLayers = GetMaterialNumLayers(idx);')],
 'remat_EKML': [('    env = (key & 0x100000) != 0;\n'
                 '    key &= 0xFF;\n'
                 '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                 '    env = (key & 0x100000) != 0;\n'
                 '    key &= 0xFF;\n'
                 '    mat = CurScenePtr->materialArray[idx];\n'
                 '    numLayers = MATERIAL_NUM_LAYERS(mat->header);\n')],
 'remat_EKML_nopad': [('    env = (key & 0x100000) != 0;\n'
                       '    key &= 0xFF;\n'
                       '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                       '    env = (key & 0x100000) != 0;\n'
                       '    key &= 0xFF;\n'
                       '    mat = CurScenePtr->materialArray[idx];\n'
                       '    numLayers = MATERIAL_NUM_LAYERS(mat->header);\n'),
                      ('    s32 stage;\n    PAD_STACK(8);\n', '    s32 stage;\n')],
 'fresh_rewrite': [('    if (MATERIAL_KIND(mat->header) == 0) {\n'
                    '        key = mat->flags & 0xF000FF;\n'
                    '    } else if (MATERIAL_KIND(mat->header) == 1) {\n'
                    '        key = ((AnimatedMaterial*)mat)->flags & 0xF000FF;\n'
                    '    }\n'
                    '    if (key == CurTevKey) {',
                    '    if (MATERIAL_KIND(mat->header) == 0) {\n'
                    '        key = mat->flags;\n'
                    '    } else if (MATERIAL_KIND(mat->header) == 1) {\n'
                    '        key = ((AnimatedMaterial*)mat)->flags;\n'
                    '    }\n'
                    '    key &= 0xF000FF;\n'
                    '    if (CurTevKey == key) {')],
 'fresh_cmp_order': [('    if (key == CurTevKey) {', '    if (CurTevKey == key) {')],
 'local': [('void SetMaterialTevStages(s32 idx, s32 time) {\n    Material* mat;',
            'static inline BOOL HasEnvMap(s32 key) {\n'
            '    BOOL env;\n'
            '\n'
            '    env = (key & 0x100000) != 0;\n'
            '    return env;\n'
            '}\n'
            '\n'
            'void SetMaterialTevStages(s32 idx, s32 time) {\n'
            '    Material* mat;'),
           ('    env = (key & 0x100000) != 0;\n', '    env = HasEnvMap(key);\n')],
 'param_mod nopad': [('void SetMaterialTevStages(s32 idx, s32 time) {\n    Material* mat;',
                      'static inline BOOL HasEnvMap(s32 key) {\n'
                      '    key &= 0x100000;\n'
                      '    return key != 0;\n'
                      '}\n'
                      '\n'
                      'void SetMaterialTevStages(s32 idx, s32 time) {\n'
                      '    Material* mat;'),
                     ('    env = (key & 0x100000) != 0;\n', '    env = HasEnvMap(key);\n'),
                     ('    PAD_STACK(8);\n', '')],
 'split ptr nopad': [('void SetMaterialTevStages(s32 idx, s32 time) {\n    Material* mat;',
                      'static inline s32 SplitTevKey(s32 key, s32* env) {\n'
                      '    *env = (key & 0x100000) != 0;\n'
                      '    return key & 0xFF;\n'
                      '}\n'
                      '\n'
                      'void SetMaterialTevStages(s32 idx, s32 time) {\n'
                      '    Material* mat;'),
                     ('    env = (key & 0x100000) != 0;\n    key &= 0xFF;\n', '    key = SplitTevKey(key, &env);\n'),
                     ('    PAD_STACK(8);\n', '')],
 'envptr': [('void SetMaterialTevStages(s32 idx, s32 time) {\n    Material* mat;',
             'static inline void GetTevKeyEnv(s32 key, s32* env) {\n'
             '    *env = (key & 0x100000) != 0;\n'
             '}\n'
             '\n'
             'void SetMaterialTevStages(s32 idx, s32 time) {\n'
             '    Material* mat;'),
            ('    env = (key & 0x100000) != 0;\n', '    GetTevKeyEnv(key, &env);\n')],
 'nl+env after nl': [('#include <wr/wrWeather.h>\n', '#include <wr/wrWeather.h>\n#include <wr/debugprint.h>\n'),
                     ('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                      '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                      '    DEBUG_PRINT("tev key %x layers %d\\n", key, numLayers + env);\n')],
 'env|nl after nl': [('#include <wr/wrWeather.h>\n', '#include <wr/wrWeather.h>\n#include <wr/debugprint.h>\n'),
                     ('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                      '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                      '    DEBUG_PRINT("tev key %x layers %d\\n", key, env | numLayers);\n')],
 'print tex gens, GX_MAX_TEXCOORD - nl': [('    numLayers = '
                                           'MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                                           '    numLayers = '
                                           'MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                                           '    DEBUG_PRINT("material %d: %d tex gens, %d tex coords left\\n", idx, '
                                           'numLayers + env, GX_MAX_TEXCOORD - numLayers);\n')],
 'print nl + env, 8 - nl': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                             '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                             '    DEBUG_PRINT("%d %d\\n", numLayers + env, 8 - numLayers);\n')],
 'print nl + env, 4 - nl': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                             '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                             '    DEBUG_PRINT("%d %d\\n", numLayers + env, 4 - numLayers);\n')],
 'print nl + 1, 8 - nl': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                           '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                           '    DEBUG_PRINT("%d %d\\n", numLayers + 1, 8 - numLayers);\n')],
 'print nl - 1, 8 - nl': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                           '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                           '    DEBUG_PRINT("%d %d\\n", numLayers - 1, 8 - numLayers);\n')],
 'print (int)nl, 8 - nl': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                            '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                            '    DEBUG_PRINT("%d %d\\n", (int)numLayers, 8 - numLayers);\n')],
 'print nl, 8 - nl': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                       '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                       '    DEBUG_PRINT("%d %d\\n", numLayers, 8 - numLayers);\n')],
 'print 8 - nl': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                   '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                   '    DEBUG_PRINT("%d\\n", 8 - numLayers);\n')],
 'print nl + env, 8 - nl - env': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                                   '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                                   '    DEBUG_PRINT("%d %d\\n", numLayers + env, 8 - numLayers - env);\n')],
 'print nl + env, 8 - (nl + env)': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                                     '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                                     '    DEBUG_PRINT("%d %d\\n", numLayers + env, 8 - (numLayers + env));\n')],
 'print nl + env, nl - env': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                               '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                               '    DEBUG_PRINT("%d %d\\n", numLayers + env, numLayers - env);\n')],
 'print nl - 1, nl - env': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                             '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                             '    DEBUG_PRINT("%d %d\\n", numLayers - 1, numLayers - env);\n')],
 'print nl + 1, nl >> 1': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                            '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                            '    DEBUG_PRINT("%d %d\\n", numLayers + 1, numLayers >> 1);\n')],
 'print env | nl, nl + 1': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                             '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                             '    DEBUG_PRINT("%d %d\\n", env | numLayers, numLayers + 1);\n')],
 'print nl, nl + env': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                         '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                         '    DEBUG_PRINT("%d %d\\n", numLayers, numLayers + env);\n')],
 'print nl + env, nl + 1': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                             '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                             '    DEBUG_PRINT("%d %d\\n", numLayers + env, numLayers + 1);\n')],
 'print base, extra': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                        '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                        '    DEBUG_PRINT("%d %d\\n", key & 7, numLayers - (key & 7));\n')],
 'print base, extra, 8 - nl': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                                '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                                '    DEBUG_PRINT("%d %d %d\\n", key & 7, numLayers - (key & 7), 8 - numLayers);\n')],
 'print key >> 20 after nl': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                               '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                               '    DEBUG_PRINT("%x\\n", key >> 20);\n')],
 'print key & 0xFF, key >> 20 after nl': [('    numLayers = '
                                           'MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                                           '    numLayers = '
                                           'MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                                           '    DEBUG_PRINT("%x %x\\n", key & 0xFF, key >> 20);\n')],
 'empty if env after nl': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                            '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                            '    if (env) {\n'
                            '    }\n')],
 'empty if nl > 8 after nl': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                               '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                               '    if (numLayers > 8) {\n'
                               '    }\n')],
 'empty if env && nl > 4 after nl': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                                      '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                                      '    if (env && numLayers > 4) {\n'
                                      '    }\n')],
 'dead store ntg = nl + env': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                                '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                                '    numTexGens = numLayers + env;\n')],
 'dead stores ns = nl + 1, ntg = nl + env': [('    numLayers = '
                                              'MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                                              '    numLayers = '
                                              'MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                                              '    numStages = numLayers + 1;\n'
                                              '    numTexGens = numLayers + env;\n')],
 'chain ns = ntg = nl + env': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                                '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                                '    numStages = numTexGens = numLayers + env;\n')],
 'chain ns = ntg = nl': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                          '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                          '    numStages = numTexGens = numLayers;\n')],
 'chain ns = ntg = nl + env, stage = nl': [('    numLayers = '
                                            'MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                                            '    numLayers = '
                                            'MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                                            '    numStages = numTexGens = numLayers + env;\n'
                                            '    stage = numLayers;\n')],
 'chain ntg = nl = layers': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                              '    numTexGens = numLayers = '
                              'MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n')],
 'chain ns = ntg = nl = layers': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                                   '    numStages = numTexGens = numLayers = '
                                   'MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n')],
 'chain ntg = (nl = layers) + env': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                                      '    numTexGens = (numLayers = '
                                      'MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header)) + env;\n')],
 'nl: numTexGens = 8 - nl': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                              '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                              '    numTexGens = GX_MAX_TEXCOORD - numLayers;\n')],
 'nl: numTexGens = nl - env': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                                '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                                '    numTexGens = numLayers - env;\n')],
 'nl: numStages = nl + env': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                               '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                               '    numStages = numLayers + env;\n')],
 'nl: numTexGens = nl + env; numStages = nl + env': [('    numLayers = '
                                                      'MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                                                      '    numLayers = '
                                                      'MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                                                      '    numTexGens = numLayers + env;\n'
                                                      '    numStages = numLayers + env;\n')],
 'nl: tex = nl + env': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                         '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                         '    tex = numLayers + env;\n')],
 'nl: numTexGens = nl; numTexGens += env': [('    numLayers = '
                                             'MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                                             '    numLayers = '
                                             'MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                                             '    numTexGens = numLayers;\n'
                                             '    numTexGens += env;\n')],
 'nl: numTexGens = env ? nl + 1 : nl': [('    numLayers = '
                                         'MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                                         '    numLayers = '
                                         'MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                                         '    numTexGens = env ? numLayers + 1 : numLayers;\n')],
 'nl: if env numTexGens = nl + 1': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                                     '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                                     '    if (env) {\n'
                                     '        numTexGens = numLayers + 1;\n'
                                     '    }\n')],
 'env: numTexGens = nl + 1': [('            numLayers = 5;\n',
                               '            numTexGens = numLayers + 1;\n            numLayers = 5;\n')],
 'env: numTexGens = nl + env': [('            numLayers = 5;\n',
                                 '            numTexGens = numLayers + env;\n            numLayers = 5;\n')],
 'before nl: numTexGens = env': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                                  '    numTexGens = env;\n'
                                  '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n')],
 'self-inc ntg = nl - env; ntg++ in env': [('    numLayers = '
                                            'MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                                            '    numLayers = '
                                            'MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                                            '    numTexGens = numLayers - env;\n'),
                                           ('            AddEnvMapTevStage(stage, 4, 4);\n'
                                            '            numLayers = 5;\n'
                                            '            stage++;\n',
                                            '            AddEnvMapTevStage(stage, 4, 4);\n'
                                            '            numLayers = 5;\n'
                                            '            stage++;\n'
                                            '            numTexGens++;\n')],
 'self-inc ntg = 8 - nl; ntg-- in env': [('    numLayers = '
                                          'MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                                          '    numLayers = '
                                          'MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                                          '    numTexGens = 8 - numLayers;\n'),
                                         ('            AddEnvMapTevStage(stage, 4, 4);\n'
                                          '            numLayers = 5;\n'
                                          '            stage++;\n',
                                          '            AddEnvMapTevStage(stage, 4, 4);\n'
                                          '            numLayers = 5;\n'
                                          '            stage++;\n'
                                          '            numTexGens--;\n')],
 'self-inc ns = nl + env... ns++ ': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                                      '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                                      '    numStages = numLayers + env;\n'),
                                     ('            AddEnvMapTevStage(stage, 4, 4);\n'
                                      '            numLayers = 5;\n'
                                      '            stage++;\n',
                                      '            AddEnvMapTevStage(stage, 4, 4);\n'
                                      '            numLayers = 5;\n'
                                      '            stage++;\n'
                                      '            numStages++;\n')],
 'tex = 8 - nl - env, tex-- in jetski': [('    numLayers = '
                                          'MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                                          '    numLayers = '
                                          'MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                                          '    numTexGens = 8 - numLayers - env;\n'),
                                         ('            stage++;\n'
                                          '            numLayers++;\n'
                                          '        }\n'
                                          '        if (QvLoadMode == QV_MODE_JETSKI && JetSkiNoCourseLightMap',
                                          '            stage++;\n'
                                          '            numLayers++;\n'
                                          '            numTexGens--;\n'
                                          '        }\n'
                                          '        if (QvLoadMode == QV_MODE_JETSKI && JetSkiNoCourseLightMap')],
 'once: env': [('    env = (key & 0x100000) != 0;\n'
                '    key &= 0xFF;\n'
                '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                '    for (i = 0; i < 1; i++) {\n'
                '        env = (key & 0x100000) != 0;\n'
                '    }\n'
                '    key &= 0xFF;\n'
                '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n')],
 'once: nl': [('    env = (key & 0x100000) != 0;\n'
               '    key &= 0xFF;\n'
               '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
               '    env = (key & 0x100000) != 0;\n'
               '    key &= 0xFF;\n'
               '    for (i = 0; i < 1; i++) {\n'
               '        numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
               '    }\n')],
 'once: env key nl': [('    env = (key & 0x100000) != 0;\n'
                       '    key &= 0xFF;\n'
                       '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                       '    for (i = 0; i < 1; i++) {\n'
                       '        env = (key & 0x100000) != 0;\n'
                       '        key &= 0xFF;\n'
                       '        numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                       '    }\n')],
 'once: key nl': [('    env = (key & 0x100000) != 0;\n'
                   '    key &= 0xFF;\n'
                   '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                   '    env = (key & 0x100000) != 0;\n'
                   '    for (i = 0; i < 1; i++) {\n'
                   '        key &= 0xFF;\n'
                   '        numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                   '    }\n')],
 'once: env key': [('    env = (key & 0x100000) != 0;\n'
                    '    key &= 0xFF;\n'
                    '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                    '    for (i = 0; i < 1; i++) {\n'
                    '        env = (key & 0x100000) != 0;\n'
                    '        key &= 0xFF;\n'
                    '    }\n'
                    '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n')],
 'once after: nl - i': [('    env = (key & 0x100000) != 0;\n'
                         '    key &= 0xFF;\n'
                         '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                         '    env = (key & 0x100000) != 0;\n'
                         '    key &= 0xFF;\n'
                         '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
                         '    for (i = 0; i < 1; i++) {\n'
                         '        numLayers -= i;\n'
                         '    }\n')],
 'once: env |= ': [('    env = (key & 0x100000) != 0;\n'
                    '    key &= 0xFF;\n'
                    '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                    '    env = 0;\n'
                    '    for (i = 0; i < 1; i++) {\n'
                    '        env |= (key & (0x100000 << i)) != 0;\n'
                    '    }\n'
                    '    key &= 0xFF;\n'
                    '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n')],
 'once: nl += ': [('    env = (key & 0x100000) != 0;\n'
                   '    key &= 0xFF;\n'
                   '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                   '    env = (key & 0x100000) != 0;\n'
                   '    key &= 0xFF;\n'
                   '    numLayers = 0;\n'
                   '    for (i = 0; i < 1; i++) {\n'
                   '        numLayers += MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx + i]->header);\n'
                   '    }\n')],
 'a1': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
         '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
         '    (void)((0 <= numLayers) && (numLayers <= 8) && "SetMaterialTevStages: error, invalid number of '
         'texture\\n");\n')],
 'a2': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
         '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
         '    (void)((numLayers <= 8) && "SetMaterialTevStages: error, invalid number of texture\\n");\n')],
 'a3': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
         '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
         '    (void)((numLayers + env <= 8) && "SetMaterialTevStages: error, invalid number of texture\\n");\n')],
 'a5': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
         '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
         '    (void)(numLayers + env <= 8 || numLayers == 0);\n')],
 'a6': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
         '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
         '    (void)((0 <= numLayers + env) && (numLayers + env <= 8) && "x");\n')],
 'a7': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
         '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
         '    ((0 <= numLayers) && (numLayers <= 8)) ? (void)0 : (void)0;\n')],
 'a8': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
         '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
         '    (void)(numLayers - env >= 0);\n')],
 'a9': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
         '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
         '    (void)(env <= numLayers);\n')],
 'a10': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
          '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
          '    (void)((env <= numLayers) && "x");\n')],
 'a11': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
          '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
          '    (void)((numLayers + env) && "x");\n')],
 'a12': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
          '    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n'
          '    (void)(numLayers + env <= GX_MAX_TEXCOORD - numLayers);\n')],
 'split shift, mask': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                        '    numLayers = CurScenePtr->materialArray[idx]->header >> 4;\n    numLayers &= 0xF;\n')],
 'header local s32': [('    s32 env;\n', '    s32 env;\n    s32 header;\n'),
                      ('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                       '    header = CurScenePtr->materialArray[idx]->header;\n'
                       '    numLayers = (header >> 4) & 0xF;\n')],
 'header local s32 split': [('    s32 env;\n', '    s32 env;\n    s32 header;\n'),
                            ('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                             '    header = CurScenePtr->materialArray[idx]->header;\n'
                             '    numLayers = header >> 4;\n'
                             '    numLayers &= 0xF;\n')],
 'header local s32 shifted': [('    s32 env;\n', '    s32 env;\n    s32 header;\n'),
                              ('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                               '    header = CurScenePtr->materialArray[idx]->header >> 4;\n'
                               '    numLayers = header & 0xF;\n')],
 'mod 16': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
             '    numLayers = (CurScenePtr->materialArray[idx]->header >> 4) % 16;\n')],
 'div 16 & 0xF': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                   '    numLayers = (CurScenePtr->materialArray[idx]->header / 16) & 0xF;\n')],
 's16 cast': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
               '    numLayers = ((s16)CurScenePtr->materialArray[idx]->header >> 4) & 0xF;\n')],
 's32 cast': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
               '    numLayers = ((s32)CurScenePtr->materialArray[idx]->header >> 4) & 0xF;\n')],
 'u8 cast >>4': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                  '    numLayers = (u8)CurScenePtr->materialArray[idx]->header >> 4;\n')],
 'u8 cast >>4 s8': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                     '    numLayers = (s8)(CurScenePtr->materialArray[idx]->header >> 4) & 0xF;\n')],
 '& 0xF0 >> 4': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                  '    numLayers = (CurScenePtr->materialArray[idx]->header & 0xF0) >> 4;\n')],
 'split mask, shift': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                        '    numLayers = CurScenePtr->materialArray[idx]->header & 0xF0;\n    numLayers >>= 4;\n')],
 '(&0xFF)>>4': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                 '    numLayers = (CurScenePtr->materialArray[idx]->header & 0xFF) >> 4;\n')],
 'split (&0xFF), >>4': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                         '    numLayers = CurScenePtr->materialArray[idx]->header & 0xFF;\n    numLayers >>= 4;\n')],
 'split (&0xFF), /16': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                         '    numLayers = CurScenePtr->materialArray[idx]->header & 0xFF;\n    numLayers /= 16;\n')],
 '(&0xF0)/16': [('    numLayers = MATERIAL_NUM_LAYERS(CurScenePtr->materialArray[idx]->header);\n',
                 '    numLayers = (CurScenePtr->materialArray[idx]->header & 0xF0) / 16;\n')]}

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
                                   'file',
 's16 env': "2026-12-04: 6/5 against the source's 2/0",
 'u16 env': "2026-12-04: 6/5 against the source's 2/0",
 's8 env': "2026-12-04: 6/5 against the source's 2/0",
 'char env': "2026-12-04: 6/5 against the source's 2/0",
 'bool expr u8': "2026-12-04: 91/3 against the source's 2/0",
 'bool expr s16': "2026-12-04: 91/3 against the source's 2/0",
 'bool shift': "2026-12-04: 9/5 against the source's 2/0",
 'key u32': "2026-12-04: 3/1 against the source's 2/0",
 'gt0': "2026-12-04: 22/10 against the source's 2/0",
 'u gt0': "2026-12-04: 2/0 against the source's 2/0",
 'ne0 u': "2026-12-04: 2/0 against the source's 2/0",
 'lt': "2026-12-04: 22/10 against the source's 2/0",
 'ne mask': "2026-12-04: 18/5 against the source's 2/0",
 'not eq0': "2026-12-04: 102/9 against the source's 2/0",
 'env s16s32': "2026-12-04: 91/3 against the source's 2/0",
 'env s8s32': "2026-12-04: 91/3 against the source's 2/0",
 'env u8s32': "2026-12-04: 91/3 against the source's 2/0",
 'env s16 inner': "2026-12-04: 12/6 against the source's 2/0",
 'test s16s32': "2026-12-04: 13/6 against the source's 2/0",
 'test u8': "2026-12-04: 12/5 against the source's 2/0",
 'env plus0': "2026-12-04: 2/0 against the source's 2/0",
 'env copy': "2026-12-04: 7/5 against the source's 2/0",
 'mode var': "2026-12-04: 8/3 against the source's 2/0",
 'test unmasked': "2026-12-04: 18/6 against the source's 2/0",
 'mode var test key': "2026-12-04: 8/3 against the source's 2/0",
 'helper nopad': "2026-12-04: 2/0 against the source's 2/0",
 'helper if': "2026-12-04: 191/16 against the source's 2/0",
 'helper local': "2026-12-04: 7/5 against the source's 2/0",
 'helper u32': "2026-12-04: 2/0 against the source's 2/0",
 'helper mat': "2026-12-04: 7/5 against the source's 2/0",
 'test helper': "2026-12-04: 7/5 against the source's 2/0",
 'test helper int': "2026-12-04: 7/5 against the source's 2/0",
 'shift and': "2026-12-05: 9/5 against the source's 2/0",
 'shift and ne': "2026-12-06: 2/1 against the source's 2/0",
 'andand': "2026-12-05: 91/0 against the source's 2/0",
 'div': "2026-12-05: 16/11 against the source's 2/0",
 'shift20 ne': "2026-12-05: 2/1 against the source's 2/0",
 'neq ne': "2026-12-05: 2/0 against the source's 2/0",
 'oror': "2026-12-05: 91/0 against the source's 2/0",
 'key u8 cast': "2026-12-05: 18/2 against the source's 2/0",
 'key shifts': "2026-12-05: 14/8 against the source's 2/0",
 'env shifts': "2026-12-05: 13/7 against the source's 2/0",
 'env bit 1<<20': "2026-12-05: 2/0 against the source's 2/0",
 'zero first': "2026-12-06: 2/0 against the source's 2/0",
 'env if': "2026-12-06: 92/10 against the source's 2/0",
 'env shift u32': "2026-12-06: 10/4 against the source's 2/0",
 'bit local both masks': "2026-12-16: 2/0 against the source's 2/0",
 'env bit then env != 0': "2026-12-16: 91/0 against the source's 2/0",
 'numBase holds test': "2026-12-16: 2/0 against the source's 2/0",
 'print (u8)env after numLayers': "2026-12-16: 2/0 against the source's 2/0; fakematch",
 'print (u8)env after mask': "2026-12-16: 2/0 against the source's 2/0; fakematch",
 'print !env after numLayers': "2026-12-16: 16/4 against the source's 2/0; fakematch",
 'print env / 2 after numLayers': "2026-12-16: 16/4 against the source's 2/0; fakematch",
 'print (u8)(env & numLayers)': "2026-12-16: 2/1 against the source's 2/0; fakematch",
 'print (u8)env, (u8)numLayers after mask': "2026-12-16: 29/0 against the source's 2/0; fakematch",
 'tevkey helper returns per kind': "2026-12-17: 7/5 against the source's 2/0",
 'tevkey helper, pad kept': "2026-12-17: 2/0 against the source's 2/0",
 'flags helper with mask arg': "2026-12-17: 16/6 against the source's 2/0",
 'numLayers helper by idx': "2026-12-17: 10/6 against the source's 2/0",
 'numLayers helper by idx, pad kept': "2026-12-17: 5/1 against the source's 2/0",
 'material helper by idx': "2026-12-17: 2/0 against the source's 2/0",
 'numLayers helper by mat ptr': "2026-12-17: 5/1 against the source's 2/0",
 'helper with local result, nopad': "2026-12-17: 7/5 against the source's 2/0",
 'helper u8 return, nopad': "2026-12-17: 91/3 against the source's 2/0",
 'helper on CurTevKey global, nopad': "2026-12-17: 2/0 against the source's 2/0",
 'env after numLayers, helper': "2026-12-17: 22/17 against the source's 2/0",
 'numLayers + env helper both': "2026-12-17: 5/1 against the source's 2/0",
 'void nl <= 8': "2026-12-17: 104/4 against the source's 2/0; dead conditions as stripped asserts, with the message "
                 "string as 1080's NSTAssert has it: the compares and branches stay; fakematch",
 'void 0 <= nl && nl <= 8': "2026-12-17: 95/13 against the source's 2/0; dead compares, as stripped asserts; fakematch",
 'void nl != 0': "2026-12-17: 14/4 against the source's 2/0; dead compares, as stripped asserts; fakematch",
 'void nl < 8': "2026-12-17: 46/0 against the source's 2/0; dead compares, as stripped asserts; fakematch",
 'void env + nl <= 8': "2026-12-17: 105/5 against the source's 2/0; dead compares, as stripped asserts; fakematch",
 'void (key & 7) <= nl': "2026-12-17: 85/3 against the source's 2/0; dead compares, as stripped asserts; fakematch",
 'void nl >= (key & 7)': "2026-12-17: 85/3 against the source's 2/0; dead compares, as stripped asserts; fakematch",
 'void env after env': "2026-12-17: 13/8 against the source's 2/0; dead compares, as stripped asserts; fakematch",
 'void key < 0x100 after env': "2026-12-17: 104/4 against the source's 2/0; dead compares, as stripped asserts; "
                               'fakematch',
 'void nl <= 8 before': "2026-12-17: 105/5 against the source's 2/0; dead compares, as stripped asserts; fakematch",
 'env tern TF pad4': "2026-12-17: 186/11 against the source's 2/0",
 'key tern pad4': "2026-12-17: 18/8 against the source's 2/0",
 'numLayers in if pad4': "2026-12-17: 18/10 against the source's 2/0",
 'key tern nopad': "2026-12-17: 23/13 against the source's 2/0",
 'flags_helper': "2026-12-17: 29/12 against the source's 2/0",
 'tevkey_helper': "2026-12-17: 16/6 against the source's 2/0",
 'layers_helper': "2026-12-17: 5/1 against the source's 2/0",
 'env_helper_local': "2026-12-17: 7/5 against the source's 2/0",
 'layersP': "2026-12-17: 5/1 against the source's 2/0",
 'layersI_retu8': "2026-12-17: 4/1 against the source's 2/0",
 'remat_EKML': "2026-12-17: 2/0 against the source's 2/0",
 'remat_EKML_nopad': "2026-12-17: 7/5 against the source's 2/0",
 'fresh_rewrite': "2026-12-17: 18/6 against the source's 2/0",
 'fresh_cmp_order': "2026-12-17: 3/0 against the source's 2/0",
 'local': "2026-12-17: 2/0 against the source's 2/0",
 'param_mod nopad': "2026-12-17: 2/0 against the source's 2/0",
 'split ptr nopad': "2026-12-17: 8/3 against the source's 2/0",
 'envptr': "2026-12-17: 2/0 against the source's 2/0",
 'nl+env after nl': "2026-12-17: 4/1 against the source's 2/0; fakematch",
 'env|nl after nl': "2026-12-17: 2/1 against the source's 2/0; fakematch",
 'print tex gens, GX_MAX_TEXCOORD - nl': "2026-12-17: 0/0 against the source's 2/0; dead prints of numLayers and env "
                                         'after numLayers; fakematch',
 'print nl + env, 8 - nl': "2026-12-17: 0/0 against the source's 2/0; dead prints of numLayers and env after "
                           'numLayers; fakematch',
 'print nl + env, 4 - nl': "2026-12-17: 0/0 against the source's 2/0; dead prints of numLayers and env after "
                           'numLayers; fakematch',
 'print nl + 1, 8 - nl': "2026-12-17: 0/0 against the source's 2/0; dead prints of numLayers and env after numLayers; "
                         'fakematch',
 'print nl - 1, 8 - nl': "2026-12-17: 0/0 against the source's 2/0; dead prints of numLayers and env after numLayers; "
                         'fakematch',
 'print (int)nl, 8 - nl': "2026-12-17: 0/0 against the source's 2/0; dead prints of numLayers and env after numLayers; "
                          'fakematch',
 'print nl, 8 - nl': "2026-12-17: 2/1 against the source's 2/0; dead prints of numLayers and env after numLayers; "
                     'fakematch',
 'print 8 - nl': "2026-12-17: 2/1 against the source's 2/0; dead prints of numLayers and env after numLayers; "
                 'fakematch',
 'print nl + env, 8 - nl - env': "2026-12-17: 14/4 against the source's 2/0; dead prints of numLayers and env after "
                                 'numLayers; fakematch',
 'print nl + env, 8 - (nl + env)': "2026-12-17: 14/4 against the source's 2/0; dead prints of numLayers and env after "
                                   'numLayers; fakematch',
 'print nl + env, nl - env': "2026-12-17: 0/0 against the source's 2/0; dead prints of numLayers and env after "
                             'numLayers; fakematch',
 'print nl - 1, nl - env': "2026-12-17: 0/0 against the source's 2/0; dead prints of numLayers and env after "
                           'numLayers; fakematch',
 'print nl + 1, nl >> 1': "2026-12-17: 0/0 against the source's 2/0; dead prints of numLayers and env after numLayers; "
                          'fakematch',
 'print env | nl, nl + 1': "2026-12-17: 0/0 against the source's 2/0; dead prints of numLayers and env after "
                           'numLayers; fakematch',
 'print nl, nl + env': "2026-12-17: 4/1 against the source's 2/0; dead prints of numLayers and env after numLayers; "
                       'fakematch',
 'print nl + env, nl + 1': "2026-12-17: 2/0 against the source's 2/0; dead prints of numLayers and env after "
                           'numLayers; fakematch',
 'print base, extra': "2026-12-17: 88/7 against the source's 2/0; dead prints of numLayers and env after numLayers; "
                      'fakematch',
 'print base, extra, 8 - nl': "2026-12-17: 85/6 against the source's 2/0; dead prints of numLayers and env after "
                              'numLayers; fakematch',
 'print key >> 20 after nl': "2026-12-17: 2/0 against the source's 2/0; dead prints of numLayers and env after "
                             'numLayers; fakematch',
 'print key & 0xFF, key >> 20 after nl': "2026-12-17: 2/0 against the source's 2/0; dead prints of numLayers and env "
                                         'after numLayers; fakematch',
 'empty if env after nl': "2026-12-17: 2/0 against the source's 2/0; empty ifs, dead stores and chained assignments "
                          'after numLayers',
 'empty if nl > 8 after nl': "2026-12-17: 2/0 against the source's 2/0; empty ifs, dead stores and chained assignments "
                             'after numLayers',
 'empty if env && nl > 4 after nl': "2026-12-17: 2/0 against the source's 2/0; empty ifs, dead stores and chained "
                                    'assignments after numLayers',
 'dead store ntg = nl + env': "2026-12-17: 2/0 against the source's 2/0; dead stores as a refactor leftover "
                              '(numTexGens/numStages/tex = numLayers + env etc.): the IR deletes them before the '
                              'backend',
 'dead stores ns = nl + 1, ntg = nl + env': "2026-12-17: 2/0 against the source's 2/0; empty ifs, dead stores and "
                                            'chained assignments after numLayers',
 'chain ns = ntg = nl + env': "2026-12-17: 4/1 against the source's 2/0; empty ifs, dead stores and chained "
                              'assignments after numLayers',
 'chain ns = ntg = nl': "2026-12-17: 4/1 against the source's 2/0; empty ifs, dead stores and chained assignments "
                        'after numLayers',
 'chain ns = ntg = nl + env, stage = nl': "2026-12-17: 2/0 against the source's 2/0; empty ifs, dead stores and "
                                          'chained assignments after numLayers',
 'chain ntg = nl = layers': "2026-12-17: 2/0 against the source's 2/0; empty ifs, dead stores and chained assignments "
                            'after numLayers',
 'chain ns = ntg = nl = layers': "2026-12-17: 2/0 against the source's 2/0; empty ifs, dead stores and chained "
                                 'assignments after numLayers',
 'chain ntg = (nl = layers) + env': "2026-12-17: 2/0 against the source's 2/0; empty ifs, dead stores and chained "
                                    'assignments after numLayers',
 'nl: numTexGens = 8 - nl': "2026-12-17: 2/0 against the source's 2/0; dead stores as a refactor leftover "
                            '(numTexGens/numStages/tex = numLayers + env etc.): the IR deletes them before the backend',
 'nl: numTexGens = nl - env': "2026-12-17: 2/0 against the source's 2/0; dead stores as a refactor leftover "
                              '(numTexGens/numStages/tex = numLayers + env etc.): the IR deletes them before the '
                              'backend',
 'nl: numStages = nl + env': "2026-12-17: 2/0 against the source's 2/0; dead stores as a refactor leftover "
                             '(numTexGens/numStages/tex = numLayers + env etc.): the IR deletes them before the '
                             'backend',
 'nl: numTexGens = nl + env; numStages = nl + env': "2026-12-17: 2/0 against the source's 2/0; dead stores as a "
                                                    'refactor leftover (numTexGens/numStages/tex = numLayers + env '
                                                    'etc.): the IR deletes them before the backend',
 'nl: tex = nl + env': "2026-12-17: 2/0 against the source's 2/0; dead stores as a refactor leftover "
                       '(numTexGens/numStages/tex = numLayers + env etc.): the IR deletes them before the backend',
 'nl: numTexGens = nl; numTexGens += env': "2026-12-17: 4/1 against the source's 2/0; dead stores as a refactor "
                                           'leftover (numTexGens/numStages/tex = numLayers + env etc.): the IR deletes '
                                           'them before the backend',
 'nl: numTexGens = env ? nl + 1 : nl': "2026-12-17: 7/5 against the source's 2/0; dead stores as a refactor leftover "
                                       '(numTexGens/numStages/tex = numLayers + env etc.): the IR deletes them before '
                                       'the backend',
 'nl: if env numTexGens = nl + 1': "2026-12-17: 2/0 against the source's 2/0; dead stores as a refactor leftover "
                                   '(numTexGens/numStages/tex = numLayers + env etc.): the IR deletes them before the '
                                   'backend',
 'env: numTexGens = nl + 1': "2026-12-17: 2/0 against the source's 2/0; dead stores as a refactor leftover "
                             '(numTexGens/numStages/tex = numLayers + env etc.): the IR deletes them before the '
                             'backend',
 'env: numTexGens = nl + env': "2026-12-17: 2/0 against the source's 2/0; dead stores as a refactor leftover "
                               '(numTexGens/numStages/tex = numLayers + env etc.): the IR deletes them before the '
                               'backend',
 'before nl: numTexGens = env': "2026-12-17: 2/0 against the source's 2/0; dead stores as a refactor leftover "
                                '(numTexGens/numStages/tex = numLayers + env etc.): the IR deletes them before the '
                                'backend',
 'self-inc ntg = nl - env; ntg++ in env': "2026-12-17: 4/1 against the source's 2/0; variables that only update "
                                          'themselves (numTexGens = ...; numTexGens++ later): the IR deletes the whole '
                                          'chain',
 'self-inc ntg = 8 - nl; ntg-- in env': "2026-12-17: 4/1 against the source's 2/0; variables that only update "
                                        'themselves (numTexGens = ...; numTexGens++ later): the IR deletes the whole '
                                        'chain',
 'self-inc ns = nl + env... ns++ ': "2026-12-17: 4/1 against the source's 2/0; variables that only update themselves "
                                    '(numTexGens = ...; numTexGens++ later): the IR deletes the whole chain',
 'tex = 8 - nl - env, tex-- in jetski': "2026-12-17: 4/1 against the source's 2/0; variables that only update "
                                        'themselves (numTexGens = ...; numTexGens++ later): the IR deletes the whole '
                                        'chain',
 'once: env': "2026-12-17: 7/5 against the source's 2/0; loops of one iteration in the first block: same code, frame "
              '+8 (two loop unrolling temps)',
 'once: nl': "2026-12-17: 7/5 against the source's 2/0; loops of one iteration in the first block: same code, frame +8 "
             '(two loop unrolling temps)',
 'once: env key nl': "2026-12-17: 7/5 against the source's 2/0; loops of one iteration in the first block: same code, "
                     'frame +8 (two loop unrolling temps)',
 'once: key nl': "2026-12-17: 7/5 against the source's 2/0; loops of one iteration in the first block: same code, "
                 'frame +8 (two loop unrolling temps)',
 'once: env key': "2026-12-17: 7/5 against the source's 2/0; loops of one iteration in the first block: same code, "
                  'frame +8 (two loop unrolling temps)',
 'once after: nl - i': "2026-12-17: 7/5 against the source's 2/0; loops of one iteration in the first block: same "
                       'code, frame +8 (two loop unrolling temps)',
 'once: env |= ': "2026-12-17: 96/5 against the source's 2/0; loops of one iteration in the first block: same code, "
                  'frame +8 (two loop unrolling temps)',
 'once: nl += ': "2026-12-17: 9/6 against the source's 2/0; loops of one iteration in the first block: same code, "
                 'frame +8 (two loop unrolling temps)',
 'a1': "2026-12-17: 247/16 against the source's 2/0; dead conditions as stripped asserts, with the message string as "
       "1080's NSTAssert has it: the compares and branches stay; fakematch",
 'a2': "2026-12-17: 104/4 against the source's 2/0; dead conditions as stripped asserts, with the message string as "
       "1080's NSTAssert has it: the compares and branches stay; fakematch",
 'a3': "2026-12-17: 105/5 against the source's 2/0; dead conditions as stripped asserts, with the message string as "
       "1080's NSTAssert has it: the compares and branches stay; fakematch",
 'a5': "2026-12-17: 97/17 against the source's 2/0; dead conditions as stripped asserts, with the message string as "
       "1080's NSTAssert has it: the compares and branches stay; fakematch",
 'a6': "2026-12-17: 249/19 against the source's 2/0; dead conditions as stripped asserts, with the message string as "
       "1080's NSTAssert has it: the compares and branches stay; fakematch",
 'a7': "2026-12-17: 9/6 against the source's 2/0; dead conditions as stripped asserts, with the message string as "
       "1080's NSTAssert has it: the compares and branches stay; fakematch",
 'a8': "2026-12-17: 108/5 against the source's 2/0; dead conditions as stripped asserts, with the message string as "
       "1080's NSTAssert has it: the compares and branches stay; fakematch",
 'a9': "2026-12-17: 100/9 against the source's 2/0; dead conditions as stripped asserts, with the message string as "
       "1080's NSTAssert has it: the compares and branches stay; fakematch",
 'a10': "2026-12-17: 100/9 against the source's 2/0; dead conditions as stripped asserts, with the message string as "
        "1080's NSTAssert has it: the compares and branches stay; fakematch",
 'a11': "2026-12-17: 105/5 against the source's 2/0; dead conditions as stripped asserts, with the message string as "
        "1080's NSTAssert has it: the compares and branches stay; fakematch",
 'a12': "2026-12-17: 104/4 against the source's 2/0; dead conditions as stripped asserts, with the message string as "
        "1080's NSTAssert has it: the compares and branches stay; fakematch",
 'split shift, mask': "2026-12-17: 16/6 against the source's 2/0; spellings of the layer count itself; with the mask "
                      'before the shift the srawi is the missing carry writer, and the peephole folds it into the '
                      'extrwi',
 'header local s32': "2026-12-17: 7/5 against the source's 2/0; spellings of the layer count itself; with the mask "
                     'before the shift the srawi is the missing carry writer, and the peephole folds it into the '
                     'extrwi',
 'header local s32 split': "2026-12-17: 21/11 against the source's 2/0; spellings of the layer count itself; with the "
                           'mask before the shift the srawi is the missing carry writer, and the peephole folds it '
                           'into the extrwi',
 'header local s32 shifted': "2026-12-17: 21/11 against the source's 2/0; spellings of the layer count itself; with "
                             'the mask before the shift the srawi is the missing carry writer, and the peephole folds '
                             'it into the extrwi',
 'mod 16': "2026-12-17: 20/9 against the source's 2/0; spellings of the layer count itself; with the mask before the "
           'shift the srawi is the missing carry writer, and the peephole folds it into the extrwi',
 'div 16 & 0xF': "2026-12-17: 18/7 against the source's 2/0; spellings of the layer count itself; with the mask before "
                 'the shift the srawi is the missing carry writer, and the peephole folds it into the extrwi',
 's16 cast': "2026-12-17: 3/1 against the source's 2/0; spellings of the layer count itself; with the mask before the "
             'shift the srawi is the missing carry writer, and the peephole folds it into the extrwi',
 's32 cast': "2026-12-17: 2/0 against the source's 2/0; spellings of the layer count itself; with the mask before the "
             'shift the srawi is the missing carry writer, and the peephole folds it into the extrwi',
 'u8 cast >>4': "2026-12-17: 0/0 against the source's 2/0; spellings of the layer count itself; with the mask before "
                'the shift the srawi is the missing carry writer, and the peephole folds it into the extrwi',
 'u8 cast >>4 s8': "2026-12-17: 17/6 against the source's 2/0; spellings of the layer count itself; with the mask "
                   'before the shift the srawi is the missing carry writer, and the peephole folds it into the extrwi',
 '& 0xF0 >> 4': "2026-12-17: 0/0 against the source's 2/0; spellings of the layer count itself; with the mask before "
                'the shift the srawi is the missing carry writer, and the peephole folds it into the extrwi',
 'split mask, shift': "2026-12-17: 0/0 against the source's 2/0; spellings of the layer count itself; with the mask "
                      'before the shift the srawi is the missing carry writer, and the peephole folds it into the '
                      'extrwi',
 '(&0xFF)>>4': "2026-12-17: 0/0 against the source's 2/0; spellings of the layer count itself; with the mask before "
               'the shift the srawi is the missing carry writer, and the peephole folds it into the extrwi',
 'split (&0xFF), >>4': "2026-12-17: 0/0 against the source's 2/0; spellings of the layer count itself; with the mask "
                       'before the shift the srawi is the missing carry writer, and the peephole folds it into the '
                       'extrwi',
 'split (&0xFF), /16': "2026-12-17: 17/7 against the source's 2/0; spellings of the layer count itself; with the mask "
                       'before the shift the srawi is the missing carry writer, and the peephole folds it into the '
                       'extrwi',
 '(&0xF0)/16': "2026-12-17: 17/7 against the source's 2/0; spellings of the layer count itself; with the mask before "
               'the shift the srawi is the missing carry writer, and the peephole folds it into the extrwi'}
