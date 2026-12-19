# Spellings tried on waveBG:WaveBGInit, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'PAL: enum local wrap, set before prompt': [('    s32 i;\n    PAD_STACK(8);\n',
                                              '    s32 i;\n    GXTexWrapMode wrap;\n    PAD_STACK(8);\n'),
                                             ('        ProgressiveScanPrompt = 0;\n'
                                              '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n',
                                              '        wrap = GX_CLAMP;\n'
                                              '        ProgressiveScanPrompt = 0;\n'
                                              '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n'),
                                             ('descriptorArray[10].textureHeader->wrapS = GX_CLAMP;',
                                              'descriptorArray[10].textureHeader->wrapS = wrap;'),
                                             ('descriptorArray[11].textureHeader->wrapS = GX_CLAMP;',
                                              'descriptorArray[11].textureHeader->wrapS = wrap;'),
                                             ('descriptorArray[12].textureHeader->wrapS = GX_CLAMP;',
                                              'descriptorArray[12].textureHeader->wrapS = wrap;'),
                                             ('descriptorArray[13].textureHeader->wrapS = GX_CLAMP;',
                                              'descriptorArray[13].textureHeader->wrapS = wrap;'),
                                             ('descriptorArray[14].textureHeader->wrapS = GX_CLAMP;',
                                              'descriptorArray[14].textureHeader->wrapS = wrap;'),
                                             ('descriptorArray[10].textureHeader->wrapT = GX_CLAMP;',
                                              'descriptorArray[10].textureHeader->wrapT = wrap;'),
                                             ('descriptorArray[11].textureHeader->wrapT = GX_CLAMP;',
                                              'descriptorArray[11].textureHeader->wrapT = wrap;'),
                                             ('descriptorArray[12].textureHeader->wrapT = GX_CLAMP;',
                                              'descriptorArray[12].textureHeader->wrapT = wrap;'),
                                             ('descriptorArray[13].textureHeader->wrapT = GX_CLAMP;',
                                              'descriptorArray[13].textureHeader->wrapT = wrap;'),
                                             ('descriptorArray[14].textureHeader->wrapT = GX_CLAMP;',
                                              'descriptorArray[14].textureHeader->wrapT = wrap;')],
 'PAL: prompt = FALSE as BOOL local': [('    s32 i;\n    PAD_STACK(8);\n',
                                        '    s32 i;\n    BOOL progressive;\n    PAD_STACK(8);\n'),
                                       ('        ProgressiveScanPrompt = 0;\n'
                                        '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n',
                                        '        progressive = FALSE;\n'
                                        '        ProgressiveScanPrompt = progressive;\n'
                                        '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n')],
 'PAL: prompt via s16 local': [('    s32 i;\n    PAD_STACK(8);\n', '    s32 i;\n    s16 prompt;\n    PAD_STACK(8);\n'),
                               ('        ProgressiveScanPrompt = 0;\n'
                                '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n',
                                '        prompt = 0;\n'
                                '        ProgressiveScanPrompt = prompt;\n'
                                '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n')],
 'PAL: and-0': [('        ProgressiveScanPrompt = 0;\n        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n',
                 '        ProgressiveScanPrompt = 0 && VIGetDTVStatus();\n'
                 '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n')],
 'PAL: ternary': [('        ProgressiveScanPrompt = 0;\n        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n',
                   '        ProgressiveScanPrompt = ProgressiveScanPrompt ? 0 : 0;\n'
                   '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n')],
 'PAL: dead if': [('        ProgressiveScanPrompt = 0;\n        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n',
                   '        ProgressiveScanPrompt = 0;\n'
                   '        if (0 && ProgressiveScanPrompt == 0) {\n'
                   '            OSReport("x");\n'
                   '        } else {\n'
                   '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n'
                   '        }\n')],
 'PAL: s16 cast': [('        ProgressiveScanPrompt = 0;\n'
                    '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n',
                    '        ProgressiveScanPrompt = (s16)0;\n'
                    '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n')],
 'PAL: bool expr': [('        ProgressiveScanPrompt = 0;\n'
                     '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n',
                     '        ProgressiveScanPrompt = (0 == 1);\n'
                     '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n')],
 'PAL: andassign': [('        ProgressiveScanPrompt = 0;\n'
                     '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n',
                     '        ProgressiveScanPrompt &= 0;\n'
                     '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n')],
 'PAL: loop const': [('        WaveBGTexPalette->descriptorArray[10].textureHeader->wrapS = GX_CLAMP;\n'
                      '        WaveBGTexPalette->descriptorArray[10].textureHeader->wrapT = GX_CLAMP;\n'
                      '        WaveBGTexPalette->descriptorArray[11].textureHeader->wrapS = GX_CLAMP;\n'
                      '        WaveBGTexPalette->descriptorArray[11].textureHeader->wrapT = GX_CLAMP;\n'
                      '        WaveBGTexPalette->descriptorArray[12].textureHeader->wrapS = GX_CLAMP;\n'
                      '        WaveBGTexPalette->descriptorArray[12].textureHeader->wrapT = GX_CLAMP;\n'
                      '        WaveBGTexPalette->descriptorArray[13].textureHeader->wrapS = GX_CLAMP;\n'
                      '        WaveBGTexPalette->descriptorArray[13].textureHeader->wrapT = GX_CLAMP;\n'
                      '        WaveBGTexPalette->descriptorArray[14].textureHeader->wrapS = GX_CLAMP;\n'
                      '        WaveBGTexPalette->descriptorArray[14].textureHeader->wrapT = GX_CLAMP;\n',
                      '        for (i = 10; i < 15; i++) {\n'
                      '            WaveBGTexPalette->descriptorArray[i].textureHeader->wrapS = GX_CLAMP;\n'
                      '            WaveBGTexPalette->descriptorArray[i].textureHeader->wrapT = GX_CLAMP;\n'
                      '        }\n')],
 'PAL: loop wrap local': [('    s32 i;\n    PAD_STACK(8);\n',
                           '    s32 i;\n    GXTexWrapMode wrap;\n    PAD_STACK(8);\n'),
                          ('        ProgressiveScanPrompt = 0;\n'
                           '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n',
                           '        wrap = GX_CLAMP;\n'
                           '        ProgressiveScanPrompt = 0;\n'
                           '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n'),
                          ('        WaveBGTexPalette->descriptorArray[10].textureHeader->wrapS = GX_CLAMP;\n'
                           '        WaveBGTexPalette->descriptorArray[10].textureHeader->wrapT = GX_CLAMP;\n'
                           '        WaveBGTexPalette->descriptorArray[11].textureHeader->wrapS = GX_CLAMP;\n'
                           '        WaveBGTexPalette->descriptorArray[11].textureHeader->wrapT = GX_CLAMP;\n'
                           '        WaveBGTexPalette->descriptorArray[12].textureHeader->wrapS = GX_CLAMP;\n'
                           '        WaveBGTexPalette->descriptorArray[12].textureHeader->wrapT = GX_CLAMP;\n'
                           '        WaveBGTexPalette->descriptorArray[13].textureHeader->wrapS = GX_CLAMP;\n'
                           '        WaveBGTexPalette->descriptorArray[13].textureHeader->wrapT = GX_CLAMP;\n'
                           '        WaveBGTexPalette->descriptorArray[14].textureHeader->wrapS = GX_CLAMP;\n'
                           '        WaveBGTexPalette->descriptorArray[14].textureHeader->wrapT = GX_CLAMP;\n',
                           '        for (i = 10; i < 15; i++) {\n'
                           '            WaveBGTexPalette->descriptorArray[i].textureHeader->wrapS = wrap;\n'
                           '            WaveBGTexPalette->descriptorArray[i].textureHeader->wrapT = wrap;\n'
                           '        }\n')],
 'PAL: inline returns 0': [('void WaveBGInit(void) {\n',
                            'static inline s16 IsProgressiveScanAvailable(void) {\n'
                            '    return 0;\n'
                            '}\n'
                            '\n'
                            'void WaveBGInit(void) {\n'),
                           ('        ProgressiveScanPrompt = 0;\n'
                            '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n',
                            '        ProgressiveScanPrompt = IsProgressiveScanAvailable();\n'
                            '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n')],
 'PAL: inline sets prompt param': [('void WaveBGInit(void) {\n',
                                    'static inline void SetPrompt(s16 v) {\n'
                                    '    ProgressiveScanPrompt = v;\n'
                                    '}\n'
                                    '\n'
                                    'void WaveBGInit(void) {\n'),
                                   ('        ProgressiveScanPrompt = 0;\n'
                                    '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n',
                                    '        SetPrompt(0);\n'
                                    '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n')],
 'PAL: inline load intro with prompt': [('void WaveBGInit(void) {\n',
                                         'static inline void LoadIntro(s16 prompt, char* name) {\n'
                                         '    ProgressiveScanPrompt = prompt;\n'
                                         '    WaveLoadTPL(&WaveBGTexPalette, name);\n'
                                         '}\n'
                                         '\n'
                                         'void WaveBGInit(void) {\n'),
                                        ('        ProgressiveScanPrompt = 0;\n'
                                         '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n',
                                         '        LoadIntro(0, "LoadScr/intro.tpl");\n')],
 'PAL: inline wrap clamp': [('void WaveBGInit(void) {\n',
                             'static inline void ClampTex(TEXPalettePtr pal, s32 id, GXTexWrapMode mode) {\n'
                             '    pal->descriptorArray[id].textureHeader->wrapS = mode;\n'
                             '    pal->descriptorArray[id].textureHeader->wrapT = mode;\n'
                             '}\n'
                             '\n'
                             'void WaveBGInit(void) {\n'),
                            ('        WaveBGTexPalette->descriptorArray[10].textureHeader->wrapS = GX_CLAMP;\n'
                             '        WaveBGTexPalette->descriptorArray[10].textureHeader->wrapT = GX_CLAMP;\n',
                             '        ClampTex(WaveBGTexPalette, 10, GX_CLAMP);\n'),
                            ('        WaveBGTexPalette->descriptorArray[11].textureHeader->wrapS = GX_CLAMP;\n'
                             '        WaveBGTexPalette->descriptorArray[11].textureHeader->wrapT = GX_CLAMP;\n',
                             '        ClampTex(WaveBGTexPalette, 11, GX_CLAMP);\n'),
                            ('        WaveBGTexPalette->descriptorArray[12].textureHeader->wrapS = GX_CLAMP;\n'
                             '        WaveBGTexPalette->descriptorArray[12].textureHeader->wrapT = GX_CLAMP;\n',
                             '        ClampTex(WaveBGTexPalette, 12, GX_CLAMP);\n'),
                            ('        WaveBGTexPalette->descriptorArray[13].textureHeader->wrapS = GX_CLAMP;\n'
                             '        WaveBGTexPalette->descriptorArray[13].textureHeader->wrapT = GX_CLAMP;\n',
                             '        ClampTex(WaveBGTexPalette, 13, GX_CLAMP);\n'),
                            ('        WaveBGTexPalette->descriptorArray[14].textureHeader->wrapS = GX_CLAMP;\n'
                             '        WaveBGTexPalette->descriptorArray[14].textureHeader->wrapT = GX_CLAMP;\n',
                             '        ClampTex(WaveBGTexPalette, 14, GX_CLAMP);\n')],
 'PAL: if 0 inline': [('void WaveBGInit(void) {\n',
                       'static inline BOOL IsDTV(void) {\n    return FALSE;\n}\n\nvoid WaveBGInit(void) {\n'),
                      ('        ProgressiveScanPrompt = 0;\n'
                       '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n',
                       '        ProgressiveScanPrompt = 0;\n'
                       '        if (IsDTV()) {\n'
                       '            OSReport("x");\n'
                       '        } else {\n'
                       '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n'
                       '        }\n')],
 'PAL: land local': [('    s32 i;\n    PAD_STACK(8);\n', '    s32 i;\n    BOOL dtv;\n    PAD_STACK(8);\n'),
                     ('        ProgressiveScanPrompt = 0;\n'
                      '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n',
                      '        dtv = FALSE;\n'
                      '        ProgressiveScanPrompt = dtv && ProgressiveScanPrompt == 0;\n'
                      '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n')],
 'PAL: lor local': [('    s32 i;\n    PAD_STACK(8);\n', '    s32 i;\n    BOOL dtv;\n    PAD_STACK(8);\n'),
                    ('        ProgressiveScanPrompt = 0;\n'
                     '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n',
                     '        dtv = FALSE;\n'
                     '        ProgressiveScanPrompt = dtv || ProgressiveScanPrompt != 0;\n'
                     '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n')],
 'PAL: cond local': [('    s32 i;\n    PAD_STACK(8);\n', '    s32 i;\n    BOOL dtv;\n    PAD_STACK(8);\n'),
                     ('        ProgressiveScanPrompt = 0;\n'
                      '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n',
                      '        dtv = FALSE;\n'
                      '        ProgressiveScanPrompt = dtv ? 1 : 0;\n'
                      '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n')],
 'PAL: dead FALSE': [('#if VERSION < VERSION_PAL\n    DVDFileInfo info;\n#endif\n', '    DVDFileInfo info;\n'),
                     ('#if VERSION < VERSION_PAL\n    s32 length;\n#endif\n', '    s32 length;\n'),
                     ('#if VERSION == VERSION_PAL\n'
                      '        ProgressiveScanPrompt = 0;\n'
                      '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n'
                      '#else\n',
                      '        ProgressiveScanPrompt = 0;\n'),
                     ('        if (VIGetDTVStatus() != 0 && ProgressiveScanPrompt == 0) {\n', '        if (FALSE) {\n'),
                     ('            WaveLoadTPL(&WaveBGTexPalette, INTRO_TPL);\n        }\n#endif\n',
                      '            WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n        }\n')],
 'PAL: dead prompt != 0 after reset': [('#if VERSION < VERSION_PAL\n    DVDFileInfo info;\n#endif\n',
                                        '    DVDFileInfo info;\n'),
                                       ('#if VERSION < VERSION_PAL\n    s32 length;\n#endif\n', '    s32 length;\n'),
                                       ('#if VERSION == VERSION_PAL\n'
                                        '        ProgressiveScanPrompt = 0;\n'
                                        '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n'
                                        '#else\n',
                                        '        ProgressiveScanPrompt = 0;\n'),
                                       ('        if (VIGetDTVStatus() != 0 && ProgressiveScanPrompt == 0) {\n',
                                        '        if (ProgressiveScanPrompt != 0) {\n'),
                                       ('            WaveLoadTPL(&WaveBGTexPalette, INTRO_TPL);\n        }\n#endif\n',
                                        '            WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n'
                                        '        }\n')],
 'PAL: no reset, if 0': [('#if VERSION < VERSION_PAL\n    DVDFileInfo info;\n#endif\n', '    DVDFileInfo info;\n'),
                         ('#if VERSION < VERSION_PAL\n    s32 length;\n#endif\n', '    s32 length;\n'),
                         ('#if VERSION == VERSION_PAL\n'
                          '        ProgressiveScanPrompt = 0;\n'
                          '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n'
                          '#else\n',
                          ''),
                         ('        if (VIGetDTVStatus() != 0 && ProgressiveScanPrompt == 0) {\n', '        if (0) {\n'),
                         ('            WaveLoadTPL(&WaveBGTexPalette, INTRO_TPL);\n        }\n#endif\n',
                          '            WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n        }\n')],
 'PAL: reset in else': [('#if VERSION < VERSION_PAL\n    DVDFileInfo info;\n#endif\n', '    DVDFileInfo info;\n'),
                        ('#if VERSION < VERSION_PAL\n    s32 length;\n#endif\n', '    s32 length;\n'),
                        ('#if VERSION == VERSION_PAL\n'
                         '        ProgressiveScanPrompt = 0;\n'
                         '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n'
                         '#else\n',
                         ''),
                        ('        if (VIGetDTVStatus() != 0 && ProgressiveScanPrompt == 0) {\n', '        if (0) {\n'),
                        ('            WaveLoadTPL(&WaveBGTexPalette, INTRO_TPL);\n        }\n#endif\n',
                         '            WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n        }\n'),
                        ('            WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n        }\n',
                         '            ProgressiveScanPrompt = 0;\n'
                         '            WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n'
                         '        }\n')],
 'PAL: P = i = 0': [('        ProgressiveScanPrompt = 0;\n'
                     '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n',
                     '        ProgressiveScanPrompt = i = 0;\n'
                     '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n')],
 'PAL: P = prompt = 0 (s16 local)': [('    s32 i;\n    PAD_STACK(8);\n',
                                      '    s32 i;\n    s16 prompt;\n    PAD_STACK(8);\n'),
                                     ('        ProgressiveScanPrompt = 0;\n'
                                      '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n',
                                      '        ProgressiveScanPrompt = prompt = 0;\n'
                                      '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n')],
 'PAL: P = prompt = FALSE (BOOL local)': [('    s32 i;\n    PAD_STACK(8);\n',
                                           '    s32 i;\n    BOOL progressive;\n    PAD_STACK(8);\n'),
                                          ('        ProgressiveScanPrompt = 0;\n'
                                           '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n',
                                           '        ProgressiveScanPrompt = progressive = FALSE;\n'
                                           '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n')],
 'PAL: P = wrap = 0': [('    s32 i;\n    PAD_STACK(8);\n', '    s32 i;\n    GXTexWrapMode wrap;\n    PAD_STACK(8);\n'),
                       ('        ProgressiveScanPrompt = 0;\n'
                        '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n',
                        '        ProgressiveScanPrompt = wrap = GX_CLAMP;\n'
                        '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n'),
                       ('descriptorArray[10].textureHeader->wrapS = GX_CLAMP;',
                        'descriptorArray[10].textureHeader->wrapS = wrap;'),
                       ('descriptorArray[10].textureHeader->wrapT = GX_CLAMP;',
                        'descriptorArray[10].textureHeader->wrapT = wrap;'),
                       ('descriptorArray[11].textureHeader->wrapS = GX_CLAMP;',
                        'descriptorArray[11].textureHeader->wrapS = wrap;'),
                       ('descriptorArray[11].textureHeader->wrapT = GX_CLAMP;',
                        'descriptorArray[11].textureHeader->wrapT = wrap;'),
                       ('descriptorArray[12].textureHeader->wrapS = GX_CLAMP;',
                        'descriptorArray[12].textureHeader->wrapS = wrap;'),
                       ('descriptorArray[12].textureHeader->wrapT = GX_CLAMP;',
                        'descriptorArray[12].textureHeader->wrapT = wrap;'),
                       ('descriptorArray[13].textureHeader->wrapS = GX_CLAMP;',
                        'descriptorArray[13].textureHeader->wrapS = wrap;'),
                       ('descriptorArray[13].textureHeader->wrapT = GX_CLAMP;',
                        'descriptorArray[13].textureHeader->wrapT = wrap;'),
                       ('descriptorArray[14].textureHeader->wrapS = GX_CLAMP;',
                        'descriptorArray[14].textureHeader->wrapS = wrap;'),
                       ('descriptorArray[14].textureHeader->wrapT = GX_CLAMP;',
                        'descriptorArray[14].textureHeader->wrapT = wrap;')],
 'PAL: s32 wrap = P = 0': [('    s32 i;\n    PAD_STACK(8);\n', '    s32 i;\n    s32 wrap;\n    PAD_STACK(8);\n'),
                           ('        ProgressiveScanPrompt = 0;\n'
                            '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n',
                            '        wrap = ProgressiveScanPrompt = 0;\n'
                            '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n'),
                           ('descriptorArray[10].textureHeader->wrapS = GX_CLAMP;',
                            'descriptorArray[10].textureHeader->wrapS = wrap;'),
                           ('descriptorArray[10].textureHeader->wrapT = GX_CLAMP;',
                            'descriptorArray[10].textureHeader->wrapT = wrap;'),
                           ('descriptorArray[11].textureHeader->wrapS = GX_CLAMP;',
                            'descriptorArray[11].textureHeader->wrapS = wrap;'),
                           ('descriptorArray[11].textureHeader->wrapT = GX_CLAMP;',
                            'descriptorArray[11].textureHeader->wrapT = wrap;'),
                           ('descriptorArray[12].textureHeader->wrapS = GX_CLAMP;',
                            'descriptorArray[12].textureHeader->wrapS = wrap;'),
                           ('descriptorArray[12].textureHeader->wrapT = GX_CLAMP;',
                            'descriptorArray[12].textureHeader->wrapT = wrap;'),
                           ('descriptorArray[13].textureHeader->wrapS = GX_CLAMP;',
                            'descriptorArray[13].textureHeader->wrapS = wrap;'),
                           ('descriptorArray[13].textureHeader->wrapT = GX_CLAMP;',
                            'descriptorArray[13].textureHeader->wrapT = wrap;'),
                           ('descriptorArray[14].textureHeader->wrapS = GX_CLAMP;',
                            'descriptorArray[14].textureHeader->wrapS = wrap;'),
                           ('descriptorArray[14].textureHeader->wrapT = GX_CLAMP;',
                            'descriptorArray[14].textureHeader->wrapT = wrap;')],
 'PAL: wrap = P = 0 int': [('    s32 i;\n    PAD_STACK(8);\n', '    s32 i;\n    int wrap;\n    PAD_STACK(8);\n'),
                           ('        ProgressiveScanPrompt = 0;\n'
                            '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n',
                            '        wrap = ProgressiveScanPrompt = 0;\n'
                            '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n'),
                           ('descriptorArray[10].textureHeader->wrapS = GX_CLAMP;',
                            'descriptorArray[10].textureHeader->wrapS = wrap;'),
                           ('descriptorArray[10].textureHeader->wrapT = GX_CLAMP;',
                            'descriptorArray[10].textureHeader->wrapT = wrap;'),
                           ('descriptorArray[11].textureHeader->wrapS = GX_CLAMP;',
                            'descriptorArray[11].textureHeader->wrapS = wrap;'),
                           ('descriptorArray[11].textureHeader->wrapT = GX_CLAMP;',
                            'descriptorArray[11].textureHeader->wrapT = wrap;'),
                           ('descriptorArray[12].textureHeader->wrapS = GX_CLAMP;',
                            'descriptorArray[12].textureHeader->wrapS = wrap;'),
                           ('descriptorArray[12].textureHeader->wrapT = GX_CLAMP;',
                            'descriptorArray[12].textureHeader->wrapT = wrap;'),
                           ('descriptorArray[13].textureHeader->wrapS = GX_CLAMP;',
                            'descriptorArray[13].textureHeader->wrapS = wrap;'),
                           ('descriptorArray[13].textureHeader->wrapT = GX_CLAMP;',
                            'descriptorArray[13].textureHeader->wrapT = wrap;'),
                           ('descriptorArray[14].textureHeader->wrapS = GX_CLAMP;',
                            'descriptorArray[14].textureHeader->wrapS = wrap;'),
                           ('descriptorArray[14].textureHeader->wrapT = GX_CLAMP;',
                            'descriptorArray[14].textureHeader->wrapT = wrap;')],
 'PAL: P = wrap = 0 GXTexWrapMode': [('    s32 i;\n    PAD_STACK(8);\n',
                                      '    s32 i;\n    GXTexWrapMode wrap;\n    PAD_STACK(8);\n'),
                                     ('        ProgressiveScanPrompt = 0;\n'
                                      '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n',
                                      '        ProgressiveScanPrompt = wrap = 0;\n'
                                      '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n'),
                                     ('descriptorArray[10].textureHeader->wrapS = GX_CLAMP;',
                                      'descriptorArray[10].textureHeader->wrapS = wrap;'),
                                     ('descriptorArray[10].textureHeader->wrapT = GX_CLAMP;',
                                      'descriptorArray[10].textureHeader->wrapT = wrap;'),
                                     ('descriptorArray[11].textureHeader->wrapS = GX_CLAMP;',
                                      'descriptorArray[11].textureHeader->wrapS = wrap;'),
                                     ('descriptorArray[11].textureHeader->wrapT = GX_CLAMP;',
                                      'descriptorArray[11].textureHeader->wrapT = wrap;'),
                                     ('descriptorArray[12].textureHeader->wrapS = GX_CLAMP;',
                                      'descriptorArray[12].textureHeader->wrapS = wrap;'),
                                     ('descriptorArray[12].textureHeader->wrapT = GX_CLAMP;',
                                      'descriptorArray[12].textureHeader->wrapT = wrap;'),
                                     ('descriptorArray[13].textureHeader->wrapS = GX_CLAMP;',
                                      'descriptorArray[13].textureHeader->wrapS = wrap;'),
                                     ('descriptorArray[13].textureHeader->wrapT = GX_CLAMP;',
                                      'descriptorArray[13].textureHeader->wrapT = wrap;'),
                                     ('descriptorArray[14].textureHeader->wrapS = GX_CLAMP;',
                                      'descriptorArray[14].textureHeader->wrapS = wrap;'),
                                     ('descriptorArray[14].textureHeader->wrapT = GX_CLAMP;',
                                      'descriptorArray[14].textureHeader->wrapT = wrap;')],
 'PAL: inline s16 local, P = prompt = 0': [('void WaveBGInit(void) {\n',
                                            'static inline void ClearPrompt(void) {\n'
                                            '    s16 prompt;\n'
                                            '\n'
                                            '    ProgressiveScanPrompt = prompt = 0;\n'
                                            '}\n'
                                            '\n'
                                            'void WaveBGInit(void) {\n'),
                                           ('        ProgressiveScanPrompt = 0;\n'
                                            '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n',
                                            '        ClearPrompt();\n'
                                            '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n')],
 'PAL: inline s16 param, P = prompt = 0': [('void WaveBGInit(void) {\n',
                                            'static inline void SetPrompt(s16 prompt) {\n'
                                            '    ProgressiveScanPrompt = prompt = 0;\n'
                                            '}\n'
                                            '\n'
                                            'void WaveBGInit(void) {\n'),
                                           ('        ProgressiveScanPrompt = 0;\n'
                                            '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n',
                                            '        SetPrompt(0);\n'
                                            '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n')],
 'PAL: inline s16 local, return prompt = 0': [('void WaveBGInit(void) {\n',
                                               'static inline s16 NoPrompt(void) {\n'
                                               '    s16 prompt;\n'
                                               '\n'
                                               '    return prompt = 0;\n'
                                               '}\n'
                                               '\n'
                                               'void WaveBGInit(void) {\n'),
                                              ('        ProgressiveScanPrompt = 0;\n'
                                               '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n',
                                               '        ProgressiveScanPrompt = NoPrompt();\n'
                                               '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n')],
 'PAL: inline u8 local, P = prompt = 0': [('void WaveBGInit(void) {\n',
                                           'static inline void ClearPrompt(void) {\n'
                                           '    u8 prompt;\n'
                                           '\n'
                                           '    ProgressiveScanPrompt = prompt = 0;\n'
                                           '}\n'
                                           '\n'
                                           'void WaveBGInit(void) {\n'),
                                          ('        ProgressiveScanPrompt = 0;\n'
                                           '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n',
                                           '        ClearPrompt();\n'
                                           '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n')],
 'PAL: inline s32 local, P = prompt = 0': [('void WaveBGInit(void) {\n',
                                            'static inline void ClearPrompt(void) {\n'
                                            '    s32 prompt;\n'
                                            '\n'
                                            '    ProgressiveScanPrompt = prompt = 0;\n'
                                            '}\n'
                                            '\n'
                                            'void WaveBGInit(void) {\n'),
                                           ('        ProgressiveScanPrompt = 0;\n'
                                            '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n',
                                            '        ClearPrompt();\n'
                                            '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n')],
 'chain T = S = 0': [('        WaveBGTexPalette->descriptorArray[10].textureHeader->wrapS = GX_CLAMP;\n'
                      '        WaveBGTexPalette->descriptorArray[10].textureHeader->wrapT = GX_CLAMP;\n'
                      '        WaveBGTexPalette->descriptorArray[11].textureHeader->wrapS = GX_CLAMP;\n'
                      '        WaveBGTexPalette->descriptorArray[11].textureHeader->wrapT = GX_CLAMP;\n'
                      '        WaveBGTexPalette->descriptorArray[12].textureHeader->wrapS = GX_CLAMP;\n'
                      '        WaveBGTexPalette->descriptorArray[12].textureHeader->wrapT = GX_CLAMP;\n'
                      '        WaveBGTexPalette->descriptorArray[13].textureHeader->wrapS = GX_CLAMP;\n'
                      '        WaveBGTexPalette->descriptorArray[13].textureHeader->wrapT = GX_CLAMP;\n'
                      '        WaveBGTexPalette->descriptorArray[14].textureHeader->wrapS = GX_CLAMP;\n'
                      '        WaveBGTexPalette->descriptorArray[14].textureHeader->wrapT = GX_CLAMP;\n',
                      '        WaveBGTexPalette->descriptorArray[10].textureHeader->wrapT = '
                      'WaveBGTexPalette->descriptorArray[10].textureHeader->wrapS = GX_CLAMP;\n'
                      '        WaveBGTexPalette->descriptorArray[11].textureHeader->wrapT = '
                      'WaveBGTexPalette->descriptorArray[11].textureHeader->wrapS = GX_CLAMP;\n'
                      '        WaveBGTexPalette->descriptorArray[12].textureHeader->wrapT = '
                      'WaveBGTexPalette->descriptorArray[12].textureHeader->wrapS = GX_CLAMP;\n'
                      '        WaveBGTexPalette->descriptorArray[13].textureHeader->wrapT = '
                      'WaveBGTexPalette->descriptorArray[13].textureHeader->wrapS = GX_CLAMP;\n'
                      '        WaveBGTexPalette->descriptorArray[14].textureHeader->wrapT = '
                      'WaveBGTexPalette->descriptorArray[14].textureHeader->wrapS = GX_CLAMP;\n')],
 'chain S = T = 0': [('        WaveBGTexPalette->descriptorArray[10].textureHeader->wrapS = GX_CLAMP;\n'
                      '        WaveBGTexPalette->descriptorArray[10].textureHeader->wrapT = GX_CLAMP;\n'
                      '        WaveBGTexPalette->descriptorArray[11].textureHeader->wrapS = GX_CLAMP;\n'
                      '        WaveBGTexPalette->descriptorArray[11].textureHeader->wrapT = GX_CLAMP;\n'
                      '        WaveBGTexPalette->descriptorArray[12].textureHeader->wrapS = GX_CLAMP;\n'
                      '        WaveBGTexPalette->descriptorArray[12].textureHeader->wrapT = GX_CLAMP;\n'
                      '        WaveBGTexPalette->descriptorArray[13].textureHeader->wrapS = GX_CLAMP;\n'
                      '        WaveBGTexPalette->descriptorArray[13].textureHeader->wrapT = GX_CLAMP;\n'
                      '        WaveBGTexPalette->descriptorArray[14].textureHeader->wrapS = GX_CLAMP;\n'
                      '        WaveBGTexPalette->descriptorArray[14].textureHeader->wrapT = GX_CLAMP;\n',
                      '        WaveBGTexPalette->descriptorArray[10].textureHeader->wrapS = '
                      'WaveBGTexPalette->descriptorArray[10].textureHeader->wrapT = GX_CLAMP;\n'
                      '        WaveBGTexPalette->descriptorArray[11].textureHeader->wrapS = '
                      'WaveBGTexPalette->descriptorArray[11].textureHeader->wrapT = GX_CLAMP;\n'
                      '        WaveBGTexPalette->descriptorArray[12].textureHeader->wrapS = '
                      'WaveBGTexPalette->descriptorArray[12].textureHeader->wrapT = GX_CLAMP;\n'
                      '        WaveBGTexPalette->descriptorArray[13].textureHeader->wrapS = '
                      'WaveBGTexPalette->descriptorArray[13].textureHeader->wrapT = GX_CLAMP;\n'
                      '        WaveBGTexPalette->descriptorArray[14].textureHeader->wrapS = '
                      'WaveBGTexPalette->descriptorArray[14].textureHeader->wrapT = GX_CLAMP;\n')],
 'tex loop': [('        TEXGetGXTexObjFromPalette(WaveBGTexPalette, &WaveBGTexObjs[0], 0);\n'
               '        TEXGetGXTexObjFromPalette(WaveBGTexPalette, &WaveBGTexObjs[1], 1);\n'
               '        TEXGetGXTexObjFromPalette(WaveBGTexPalette, &WaveBGTexObjs[2], 2);\n'
               '        TEXGetGXTexObjFromPalette(WaveBGTexPalette, &WaveBGTexObjs[3], 3);\n'
               '        TEXGetGXTexObjFromPalette(WaveBGTexPalette, &WaveBGTexObjs[4], 4);\n'
               '        TEXGetGXTexObjFromPalette(WaveBGTexPalette, &WaveBGTexObjs[5], 5);\n'
               '        TEXGetGXTexObjFromPalette(WaveBGTexPalette, &WaveBGTexObjs[6], 6);\n',
               '        for (i = 0; i < 7; i++) {\n'
               '            TEXGetGXTexObjFromPalette(WaveBGTexPalette, &WaveBGTexObjs[i], i);\n'
               '        }\n')],
 'tex loop + loop i stores': [('        TEXGetGXTexObjFromPalette(WaveBGTexPalette, &WaveBGTexObjs[0], 0);\n'
                               '        TEXGetGXTexObjFromPalette(WaveBGTexPalette, &WaveBGTexObjs[1], 1);\n'
                               '        TEXGetGXTexObjFromPalette(WaveBGTexPalette, &WaveBGTexObjs[2], 2);\n'
                               '        TEXGetGXTexObjFromPalette(WaveBGTexPalette, &WaveBGTexObjs[3], 3);\n'
                               '        TEXGetGXTexObjFromPalette(WaveBGTexPalette, &WaveBGTexObjs[4], 4);\n'
                               '        TEXGetGXTexObjFromPalette(WaveBGTexPalette, &WaveBGTexObjs[5], 5);\n'
                               '        TEXGetGXTexObjFromPalette(WaveBGTexPalette, &WaveBGTexObjs[6], 6);\n',
                               '        for (i = 0; i < 7; i++) {\n'
                               '            TEXGetGXTexObjFromPalette(WaveBGTexPalette, &WaveBGTexObjs[i], i);\n'
                               '        }\n'),
                              ('        WaveBGTexPalette->descriptorArray[10].textureHeader->wrapS = GX_CLAMP;\n'
                               '        WaveBGTexPalette->descriptorArray[10].textureHeader->wrapT = GX_CLAMP;\n'
                               '        WaveBGTexPalette->descriptorArray[11].textureHeader->wrapS = GX_CLAMP;\n'
                               '        WaveBGTexPalette->descriptorArray[11].textureHeader->wrapT = GX_CLAMP;\n'
                               '        WaveBGTexPalette->descriptorArray[12].textureHeader->wrapS = GX_CLAMP;\n'
                               '        WaveBGTexPalette->descriptorArray[12].textureHeader->wrapT = GX_CLAMP;\n'
                               '        WaveBGTexPalette->descriptorArray[13].textureHeader->wrapS = GX_CLAMP;\n'
                               '        WaveBGTexPalette->descriptorArray[13].textureHeader->wrapT = GX_CLAMP;\n'
                               '        WaveBGTexPalette->descriptorArray[14].textureHeader->wrapS = GX_CLAMP;\n'
                               '        WaveBGTexPalette->descriptorArray[14].textureHeader->wrapT = GX_CLAMP;\n',
                               '        for (i = 10; i < 15; i++) {\n'
                               '            WaveBGTexPalette->descriptorArray[i].textureHeader->wrapS = GX_CLAMP;\n'
                               '            WaveBGTexPalette->descriptorArray[i].textureHeader->wrapT = GX_CLAMP;\n'
                               '        }\n')],
 'P = FALSE': [('        ProgressiveScanPrompt = 0;\n        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n',
                '        ProgressiveScanPrompt = FALSE;\n'
                '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n')],
 'P after load': [('        ProgressiveScanPrompt = 0;\n        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n',
                   '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n'
                   '        ProgressiveScanPrompt = 0;\n')],
 'loop i stores from 0': [('        WaveBGTexPalette->descriptorArray[10].textureHeader->wrapS = GX_CLAMP;\n'
                           '        WaveBGTexPalette->descriptorArray[10].textureHeader->wrapT = GX_CLAMP;\n'
                           '        WaveBGTexPalette->descriptorArray[11].textureHeader->wrapS = GX_CLAMP;\n'
                           '        WaveBGTexPalette->descriptorArray[11].textureHeader->wrapT = GX_CLAMP;\n'
                           '        WaveBGTexPalette->descriptorArray[12].textureHeader->wrapS = GX_CLAMP;\n'
                           '        WaveBGTexPalette->descriptorArray[12].textureHeader->wrapT = GX_CLAMP;\n'
                           '        WaveBGTexPalette->descriptorArray[13].textureHeader->wrapS = GX_CLAMP;\n'
                           '        WaveBGTexPalette->descriptorArray[13].textureHeader->wrapT = GX_CLAMP;\n'
                           '        WaveBGTexPalette->descriptorArray[14].textureHeader->wrapS = GX_CLAMP;\n'
                           '        WaveBGTexPalette->descriptorArray[14].textureHeader->wrapT = GX_CLAMP;\n',
                           '        for (i = 0; i < 5; i++) {\n'
                           '            WaveBGTexPalette->descriptorArray[10 + i].textureHeader->wrapS = GX_CLAMP;\n'
                           '            WaveBGTexPalette->descriptorArray[10 + i].textureHeader->wrapT = GX_CLAMP;\n'
                           '        }\n')],
 'while loop stores': [('        WaveBGTexPalette->descriptorArray[10].textureHeader->wrapS = GX_CLAMP;\n'
                        '        WaveBGTexPalette->descriptorArray[10].textureHeader->wrapT = GX_CLAMP;\n'
                        '        WaveBGTexPalette->descriptorArray[11].textureHeader->wrapS = GX_CLAMP;\n'
                        '        WaveBGTexPalette->descriptorArray[11].textureHeader->wrapT = GX_CLAMP;\n'
                        '        WaveBGTexPalette->descriptorArray[12].textureHeader->wrapS = GX_CLAMP;\n'
                        '        WaveBGTexPalette->descriptorArray[12].textureHeader->wrapT = GX_CLAMP;\n'
                        '        WaveBGTexPalette->descriptorArray[13].textureHeader->wrapS = GX_CLAMP;\n'
                        '        WaveBGTexPalette->descriptorArray[13].textureHeader->wrapT = GX_CLAMP;\n'
                        '        WaveBGTexPalette->descriptorArray[14].textureHeader->wrapS = GX_CLAMP;\n'
                        '        WaveBGTexPalette->descriptorArray[14].textureHeader->wrapT = GX_CLAMP;\n',
                        '        i = 10;\n'
                        '        while (i < 15) {\n'
                        '            WaveBGTexPalette->descriptorArray[i].textureHeader->wrapS = GX_CLAMP;\n'
                        '            WaveBGTexPalette->descriptorArray[i].textureHeader->wrapT = GX_CLAMP;\n'
                        '            i++;\n'
                        '        }\n')],
 's16 x loopdepth probe': [('    s32 i;\n    PAD_STACK(8);\n', '    s32 i;\n    s16 x;\n    PAD_STACK(8);\n'),
                           ('        ProgressiveScanPrompt = 0;\n'
                            '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n',
                            '        x = 0;\n'
                            '        ProgressiveScanPrompt = x;\n'
                            '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n'),
                           ('        WaveBGTexPalette->descriptorArray[10].textureHeader->wrapS = GX_CLAMP;\n'
                            '        WaveBGTexPalette->descriptorArray[10].textureHeader->wrapT = GX_CLAMP;\n'
                            '        WaveBGTexPalette->descriptorArray[11].textureHeader->wrapS = GX_CLAMP;\n'
                            '        WaveBGTexPalette->descriptorArray[11].textureHeader->wrapT = GX_CLAMP;\n'
                            '        WaveBGTexPalette->descriptorArray[12].textureHeader->wrapS = GX_CLAMP;\n'
                            '        WaveBGTexPalette->descriptorArray[12].textureHeader->wrapT = GX_CLAMP;\n'
                            '        WaveBGTexPalette->descriptorArray[13].textureHeader->wrapS = GX_CLAMP;\n'
                            '        WaveBGTexPalette->descriptorArray[13].textureHeader->wrapT = GX_CLAMP;\n'
                            '        WaveBGTexPalette->descriptorArray[14].textureHeader->wrapS = GX_CLAMP;\n'
                            '        WaveBGTexPalette->descriptorArray[14].textureHeader->wrapT = GX_CLAMP;\n',
                            '        for (i = 10; i < 15; i++) {\n'
                            '            WaveBGTexPalette->descriptorArray[i].textureHeader->wrapS = x;\n'
                            '            WaveBGTexPalette->descriptorArray[i].textureHeader->wrapT = x;\n'
                            '        }\n')],
 'file, then P': [('        ProgressiveScanPrompt = 0;\n        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n',
                   '        file = "LoadScr/intro.tpl";\n'
                   '        ProgressiveScanPrompt = 0;\n'
                   '        WaveLoadTPL(&WaveBGTexPalette, file);\n')],
 'P, then file': [('        ProgressiveScanPrompt = 0;\n        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n',
                   '        ProgressiveScanPrompt = 0;\n'
                   '        file = "LoadScr/intro.tpl";\n'
                   '        WaveLoadTPL(&WaveBGTexPalette, file);\n')],
 'filename local, then P': [('    s32 i;\n    PAD_STACK(8);\n', '    s32 i;\n    char* filename;\n    PAD_STACK(8);\n'),
                            ('        ProgressiveScanPrompt = 0;\n'
                             '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n',
                             '        filename = "LoadScr/intro.tpl";\n'
                             '        ProgressiveScanPrompt = 0;\n'
                             '        WaveLoadTPL(&WaveBGTexPalette, filename);\n')],
 'P, then filename local': [('    s32 i;\n    PAD_STACK(8);\n', '    s32 i;\n    char* filename;\n    PAD_STACK(8);\n'),
                            ('        ProgressiveScanPrompt = 0;\n'
                             '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n',
                             '        ProgressiveScanPrompt = 0;\n'
                             '        filename = "LoadScr/intro.tpl";\n'
                             '        WaveLoadTPL(&WaveBGTexPalette, filename);\n')],
 'block filename, then P': [('        ProgressiveScanPrompt = 0;\n'
                             '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n',
                             '        {\n'
                             '            char* filename = "LoadScr/intro.tpl";\n'
                             '\n'
                             '            ProgressiveScanPrompt = 0;\n'
                             '            WaveLoadTPL(&WaveBGTexPalette, filename);\n'
                             '        }\n')],
 'block filename, P first': [('        ProgressiveScanPrompt = 0;\n'
                              '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n',
                              '        ProgressiveScanPrompt = 0;\n'
                              '        {\n'
                              '            char* filename = "LoadScr/intro.tpl";\n'
                              '\n'
                              '            WaveLoadTPL(&WaveBGTexPalette, filename);\n'
                              '        }\n')],
 'inline returns P = 0': [('void WaveBGInit(void) {\n',
                           'static inline s16 ClearPrompt(void) {\n'
                           '    return ProgressiveScanPrompt = 0;\n'
                           '}\n'
                           '\n'
                           'void WaveBGInit(void) {\n'),
                          ('        ProgressiveScanPrompt = 0;\n'
                           '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n',
                           '        ClearPrompt();\n        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n')],
 'inline s16 param set in body': [('void WaveBGInit(void) {\n',
                                   'static inline void SetPrompt(s16 prompt) {\n'
                                   '    ProgressiveScanPrompt = prompt;\n'
                                   '}\n'
                                   '\n'
                                   'void WaveBGInit(void) {\n'),
                                  ('        ProgressiveScanPrompt = 0;\n'
                                   '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n',
                                   '        SetPrompt(FALSE);\n'
                                   '        WaveLoadTPL(&WaveBGTexPalette, "LoadScr/intro.tpl");\n')]}

