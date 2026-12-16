# Spellings tried on image:LoadMenuSprite, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'i=0 at top': [('void LoadMenuSprite(Sprite** sprite, char* path, s32 hudIndex) {\n    DVDChangeDir("Menus");\n',
                 'void LoadMenuSprite(Sprite** sprite, char* path, s32 hudIndex) {\n'
                 '    s32 i = 0;\n'
                 '    u32 offset;\n'
                 '\n'
                 '    DVDChangeDir("Menus");\n'),
                ('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                 '        offset = HudDataHeaderSize;\n'
                 '        for (; i < hudIndex; i++) {\n'
                 '            offset += OSRoundUp32B(HudDataFile[i + 1]);\n'
                 '        }\n'
                 '        (*sprite)->texPalette = (TEXPalettePtr)OSRoundUp32B((u8*)HudDataFile + offset);\n'
                 '        UnpackTexPalette_image((*sprite)->texPalette);\n')],
 'i=0 at top, file local': [('void LoadMenuSprite(Sprite** sprite, char* path, s32 hudIndex) {\n'
                             '    DVDChangeDir("Menus");\n',
                             'void LoadMenuSprite(Sprite** sprite, char* path, s32 hudIndex) {\n'
                             '    s32 i = 0;\n'
                             '    u32 offset;\n'
                             '    u32* file;\n'
                             '\n'
                             '    DVDChangeDir("Menus");\n'),
                            ('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                             '        offset = HudDataHeaderSize;\n'
                             '        file = HudDataFile;\n'
                             '        for (; i < hudIndex; i++) {\n'
                             '            offset += OSRoundUp32B(file[i + 1]);\n'
                             '        }\n'
                             '        (*sprite)->texPalette = (TEXPalettePtr)OSRoundUp32B((u8*)file + offset);\n'
                             '        UnpackTexPalette_image((*sprite)->texPalette);\n')],
 'returns offset, file first': [('static inline void GetHudDataPalette(TEXPalettePtr* pal, s32 index) {\n'
                                 '    int i;\n'
                                 '    u32 offset = HudDataHeaderSize;\n'
                                 '\n'
                                 '    for (i = 0; i < index; i++) {\n'
                                 '        offset += OSRoundUp32B(HudDataFile[i + 1]);\n'
                                 '    }\n'
                                 '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)HudDataFile + offset);\n'
                                 '    UnpackTexPalette_image(*pal);\n'
                                 '}',
                                 'static inline u32 GetHudDataOffset(s32 index) {\n'
                                 '    int i;\n'
                                 '    u32 offset = HudDataHeaderSize;\n'
                                 '\n'
                                 '    for (i = 0; i < index; i++) {\n'
                                 '        offset += OSRoundUp32B(HudDataFile[i + 1]);\n'
                                 '    }\n'
                                 '    return offset;\n'
                                 '}'),
                                ('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                                 '        (*sprite)->texPalette = (TEXPalettePtr)OSRoundUp32B((u8*)HudDataFile + '
                                 'GetHudDataOffset(hudIndex));\n'
                                 '        UnpackTexPalette_image((*sprite)->texPalette);\n')],
 'sprite param': [('static inline void GetHudDataPalette(TEXPalettePtr* pal, s32 index) {\n'
                   '    int i;\n'
                   '    u32 offset = HudDataHeaderSize;\n'
                   '\n'
                   '    for (i = 0; i < index; i++) {\n'
                   '        offset += OSRoundUp32B(HudDataFile[i + 1]);\n'
                   '    }\n'
                   '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)HudDataFile + offset);\n'
                   '    UnpackTexPalette_image(*pal);\n'
                   '}',
                   'static inline void GetHudDataPalette(Sprite** sprite, s32 index) {\n'
                   '    int i;\n'
                   '    u32 offset = HudDataHeaderSize;\n'
                   '\n'
                   '    for (i = 0; i < index; i++) {\n'
                   '        offset += OSRoundUp32B(HudDataFile[i + 1]);\n'
                   '    }\n'
                   '    (*sprite)->texPalette = (TEXPalettePtr)OSRoundUp32B((u8*)HudDataFile + offset);\n'
                   '    UnpackTexPalette_image((*sprite)->texPalette);\n'
                   '}'),
                  ('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                   '        GetHudDataPalette(sprite, hudIndex);\n')],
 'sprite param, sizes local': [('static inline void GetHudDataPalette(TEXPalettePtr* pal, s32 index) {\n'
                                '    int i;\n'
                                '    u32 offset = HudDataHeaderSize;\n'
                                '\n'
                                '    for (i = 0; i < index; i++) {\n'
                                '        offset += OSRoundUp32B(HudDataFile[i + 1]);\n'
                                '    }\n'
                                '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)HudDataFile + offset);\n'
                                '    UnpackTexPalette_image(*pal);\n'
                                '}',
                                'static inline void GetHudDataPalette(Sprite** sprite, s32 index) {\n'
                                '    int i;\n'
                                '    u32 offset = HudDataHeaderSize;\n'
                                '    u32* sizes = HudDataFile;\n'
                                '\n'
                                '    for (i = 0; i < index; i++) {\n'
                                '        offset += OSRoundUp32B(sizes[i + 1]);\n'
                                '    }\n'
                                '    (*sprite)->texPalette = (TEXPalettePtr)OSRoundUp32B((u8*)sizes + offset);\n'
                                '    UnpackTexPalette_image((*sprite)->texPalette);\n'
                                '}'),
                               ('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                                '        GetHudDataPalette(sprite, hudIndex);\n')],
 'caller local in the if, passed as a parameter': [('static inline void GetHudDataPalette(TEXPalettePtr* pal, s32 '
                                                    'index) {\n'
                                                    '    int i;\n'
                                                    '    u32 offset = HudDataHeaderSize;\n'
                                                    '\n'
                                                    '    for (i = 0; i < index; i++) {\n'
                                                    '        offset += OSRoundUp32B(HudDataFile[i + 1]);\n'
                                                    '    }\n'
                                                    '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)HudDataFile + '
                                                    'offset);\n'
                                                    '    UnpackTexPalette_image(*pal);\n'
                                                    '}',
                                                    'static inline void GetHudDataPalette(TEXPalettePtr* pal, u32* '
                                                    'sizes, s32 index) {\n'
                                                    '    int i;\n'
                                                    '    u32 offset = HudDataHeaderSize;\n'
                                                    '\n'
                                                    '    for (i = 0; i < index; i++) {\n'
                                                    '        offset += OSRoundUp32B(sizes[i + 1]);\n'
                                                    '    }\n'
                                                    '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)sizes + offset);\n'
                                                    '    UnpackTexPalette_image(*pal);\n'
                                                    '}'),
                                                   ('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                                                    '        u32* sizes = HudDataFile;\n'
                                                    '\n'
                                                    '        GetHudDataPalette(&(*sprite)->texPalette, sizes, '
                                                    'hudIndex);\n')],
 'caller local assigned before strcpy, passed as a parameter': [('static inline void GetHudDataPalette(TEXPalettePtr* '
                                                                 'pal, s32 index) {\n'
                                                                 '    int i;\n'
                                                                 '    u32 offset = HudDataHeaderSize;\n'
                                                                 '\n'
                                                                 '    for (i = 0; i < index; i++) {\n'
                                                                 '        offset += OSRoundUp32B(HudDataFile[i + 1]);\n'
                                                                 '    }\n'
                                                                 '    *pal = '
                                                                 '(TEXPalettePtr)OSRoundUp32B((u8*)HudDataFile + '
                                                                 'offset);\n'
                                                                 '    UnpackTexPalette_image(*pal);\n'
                                                                 '}',
                                                                 'static inline void GetHudDataPalette(TEXPalettePtr* '
                                                                 'pal, u32* sizes, s32 index) {\n'
                                                                 '    int i;\n'
                                                                 '    u32 offset = HudDataHeaderSize;\n'
                                                                 '\n'
                                                                 '    for (i = 0; i < index; i++) {\n'
                                                                 '        offset += OSRoundUp32B(sizes[i + 1]);\n'
                                                                 '    }\n'
                                                                 '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)sizes + '
                                                                 'offset);\n'
                                                                 '    UnpackTexPalette_image(*pal);\n'
                                                                 '}'),
                                                                ('void LoadMenuSprite(Sprite** sprite, char* path, s32 '
                                                                 'hudIndex) {\n'
                                                                 '    DVDChangeDir("Menus");\n'
                                                                 '    if (*sprite != NULL) {\n'
                                                                 '        FreeSprite(sprite, -1);\n'
                                                                 '    }\n'
                                                                 '    NewSprite(sprite);\n'
                                                                 '    strcpy((*sprite)->filename, path);\n',
                                                                 'void LoadMenuSprite(Sprite** sprite, char* path, s32 '
                                                                 'hudIndex) {\n'
                                                                 '    u32* sizes;\n'
                                                                 '\n'
                                                                 '    DVDChangeDir("Menus");\n'
                                                                 '    if (*sprite != NULL) {\n'
                                                                 '        FreeSprite(sprite, -1);\n'
                                                                 '    }\n'
                                                                 '    NewSprite(sprite);\n'
                                                                 '    sizes = HudDataFile;\n'
                                                                 '    strcpy((*sprite)->filename, path);\n'),
                                                                ('        GetHudDataPalette(&(*sprite)->texPalette, '
                                                                 'hudIndex);\n',
                                                                 '        GetHudDataPalette(&(*sprite)->texPalette, '
                                                                 'sizes, hudIndex);\n')],
 'common tail after the if': [('    if (hudIndex >= 0) {\n'
                               '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n'
                               '        (*sprite)->texNumDescriptors = (*sprite)->texPalette->numDescriptors;\n'
                               '    } else {\n'
                               '        TEXGetPalette_image(&(*sprite)->texPalette, path);\n'
                               '        (*sprite)->texNumDescriptors = (*sprite)->texPalette->numDescriptors;\n'
                               '    }\n',
                               '    if (hudIndex >= 0) {\n'
                               '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n'
                               '    } else {\n'
                               '        TEXGetPalette_image(&(*sprite)->texPalette, path);\n'
                               '    }\n'
                               '    (*sprite)->texNumDescriptors = (*sprite)->texPalette->numDescriptors;\n')],
 'inverted if': [('    if (hudIndex >= 0) {\n'
                  '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n'
                  '        (*sprite)->texNumDescriptors = (*sprite)->texPalette->numDescriptors;\n'
                  '    } else {\n'
                  '        TEXGetPalette_image(&(*sprite)->texPalette, path);\n'
                  '        (*sprite)->texNumDescriptors = (*sprite)->texPalette->numDescriptors;\n'
                  '    }\n',
                  '    if (hudIndex < 0) {\n'
                  '        TEXGetPalette_image(&(*sprite)->texPalette, path);\n'
                  '        (*sprite)->texNumDescriptors = (*sprite)->texPalette->numDescriptors;\n'
                  '    } else {\n'
                  '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n'
                  '        (*sprite)->texNumDescriptors = (*sprite)->texPalette->numDescriptors;\n'
                  '    }\n')],
 'caller local assigned after strcpy, passed as a parameter': [('static inline void GetHudDataPalette(TEXPalettePtr* '
                                                                'pal, s32 index) {\n'
                                                                '    int i;\n'
                                                                '    u32 offset = HudDataHeaderSize;\n'
                                                                '\n'
                                                                '    for (i = 0; i < index; i++) {\n'
                                                                '        offset += OSRoundUp32B(HudDataFile[i + 1]);\n'
                                                                '    }\n'
                                                                '    *pal = '
                                                                '(TEXPalettePtr)OSRoundUp32B((u8*)HudDataFile + '
                                                                'offset);\n'
                                                                '    UnpackTexPalette_image(*pal);\n'
                                                                '}',
                                                                'static inline void GetHudDataPalette(TEXPalettePtr* '
                                                                'pal, u32* sizes, s32 index) {\n'
                                                                '    int i;\n'
                                                                '    u32 offset = HudDataHeaderSize;\n'
                                                                '\n'
                                                                '    for (i = 0; i < index; i++) {\n'
                                                                '        offset += OSRoundUp32B(sizes[i + 1]);\n'
                                                                '    }\n'
                                                                '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)sizes + '
                                                                'offset);\n'
                                                                '    UnpackTexPalette_image(*pal);\n'
                                                                '}'),
                                                               ('void LoadMenuSprite(Sprite** sprite, char* path, s32 '
                                                                'hudIndex) {\n'
                                                                '    DVDChangeDir("Menus");\n'
                                                                '    if (*sprite != NULL) {\n'
                                                                '        FreeSprite(sprite, -1);\n'
                                                                '    }\n'
                                                                '    NewSprite(sprite);\n'
                                                                '    strcpy((*sprite)->filename, path);\n',
                                                                'void LoadMenuSprite(Sprite** sprite, char* path, s32 '
                                                                'hudIndex) {\n'
                                                                '    u32* sizes;\n'
                                                                '\n'
                                                                '    DVDChangeDir("Menus");\n'
                                                                '    if (*sprite != NULL) {\n'
                                                                '        FreeSprite(sprite, -1);\n'
                                                                '    }\n'
                                                                '    NewSprite(sprite);\n'
                                                                '    strcpy((*sprite)->filename, path);\n'
                                                                '    sizes = HudDataFile;\n'),
                                                               ('        GetHudDataPalette(&(*sprite)->texPalette, '
                                                                'hudIndex);\n',
                                                                '        GetHudDataPalette(&(*sprite)->texPalette, '
                                                                'sizes, hudIndex);\n')],
 'caller local assigned before NewSprite, passed as a parameter': [('static inline void '
                                                                    'GetHudDataPalette(TEXPalettePtr* pal, s32 index) '
                                                                    '{\n'
                                                                    '    int i;\n'
                                                                    '    u32 offset = HudDataHeaderSize;\n'
                                                                    '\n'
                                                                    '    for (i = 0; i < index; i++) {\n'
                                                                    '        offset += OSRoundUp32B(HudDataFile[i + '
                                                                    '1]);\n'
                                                                    '    }\n'
                                                                    '    *pal = '
                                                                    '(TEXPalettePtr)OSRoundUp32B((u8*)HudDataFile + '
                                                                    'offset);\n'
                                                                    '    UnpackTexPalette_image(*pal);\n'
                                                                    '}',
                                                                    'static inline void '
                                                                    'GetHudDataPalette(TEXPalettePtr* pal, u32* sizes, '
                                                                    's32 index) {\n'
                                                                    '    int i;\n'
                                                                    '    u32 offset = HudDataHeaderSize;\n'
                                                                    '\n'
                                                                    '    for (i = 0; i < index; i++) {\n'
                                                                    '        offset += OSRoundUp32B(sizes[i + 1]);\n'
                                                                    '    }\n'
                                                                    '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)sizes '
                                                                    '+ offset);\n'
                                                                    '    UnpackTexPalette_image(*pal);\n'
                                                                    '}'),
                                                                   ('void LoadMenuSprite(Sprite** sprite, char* path, '
                                                                    's32 hudIndex) {\n'
                                                                    '    DVDChangeDir("Menus");\n'
                                                                    '    if (*sprite != NULL) {\n'
                                                                    '        FreeSprite(sprite, -1);\n'
                                                                    '    }\n'
                                                                    '    NewSprite(sprite);\n'
                                                                    '    strcpy((*sprite)->filename, path);\n',
                                                                    'void LoadMenuSprite(Sprite** sprite, char* path, '
                                                                    's32 hudIndex) {\n'
                                                                    '    u32* sizes;\n'
                                                                    '\n'
                                                                    '    DVDChangeDir("Menus");\n'
                                                                    '    if (*sprite != NULL) {\n'
                                                                    '        FreeSprite(sprite, -1);\n'
                                                                    '    }\n'
                                                                    '    sizes = HudDataFile;\n'
                                                                    '    NewSprite(sprite);\n'
                                                                    '    strcpy((*sprite)->filename, path);\n'),
                                                                   ('        GetHudDataPalette(&(*sprite)->texPalette, '
                                                                    'hudIndex);\n',
                                                                    '        GetHudDataPalette(&(*sprite)->texPalette, '
                                                                    'sizes, hudIndex);\n')],
 'size local in loop': [('    int i;\n    u32 offset = HudDataHeaderSize;\n',
                         '    int i;\n    u32 offset = HudDataHeaderSize;\n    u32 size;\n'),
                        ('    for (i = 0; i < index; i++) {\n'
                         '        offset += OSRoundUp32B(HudDataFile[i + 1]);\n'
                         '    }\n'
                         '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)HudDataFile + offset);',
                         '    for (i = 0; i < index; i++) {\n'
                         '        size = HudDataFile[i + 1];\n'
                         '        offset += OSRoundUp32B(size);\n'
                         '    }\n'
                         '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)HudDataFile + offset);')],
 'size local in loop, sizes local': [('    int i;\n    u32 offset = HudDataHeaderSize;\n',
                                      '    int i;\n'
                                      '    u32 offset = HudDataHeaderSize;\n'
                                      '    u32* sizes = HudDataFile;\n'
                                      '    u32 size;\n'),
                                     ('    for (i = 0; i < index; i++) {\n'
                                      '        offset += OSRoundUp32B(HudDataFile[i + 1]);\n'
                                      '    }\n'
                                      '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)HudDataFile + offset);',
                                      '    for (i = 0; i < index; i++) {\n'
                                      '        size = sizes[i + 1];\n'
                                      '        offset += OSRoundUp32B(size);\n'
                                      '    }\n'
                                      '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)sizes + offset);')],
 'rounded size local in loop, sizes local': [('    int i;\n    u32 offset = HudDataHeaderSize;\n',
                                              '    int i;\n'
                                              '    u32 offset = HudDataHeaderSize;\n'
                                              '    u32* sizes = HudDataFile;\n'
                                              '    u32 size;\n'),
                                             ('    for (i = 0; i < index; i++) {\n'
                                              '        offset += OSRoundUp32B(HudDataFile[i + 1]);\n'
                                              '    }\n'
                                              '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)HudDataFile + offset);',
                                              '    for (i = 0; i < index; i++) {\n'
                                              '        size = OSRoundUp32B(sizes[i + 1]);\n'
                                              '        offset += size;\n'
                                              '    }\n'
                                              '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)sizes + offset);')],
 'rounded size local in loop': [('    int i;\n    u32 offset = HudDataHeaderSize;\n',
                                 '    int i;\n    u32 offset = HudDataHeaderSize;\n    u32 size;\n'),
                                ('    for (i = 0; i < index; i++) {\n'
                                 '        offset += OSRoundUp32B(HudDataFile[i + 1]);\n'
                                 '    }\n'
                                 '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)HudDataFile + offset);',
                                 '    for (i = 0; i < index; i++) {\n'
                                 '        size = OSRoundUp32B(HudDataFile[i + 1]);\n'
                                 '        offset += size;\n'
                                 '    }\n'
                                 '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)HudDataFile + offset);')],
 'block-scoped size, sizes local': [('    int i;\n    u32 offset = HudDataHeaderSize;\n',
                                     '    int i;\n'
                                     '    u32 offset = HudDataHeaderSize;\n'
                                     '    u32* sizes = HudDataFile;\n'),
                                    ('    for (i = 0; i < index; i++) {\n'
                                     '        offset += OSRoundUp32B(HudDataFile[i + 1]);\n'
                                     '    }\n'
                                     '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)HudDataFile + offset);',
                                     '    for (i = 0; i < index; i++) {\n'
                                     '        u32 size = sizes[i + 1];\n'
                                     '        offset += OSRoundUp32B(size);\n'
                                     '    }\n'
                                     '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)sizes + offset);')],
 'sizes local': [('    int i;\n    u32 offset = HudDataHeaderSize;\n',
                  '    int i;\n    u32 offset = HudDataHeaderSize;\n    u32* sizes = HudDataFile;\n'),
                 ('    for (i = 0; i < index; i++) {\n'
                  '        offset += OSRoundUp32B(HudDataFile[i + 1]);\n'
                  '    }\n'
                  '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)HudDataFile + offset);',
                  '    for (i = 0; i < index; i++) {\n'
                  '        offset += OSRoundUp32B(sizes[i + 1]);\n'
                  '    }\n'
                  '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)sizes + offset);')],
 'fresh rewrite (u32* file local in the helper)': [('void LoadMenuSprite(Sprite** sprite, char* path, s32 hudIndex) {\n'
                                                    '    DVDChangeDir("Menus");\n'
                                                    '    if (*sprite != NULL) {\n'
                                                    '        FreeSprite(sprite, -1);\n'
                                                    '    }\n'
                                                    '    NewSprite(sprite);\n'
                                                    '    strcpy((*sprite)->filename, path);\n'
                                                    '    if (hudIndex >= 0) {\n'
                                                    '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n'
                                                    '        (*sprite)->texNumDescriptors = '
                                                    '(*sprite)->texPalette->numDescriptors;\n'
                                                    '    } else {\n'
                                                    '        TEXGetPalette_image(&(*sprite)->texPalette, path);\n'
                                                    '        (*sprite)->texNumDescriptors = '
                                                    '(*sprite)->texPalette->numDescriptors;\n'
                                                    '    }\n'
                                                    '    DVDChangeDir("..");\n'
                                                    '}\n',
                                                    'void LoadMenuSprite(Sprite** sprite, char* path, s32 hudIndex) {\n'
                                                    '    DVDChangeDir("Menus");\n'
                                                    '    if (*sprite != NULL) {\n'
                                                    '        FreeSprite(sprite, -1);\n'
                                                    '    }\n'
                                                    '    NewSprite(sprite);\n'
                                                    '    strcpy((*sprite)->filename, path);\n'
                                                    '    if (hudIndex >= 0) {\n'
                                                    '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n'
                                                    '        (*sprite)->texNumDescriptors = '
                                                    '(*sprite)->texPalette->numDescriptors;\n'
                                                    '    } else {\n'
                                                    '        TEXGetPalette_image(&(*sprite)->texPalette, path);\n'
                                                    '        (*sprite)->texNumDescriptors = '
                                                    '(*sprite)->texPalette->numDescriptors;\n'
                                                    '    }\n'
                                                    '    DVDChangeDir("..");\n'
                                                    '}\n'),
                                                   ('// The files of HudData are 32-byte aligned, after the header\n'
                                                    'static inline void GetHudDataPalette(TEXPalettePtr* pal, s32 '
                                                    'index) {\n'
                                                    '    int i;\n'
                                                    '    u32 offset = HudDataHeaderSize;\n'
                                                    '\n'
                                                    '    for (i = 0; i < index; i++) {\n'
                                                    '        offset += OSRoundUp32B(HudDataFile[i + 1]);\n'
                                                    '    }\n'
                                                    '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)HudDataFile + '
                                                    'offset);\n'
                                                    '    UnpackTexPalette_image(*pal);\n'
                                                    '}\n'
                                                    '\n',
                                                    '// The TPL of file index in the HudData file, which is already in '
                                                    'memory\n'
                                                    '// fabricated\n'
                                                    'static inline void GetHudDataPalette(TEXPalettePtr* pal, s32 '
                                                    'index) {\n'
                                                    '    int i;\n'
                                                    '    s32 offset = HudDataHeaderSize;\n'
                                                    '    u32* file = HudDataFile;\n'
                                                    '\n'
                                                    '    for (i = 0; i < index; i++) {\n'
                                                    '        offset += OSRoundUp32B(file[i + 1]);\n'
                                                    '    }\n'
                                                    '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)file + offset);\n'
                                                    '    UnpackTexPalette_image(*pal);\n'
                                                    '}\n'
                                                    '\n')],
 'size += 31; size &= ~31 (one web per copy)': [('        size = file[i + 1];\n'
                                                 '        size = OSRoundUp32B(size);\n'
                                                 '        offset += size;\n',
                                                 '        size = file[i + 1];\n'
                                                 '        size += 31;\n'
                                                 '        size &= ~31;\n'
                                                 '        offset += size;\n')],
 'final address from HudDataFile (file becomes a CSE temp)': [('OSRoundUp32B((u8*)file + offset)',
                                                               'OSRoundUp32B((u8*)HudDataFile + offset)')],
 'no file local': [('    u32* file = HudDataFile;\n', ''),
                   ('size = file[i + 1];', 'size = HudDataFile[i + 1];'),
                   ('(u8*)file + offset', '(u8*)HudDataFile + offset')],
 'file = HudDataFile + 1': [('    u32* file = HudDataFile;\n', '    u32* file = HudDataFile + 1;\n'),
                            ('size = file[i + 1];', 'size = file[i];'),
                            ('(u8*)file + offset', '(u8*)HudDataFile + offset')],
 'raw size, rounded in the add (propagated before unrolling)': [('        size = file[i + 1];\n'
                                                                 '        size = OSRoundUp32B(size);\n'
                                                                 '        offset += size;\n',
                                                                 '        size = file[i + 1];\n'
                                                                 '        offset += OSRoundUp32B(size);\n')],
 'size = file[i + 1] + 31; size &= ~31': [('        size = file[i + 1];\n'
                                           '        size = OSRoundUp32B(size);\n'
                                           '        offset += size;\n',
                                           '        size = file[i + 1] + 31;\n'
                                           '        size &= ~31;\n'
                                           '        offset += size;\n')],
 'size += 31; offset += size & ~31': [('        size = file[i + 1];\n'
                                       '        size = OSRoundUp32B(size);\n'
                                       '        offset += size;\n',
                                       '        size = file[i + 1];\n'
                                       '        size += 31;\n'
                                       '        offset += size & ~31;\n')],
 'offset += size = OSRoundUp32B(size)': [('        size = file[i + 1];\n'
                                          '        size = OSRoundUp32B(size);\n'
                                          '        offset += size;\n',
                                          '        size = file[i + 1];\n'
                                          '        offset += size = OSRoundUp32B(size);\n')],
 'i++ between read and add': [('    for (i = 0; i < index; i++) {\n'
                               '        size = file[i + 1];\n'
                               '        size = OSRoundUp32B(size);\n'
                               '        offset += size;\n'
                               '    }\n',
                               '    for (i = 0; i < index;) {\n'
                               '        size = file[i + 1];\n'
                               '        i++;\n'
                               '        offset += OSRoundUp32B(size);\n'
                               '    }\n')],
 'pre-increment read': [('    for (i = 0; i < index; i++) {\n'
                         '        size = file[i + 1];\n'
                         '        size = OSRoundUp32B(size);\n'
                         '        offset += size;\n'
                         '    }\n',
                         '    for (i = 0; i < index;) {\n'
                         '        size = file[++i];\n'
                         '        offset += OSRoundUp32B(size);\n'
                         '    }\n')],
 'add in the for increment': [('    for (i = 0; i < index; i++) {\n'
                               '        size = file[i + 1];\n'
                               '        size = OSRoundUp32B(size);\n'
                               '        offset += size;\n'
                               '    }\n',
                               '    for (i = 0; i < index; i++, offset += OSRoundUp32B(size)) {\n'
                               '        size = file[i + 1];\n'
                               '    }\n')],
 'dead print of size and HudDataNumFiles': [('#include <wr/wrStatus.h>\n',
                                             '#include <wr/wrStatus.h>\n#include <wr/debugprint.h>\n'),
                                            ('        size = file[i + 1];\n'
                                             '        size = OSRoundUp32B(size);\n'
                                             '        offset += size;\n',
                                             '        size = file[i + 1];\n'
                                             '        DEBUG_PRINT("%d/%d %d\\n", i, HudDataNumFiles, size);\n'
                                             '        offset += OSRoundUp32B(size);\n')],
 'dead print of HudDataHeaderSize': [('#include <wr/wrStatus.h>\n',
                                      '#include <wr/wrStatus.h>\n#include <wr/debugprint.h>\n'),
                                     ('    u32 size;\n\n    for',
                                      '    u32 size;\n\n    DEBUG_PRINT("%d\\n", HudDataHeaderSize);\n    for')],
 'pad print without the pad local': [('        size = file[i + 1];\n'
                                      '        rounded = OSRoundUp32B(size);\n'
                                      '        pad = rounded - size;\n'
                                      '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                                      '        offset += rounded;\n',
                                      '        size = file[i + 1];\n'
                                      '        rounded = OSRoundUp32B(size);\n'
                                      '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, rounded - '
                                      'size);\n'
                                      '        offset += rounded;\n')],
 'pad after the add': [('        size = file[i + 1];\n'
                        '        rounded = OSRoundUp32B(size);\n'
                        '        pad = rounded - size;\n'
                        '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                        '        offset += rounded;\n',
                        '        size = file[i + 1];\n'
                        '        rounded = OSRoundUp32B(size);\n'
                        '        offset += rounded;\n'
                        '        pad = rounded - size;\n'
                        '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n')],
 'file as a parameter': [('static inline void GetHudDataPalette(TEXPalettePtr* pal, s32 index) {\n'
                          '    int i;\n'
                          '    u32 offset = HudDataHeaderSize;\n'
                          '    u32* file = HudDataFile;\n'
                          '    u32 size;\n'
                          '    u32 rounded;\n'
                          '    u32 pad;\n',
                          'static inline void GetHudDataPalette(TEXPalettePtr* pal, u32* file, s32 index) {\n'
                          '    int i;\n'
                          '    u32 offset = HudDataHeaderSize;\n'
                          '    u32 size;\n'
                          '    u32 rounded;\n'
                          '    u32 pad;\n'),
                         ('GetHudDataPalette(&(*sprite)->texPalette, hudIndex);',
                          'GetHudDataPalette(&(*sprite)->texPalette, HudDataFile, hudIndex);')],
 'offset as a parameter': [('static inline void GetHudDataPalette(TEXPalettePtr* pal, s32 index) {\n'
                            '    int i;\n'
                            '    u32 offset = HudDataHeaderSize;\n'
                            '    u32* file = HudDataFile;\n'
                            '    u32 size;\n'
                            '    u32 rounded;\n'
                            '    u32 pad;\n',
                            'static inline void GetHudDataPalette(TEXPalettePtr* pal, s32 index, u32 offset) {\n'
                            '    int i;\n'
                            '    u32* file = HudDataFile;\n'
                            '    u32 size;\n'
                            '    u32 rounded;\n'
                            '    u32 pad;\n'),
                           ('GetHudDataPalette(&(*sprite)->texPalette, hudIndex);',
                            'GetHudDataPalette(&(*sprite)->texPalette, hudIndex, HudDataHeaderSize);')],
 'file declared before offset': [('    int i;\n'
                                  '    u32 offset = HudDataHeaderSize;\n'
                                  '    u32* file = HudDataFile;\n'
                                  '    u32 size;\n'
                                  '    u32 rounded;\n'
                                  '    u32 pad;\n',
                                  '    int i;\n'
                                  '    u32* file = HudDataFile;\n'
                                  '    u32 offset = HudDataHeaderSize;\n'
                                  '    u32 size;\n'
                                  '    u32 rounded;\n'
                                  '    u32 pad;\n')],
 'palette pointer as a local of the caller': [('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                                               '        TEXPalettePtr* pal = &(*sprite)->texPalette;\n'
                                               '\n'
                                               '        GetHudDataPalette(pal, hudIndex);\n')],
 'Sprite** parameter': [('static inline void GetHudDataPalette(TEXPalettePtr* pal, s32 index) {\n',
                         'static inline void GetHudDataPalette(Sprite** sprite, s32 index) {\n'),
                        ('    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)file + offset);\n'
                         '    UnpackTexPalette_image(*pal);\n',
                         '    (*sprite)->texPalette = (TEXPalettePtr)OSRoundUp32B((u8*)file + offset);\n'
                         '    UnpackTexPalette_image((*sprite)->texPalette);\n'),
                        ('GetHudDataPalette(&(*sprite)->texPalette, hudIndex);',
                         'GetHudDataPalette(sprite, hudIndex);')],
 'size and rounded initialised to 0': [('    u32 size;\n    u32 rounded;\n',
                                        '    u32 size = 0;\n    u32 rounded = 0;\n')],
 'rounded reused for the final address': [('    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)file + offset);\n',
                                           '    rounded = OSRoundUp32B((u32)file + offset);\n'
                                           '    *pal = (TEXPalettePtr)rounded;\n')],
 'no pad (size and rounded locals)': [('        size = file[i + 1];\n'
                                       '        rounded = OSRoundUp32B(size);\n'
                                       '        pad = rounded - size;\n'
                                       '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                                       '        offset += rounded;\n',
                                       '        size = file[i + 1];\n'
                                       '        rounded = OSRoundUp32B(size);\n'
                                       '        offset += rounded;\n')],
 'size rounded in place with pad': [('        size = file[i + 1];\n'
                                     '        rounded = OSRoundUp32B(size);\n'
                                     '        pad = rounded - size;\n'
                                     '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                                     '        offset += rounded;\n',
                                     '        size = file[i + 1];\n'
                                     '        pad = size;\n'
                                     '        size = OSRoundUp32B(size);\n'
                                     '        offset += size;\n')],
 'pad with size read once (offset += OSRoundUp32B(size))': [('        size = file[i + 1];\n'
                                                             '        rounded = OSRoundUp32B(size);\n'
                                                             '        pad = rounded - size;\n'
                                                             '        DEBUG_PRINT("file %d: size %d, padding %d\\n", '
                                                             'i, size, pad);\n'
                                                             '        offset += rounded;\n',
                                                             '        size = file[i + 1];\n'
                                                             '        pad = size;\n'
                                                             '        offset += OSRoundUp32B(size);\n')],
 'inits as statements with file first': [('    int i;\n'
                                          '    u32 offset = HudDataHeaderSize;\n'
                                          '    u32* file = HudDataFile;\n'
                                          '    u32 size;\n'
                                          '    u32 rounded;\n'
                                          '    u32 pad;\n',
                                          '    int i;\n'
                                          '    u32 offset;\n'
                                          '    u32* file;\n'
                                          '    u32 size;\n'
                                          '    u32 rounded;\n'
                                          '    u32 pad;\n'
                                          '\n'
                                          '    file = HudDataFile;\n'
                                          '    offset = HudDataHeaderSize;\n')],
 'before bare FH': [('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                     '        DEBUG_PRINT("hud data %p, header %d\\n", HudDataFile, HudDataHeaderSize);\n'
                     '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n')],
 'before bare H': [('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                    '        DEBUG_PRINT("header %d\\n", HudDataHeaderSize);\n'
                    '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n')],
 'before num, H': [('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                    '        DEBUG_PRINT("hud file %d of %d, header %d\\n", hudIndex, HudDataFile[0], '
                    '(int)HudDataHeaderSize);\n'
                    '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n')],
 'before H, num': [('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                    '        DEBUG_PRINT("header %d, hud file %d of %d\\n", (int)HudDataHeaderSize, hudIndex, '
                    'HudDataFile[0]);\n'
                    '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n')],
 'before path, F, H': [('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                        '        DEBUG_PRINT("%s: hud data %p + %d\\n", path, (void*)HudDataFile, '
                        '(int)HudDataHeaderSize);\n'
                        '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n')],
 'before F+H': [('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                 '        DEBUG_PRINT("hud files at %p\\n", (u8*)HudDataFile + HudDataHeaderSize);\n'
                 '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n')],
 'before H+F': [('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                 '        DEBUG_PRINT("hud files at %p\\n", HudDataHeaderSize + (u8*)HudDataFile);\n'
                 '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n')],
 'before idx, F+H': [('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                      '        DEBUG_PRINT("hud file %d, files at %p\\n", hudIndex, (u8*)HudDataFile + '
                      'HudDataHeaderSize);\n'
                      '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n')],
 'FH B2 pad from round then size rounded': [('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                                             '        DEBUG_PRINT("hud files at %p\\n", (u8*)HudDataFile + '
                                             'HudDataHeaderSize);\n'
                                             '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n'),
                                            ('    u32 rounded;\n', ''),
                                            ('        size = file[i + 1];\n'
                                             '        rounded = OSRoundUp32B(size);\n'
                                             '        pad = rounded - size;\n'
                                             '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                                             '        offset += rounded;\n',
                                             '        size = file[i + 1];\n'
                                             '        pad = OSRoundUp32B(size) - size;\n'
                                             '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                                             '        size = OSRoundUp32B(size);\n'
                                             '        offset += size;\n')],
 'B2 pad from round then size rounded': [('    u32 rounded;\n', ''),
                                         ('        size = file[i + 1];\n'
                                          '        rounded = OSRoundUp32B(size);\n'
                                          '        pad = rounded - size;\n'
                                          '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                                          '        offset += rounded;\n',
                                          '        size = file[i + 1];\n'
                                          '        pad = OSRoundUp32B(size) - size;\n'
                                          '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                                          '        size = OSRoundUp32B(size);\n'
                                          '        offset += size;\n')],
 'FH B3 pad=size, size rounded, pad=size-pad': [('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                                                 '        DEBUG_PRINT("hud files at %p\\n", (u8*)HudDataFile + '
                                                 'HudDataHeaderSize);\n'
                                                 '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n'),
                                                ('    u32 rounded;\n', ''),
                                                ('        size = file[i + 1];\n'
                                                 '        rounded = OSRoundUp32B(size);\n'
                                                 '        pad = rounded - size;\n'
                                                 '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, '
                                                 'pad);\n'
                                                 '        offset += rounded;\n',
                                                 '        size = file[i + 1];\n'
                                                 '        pad = size;\n'
                                                 '        size = OSRoundUp32B(size);\n'
                                                 '        pad = size - pad;\n'
                                                 '        DEBUG_PRINT("file %d: padding %d\\n", i, pad);\n'
                                                 '        offset += size;\n')],
 'B3 pad=size, size rounded, pad=size-pad': [('    u32 rounded;\n', ''),
                                             ('        size = file[i + 1];\n'
                                              '        rounded = OSRoundUp32B(size);\n'
                                              '        pad = rounded - size;\n'
                                              '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                                              '        offset += rounded;\n',
                                              '        size = file[i + 1];\n'
                                              '        pad = size;\n'
                                              '        size = OSRoundUp32B(size);\n'
                                              '        pad = size - pad;\n'
                                              '        DEBUG_PRINT("file %d: padding %d\\n", i, pad);\n'
                                              '        offset += size;\n')],
 'FH B4 pad=size, size rounded': [('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                                   '        DEBUG_PRINT("hud files at %p\\n", (u8*)HudDataFile + HudDataHeaderSize);\n'
                                   '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n'),
                                  ('    u32 rounded;\n', ''),
                                  ('        size = file[i + 1];\n'
                                   '        rounded = OSRoundUp32B(size);\n'
                                   '        pad = rounded - size;\n'
                                   '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                                   '        offset += rounded;\n',
                                   '        size = file[i + 1];\n'
                                   '        pad = size;\n'
                                   '        size = OSRoundUp32B(size);\n'
                                   '        offset += size;\n')],
 'B4 pad=size, size rounded': [('    u32 rounded;\n', ''),
                               ('        size = file[i + 1];\n'
                                '        rounded = OSRoundUp32B(size);\n'
                                '        pad = rounded - size;\n'
                                '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                                '        offset += rounded;\n',
                                '        size = file[i + 1];\n'
                                '        pad = size;\n'
                                '        size = OSRoundUp32B(size);\n'
                                '        offset += size;\n')],
 'FH B5 pad=size, size rounded, print': [('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                                          '        DEBUG_PRINT("hud files at %p\\n", (u8*)HudDataFile + '
                                          'HudDataHeaderSize);\n'
                                          '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n'),
                                         ('    u32 rounded;\n', ''),
                                         ('        size = file[i + 1];\n'
                                          '        rounded = OSRoundUp32B(size);\n'
                                          '        pad = rounded - size;\n'
                                          '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                                          '        offset += rounded;\n',
                                          '        size = file[i + 1];\n'
                                          '        pad = size;\n'
                                          '        size = OSRoundUp32B(size);\n'
                                          '        DEBUG_PRINT("file %d: size %d, rounded %d\\n", i, pad, size);\n'
                                          '        offset += size;\n')],
 'B5 pad=size, size rounded, print': [('    u32 rounded;\n', ''),
                                      ('        size = file[i + 1];\n'
                                       '        rounded = OSRoundUp32B(size);\n'
                                       '        pad = rounded - size;\n'
                                       '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                                       '        offset += rounded;\n',
                                       '        size = file[i + 1];\n'
                                       '        pad = size;\n'
                                       '        size = OSRoundUp32B(size);\n'
                                       '        DEBUG_PRINT("file %d: size %d, rounded %d\\n", i, pad, size);\n'
                                       '        offset += size;\n')],
 'FH B6 rounded holds size first': [('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                                     '        DEBUG_PRINT("hud files at %p\\n", (u8*)HudDataFile + '
                                     'HudDataHeaderSize);\n'
                                     '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n'),
                                    ('        size = file[i + 1];\n'
                                     '        rounded = OSRoundUp32B(size);\n'
                                     '        pad = rounded - size;\n'
                                     '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                                     '        offset += rounded;\n',
                                     '        size = file[i + 1];\n'
                                     '        rounded = size;\n'
                                     '        rounded = OSRoundUp32B(rounded);\n'
                                     '        pad = rounded - size;\n'
                                     '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                                     '        offset += rounded;\n')],
 'B6 rounded holds size first': [('        size = file[i + 1];\n'
                                  '        rounded = OSRoundUp32B(size);\n'
                                  '        pad = rounded - size;\n'
                                  '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                                  '        offset += rounded;\n',
                                  '        size = file[i + 1];\n'
                                  '        rounded = size;\n'
                                  '        rounded = OSRoundUp32B(rounded);\n'
                                  '        pad = rounded - size;\n'
                                  '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                                  '        offset += rounded;\n')],
 'FH B7 size rounded, pad after': [('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                                    '        DEBUG_PRINT("hud files at %p\\n", (u8*)HudDataFile + HudDataHeaderSize);\n'
                                    '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n'),
                                   ('    u32 rounded;\n', ''),
                                   ('        size = file[i + 1];\n'
                                    '        rounded = OSRoundUp32B(size);\n'
                                    '        pad = rounded - size;\n'
                                    '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                                    '        offset += rounded;\n',
                                    '        size = file[i + 1];\n'
                                    '        pad = size;\n'
                                    '        size = OSRoundUp32B(size);\n'
                                    '        pad = size - pad;\n'
                                    '        offset += size;\n')],
 'B7 size rounded, pad after': [('    u32 rounded;\n', ''),
                                ('        size = file[i + 1];\n'
                                 '        rounded = OSRoundUp32B(size);\n'
                                 '        pad = rounded - size;\n'
                                 '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                                 '        offset += rounded;\n',
                                 '        size = file[i + 1];\n'
                                 '        pad = size;\n'
                                 '        size = OSRoundUp32B(size);\n'
                                 '        pad = size - pad;\n'
                                 '        offset += size;\n')],
 'pr round': [('        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n',
               '        DEBUG_PRINT("file %d: size %d, padding %d, rounded %d\\n", i, size, pad, '
               'OSRoundUp32B(size));\n')],
 'FH pr round': [('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                  '        DEBUG_PRINT("hud files at %p\\n", (u8*)HudDataFile + HudDataHeaderSize);\n'
                  '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n'),
                 ('        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n',
                  '        DEBUG_PRINT("file %d: size %d, padding %d, rounded %d\\n", i, size, pad, '
                  'OSRoundUp32B(size));\n')],
 'pr round only': [('        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n',
                    '        DEBUG_PRINT("file %d: size %d, rounded %d\\n", i, size, OSRoundUp32B(size));\n')],
 'FH pr round only': [('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                       '        DEBUG_PRINT("hud files at %p\\n", (u8*)HudDataFile + HudDataHeaderSize);\n'
                       '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n'),
                      ('        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n',
                       '        DEBUG_PRINT("file %d: size %d, rounded %d\\n", i, size, OSRoundUp32B(size));\n')],
 'pr pad expr': [('        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n',
                  '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, OSRoundUp32B(size) - size);\n')],
 'FH pr pad expr': [('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                     '        DEBUG_PRINT("hud files at %p\\n", (u8*)HudDataFile + HudDataHeaderSize);\n'
                     '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n'),
                    ('        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n',
                     '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, OSRoundUp32B(size) - size);\n')],
 'pr size+31': [('        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n',
                 '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, (size + 31) - size);\n')],
 'FH pr size+31': [('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                    '        DEBUG_PRINT("hud files at %p\\n", (u8*)HudDataFile + HudDataHeaderSize);\n'
                    '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n'),
                   ('        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n',
                    '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, (size + 31) - size);\n')],
 'pr offset': [('        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n',
                '        DEBUG_PRINT("file %d: size %d, padding %d, offset %d\\n", i, size, pad, offset + '
                'rounded);\n')],
 'FH pr offset': [('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                   '        DEBUG_PRINT("hud files at %p\\n", (u8*)HudDataFile + HudDataHeaderSize);\n'
                   '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n'),
                  ('        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n',
                   '        DEBUG_PRINT("file %d: size %d, padding %d, offset %d\\n", i, size, pad, offset + '
                   'rounded);\n')],
 'rounded for final address': [('    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)file + offset);\n',
                                '    rounded = OSRoundUp32B((u8*)file + offset);\n'
                                '    *pal = (TEXPalettePtr)rounded;\n')],
 'FH rounded for final address': [('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                                   '        DEBUG_PRINT("hud files at %p\\n", (u8*)HudDataFile + HudDataHeaderSize);\n'
                                   '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n'),
                                  ('    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)file + offset);\n',
                                   '    rounded = OSRoundUp32B((u8*)file + offset);\n'
                                   '    *pal = (TEXPalettePtr)rounded;\n')],
 'rounded init header, offset from it': [('    u32 offset = HudDataHeaderSize;\n', '    u32 offset;\n'),
                                         ('    u32 pad;\n\n    for (i = 0; i < index; i++) {\n',
                                          '    u32 pad;\n'
                                          '\n'
                                          '    rounded = HudDataHeaderSize;\n'
                                          '    offset = rounded;\n'
                                          '    for (i = 0; i < index; i++) {\n')],
 'FH rounded init header, offset from it': [('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                                             '        DEBUG_PRINT("hud files at %p\\n", (u8*)HudDataFile + '
                                             'HudDataHeaderSize);\n'
                                             '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n'),
                                            ('    u32 offset = HudDataHeaderSize;\n', '    u32 offset;\n'),
                                            ('    u32 pad;\n\n    for (i = 0; i < index; i++) {\n',
                                             '    u32 pad;\n'
                                             '\n'
                                             '    rounded = HudDataHeaderSize;\n'
                                             '    offset = rounded;\n'
                                             '    for (i = 0; i < index; i++) {\n')],
 'rounded=0 init': [('    u32 size;\n    u32 rounded;\n', '    u32 size;\n    u32 rounded = 0;\n')],
 'FH rounded=0 init': [('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                        '        DEBUG_PRINT("hud files at %p\\n", (u8*)HudDataFile + HudDataHeaderSize);\n'
                        '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n'),
                       ('    u32 size;\n    u32 rounded;\n', '    u32 size;\n    u32 rounded = 0;\n')],
 'rounded=0 init, final from rounded': [('    u32 size;\n    u32 rounded;\n', '    u32 size;\n    u32 rounded = 0;\n'),
                                        ('    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)file + offset);\n',
                                         '    rounded = OSRoundUp32B((u8*)file + offset);\n'
                                         '    *pal = (TEXPalettePtr)rounded;\n')],
 'FH rounded=0 init, final from rounded': [('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                                            '        DEBUG_PRINT("hud files at %p\\n", (u8*)HudDataFile + '
                                            'HudDataHeaderSize);\n'
                                            '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n'),
                                           ('    u32 size;\n    u32 rounded;\n',
                                            '    u32 size;\n    u32 rounded = 0;\n'),
                                           ('    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)file + offset);\n',
                                            '    rounded = OSRoundUp32B((u8*)file + offset);\n'
                                            '    *pal = (TEXPalettePtr)rounded;\n')],
 'M1 rounded=offset print': [('    u32 pad;\n\n    for (i = 0; i < index; i++) {\n',
                              '    u32 pad;\n'
                              '\n'
                              '    rounded = offset;\n'
                              '    DEBUG_PRINT("header %d\\n", rounded);\n'
                              '    for (i = 0; i < index; i++) {\n')],
 'FH M1 rounded=offset print': [('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                                 '        DEBUG_PRINT("hud files at %p\\n", (u8*)HudDataFile + HudDataHeaderSize);\n'
                                 '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n'),
                                ('    u32 pad;\n\n    for (i = 0; i < index; i++) {\n',
                                 '    u32 pad;\n'
                                 '\n'
                                 '    rounded = offset;\n'
                                 '    DEBUG_PRINT("header %d\\n", rounded);\n'
                                 '    for (i = 0; i < index; i++) {\n')],
 'M2 rounded=offset print cast': [('    u32 pad;\n\n    for (i = 0; i < index; i++) {\n',
                                   '    u32 pad;\n'
                                   '\n'
                                   '    rounded = offset;\n'
                                   '    DEBUG_PRINT("header %d\\n", (int)rounded);\n'
                                   '    for (i = 0; i < index; i++) {\n')],
 'FH M2 rounded=offset print cast': [('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                                      '        DEBUG_PRINT("hud files at %p\\n", (u8*)HudDataFile + '
                                      'HudDataHeaderSize);\n'
                                      '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n'),
                                     ('    u32 pad;\n\n    for (i = 0; i < index; i++) {\n',
                                      '    u32 pad;\n'
                                      '\n'
                                      '    rounded = offset;\n'
                                      '    DEBUG_PRINT("header %d\\n", (int)rounded);\n'
                                      '    for (i = 0; i < index; i++) {\n')],
 'M3 rounded=0 print': [('    u32 pad;\n\n    for (i = 0; i < index; i++) {\n',
                         '    u32 pad;\n'
                         '\n'
                         '    rounded = 0;\n'
                         '    DEBUG_PRINT("%d\\n", (int)rounded);\n'
                         '    for (i = 0; i < index; i++) {\n')],
 'FH M3 rounded=0 print': [('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                            '        DEBUG_PRINT("hud files at %p\\n", (u8*)HudDataFile + HudDataHeaderSize);\n'
                            '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n'),
                           ('    u32 pad;\n\n    for (i = 0; i < index; i++) {\n',
                            '    u32 pad;\n'
                            '\n'
                            '    rounded = 0;\n'
                            '    DEBUG_PRINT("%d\\n", (int)rounded);\n'
                            '    for (i = 0; i < index; i++) {\n')],
 'M4 rounded = OSRoundUp32B(offset) print': [('    u32 pad;\n\n    for (i = 0; i < index; i++) {\n',
                                              '    u32 pad;\n'
                                              '\n'
                                              '    rounded = OSRoundUp32B(offset);\n'
                                              '    DEBUG_PRINT("header %d\\n", (int)rounded);\n'
                                              '    for (i = 0; i < index; i++) {\n')],
 'FH M4 rounded = OSRoundUp32B(offset) print': [('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                                                 '        DEBUG_PRINT("hud files at %p\\n", (u8*)HudDataFile + '
                                                 'HudDataHeaderSize);\n'
                                                 '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n'),
                                                ('    u32 pad;\n\n    for (i = 0; i < index; i++) {\n',
                                                 '    u32 pad;\n'
                                                 '\n'
                                                 '    rounded = OSRoundUp32B(offset);\n'
                                                 '    DEBUG_PRINT("header %d\\n", (int)rounded);\n'
                                                 '    for (i = 0; i < index; i++) {\n')],
 'before FH': [('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                '        DEBUG_PRINT("hud data %p, header %d\\n", (void*)HudDataFile, (int)HudDataHeaderSize);\n'
                '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n')],
 'FH A rounded=0, print last after loop': [('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                                            '        DEBUG_PRINT("hud files at %p\\n", (u8*)HudDataFile + '
                                            'HudDataHeaderSize);\n'
                                            '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n'),
                                           ('    u32 rounded;\n', '    u32 rounded = 0;\n'),
                                           ('    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)file + offset);\n',
                                            '    DEBUG_PRINT("hud file %d at %d, last padded size %d\\n", index, '
                                            'offset, rounded);\n'
                                            '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)file + offset);\n')],
 'FH A2 print last after loop (no init)': [('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                                            '        DEBUG_PRINT("hud files at %p\\n", (u8*)HudDataFile + '
                                            'HudDataHeaderSize);\n'
                                            '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n'),
                                           ('    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)file + offset);\n',
                                            '    DEBUG_PRINT("hud file %d at %d, last padded size %d\\n", index, '
                                            'offset, rounded);\n'
                                            '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)file + offset);\n')],
 'FH D print previous at loop top': [('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                                      '        DEBUG_PRINT("hud files at %p\\n", (u8*)HudDataFile + '
                                      'HudDataHeaderSize);\n'
                                      '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n'),
                                     ('        size = file[i + 1];\n        rounded',
                                      '        DEBUG_PRINT("previous %d\\n", rounded);\n'
                                      '        size = file[i + 1];\n'
                                      '        rounded')],
 'FH D2 rounded=0, print previous at loop top': [('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                                                  '        DEBUG_PRINT("hud files at %p\\n", (u8*)HudDataFile + '
                                                  'HudDataHeaderSize);\n'
                                                  '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n'),
                                                 ('    u32 rounded;\n', '    u32 rounded = 0;\n'),
                                                 ('        size = file[i + 1];\n        rounded',
                                                  '        DEBUG_PRINT("previous %d\\n", rounded);\n'
                                                  '        size = file[i + 1];\n'
                                                  '        rounded')],
 'FH E rounded=0 printed before loop': [('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                                         '        DEBUG_PRINT("hud files at %p\\n", (u8*)HudDataFile + '
                                         'HudDataHeaderSize);\n'
                                         '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n'),
                                        ('    u32 rounded;\n', '    u32 rounded = 0;\n'),
                                        ('\n    for (i = 0; i < index; i++) {\n',
                                         '\n'
                                         '    DEBUG_PRINT("offset %d rounded %d\\n", offset, rounded);\n'
                                         '    for (i = 0; i < index; i++) {\n')],
 'FH F rounded = header, offset = rounded, print': [('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                                                     '        DEBUG_PRINT("hud files at %p\\n", (u8*)HudDataFile + '
                                                     'HudDataHeaderSize);\n'
                                                     '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n'),
                                                    ('    u32 offset = HudDataHeaderSize;\n', '    u32 offset;\n'),
                                                    ('\n    for (i = 0; i < index; i++) {\n',
                                                     '\n'
                                                     '    rounded = HudDataHeaderSize;\n'
                                                     '    DEBUG_PRINT("header %d\\n", rounded);\n'
                                                     '    offset = rounded;\n'
                                                     '    for (i = 0; i < index; i++) {\n')],
 'FH G rounded=0 init, offset+rounded final': [('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                                                '        DEBUG_PRINT("hud files at %p\\n", (u8*)HudDataFile + '
                                                'HudDataHeaderSize);\n'
                                                '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n'),
                                               ('    u32 rounded;\n', '    u32 rounded = 0;\n'),
                                               ('\n    for (i = 0; i < index; i++) {\n',
                                                '\n    for (i = 0; i < index; i++) {\n        offset += rounded;\n'),
                                               ('        offset += rounded;\n    }\n',
                                                '    }\n    offset += rounded;\n')],
 'round twice (CSE), no rounded local': [('    u32 rounded;\n', ''),
                                         ('        size = file[i + 1];\n'
                                          '        rounded = OSRoundUp32B(size);\n'
                                          '        pad = rounded - size;\n'
                                          '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                                          '        offset += rounded;\n',
                                          '        size = file[i + 1];\n'
                                          '        pad = OSRoundUp32B(size) - size;\n'
                                          '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                                          '        offset += OSRoundUp32B(size);\n')],
 'round twice, add first': [('    u32 rounded;\n', ''),
                            ('        size = file[i + 1];\n'
                             '        rounded = OSRoundUp32B(size);\n'
                             '        pad = rounded - size;\n'
                             '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                             '        offset += rounded;\n',
                             '        size = file[i + 1];\n'
                             '        offset += OSRoundUp32B(size);\n'
                             '        pad = OSRoundUp32B(size) - size;\n'
                             '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n')],
 'loop-local size rounded pad': [('    u32 size;\n    u32 rounded;\n    u32 pad;\n', ''),
                                 ('        size = file[i + 1];\n'
                                  '        rounded = OSRoundUp32B(size);\n'
                                  '        pad = rounded - size;\n'
                                  '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                                  '        offset += rounded;\n',
                                  '        u32 size = file[i + 1];\n'
                                  '        u32 rounded = OSRoundUp32B(size);\n'
                                  '        u32 pad = rounded - size;\n'
                                  '\n'
                                  '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                                  '        offset += rounded;\n')],
 'loop-local rounded pad': [('    u32 rounded;\n    u32 pad;\n', ''),
                            ('        size = file[i + 1];\n'
                             '        rounded = OSRoundUp32B(size);\n'
                             '        pad = rounded - size;\n'
                             '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                             '        offset += rounded;\n',
                             '        u32 rounded;\n'
                             '        u32 pad;\n'
                             '\n'
                             '        size = file[i + 1];\n'
                             '        rounded = OSRoundUp32B(size);\n'
                             '        pad = rounded - size;\n'
                             '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                             '        offset += rounded;\n')],
 'loop-local rounded': [('    u32 rounded;\n', ''),
                        ('        size = file[i + 1];\n'
                         '        rounded = OSRoundUp32B(size);\n'
                         '        pad = rounded - size;\n'
                         '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                         '        offset += rounded;\n',
                         '        u32 rounded;\n'
                         '\n'
                         '        size = file[i + 1];\n'
                         '        rounded = OSRoundUp32B(size);\n'
                         '        pad = rounded - size;\n'
                         '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                         '        offset += rounded;\n')],
 'loop-local pad': [('    u32 pad;\n', ''),
                    ('        size = file[i + 1];\n'
                     '        rounded = OSRoundUp32B(size);\n'
                     '        pad = rounded - size;\n'
                     '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                     '        offset += rounded;\n',
                     '        u32 pad;\n'
                     '\n'
                     '        size = file[i + 1];\n'
                     '        rounded = OSRoundUp32B(size);\n'
                     '        pad = rounded - size;\n'
                     '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                     '        offset += rounded;\n')],
 'pad = round - size, offset += size + pad': [('    u32 rounded;\n', ''),
                                              ('        size = file[i + 1];\n'
                                               '        rounded = OSRoundUp32B(size);\n'
                                               '        pad = rounded - size;\n'
                                               '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                                               '        offset += rounded;\n',
                                               '        size = file[i + 1];\n'
                                               '        pad = OSRoundUp32B(size) - size;\n'
                                               '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                                               '        offset += size + pad;\n')],
 'file[1 + i]': [('        size = file[i + 1];\n', '        size = file[1 + i];\n')],
 '(file + 1)[i]': [('        size = file[i + 1];\n', '        size = (file + 1)[i];\n')],
 '*(file + i + 1)': [('        size = file[i + 1];\n', '        size = *(file + i + 1);\n')],
 'file[i + 1] with s32 i': [('    int i;\n    u32 offset', '    s32 i;\n    u32 offset')],
 'u32 offset s32': [('    u32 offset = HudDataHeaderSize;\n', '    s32 offset = HudDataHeaderSize;\n')],
 'void* pal walk via u8 file': [('    u32* file = HudDataFile;\n', '    u32* file = (u32*)HudDataFile;\n')],
 'no file local, rounded = header': [('    u32* file = HudDataFile;\n', ''),
                                     ('        size = file[i + 1];\n', '        size = HudDataFile[i + 1];\n'),
                                     ('    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)file + offset);\n',
                                      '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)HudDataFile + offset);\n'),
                                     ('    u32 offset = HudDataHeaderSize;\n', '    u32 offset;\n'),
                                     ('    u32 pad;\n\n    for',
                                      '    u32 pad;\n'
                                      '\n'
                                      '    rounded = HudDataHeaderSize;\n'
                                      '    offset = rounded;\n'
                                      '    for')],
 'no file local, offset = header in for init': [('    u32* file = HudDataFile;\n', ''),
                                                ('        size = file[i + 1];\n',
                                                 '        size = HudDataFile[i + 1];\n'),
                                                ('    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)file + offset);\n',
                                                 '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)HudDataFile + '
                                                 'offset);\n'),
                                                ('    u32 offset = HudDataHeaderSize;\n', '    u32 offset;\n'),
                                                ('    for (i = 0; i < index; i++) {\n',
                                                 '    for (i = 0, offset = HudDataHeaderSize; i < index; i++) {\n')],
 'offset = header in for init': [('    u32 offset = HudDataHeaderSize;\n', '    u32 offset;\n'),
                                 ('    for (i = 0; i < index; i++) {\n',
                                  '    for (i = 0, offset = HudDataHeaderSize; i < index; i++) {\n')],
 'no file local, offset init after decl': [('    u32* file = HudDataFile;\n', ''),
                                           ('        size = file[i + 1];\n', '        size = HudDataFile[i + 1];\n'),
                                           ('    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)file + offset);\n',
                                            '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)HudDataFile + offset);\n'),
                                           ('    u32 offset = HudDataHeaderSize;\n', '    u32 offset;\n'),
                                           ('    u32 pad;\n\n    for',
                                            '    u32 pad;\n\n    offset = HudDataHeaderSize;\n    for')],
 'nofile FH': [('    u32* file = HudDataFile;\n', ''),
               ('        size = file[i + 1];\n', '        size = HudDataFile[i + 1];\n'),
               ('    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)file + offset);\n',
                '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)HudDataFile + offset);\n'),
               ('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                '        DEBUG_PRINT("hud files at %p\\n", (u8*)HudDataFile + HudDataHeaderSize);\n'
                '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n')],
 'nofile FH RH': [('    u32* file = HudDataFile;\n', ''),
                  ('        size = file[i + 1];\n', '        size = HudDataFile[i + 1];\n'),
                  ('    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)file + offset);\n',
                   '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)HudDataFile + offset);\n'),
                  ('    u32 offset = HudDataHeaderSize;\n', '    u32 offset;\n'),
                  ('    u32 pad;\n\n    for',
                   '    u32 pad;\n\n    rounded = HudDataHeaderSize;\n    offset = rounded;\n    for'),
                  ('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                   '        DEBUG_PRINT("hud files at %p\\n", (u8*)HudDataFile + HudDataHeaderSize);\n'
                   '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n')],
 'nofile F': [('    u32* file = HudDataFile;\n', ''),
              ('        size = file[i + 1];\n', '        size = HudDataFile[i + 1];\n'),
              ('    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)file + offset);\n',
               '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)HudDataFile + offset);\n'),
              ('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
               '        DEBUG_PRINT("hud files at %p\\n", HudDataFile);\n'
               '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n')],
 'nofile F RH': [('    u32* file = HudDataFile;\n', ''),
                 ('        size = file[i + 1];\n', '        size = HudDataFile[i + 1];\n'),
                 ('    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)file + offset);\n',
                  '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)HudDataFile + offset);\n'),
                 ('    u32 offset = HudDataHeaderSize;\n', '    u32 offset;\n'),
                 ('    u32 pad;\n\n    for',
                  '    u32 pad;\n\n    rounded = HudDataHeaderSize;\n    offset = rounded;\n    for'),
                 ('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                  '        DEBUG_PRINT("hud files at %p\\n", HudDataFile);\n'
                  '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n')],
 'nofile H,F': [('    u32* file = HudDataFile;\n', ''),
                ('        size = file[i + 1];\n', '        size = HudDataFile[i + 1];\n'),
                ('    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)file + offset);\n',
                 '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)HudDataFile + offset);\n'),
                ('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                 '        DEBUG_PRINT("hud header %d files %p\\n", HudDataHeaderSize, HudDataFile);\n'
                 '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n')],
 'nofile H,F RH': [('    u32* file = HudDataFile;\n', ''),
                   ('        size = file[i + 1];\n', '        size = HudDataFile[i + 1];\n'),
                   ('    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)file + offset);\n',
                    '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)HudDataFile + offset);\n'),
                   ('    u32 offset = HudDataHeaderSize;\n', '    u32 offset;\n'),
                   ('    u32 pad;\n\n    for',
                    '    u32 pad;\n\n    rounded = HudDataHeaderSize;\n    offset = rounded;\n    for'),
                   ('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                    '        DEBUG_PRINT("hud header %d files %p\\n", HudDataHeaderSize, HudDataFile);\n'
                    '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n')],
 'nofile F,H': [('    u32* file = HudDataFile;\n', ''),
                ('        size = file[i + 1];\n', '        size = HudDataFile[i + 1];\n'),
                ('    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)file + offset);\n',
                 '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)HudDataFile + offset);\n'),
                ('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                 '        DEBUG_PRINT("hud files %p header %d\\n", HudDataFile, HudDataHeaderSize);\n'
                 '        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n')],
 'offset helper direct, F+call': [('static inline void GetHudDataPalette(TEXPalettePtr* pal, s32 index) {\n'
                                   '    int i;\n'
                                   '    u32 offset = HudDataHeaderSize;\n'
                                   '    u32* file = HudDataFile;\n'
                                   '    u32 size;\n'
                                   '    u32 rounded;\n'
                                   '    u32 pad;\n'
                                   '\n'
                                   '    for (i = 0; i < index; i++) {\n'
                                   '        size = file[i + 1];\n'
                                   '        rounded = OSRoundUp32B(size);\n'
                                   '        pad = rounded - size;\n'
                                   '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                                   '        offset += rounded;\n'
                                   '    }\n'
                                   '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)file + offset);\n'
                                   '    UnpackTexPalette_image(*pal);\n'
                                   '}\n',
                                   'static inline u32 GetHudDataOffset(s32 index) {\n'
                                   '    int i;\n'
                                   '    u32 offset = HudDataHeaderSize;\n'
                                   '    u32 size;\n'
                                   '    u32 rounded;\n'
                                   '    u32 pad;\n'
                                   '\n'
                                   '    for (i = 0; i < index; i++) {\n'
                                   '        size = HudDataFile[i + 1];\n'
                                   '        rounded = OSRoundUp32B(size);\n'
                                   '        pad = rounded - size;\n'
                                   '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                                   '        offset += rounded;\n'
                                   '    }\n'
                                   '    return offset;\n'
                                   '}\n'
                                   '\n'
                                   'static inline void GetHudDataPalette(TEXPalettePtr* pal, s32 index) {\n'
                                   '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)HudDataFile + '
                                   'GetHudDataOffset(index));\n'
                                   '    UnpackTexPalette_image(*pal);\n'
                                   '}\n')],
 'offset helper direct, filelocal outer': [('static inline void GetHudDataPalette(TEXPalettePtr* pal, s32 index) {\n'
                                            '    int i;\n'
                                            '    u32 offset = HudDataHeaderSize;\n'
                                            '    u32* file = HudDataFile;\n'
                                            '    u32 size;\n'
                                            '    u32 rounded;\n'
                                            '    u32 pad;\n'
                                            '\n'
                                            '    for (i = 0; i < index; i++) {\n'
                                            '        size = file[i + 1];\n'
                                            '        rounded = OSRoundUp32B(size);\n'
                                            '        pad = rounded - size;\n'
                                            '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                                            '        offset += rounded;\n'
                                            '    }\n'
                                            '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)file + offset);\n'
                                            '    UnpackTexPalette_image(*pal);\n'
                                            '}\n',
                                            'static inline u32 GetHudDataOffset(s32 index) {\n'
                                            '    int i;\n'
                                            '    u32 offset = HudDataHeaderSize;\n'
                                            '    u32 size;\n'
                                            '    u32 rounded;\n'
                                            '    u32 pad;\n'
                                            '\n'
                                            '    for (i = 0; i < index; i++) {\n'
                                            '        size = HudDataFile[i + 1];\n'
                                            '        rounded = OSRoundUp32B(size);\n'
                                            '        pad = rounded - size;\n'
                                            '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                                            '        offset += rounded;\n'
                                            '    }\n'
                                            '    return offset;\n'
                                            '}\n'
                                            '\n'
                                            'static inline void GetHudDataPalette(TEXPalettePtr* pal, s32 index) {\n'
                                            '    u8* file = (u8*)HudDataFile;\n'
                                            '\n'
                                            '    *pal = (TEXPalettePtr)OSRoundUp32B(file + GetHudDataOffset(index));\n'
                                            '    UnpackTexPalette_image(*pal);\n'
                                            '}\n')],
 'offset helper direct, call+F': [('static inline void GetHudDataPalette(TEXPalettePtr* pal, s32 index) {\n'
                                   '    int i;\n'
                                   '    u32 offset = HudDataHeaderSize;\n'
                                   '    u32* file = HudDataFile;\n'
                                   '    u32 size;\n'
                                   '    u32 rounded;\n'
                                   '    u32 pad;\n'
                                   '\n'
                                   '    for (i = 0; i < index; i++) {\n'
                                   '        size = file[i + 1];\n'
                                   '        rounded = OSRoundUp32B(size);\n'
                                   '        pad = rounded - size;\n'
                                   '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                                   '        offset += rounded;\n'
                                   '    }\n'
                                   '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)file + offset);\n'
                                   '    UnpackTexPalette_image(*pal);\n'
                                   '}\n',
                                   'static inline u32 GetHudDataOffset(s32 index) {\n'
                                   '    int i;\n'
                                   '    u32 offset = HudDataHeaderSize;\n'
                                   '    u32 size;\n'
                                   '    u32 rounded;\n'
                                   '    u32 pad;\n'
                                   '\n'
                                   '    for (i = 0; i < index; i++) {\n'
                                   '        size = HudDataFile[i + 1];\n'
                                   '        rounded = OSRoundUp32B(size);\n'
                                   '        pad = rounded - size;\n'
                                   '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                                   '        offset += rounded;\n'
                                   '    }\n'
                                   '    return offset;\n'
                                   '}\n'
                                   '\n'
                                   'static inline void GetHudDataPalette(TEXPalettePtr* pal, s32 index) {\n'
                                   '    *pal = (TEXPalettePtr)OSRoundUp32B(GetHudDataOffset(index) + '
                                   '(u8*)HudDataFile);\n'
                                   '    UnpackTexPalette_image(*pal);\n'
                                   '}\n')],
 'offset helper direct, offset local': [('static inline void GetHudDataPalette(TEXPalettePtr* pal, s32 index) {\n'
                                         '    int i;\n'
                                         '    u32 offset = HudDataHeaderSize;\n'
                                         '    u32* file = HudDataFile;\n'
                                         '    u32 size;\n'
                                         '    u32 rounded;\n'
                                         '    u32 pad;\n'
                                         '\n'
                                         '    for (i = 0; i < index; i++) {\n'
                                         '        size = file[i + 1];\n'
                                         '        rounded = OSRoundUp32B(size);\n'
                                         '        pad = rounded - size;\n'
                                         '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                                         '        offset += rounded;\n'
                                         '    }\n'
                                         '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)file + offset);\n'
                                         '    UnpackTexPalette_image(*pal);\n'
                                         '}\n',
                                         'static inline u32 GetHudDataOffset(s32 index) {\n'
                                         '    int i;\n'
                                         '    u32 offset = HudDataHeaderSize;\n'
                                         '    u32 size;\n'
                                         '    u32 rounded;\n'
                                         '    u32 pad;\n'
                                         '\n'
                                         '    for (i = 0; i < index; i++) {\n'
                                         '        size = HudDataFile[i + 1];\n'
                                         '        rounded = OSRoundUp32B(size);\n'
                                         '        pad = rounded - size;\n'
                                         '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                                         '        offset += rounded;\n'
                                         '    }\n'
                                         '    return offset;\n'
                                         '}\n'
                                         '\n'
                                         'static inline void GetHudDataPalette(TEXPalettePtr* pal, s32 index) {\n'
                                         '    u32 offset = GetHudDataOffset(index);\n'
                                         '\n'
                                         '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)HudDataFile + offset);\n'
                                         '    UnpackTexPalette_image(*pal);\n'
                                         '}\n')],
 'offset helper filelocal, F+call': [('static inline void GetHudDataPalette(TEXPalettePtr* pal, s32 index) {\n'
                                      '    int i;\n'
                                      '    u32 offset = HudDataHeaderSize;\n'
                                      '    u32* file = HudDataFile;\n'
                                      '    u32 size;\n'
                                      '    u32 rounded;\n'
                                      '    u32 pad;\n'
                                      '\n'
                                      '    for (i = 0; i < index; i++) {\n'
                                      '        size = file[i + 1];\n'
                                      '        rounded = OSRoundUp32B(size);\n'
                                      '        pad = rounded - size;\n'
                                      '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                                      '        offset += rounded;\n'
                                      '    }\n'
                                      '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)file + offset);\n'
                                      '    UnpackTexPalette_image(*pal);\n'
                                      '}\n',
                                      'static inline u32 GetHudDataOffset(s32 index) {\n'
                                      '    int i;\n'
                                      '    u32 offset = HudDataHeaderSize;\n'
                                      '    u32* file = HudDataFile;\n'
                                      '    u32 size;\n'
                                      '    u32 rounded;\n'
                                      '    u32 pad;\n'
                                      '\n'
                                      '    for (i = 0; i < index; i++) {\n'
                                      '        size = file[i + 1];\n'
                                      '        rounded = OSRoundUp32B(size);\n'
                                      '        pad = rounded - size;\n'
                                      '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                                      '        offset += rounded;\n'
                                      '    }\n'
                                      '    return offset;\n'
                                      '}\n'
                                      '\n'
                                      'static inline void GetHudDataPalette(TEXPalettePtr* pal, s32 index) {\n'
                                      '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)HudDataFile + '
                                      'GetHudDataOffset(index));\n'
                                      '    UnpackTexPalette_image(*pal);\n'
                                      '}\n')],
 'offset helper filelocal, filelocal outer': [('static inline void GetHudDataPalette(TEXPalettePtr* pal, s32 index) {\n'
                                               '    int i;\n'
                                               '    u32 offset = HudDataHeaderSize;\n'
                                               '    u32* file = HudDataFile;\n'
                                               '    u32 size;\n'
                                               '    u32 rounded;\n'
                                               '    u32 pad;\n'
                                               '\n'
                                               '    for (i = 0; i < index; i++) {\n'
                                               '        size = file[i + 1];\n'
                                               '        rounded = OSRoundUp32B(size);\n'
                                               '        pad = rounded - size;\n'
                                               '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                                               '        offset += rounded;\n'
                                               '    }\n'
                                               '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)file + offset);\n'
                                               '    UnpackTexPalette_image(*pal);\n'
                                               '}\n',
                                               'static inline u32 GetHudDataOffset(s32 index) {\n'
                                               '    int i;\n'
                                               '    u32 offset = HudDataHeaderSize;\n'
                                               '    u32* file = HudDataFile;\n'
                                               '    u32 size;\n'
                                               '    u32 rounded;\n'
                                               '    u32 pad;\n'
                                               '\n'
                                               '    for (i = 0; i < index; i++) {\n'
                                               '        size = file[i + 1];\n'
                                               '        rounded = OSRoundUp32B(size);\n'
                                               '        pad = rounded - size;\n'
                                               '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                                               '        offset += rounded;\n'
                                               '    }\n'
                                               '    return offset;\n'
                                               '}\n'
                                               '\n'
                                               'static inline void GetHudDataPalette(TEXPalettePtr* pal, s32 index) {\n'
                                               '    u8* file = (u8*)HudDataFile;\n'
                                               '\n'
                                               '    *pal = (TEXPalettePtr)OSRoundUp32B(file + '
                                               'GetHudDataOffset(index));\n'
                                               '    UnpackTexPalette_image(*pal);\n'
                                               '}\n')],
 'offset helper filelocal, call+F': [('static inline void GetHudDataPalette(TEXPalettePtr* pal, s32 index) {\n'
                                      '    int i;\n'
                                      '    u32 offset = HudDataHeaderSize;\n'
                                      '    u32* file = HudDataFile;\n'
                                      '    u32 size;\n'
                                      '    u32 rounded;\n'
                                      '    u32 pad;\n'
                                      '\n'
                                      '    for (i = 0; i < index; i++) {\n'
                                      '        size = file[i + 1];\n'
                                      '        rounded = OSRoundUp32B(size);\n'
                                      '        pad = rounded - size;\n'
                                      '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                                      '        offset += rounded;\n'
                                      '    }\n'
                                      '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)file + offset);\n'
                                      '    UnpackTexPalette_image(*pal);\n'
                                      '}\n',
                                      'static inline u32 GetHudDataOffset(s32 index) {\n'
                                      '    int i;\n'
                                      '    u32 offset = HudDataHeaderSize;\n'
                                      '    u32* file = HudDataFile;\n'
                                      '    u32 size;\n'
                                      '    u32 rounded;\n'
                                      '    u32 pad;\n'
                                      '\n'
                                      '    for (i = 0; i < index; i++) {\n'
                                      '        size = file[i + 1];\n'
                                      '        rounded = OSRoundUp32B(size);\n'
                                      '        pad = rounded - size;\n'
                                      '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                                      '        offset += rounded;\n'
                                      '    }\n'
                                      '    return offset;\n'
                                      '}\n'
                                      '\n'
                                      'static inline void GetHudDataPalette(TEXPalettePtr* pal, s32 index) {\n'
                                      '    *pal = (TEXPalettePtr)OSRoundUp32B(GetHudDataOffset(index) + '
                                      '(u8*)HudDataFile);\n'
                                      '    UnpackTexPalette_image(*pal);\n'
                                      '}\n')],
 'offset helper filelocal, offset local': [('static inline void GetHudDataPalette(TEXPalettePtr* pal, s32 index) {\n'
                                            '    int i;\n'
                                            '    u32 offset = HudDataHeaderSize;\n'
                                            '    u32* file = HudDataFile;\n'
                                            '    u32 size;\n'
                                            '    u32 rounded;\n'
                                            '    u32 pad;\n'
                                            '\n'
                                            '    for (i = 0; i < index; i++) {\n'
                                            '        size = file[i + 1];\n'
                                            '        rounded = OSRoundUp32B(size);\n'
                                            '        pad = rounded - size;\n'
                                            '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                                            '        offset += rounded;\n'
                                            '    }\n'
                                            '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)file + offset);\n'
                                            '    UnpackTexPalette_image(*pal);\n'
                                            '}\n',
                                            'static inline u32 GetHudDataOffset(s32 index) {\n'
                                            '    int i;\n'
                                            '    u32 offset = HudDataHeaderSize;\n'
                                            '    u32* file = HudDataFile;\n'
                                            '    u32 size;\n'
                                            '    u32 rounded;\n'
                                            '    u32 pad;\n'
                                            '\n'
                                            '    for (i = 0; i < index; i++) {\n'
                                            '        size = file[i + 1];\n'
                                            '        rounded = OSRoundUp32B(size);\n'
                                            '        pad = rounded - size;\n'
                                            '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                                            '        offset += rounded;\n'
                                            '    }\n'
                                            '    return offset;\n'
                                            '}\n'
                                            '\n'
                                            'static inline void GetHudDataPalette(TEXPalettePtr* pal, s32 index) {\n'
                                            '    u32 offset = GetHudDataOffset(index);\n'
                                            '\n'
                                            '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)HudDataFile + offset);\n'
                                            '    UnpackTexPalette_image(*pal);\n'
                                            '}\n')],
 'caller direct, F+call': [('static inline void GetHudDataPalette(TEXPalettePtr* pal, s32 index) {\n'
                            '    int i;\n'
                            '    u32 offset = HudDataHeaderSize;\n'
                            '    u32* file = HudDataFile;\n'
                            '    u32 size;\n'
                            '    u32 rounded;\n'
                            '    u32 pad;\n'
                            '\n'
                            '    for (i = 0; i < index; i++) {\n'
                            '        size = file[i + 1];\n'
                            '        rounded = OSRoundUp32B(size);\n'
                            '        pad = rounded - size;\n'
                            '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                            '        offset += rounded;\n'
                            '    }\n'
                            '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)file + offset);\n'
                            '    UnpackTexPalette_image(*pal);\n'
                            '}\n',
                            'static inline u32 GetHudDataOffset(s32 index) {\n'
                            '    int i;\n'
                            '    u32 offset = HudDataHeaderSize;\n'
                            '    u32 size;\n'
                            '    u32 rounded;\n'
                            '    u32 pad;\n'
                            '\n'
                            '    for (i = 0; i < index; i++) {\n'
                            '        size = HudDataFile[i + 1];\n'
                            '        rounded = OSRoundUp32B(size);\n'
                            '        pad = rounded - size;\n'
                            '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                            '        offset += rounded;\n'
                            '    }\n'
                            '    return offset;\n'
                            '}\n'
                            '\n'),
                           ('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n'
                            '        (*sprite)->texNumDescriptors = (*sprite)->texPalette->numDescriptors;\n',
                            '        (*sprite)->texPalette = (TEXPalettePtr)OSRoundUp32B((u8*)HudDataFile + '
                            'GetHudDataOffset(hudIndex));\n'
                            '        UnpackTexPalette_image((*sprite)->texPalette);\n'
                            '        (*sprite)->texNumDescriptors = (*sprite)->texPalette->numDescriptors;\n')],
 'caller direct, call+F': [('static inline void GetHudDataPalette(TEXPalettePtr* pal, s32 index) {\n'
                            '    int i;\n'
                            '    u32 offset = HudDataHeaderSize;\n'
                            '    u32* file = HudDataFile;\n'
                            '    u32 size;\n'
                            '    u32 rounded;\n'
                            '    u32 pad;\n'
                            '\n'
                            '    for (i = 0; i < index; i++) {\n'
                            '        size = file[i + 1];\n'
                            '        rounded = OSRoundUp32B(size);\n'
                            '        pad = rounded - size;\n'
                            '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                            '        offset += rounded;\n'
                            '    }\n'
                            '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)file + offset);\n'
                            '    UnpackTexPalette_image(*pal);\n'
                            '}\n',
                            'static inline u32 GetHudDataOffset(s32 index) {\n'
                            '    int i;\n'
                            '    u32 offset = HudDataHeaderSize;\n'
                            '    u32 size;\n'
                            '    u32 rounded;\n'
                            '    u32 pad;\n'
                            '\n'
                            '    for (i = 0; i < index; i++) {\n'
                            '        size = HudDataFile[i + 1];\n'
                            '        rounded = OSRoundUp32B(size);\n'
                            '        pad = rounded - size;\n'
                            '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                            '        offset += rounded;\n'
                            '    }\n'
                            '    return offset;\n'
                            '}\n'
                            '\n'),
                           ('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n'
                            '        (*sprite)->texNumDescriptors = (*sprite)->texPalette->numDescriptors;\n',
                            '        (*sprite)->texPalette = (TEXPalettePtr)OSRoundUp32B(GetHudDataOffset(hudIndex) + '
                            '(u8*)HudDataFile);\n'
                            '        UnpackTexPalette_image((*sprite)->texPalette);\n'
                            '        (*sprite)->texNumDescriptors = (*sprite)->texPalette->numDescriptors;\n')],
 'caller filelocal, F+call': [('static inline void GetHudDataPalette(TEXPalettePtr* pal, s32 index) {\n'
                               '    int i;\n'
                               '    u32 offset = HudDataHeaderSize;\n'
                               '    u32* file = HudDataFile;\n'
                               '    u32 size;\n'
                               '    u32 rounded;\n'
                               '    u32 pad;\n'
                               '\n'
                               '    for (i = 0; i < index; i++) {\n'
                               '        size = file[i + 1];\n'
                               '        rounded = OSRoundUp32B(size);\n'
                               '        pad = rounded - size;\n'
                               '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                               '        offset += rounded;\n'
                               '    }\n'
                               '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)file + offset);\n'
                               '    UnpackTexPalette_image(*pal);\n'
                               '}\n',
                               'static inline u32 GetHudDataOffset(s32 index) {\n'
                               '    int i;\n'
                               '    u32 offset = HudDataHeaderSize;\n'
                               '    u32* file = HudDataFile;\n'
                               '    u32 size;\n'
                               '    u32 rounded;\n'
                               '    u32 pad;\n'
                               '\n'
                               '    for (i = 0; i < index; i++) {\n'
                               '        size = file[i + 1];\n'
                               '        rounded = OSRoundUp32B(size);\n'
                               '        pad = rounded - size;\n'
                               '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                               '        offset += rounded;\n'
                               '    }\n'
                               '    return offset;\n'
                               '}\n'
                               '\n'),
                              ('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n'
                               '        (*sprite)->texNumDescriptors = (*sprite)->texPalette->numDescriptors;\n',
                               '        (*sprite)->texPalette = (TEXPalettePtr)OSRoundUp32B((u8*)HudDataFile + '
                               'GetHudDataOffset(hudIndex));\n'
                               '        UnpackTexPalette_image((*sprite)->texPalette);\n'
                               '        (*sprite)->texNumDescriptors = (*sprite)->texPalette->numDescriptors;\n')],
 'caller filelocal, call+F': [('static inline void GetHudDataPalette(TEXPalettePtr* pal, s32 index) {\n'
                               '    int i;\n'
                               '    u32 offset = HudDataHeaderSize;\n'
                               '    u32* file = HudDataFile;\n'
                               '    u32 size;\n'
                               '    u32 rounded;\n'
                               '    u32 pad;\n'
                               '\n'
                               '    for (i = 0; i < index; i++) {\n'
                               '        size = file[i + 1];\n'
                               '        rounded = OSRoundUp32B(size);\n'
                               '        pad = rounded - size;\n'
                               '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                               '        offset += rounded;\n'
                               '    }\n'
                               '    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)file + offset);\n'
                               '    UnpackTexPalette_image(*pal);\n'
                               '}\n',
                               'static inline u32 GetHudDataOffset(s32 index) {\n'
                               '    int i;\n'
                               '    u32 offset = HudDataHeaderSize;\n'
                               '    u32* file = HudDataFile;\n'
                               '    u32 size;\n'
                               '    u32 rounded;\n'
                               '    u32 pad;\n'
                               '\n'
                               '    for (i = 0; i < index; i++) {\n'
                               '        size = file[i + 1];\n'
                               '        rounded = OSRoundUp32B(size);\n'
                               '        pad = rounded - size;\n'
                               '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                               '        offset += rounded;\n'
                               '    }\n'
                               '    return offset;\n'
                               '}\n'
                               '\n'),
                              ('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n'
                               '        (*sprite)->texNumDescriptors = (*sprite)->texPalette->numDescriptors;\n',
                               '        (*sprite)->texPalette = (TEXPalettePtr)OSRoundUp32B(GetHudDataOffset(hudIndex) '
                               '+ (u8*)HudDataFile);\n'
                               '        UnpackTexPalette_image((*sprite)->texPalette);\n'
                               '        (*sprite)->texNumDescriptors = (*sprite)->texPalette->numDescriptors;\n')],
 'do-while with guard': [('    for (i = 0; i < index; i++) {\n'
                          '        size = file[i + 1];\n'
                          '        rounded = OSRoundUp32B(size);\n'
                          '        pad = rounded - size;\n'
                          '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                          '        offset += rounded;\n'
                          '    }\n',
                          '    if (index > 0) {\n'
                          '        i = 0;\n'
                          '        do {\n'
                          '            size = file[i + 1];\n'
                          '            rounded = OSRoundUp32B(size);\n'
                          '            pad = rounded - size;\n'
                          '            DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                          '            offset += rounded;\n'
                          '            i++;\n'
                          '        } while (i < index);\n'
                          '    }\n')],
 'while loop': [('    for (i = 0; i < index; i++) {\n'
                 '        size = file[i + 1];\n'
                 '        rounded = OSRoundUp32B(size);\n'
                 '        pad = rounded - size;\n'
                 '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                 '        offset += rounded;\n'
                 '    }\n',
                 '    i = 0;\n'
                 '    while (i < index) {\n'
                 '        size = file[i + 1];\n'
                 '        rounded = OSRoundUp32B(size);\n'
                 '        pad = rounded - size;\n'
                 '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                 '        offset += rounded;\n'
                 '        i++;\n'
                 '    }\n')],
 'pad int': [('    u32 pad;\n', '    int pad;\n')],
 'size/rounded/pad s32': [('    u32 size;\n    u32 rounded;\n    u32 pad;\n',
                           '    s32 size;\n    s32 rounded;\n    s32 pad;\n')],
 'pad before rounded': [('        size = file[i + 1];\n'
                         '        rounded = OSRoundUp32B(size);\n'
                         '        pad = rounded - size;\n'
                         '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                         '        offset += rounded;\n',
                         '        size = file[i + 1];\n'
                         '        rounded = OSRoundUp32B(size);\n'
                         '        offset += rounded;\n'
                         '        pad = rounded - size;\n')],
 'P2 file, offset params': [('static inline void GetHudDataPalette(TEXPalettePtr* pal, s32 index) {\n',
                             'static inline void GetHudDataPalette(TEXPalettePtr* pal, u32* file, s32 offset, s32 '
                             'index) {\n'),
                            ('    u32* file = HudDataFile;\n', ''),
                            ('    u32 offset = HudDataHeaderSize;\n', ''),
                            ('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                             '        GetHudDataPalette(&(*sprite)->texPalette, HudDataFile, HudDataHeaderSize, '
                             'hudIndex);\n')],
 'P3 file, header params': [('static inline void GetHudDataPalette(TEXPalettePtr* pal, s32 index) {\n',
                             'static inline void GetHudDataPalette(TEXPalettePtr* pal, u32* file, s32 header, s32 '
                             'index) {\n'),
                            ('    u32* file = HudDataFile;\n', ''),
                            ('    u32 offset = HudDataHeaderSize;\n', '    u32 offset = header;\n'),
                            ('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                             '        GetHudDataPalette(&(*sprite)->texPalette, HudDataFile, HudDataHeaderSize, '
                             'hudIndex);\n')],
 'P4 header param': [('static inline void GetHudDataPalette(TEXPalettePtr* pal, s32 index) {\n',
                      'static inline void GetHudDataPalette(TEXPalettePtr* pal, s32 header, s32 index) {\n'),
                     ('    u32 offset = HudDataHeaderSize;\n', '    u32 offset = header;\n'),
                     ('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                      '        GetHudDataPalette(&(*sprite)->texPalette, HudDataHeaderSize, hudIndex);\n')],
 'P5 file, header params, file local': [('static inline void GetHudDataPalette(TEXPalettePtr* pal, s32 index) {\n',
                                         'static inline void GetHudDataPalette(TEXPalettePtr* pal, u32* data, s32 '
                                         'header, s32 index) {\n'),
                                        ('    u32* file = HudDataFile;\n', '    u32* file = data;\n'),
                                        ('    u32 offset = HudDataHeaderSize;\n', '    u32 offset = header;\n'),
                                        ('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                                         '        GetHudDataPalette(&(*sprite)->texPalette, HudDataFile, '
                                         'HudDataHeaderSize, hudIndex);\n')],
 'P6 header first': [('static inline void GetHudDataPalette(TEXPalettePtr* pal, s32 index) {\n',
                      'static inline void GetHudDataPalette(TEXPalettePtr* pal, s32 header, u32* file, s32 index) {\n'),
                     ('    u32* file = HudDataFile;\n', ''),
                     ('    u32 offset = HudDataHeaderSize;\n', '    u32 offset = header;\n'),
                     ('        GetHudDataPalette(&(*sprite)->texPalette, hudIndex);\n',
                      '        GetHudDataPalette(&(*sprite)->texPalette, HudDataHeaderSize, HudDataFile, '
                      'hudIndex);\n')],
 'palette at helper(file + offset)': [('// The files of HudData are 32-byte aligned, after the header\n',
                                       'static inline TEXPalettePtr HudPaletteAt(u8* p) {\n'
                                       '    return (TEXPalettePtr)OSRoundUp32B(p);\n'
                                       '}\n'
                                       '\n'
                                       '// The files of HudData are 32-byte aligned, after the header\n'),
                                      ('    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)file + offset);\n',
                                       '    *pal = HudPaletteAt((u8*)file + offset);\n')],
 'unpack helper(pal, file + offset)': [('// The files of HudData are 32-byte aligned, after the header\n',
                                        'static inline void SetHudPalette(TEXPalettePtr* pal, u8* p) {\n'
                                        '    *pal = (TEXPalettePtr)OSRoundUp32B(p);\n'
                                        '    UnpackTexPalette_image(*pal);\n'
                                        '}\n'
                                        '\n'
                                        '// The files of HudData are 32-byte aligned, after the header\n'),
                                       ('    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)file + offset);\n'
                                        '    UnpackTexPalette_image(*pal);\n',
                                        '    SetHudPalette(pal, (u8*)file + offset);\n')],
 'rounded as a ternary on the alignment': [('        rounded = OSRoundUp32B(size);\n',
                                            '        rounded = (size & 31) ? OSRoundUp32B(size) : size;\n')],
 'rounded in place, two steps': [('        rounded = OSRoundUp32B(size);\n',
                                  '        rounded = size + 31;\n        rounded &= ~31;\n')],
 'rounded loaded then rounded in place, size from it': [('        size = file[i + 1];\n'
                                                         '        rounded = OSRoundUp32B(size);\n',
                                                         '        rounded = size = file[i + 1];\n'
                                                         '        rounded = OSRoundUp32B(rounded);\n')],
 'offset in place via rounded at end': [('    *pal = (TEXPalettePtr)OSRoundUp32B((u8*)file + offset);\n',
                                         '    offset += (u32)file;\n'
                                         '    *pal = (TEXPalettePtr)OSRoundUp32B(offset);\n')],
 'fresh rewrite 2026-12-17 (no size/rounded/pad locals)': [('    u32 size;\n    u32 rounded;\n    u32 pad;\n', ''),
                                                           ('        size = file[i + 1];\n'
                                                            '        rounded = OSRoundUp32B(size);\n'
                                                            '        pad = rounded - size;\n'
                                                            '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, '
                                                            'size, pad);\n'
                                                            '        offset += rounded;\n',
                                                            '        offset += OSRoundUp32B(file[i + 1]);\n')],
 'helper H1': [('static inline void GetHudDataPalette(',
                'static inline u32 HudDataFileSize(u32* file, int i) {\n'
                '    return OSRoundUp32B(file[i + 1]);\n'
                '}\n'
                '\n'
                'static inline void GetHudDataPalette('),
               ('        size = file[i + 1];\n'
                '        rounded = OSRoundUp32B(size);\n'
                '        pad = rounded - size;\n'
                '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                '        offset += rounded;\n',
                '        offset += HudDataFileSize(file, i);\n')],
 'helper H2': [('static inline void GetHudDataPalette(',
                'static inline u32 HudDataFileSize(u32* file, int i) {\n'
                '    u32 size = file[i + 1];\n'
                '    u32 rounded = OSRoundUp32B(size);\n'
                '\n'
                '    return rounded;\n'
                '}\n'
                '\n'
                'static inline void GetHudDataPalette('),
               ('        size = file[i + 1];\n'
                '        rounded = OSRoundUp32B(size);\n'
                '        pad = rounded - size;\n'
                '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                '        offset += rounded;\n',
                '        offset += HudDataFileSize(file, i);\n')],
 'helper H3': [('static inline void GetHudDataPalette(',
                'static inline u32 HudDataFileSize(int i) {\n'
                '    return OSRoundUp32B(HudDataFile[i + 1]);\n'
                '}\n'
                '\n'
                'static inline void GetHudDataPalette('),
               ('        size = file[i + 1];\n'
                '        rounded = OSRoundUp32B(size);\n'
                '        pad = rounded - size;\n'
                '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                '        offset += rounded;\n',
                '        offset += HudDataFileSize(i);\n')],
 'helper H4 (pad in helper)': [('static inline void GetHudDataPalette(',
                                'static inline u32 HudDataFileSize(u32* file, int i) {\n'
                                '    u32 size = file[i + 1];\n'
                                '    u32 rounded = OSRoundUp32B(size);\n'
                                '    u32 pad = rounded - size;\n'
                                '\n'
                                '    DEBUG_PRINT("file %d: size %d, padding %d\\\\n", i, size, pad);\n'
                                '    return rounded;\n'
                                '}\n'
                                '\n'
                                'static inline void GetHudDataPalette('),
                               ('        size = file[i + 1];\n'
                                '        rounded = OSRoundUp32B(size);\n'
                                '        pad = rounded - size;\n'
                                '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                                '        offset += rounded;\n',
                                '        offset += HudDataFileSize(file, i);\n')],
 'helper H1 rounded=': [('static inline void GetHudDataPalette(',
                         'static inline u32 HudDataFileSize(u32* file, int i) {\n'
                         '    return OSRoundUp32B(file[i + 1]);\n'
                         '}\n'
                         '\n'
                         'static inline void GetHudDataPalette('),
                        ('        size = file[i + 1];\n'
                         '        rounded = OSRoundUp32B(size);\n'
                         '        pad = rounded - size;\n'
                         '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                         '        offset += rounded;\n',
                         '        rounded = HudDataFileSize(file, i);\n        offset += rounded;\n')],
 'struct sizes pad': [('static inline void GetHudDataPalette(',
                       'typedef struct HudDataHeader {\n'
                       '    u32 numFiles;\n'
                       '    u32 sizes[1];\n'
                       '} HudDataHeader;\n'
                       '\n'
                       'static inline void GetHudDataPalette('),
                      ('size = file[i + 1];', 'size = ((HudDataHeader*)file)->sizes[i];')],
 'struct sizes nopad': [('static inline void GetHudDataPalette(',
                         'typedef struct HudDataHeader {\n'
                         '    u32 numFiles;\n'
                         '    u32 sizes[1];\n'
                         '} HudDataHeader;\n'
                         '\n'
                         'static inline void GetHudDataPalette('),
                        ('        size = file[i + 1];\n'
                         '        rounded = OSRoundUp32B(size);\n'
                         '        pad = rounded - size;\n'
                         '        DEBUG_PRINT("file %d: size %d, padding %d\\n", i, size, pad);\n'
                         '        offset += rounded;\n',
                         '        offset += OSRoundUp32B(((HudDataHeader*)file)->sizes[i]);\n')]}

TRIED = {'i=0 at top': "2026-12-04: 140/82 against the source's 65/16; seeded from an earlier agent's scratch file",
 'i=0 at top, file local': "2026-12-04: 140/82 against the source's 65/16; seeded from an earlier agent's scratch file",
 'returns offset, file first': "2026-12-05: 71/21 against the source's 65/16; 2026-12-05 wt1",
 'sprite param': "2026-12-05: 71/21 against the source's 65/16; 2026-12-05 wt1",
 'sprite param, sizes local': "2026-12-05: 80/27 against the source's 65/16; 2026-12-05 wt1",
 'caller local in the if, passed as a parameter': "2026-12-05: 86/22 against the source's 65/16; 2026-12-05 wt1",
 'caller local assigned before strcpy, passed as a parameter': "2026-12-05: 79/2 against the source's 65/16; "
                                                               '2026-12-05 wt1',
 'common tail after the if': "2026-12-05: 77/24 against the source's 65/16; 2026-12-05 wt1",
 'inverted if': "2026-12-05: 172/107 against the source's 65/16; 2026-12-05 wt1",
 'caller local assigned after strcpy, passed as a parameter': "2026-12-05: 87/24 against the source's 65/16; "
                                                              '2026-12-05 wt1',
 'caller local assigned before NewSprite, passed as a parameter': "2026-12-05: 79/2 against the source's 65/16; "
                                                                  '2026-12-05 wt1',
 'size local in loop': "2026-12-07: 65/16 against the source's 65/16",
 'size local in loop, sizes local': "2026-12-07: 86/22 against the source's 65/16",
 'rounded size local in loop, sizes local': "2026-12-07: 86/22 against the source's 65/16",
 'rounded size local in loop': "2026-12-07: 65/16 against the source's 65/16",
 'block-scoped size, sizes local': "2026-12-07: 86/22 against the source's 65/16",
 'sizes local': "2026-12-07: 86/22 against the source's 65/16",
 'fresh rewrite (u32* file local in the helper)': "2026-12-08: 86/22 against the source's 65/16; fresh rewrite from "
                                                  'the asm (2026-12-08)',
 'size += 31; size &= ~31 (one web per copy)': "2026-12-10: 45/11 against the source's 51/10; 2026-12-10 size-variable "
                                               'session',
 'final address from HudDataFile (file becomes a CSE temp)': "2026-12-10: 44/10 against the source's 51/10; the file "
                                                             'local then holds the global that the final statement '
                                                             'reads again (Fakematches); fakematch',
 'no file local': "2026-12-10: 64/26 against the source's 51/10; 2026-12-10 size-variable session",
 'file = HudDataFile + 1': "2026-12-10: 56/34 against the source's 51/10; 2026-12-10 size-variable session",
 'raw size, rounded in the add (propagated before unrolling)': "2026-12-10: 86/22 against the source's 51/10; "
                                                               '2026-12-10 size-variable session',
 'size = file[i + 1] + 31; size &= ~31': "2026-12-10: 64/23 against the source's 51/10; 2026-12-10 size-variable "
                                         'session',
 'size += 31; offset += size & ~31': "2026-12-10: 78/22 against the source's 51/10; 2026-12-10 size-variable session",
 'offset += size = OSRoundUp32B(size)': "2026-12-10: 78/22 against the source's 51/10; 2026-12-10 size-variable "
                                        'session',
 'i++ between read and add': "2026-12-10: 139/76 against the source's 51/10; 2026-12-10 size-variable session",
 'pre-increment read': "2026-12-10: 119/82 against the source's 51/10; 2026-12-10 size-variable session",
 'add in the for increment': "2026-12-10: 139/76 against the source's 51/10; 2026-12-10 size-variable session",
 'dead print of size and HudDataNumFiles': "2026-12-10: 86/22 against the source's 51/10; 2026-12-10 size-variable "
                                           'session',
 'dead print of HudDataHeaderSize': "2026-12-10: 51/10 against the source's 51/10; 2026-12-10 size-variable session",
 'pad print without the pad local': "2026-12-11: 71/30 against the source's 17/0",
 'pad after the add': "2026-12-17: 17/0 against the source's 17/0; 2026-12-17 wt1",
 'file as a parameter': "2026-12-11: 25/0 against the source's 17/0",
 'offset as a parameter': "2026-12-11: 27/0 against the source's 17/0",
 'file declared before offset': "2026-12-11: 26/0 against the source's 17/0",
 'palette pointer as a local of the caller': "2026-12-11: 45/0 against the source's 17/0",
 'Sprite** parameter': "2026-12-11: 35/16 against the source's 17/0",
 'size and rounded initialised to 0': "2026-12-11: 17/0 against the source's 17/0",
 'rounded reused for the final address': "2026-12-11: 17/0 against the source's 17/0; fakematch",
 'no pad (size and rounded locals)': "2026-12-11: 86/22 against the source's 17/0",
 'size rounded in place with pad': "2026-12-11: 51/10 against the source's 17/0",
 'pad with size read once (offset += OSRoundUp32B(size))': "2026-12-11: 78/22 against the source's 17/0",
 'inits as statements with file first': "2026-12-11: 18/0 against the source's 17/0",
 'before bare FH': "2026-12-16: 17/0 against the source's 17/0; 2026-12-16 wt2 CSE-print session",
 'before bare H': "2026-12-16: 17/0 against the source's 17/0; 2026-12-16 wt2 CSE-print session",
 'before num, H': "2026-12-16: 32/5 against the source's 17/0; 2026-12-16 wt2 CSE-print session",
 'before H, num': "2026-12-16: 32/5 against the source's 17/0; 2026-12-16 wt2 CSE-print session",
 'before path, F, H': "2026-12-16: 76/24 against the source's 17/0; 2026-12-16 wt2 CSE-print session",
 'before F+H': "2026-12-16: 73/22 against the source's 17/0; 2026-12-16 wt2 CSE-print session",
 'before H+F': "2026-12-16: 73/22 against the source's 17/0; 2026-12-16 wt2 CSE-print session",
 'before idx, F+H': "2026-12-16: 73/22 against the source's 17/0; 2026-12-16 wt2 CSE-print session",
 'FH B2 pad from round then size rounded': "2026-12-16: 56/15 against the source's 17/0; 2026-12-16 wt2 CSE-print "
                                           'session',
 'B2 pad from round then size rounded': "2026-12-16: 51/10 against the source's 17/0; 2026-12-16 wt2 CSE-print session",
 'FH B3 pad=size, size rounded, pad=size-pad': "2026-12-16: 56/15 against the source's 17/0; 2026-12-16 wt2 CSE-print "
                                               'session',
 'B3 pad=size, size rounded, pad=size-pad': "2026-12-16: 51/10 against the source's 17/0; 2026-12-16 wt2 CSE-print "
                                            'session',
 'FH B4 pad=size, size rounded': "2026-12-16: 56/15 against the source's 17/0; 2026-12-16 wt2 CSE-print session",
 'B4 pad=size, size rounded': "2026-12-16: 51/10 against the source's 17/0; 2026-12-16 wt2 CSE-print session",
 'FH B5 pad=size, size rounded, print': "2026-12-16: 56/15 against the source's 17/0; 2026-12-16 wt2 CSE-print session",
 'B5 pad=size, size rounded, print': "2026-12-16: 51/10 against the source's 17/0; 2026-12-16 wt2 CSE-print session",
 'FH B6 rounded holds size first': "2026-12-16: 73/22 against the source's 17/0; 2026-12-16 wt2 CSE-print session",
 'B6 rounded holds size first': "2026-12-16: 17/0 against the source's 17/0; 2026-12-16 wt2 CSE-print session",
 'FH B7 size rounded, pad after': "2026-12-16: 56/15 against the source's 17/0; 2026-12-16 wt2 CSE-print session",
 'B7 size rounded, pad after': "2026-12-16: 51/10 against the source's 17/0; 2026-12-16 wt2 CSE-print session",
 'pr round': "2026-12-16: 82/19 against the source's 17/0; 2026-12-16 wt2 CSE-print session",
 'FH pr round': "2026-12-16: 82/19 against the source's 17/0; 2026-12-16 wt2 CSE-print session",
 'pr round only': "2026-12-16: 82/19 against the source's 17/0; 2026-12-16 wt2 CSE-print session",
 'FH pr round only': "2026-12-16: 82/19 against the source's 17/0; 2026-12-16 wt2 CSE-print session",
 'pr pad expr': "2026-12-16: 43/19 against the source's 17/0; 2026-12-16 wt2 CSE-print session",
 'FH pr pad expr': "2026-12-16: 48/24 against the source's 17/0; 2026-12-16 wt2 CSE-print session",
 'pr size+31': "2026-12-16: 17/0 against the source's 17/0; 2026-12-16 wt2 CSE-print session",
 'FH pr size+31': "2026-12-16: 73/22 against the source's 17/0; 2026-12-16 wt2 CSE-print session",
 'pr offset': "2026-12-16: 17/0 against the source's 17/0; 2026-12-16 wt2 CSE-print session",
 'FH pr offset': "2026-12-16: 32/5 against the source's 17/0; 2026-12-16 wt2 CSE-print session",
 'rounded for final address': "2026-12-16: 17/0 against the source's 17/0; 2026-12-16 wt2 CSE-print session",
 'FH rounded for final address': "2026-12-16: 73/22 against the source's 17/0; 2026-12-16 wt2 CSE-print session",
 'rounded init header, offset from it': "2026-12-16: 18/0 against the source's 17/0; 2026-12-16 wt2 CSE-print session",
 'FH rounded init header, offset from it': "2026-12-16: 29/5 against the source's 17/0; 2026-12-16 wt2 CSE-print "
                                           'session',
 'rounded=0 init': "2026-12-16: 17/0 against the source's 17/0; 2026-12-16 wt2 CSE-print session",
 'FH rounded=0 init': "2026-12-16: 73/22 against the source's 17/0; 2026-12-16 wt2 CSE-print session",
 'rounded=0 init, final from rounded': "2026-12-16: 17/0 against the source's 17/0; 2026-12-16 wt2 CSE-print session",
 'FH rounded=0 init, final from rounded': "2026-12-16: 73/22 against the source's 17/0; 2026-12-16 wt2 CSE-print "
                                          'session',
 'M1 rounded=offset print': "2026-12-16: 17/0 against the source's 17/0; 2026-12-16 wt2: dead pre-loop def of rounded "
                            'read only by a print; fakematch',
 'FH M1 rounded=offset print': "2026-12-16: 73/22 against the source's 17/0; 2026-12-16 wt2: dead pre-loop def of "
                               'rounded read only by a print; fakematch',
 'M2 rounded=offset print cast': "2026-12-16: 27/0 against the source's 17/0; 2026-12-16 wt2: dead pre-loop def of "
                                 'rounded read only by a print; fakematch',
 'FH M2 rounded=offset print cast': "2026-12-16: 73/22 against the source's 17/0; 2026-12-16 wt2: dead pre-loop def of "
                                    'rounded read only by a print; fakematch',
 'M3 rounded=0 print': "2026-12-16: 17/0 against the source's 17/0; 2026-12-16 wt2: dead pre-loop def of rounded read "
                       'only by a print; fakematch',
 'FH M3 rounded=0 print': "2026-12-16: 73/22 against the source's 17/0; 2026-12-16 wt2: dead pre-loop def of rounded "
                          'read only by a print; fakematch',
 'M4 rounded = OSRoundUp32B(offset) print': "2026-12-16: 46/0 against the source's 17/0; 2026-12-16 wt2: dead pre-loop "
                                            'def of rounded read only by a print; fakematch',
 'FH M4 rounded = OSRoundUp32B(offset) print': "2026-12-16: 77/22 against the source's 17/0; 2026-12-16 wt2: dead "
                                               'pre-loop def of rounded read only by a print; fakematch',
 'before FH': "2026-12-16: 73/22 against the source's 17/0; 2026-12-16 wt2: (int)/(void*) casts on the globals",
 'FH A rounded=0, print last after loop': "2026-12-16: 73/22 against the source's 17/0",
 'FH A2 print last after loop (no init)': "2026-12-16: 73/22 against the source's 17/0",
 'FH D print previous at loop top': "2026-12-16: 73/22 against the source's 17/0",
 'FH D2 rounded=0, print previous at loop top': "2026-12-16: 73/22 against the source's 17/0",
 'FH E rounded=0 printed before loop': "2026-12-16: 73/22 against the source's 17/0",
 'FH F rounded = header, offset = rounded, print': "2026-12-16: 29/5 against the source's 17/0",
 'FH G rounded=0 init, offset+rounded final': "2026-12-16: 76/35 against the source's 17/0",
 'round twice (CSE), no rounded local': "2026-12-17: 78/22 against the source's 17/0; 2026-12-17 wt1",
 'round twice, add first': "2026-12-17: 78/22 against the source's 17/0; 2026-12-17 wt1",
 'loop-local size rounded pad': "2026-12-17: 17/0 against the source's 17/0; 2026-12-17 wt1",
 'loop-local rounded pad': "2026-12-17: 17/0 against the source's 17/0; 2026-12-17 wt1",
 'loop-local rounded': "2026-12-17: 17/0 against the source's 17/0; 2026-12-17 wt1",
 'loop-local pad': "2026-12-17: 17/0 against the source's 17/0; 2026-12-17 wt1",
 'pad = round - size, offset += size + pad': "2026-12-17: 78/22 against the source's 17/0; 2026-12-17 wt1",
 'file[1 + i]': "2026-12-17: 17/0 against the source's 17/0; 2026-12-17 wt1",
 '(file + 1)[i]': "2026-12-17: 17/0 against the source's 17/0; 2026-12-17 wt1",
 '*(file + i + 1)': "2026-12-17: 17/0 against the source's 17/0; 2026-12-17 wt1",
 'file[i + 1] with s32 i': "2026-12-17: 19/2 against the source's 17/0; 2026-12-17 wt1",
 'u32 offset s32': "2026-12-17: 17/0 against the source's 17/0; 2026-12-17 wt1",
 'void* pal walk via u8 file': "2026-12-17: 17/0 against the source's 17/0; 2026-12-17 wt1",
 'no file local, rounded = header': "2026-12-17: 45/16 against the source's 17/0; 2026-12-17 wt1",
 'no file local, offset = header in for init': "2026-12-17: 45/16 against the source's 17/0; 2026-12-17 wt1",
 'offset = header in for init': "2026-12-17: 18/0 against the source's 17/0; 2026-12-17 wt1",
 'no file local, offset init after decl': "2026-12-17: 45/16 against the source's 17/0; 2026-12-17 wt1",
 'nofile FH': "2026-12-17: 73/22 against the source's 17/0; 2026-12-17 wt1",
 'nofile FH RH': "2026-12-17: 73/22 against the source's 17/0; 2026-12-17 wt1",
 'nofile F': "2026-12-17: 45/16 against the source's 17/0; 2026-12-17 wt1",
 'nofile F RH': "2026-12-17: 45/16 against the source's 17/0; 2026-12-17 wt1",
 'nofile H,F': "2026-12-17: 45/16 against the source's 17/0; 2026-12-17 wt1",
 'nofile H,F RH': "2026-12-17: 45/16 against the source's 17/0; 2026-12-17 wt1",
 'nofile F,H': "2026-12-17: 45/16 against the source's 17/0; 2026-12-17 wt1",
 'offset helper direct, F+call': "2026-12-17: 125/87 against the source's 17/0; 2026-12-17 wt1",
 'offset helper direct, filelocal outer': "2026-12-17: 125/84 against the source's 17/0; 2026-12-17 wt1",
 'offset helper direct, call+F': "2026-12-17: 125/87 against the source's 17/0; 2026-12-17 wt1",
 'offset helper direct, offset local': "2026-12-17: 125/87 against the source's 17/0; 2026-12-17 wt1",
 'offset helper filelocal, F+call': "2026-12-17: 125/87 against the source's 17/0; 2026-12-17 wt1",
 'offset helper filelocal, filelocal outer': "2026-12-17: 125/84 against the source's 17/0; 2026-12-17 wt1",
 'offset helper filelocal, call+F': "2026-12-17: 125/87 against the source's 17/0; 2026-12-17 wt1",
 'offset helper filelocal, offset local': "2026-12-17: 125/87 against the source's 17/0; 2026-12-17 wt1",
 'caller direct, F+call': "2026-12-17: 48/21 against the source's 17/0; 2026-12-17 wt1",
 'caller direct, call+F': "2026-12-17: 48/21 against the source's 17/0; 2026-12-17 wt1",
 'caller filelocal, F+call': "2026-12-17: 42/16 against the source's 17/0; 2026-12-17 wt1",
 'caller filelocal, call+F': "2026-12-17: 42/16 against the source's 17/0; 2026-12-17 wt1",
 'do-while with guard': "2026-12-17: 100/81 against the source's 17/0; 2026-12-17 wt1",
 'while loop': "2026-12-17: 17/0 against the source's 17/0; 2026-12-17 wt1",
 'pad int': "2026-12-17: 17/0 against the source's 17/0; 2026-12-17 wt1",
 'size/rounded/pad s32': "2026-12-17: 17/0 against the source's 17/0; 2026-12-17 wt1",
 'pad before rounded': "2026-12-17: 17/0 against the source's 17/0; 2026-12-17 wt1",
 'P2 file, offset params': "2026-12-17: 27/0 against the source's 17/0; 2026-12-17 wt1",
 'P3 file, header params': "2026-12-17: 30/5 against the source's 17/0; 2026-12-17 wt1",
 'P4 header param': "2026-12-17: 22/5 against the source's 17/0; 2026-12-17 wt1",
 'P5 file, header params, file local': "2026-12-17: 30/5 against the source's 17/0; 2026-12-17 wt1",
 'P6 header first': "2026-12-17: 30/5 against the source's 17/0; 2026-12-17 wt1",
 'palette at helper(file + offset)': "2026-12-17: 27/10 against the source's 17/0",
 'unpack helper(pal, file + offset)': "2026-12-17: 27/10 against the source's 17/0",
 'rounded as a ternary on the alignment': "2026-12-17: 125/77 against the source's 17/0",
 'rounded in place, two steps': "2026-12-17: 78/23 against the source's 17/0",
 'rounded loaded then rounded in place, size from it': "2026-12-17: 51/10 against the source's 17/0",
 'offset in place via rounded at end': "2026-12-17: 18/2 against the source's 17/0",
 'fresh rewrite 2026-12-17 (no size/rounded/pad locals)': "2026-12-17: 86/22 against the source's 17/0",
 'helper H1': "2026-12-17: 83/27 against the source's 17/0",
 'helper H2': "2026-12-17: 83/26 against the source's 17/0",
 'helper H3': "2026-12-17: 83/27 against the source's 17/0",
 'helper H4 (pad in helper)': "2026-12-17: 64/22 against the source's 17/0",
 'helper H1 rounded=': "2026-12-17: 83/26 against the source's 17/0",
 'struct sizes pad': "2026-12-17: 17/0 against the source's 17/0",
 'struct sizes nopad': "2026-12-17: 86/22 against the source's 17/0"}
