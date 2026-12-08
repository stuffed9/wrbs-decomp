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
                                                    '\n')]}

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
                                                  'the asm (2026-12-08)'}