TRIED = {'PAL: enum local wrap, set before prompt': "2026-12-19: 13/3 against the source's 0/0; PAL arm, scored on GWRP01 with "
                                            'func_diff: none below 115 except ones that drop the kept zero (structure '
                                            'differs)',
 'PAL: prompt = FALSE as BOOL local': "2026-12-19: 50/50 against the source's 0/0; PAL arm, scored on GWRP01 with "
                                      'func_diff: none below 115 except ones that drop the kept zero (structure '
                                      'differs)',
 'PAL: prompt via s16 local': "2026-12-19: 50/50 against the source's 0/0; PAL arm, scored on GWRP01 with func_diff: "
                              'none below 115 except ones that drop the kept zero (structure differs)',
 'PAL: and-0': "2026-12-19: 0/0 against the source's 0/0; PAL arm, scored on GWRP01 with func_diff: none below 115 "
               'except ones that drop the kept zero (structure differs)',
 'PAL: ternary': "2026-12-19: 0/0 against the source's 0/0; PAL arm, scored on GWRP01 with func_diff: none below 115 "
                 'except ones that drop the kept zero (structure differs)',
 'PAL: dead if': "2026-12-19: 0/0 against the source's 0/0; PAL arm, scored on GWRP01 with func_diff: none below 115 "
                 'except ones that drop the kept zero (structure differs)',
 'PAL: s16 cast': "2026-12-19: 0/0 against the source's 0/0; PAL arm, scored on GWRP01 with func_diff: none below 115 "
                  'except ones that drop the kept zero (structure differs)',
 'PAL: bool expr': "2026-12-19: 0/0 against the source's 0/0; PAL arm, scored on GWRP01 with func_diff: none below 115 "
                   'except ones that drop the kept zero (structure differs)',
 'PAL: andassign': "2026-12-19: 0/0 against the source's 0/0; PAL arm, scored on GWRP01 with func_diff: none below 115 "
                   'except ones that drop the kept zero (structure differs)',
 'PAL: loop const': "2026-12-19: 50/50 against the source's 0/0; PAL (try_variants --version GWRP01): 115 or worse "
                    '(chained wrap stores, loops over the descriptors unroll to the same code, P = FALSE; the TEXGet '
                    'calls as a loop 31/33, P after the load 15/8)',
 'PAL: loop wrap local': "2026-12-19: 63/53 against the source's 0/0; PAL arm, scored on GWRP01 with func_diff: none "
                         'below 115 except ones that drop the kept zero (structure differs)',
 'PAL: inline returns 0': "2026-12-19: 0/0 against the source's 0/0; PAL arm, scored on GWRP01 with func_diff: none "
                          'below 115 except ones that drop the kept zero (structure differs)',
 'PAL: inline sets prompt param': "2026-12-19: 0/0 against the source's 0/0; PAL arm, scored on GWRP01 with func_diff: "
                                  'none below 115 except ones that drop the kept zero (structure differs)',
 'PAL: inline load intro with prompt': "2026-12-19: 0/0 against the source's 0/0; PAL arm, scored on GWRP01 with "
                                       'func_diff: none below 115 except ones that drop the kept zero (structure '
                                       'differs)',
 'PAL: inline wrap clamp': "2026-12-19: 20/5 against the source's 0/0; PAL arm, scored on GWRP01 with func_diff: none "
                           'below 115 except ones that drop the kept zero (structure differs)',
 'PAL: if 0 inline': "2026-12-19: 0/0 against the source's 0/0; PAL arm, scored on GWRP01 with func_diff: none below "
                     '115 except ones that drop the kept zero (structure differs)',
 'PAL: land local': "2026-12-19: 50/50 against the source's 0/0; PAL arm, scored on GWRP01 with func_diff: none below "
                    '115 except ones that drop the kept zero (structure differs)',
 'PAL: lor local': "2026-12-19: 50/50 against the source's 0/0; PAL arm, scored on GWRP01 with func_diff: none below "
                   '115 except ones that drop the kept zero (structure differs)',
 'PAL: cond local': "2026-12-19: 50/50 against the source's 0/0; PAL arm, scored on GWRP01 with func_diff: none below "
                    '115 except ones that drop the kept zero (structure differs)',
 'PAL: dead FALSE': "2026-12-19: 251/131 against the source's 0/0; PAL arm, scored on GWRP01 with func_diff: none "
                    'below 115 except ones that drop the kept zero (structure differs)',
 'PAL: dead prompt != 0 after reset': "2026-12-19: 251/131 against the source's 0/0; PAL arm, scored on GWRP01 with "
                                      'func_diff: none below 115 except ones that drop the kept zero (structure '
                                      'differs)',
 'PAL: no reset, if 0': "2026-12-19: 138/128 against the source's 0/0; PAL arm, scored on GWRP01 with func_diff: none "
                        'below 115 except ones that drop the kept zero (structure differs)',
 'PAL: reset in else': "2026-12-19: 251/131 against the source's 0/0; PAL arm, scored on GWRP01 with func_diff: none "
                       'below 115 except ones that drop the kept zero (structure differs)',
 'PAL: P = i = 0': "2026-12-19: 0/0 against the source's 0/0; PAL arm, scored on GWRP01 with func_diff: none below 115 "
                   'except ones that drop the kept zero (structure differs)',
 'PAL: P = prompt = 0 (s16 local)': "2026-12-19: 50/50 against the source's 0/0; PAL arm, scored on GWRP01 with "
                                    'func_diff: none below 115 except ones that drop the kept zero (structure differs)',
 'PAL: P = prompt = FALSE (BOOL local)': "2026-12-19: 50/50 against the source's 0/0; PAL arm, scored on GWRP01 with "
                                         'func_diff: none below 115 except ones that drop the kept zero (structure '
                                         'differs)',
 'PAL: P = wrap = 0': "2026-12-19: 13/3 against the source's 0/0; PAL: 5 masked on GWRP01; a wrap local chained with "
                      'ProgressiveScanPrompt and read by the ten stores; fakematch',
 'PAL: s32 wrap = P = 0': "2026-12-19: 13/3 against the source's 0/0; PAL: 5 masked on GWRP01; a wrap local chained "
                          'with ProgressiveScanPrompt and read by the ten stores; fakematch',
 'PAL: wrap = P = 0 int': "2026-12-19: 13/3 against the source's 0/0; PAL: 5 masked on GWRP01; a wrap local chained "
                          'with ProgressiveScanPrompt and read by the ten stores; fakematch',
 'PAL: P = wrap = 0 GXTexWrapMode': "2026-12-19: 13/3 against the source's 0/0; PAL: 5 masked on GWRP01; a wrap local "
                                    'chained with ProgressiveScanPrompt and read by the ten stores; fakematch',
 'PAL: inline s16 local, P = prompt = 0': "2026-12-19: 0/0 against the source's 0/0; PAL: s16 variants match GWRP01 (0 "
                                          "masked, func_diff 0 with symbols masked); u8 and s32 give 115. An inline's "
                                          's16 local or parameter is an @ object inside the coalesce window, so value '
                                          "numbering merges the prompt's and the stores' li 0 into its li; the chain "
                                          'keeps the IR from propagating it. The local means nothing: fakematch; '
                                          'fakematch',
 'PAL: inline s16 param, P = prompt = 0': "2026-12-19: 0/0 against the source's 0/0; PAL: s16 variants match GWRP01 (0 "
                                          "masked, func_diff 0 with symbols masked); u8 and s32 give 115. An inline's "
                                          's16 local or parameter is an @ object inside the coalesce window, so value '
                                          "numbering merges the prompt's and the stores' li 0 into its li; the chain "
                                          'keeps the IR from propagating it. The local means nothing: fakematch; '
                                          'fakematch',
 'PAL: inline s16 local, return prompt = 0': "2026-12-19: 0/0 against the source's 0/0; PAL: s16 variants match GWRP01 "
                                             '(0 masked, func_diff 0 with symbols masked); u8 and s32 give 115. An '
                                             "inline's s16 local or parameter is an @ object inside the coalesce "
                                             "window, so value numbering merges the prompt's and the stores' li 0 into "
                                             'its li; the chain keeps the IR from propagating it. The local means '
                                             'nothing: fakematch; fakematch',
 'PAL: inline u8 local, P = prompt = 0': "2026-12-19: 0/0 against the source's 0/0; PAL: s16 variants match GWRP01 (0 "
                                         "masked, func_diff 0 with symbols masked); u8 and s32 give 115. An inline's "
                                         's16 local or parameter is an @ object inside the coalesce window, so value '
                                         "numbering merges the prompt's and the stores' li 0 into its li; the chain "
                                         'keeps the IR from propagating it. The local means nothing: fakematch; '
                                         'fakematch',
 'PAL: inline s32 local, P = prompt = 0': "2026-12-19: 0/0 against the source's 0/0; PAL: s16 variants match GWRP01 (0 "
                                          "masked, func_diff 0 with symbols masked); u8 and s32 give 115. An inline's "
                                          's16 local or parameter is an @ object inside the coalesce window, so value '
                                          "numbering merges the prompt's and the stores' li 0 into its li; the chain "
                                          'keeps the IR from propagating it. The local means nothing: fakematch; '
                                          'fakematch',
 'chain T = S = 0': "2026-12-19: 0/0 against the source's 0/0; PAL (try_variants --version GWRP01): 115 or worse "
                    '(chained wrap stores, loops over the descriptors unroll to the same code, P = FALSE; the TEXGet '
                    'calls as a loop 31/33, P after the load 15/8)',
 'chain S = T = 0': "2026-12-19: 12/12 against the source's 0/0; PAL (try_variants --version GWRP01): 115 or worse "
                    '(chained wrap stores, loops over the descriptors unroll to the same code, P = FALSE; the TEXGet '
                    'calls as a loop 31/33, P after the load 15/8)',
 'tex loop': "2026-12-19: 47/34 against the source's 0/0; PAL (try_variants --version GWRP01): 115 or worse (chained "
             'wrap stores, loops over the descriptors unroll to the same code, P = FALSE; the TEXGet calls as a loop '
             '31/33, P after the load 15/8)',
 'tex loop + loop i stores': "2026-12-19: 97/84 against the source's 0/0; PAL (try_variants --version GWRP01): 115 or "
                             'worse (chained wrap stores, loops over the descriptors unroll to the same code, P = '
                             'FALSE; the TEXGet calls as a loop 31/33, P after the load 15/8)',
 'P = FALSE': "2026-12-19: 0/0 against the source's 0/0; PAL (try_variants --version GWRP01): 115 or worse (chained "
              'wrap stores, loops over the descriptors unroll to the same code, P = FALSE; the TEXGet calls as a loop '
              '31/33, P after the load 15/8)',
 'P after load': "2026-12-19: 0/0 against the source's 0/0; PAL (try_variants --version GWRP01): 115 or worse (chained "
                 'wrap stores, loops over the descriptors unroll to the same code, P = FALSE; the TEXGet calls as a '
                 'loop 31/33, P after the load 15/8)',
 'loop i stores from 0': "2026-12-19: 50/50 against the source's 0/0; PAL (try_variants --version GWRP01): 115 or "
                         'worse (chained wrap stores, loops over the descriptors unroll to the same code, P = FALSE; '
                         'the TEXGet calls as a loop 31/33, P after the load 15/8)',
 'while loop stores': "2026-12-19: 50/50 against the source's 0/0; PAL (try_variants --version GWRP01): 115 or worse "
                      '(chained wrap stores, loops over the descriptors unroll to the same code, P = FALSE; the TEXGet '
                      'calls as a loop 31/33, P after the load 15/8)',
 's16 x loopdepth probe': "2026-12-19: 51/51 against the source's 0/0; PAL (try_variants --version GWRP01): 115 or "
                          'worse (chained wrap stores, loops over the descriptors unroll to the same code, P = FALSE; '
                          'the TEXGet calls as a loop 31/33, P after the load 15/8)',
 'file, then P': "2026-12-19: 0/0 against the source's 0/0; PAL: 115, the file name in a local (file, filename, block "
                 'local) changes nothing',
 'P, then file': "2026-12-19: 0/0 against the source's 0/0; PAL: 115, the file name in a local (file, filename, block "
                 'local) changes nothing',
 'filename local, then P': "2026-12-19: 50/50 against the source's 0/0; PAL: 115, the file name in a local (file, "
                           'filename, block local) changes nothing',
 'P, then filename local': "2026-12-19: 50/50 against the source's 0/0; PAL: 115, the file name in a local (file, "
                           'filename, block local) changes nothing',
 'block filename, then P': "2026-12-19: 0/0 against the source's 0/0; PAL: 115, the file name in a local (file, "
                           'filename, block local) changes nothing',
 'block filename, P first': "2026-12-19: 0/0 against the source's 0/0; PAL: 115, the file name in a local (file, "
                            'filename, block local) changes nothing',
 'inline returns P = 0': "2026-12-19: 0/0 against the source's 0/0; PAL: 115; an inline's parameter set from a "
                         'constant is propagated',
 'inline s16 param set in body': "2026-12-19: 0/0 against the source's 0/0; PAL: 115; an inline's parameter set from a "
                                 'constant is propagated'}
