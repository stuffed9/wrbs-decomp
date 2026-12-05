# Spellings tried on wrStatus:DrawTurboHUD, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'pips pointer local': [('    static u16 blinkFrames;\n    u32 i;\n',
                         '    static u16 blinkFrames;\n    u32 i;\n    s32* pips;\n'),
                        ('    TurboPipsShown[player] = HudDisplayedTurboMeter[player] / 15;\n'
                         '    if (TurboPipsShown[player] > 5) {\n'
                         '        TurboPipsShown[player] = 5;\n'
                         '    }\n',
                         '    pips = &TurboPipsShown[player];\n'
                         '    *pips = HudDisplayedTurboMeter[player] / 15;\n'
                         '    if (*pips > 5) {\n'
                         '        *pips = 5;\n'
                         '    }\n'),
                        ('i < TurboPipsShown[player] && i < 4', 'i < *pips && i < 4')],
 'pips pointer local first decl': [('    static u16 blinkFrames;\n    u32 i;\n',
                                    '    static u16 blinkFrames;\n    s32* pips;\n    u32 i;\n'),
                                   ('    TurboPipsShown[player] = HudDisplayedTurboMeter[player] / 15;\n'
                                    '    if (TurboPipsShown[player] > 5) {\n'
                                    '        TurboPipsShown[player] = 5;\n'
                                    '    }\n',
                                    '    pips = &TurboPipsShown[player];\n'
                                    '    *pips = HudDisplayedTurboMeter[player] / 15;\n'
                                    '    if (*pips > 5) {\n'
                                    '        *pips = 5;\n'
                                    '    }\n'),
                                   ('i < TurboPipsShown[player] && i < 4', 'i < *pips && i < 4')],
 'meter pointer local': [('    static u16 blinkFrames;\n    u32 i;\n',
                          '    static u16 blinkFrames;\n    u32 i;\n    s32* meter;\n'),
                         ('    TurboPipsShown[player] = HudDisplayedTurboMeter[player] / 15;\n'
                          '    if (TurboPipsShown[player] > 5) {\n'
                          '        TurboPipsShown[player] = 5;\n'
                          '    }\n',
                          '    meter = &HudDisplayedTurboMeter[player];\n'
                          '    TurboPipsShown[player] = *meter / 15;\n'
                          '    if (TurboPipsShown[player] > 5) {\n'
                          '        TurboPipsShown[player] = 5;\n'
                          '    }\n'),
                         ('if (HudDisplayedTurboMeter[player] >= 75 ||', 'if (*meter >= 75 ||')],
 'pos pointer in loop': [('    for (i = 0; i < TurboPipsShown[player] && i < 4; i++) {\n'
                          '        DrawSpriteUntinted(MessageSpritePtr, TurboPipPositions[i][0], '
                          'TurboPipPositions[i][1]);\n'
                          '    }\n',
                          '    for (i = 0; i < TurboPipsShown[player] && i < 4; i++) {\n'
                          '        u16* pos = TurboPipPositions[i];\n'
                          '        DrawSpriteUntinted(MessageSpritePtr, pos[0], pos[1]);\n'
                          '    }\n')],
 'explicit f32 casts': [('TurboPipPositions[i][0], TurboPipPositions[i][1]',
                         '(f32)TurboPipPositions[i][0], (f32)TurboPipPositions[i][1]')],
 'while loop': [('    for (i = 0; i < TurboPipsShown[player] && i < 4; i++) {\n'
                 '        DrawSpriteUntinted(MessageSpritePtr, TurboPipPositions[i][0], TurboPipPositions[i][1]);\n'
                 '    }\n',
                 '    i = 0;\n'
                 '    while (i < TurboPipsShown[player] && i < 4) {\n'
                 '        DrawSpriteUntinted(MessageSpritePtr, TurboPipPositions[i][0], TurboPipPositions[i][1]);\n'
                 '        i++;\n'
                 '    }\n')],
 's32 i with u32 cast': [('    static u16 blinkFrames;\n    u32 i;\n', '    static u16 blinkFrames;\n    s32 i;\n'),
                         ('i < TurboPipsShown[player] && i < 4', '(u32)i < TurboPipsShown[player] && (u32)i < 4')],
 'descriptor 41 before pips': [('    TurboPipsShown[player] = HudDisplayedTurboMeter[player] / 15;\n'
                                '    if (TurboPipsShown[player] > 5) {\n'
                                '        TurboPipsShown[player] = 5;\n'
                                '    }\n'
                                '    MessageSpritePtr->descriptor = 41;\n',
                                '    MessageSpritePtr->descriptor = 41;\n'
                                '    TurboPipsShown[player] = HudDisplayedTurboMeter[player] / 15;\n'
                                '    if (TurboPipsShown[player] > 5) {\n'
                                '        TurboPipsShown[player] = 5;\n'
                                '    }\n')],
 'loop 4 first': [('i < TurboPipsShown[player] && i < 4', 'i < 4 && i < TurboPipsShown[player]')],
 'x y f32 locals': [('    static u16 blinkFrames;\n    u32 i;\n',
                     '    static u16 blinkFrames;\n    u32 i;\n    f32 x;\n    f32 y;\n'),
                    ('    for (i = 0; i < TurboPipsShown[player] && i < 4; i++) {\n'
                     '        DrawSpriteUntinted(MessageSpritePtr, TurboPipPositions[i][0], TurboPipPositions[i][1]);\n'
                     '    }\n',
                     '    for (i = 0; i < TurboPipsShown[player] && i < 4; i++) {\n'
                     '        x = TurboPipPositions[i][0];\n'
                     '        y = TurboPipPositions[i][1];\n'
                     '        DrawSpriteUntinted(MessageSpritePtr, x, y);\n'
                     '    }\n')],
 'clamp ternary': [('    if (TurboPipsShown[player] > 5) {\n        TurboPipsShown[player] = 5;\n    }\n',
                    '    TurboPipsShown[player] = TurboPipsShown[player] > 5 ? 5 : TurboPipsShown[player];\n')],
 'clamp >= 6': [('if (TurboPipsShown[player] > 5) {', 'if (TurboPipsShown[player] >= 6) {')],
 'pips at 841 loop uses meter/15': [('i < TurboPipsShown[player] && i < 4',
                                     'i < HudDisplayedTurboMeter[player] / 15 && i < 4')],
 'loop index s32 TurboPipsShown u32 cast': [('i < TurboPipsShown[player] && i < 4',
                                             'i < (u32)TurboPipsShown[player] && i < 4')],
 'both pointers decl pips meter i assign pips first': [('    static u16 blinkFrames;\n    u32 i;\n',
                                                        '    static u16 blinkFrames;\n'
                                                        '    s32* pips;\n'
                                                        '    s32* meter;\n'
                                                        '    u32 i;\n'),
                                                       ('    TurboPipsShown[player] = HudDisplayedTurboMeter[player] / '
                                                        '15;\n'
                                                        '    if (TurboPipsShown[player] > 5) {\n'
                                                        '        TurboPipsShown[player] = 5;\n'
                                                        '    }\n',
                                                        '    pips = &TurboPipsShown[player];\n'
                                                        '    meter = &HudDisplayedTurboMeter[player];\n'
                                                        '    *pips = *meter / 15;\n'
                                                        '    if (*pips > 5) {\n'
                                                        '        *pips = 5;\n'
                                                        '    }\n'),
                                                       ('i < TurboPipsShown[player] && i < 4', 'i < *pips && i < 4'),
                                                       ('if (HudDisplayedTurboMeter[player] >= 75 ||',
                                                        'if (*meter >= 75 ||')],
 'both pointers decl pips meter i assign meter first': [('    static u16 blinkFrames;\n    u32 i;\n',
                                                         '    static u16 blinkFrames;\n'
                                                         '    s32* pips;\n'
                                                         '    s32* meter;\n'
                                                         '    u32 i;\n'),
                                                        ('    TurboPipsShown[player] = HudDisplayedTurboMeter[player] '
                                                         '/ 15;\n'
                                                         '    if (TurboPipsShown[player] > 5) {\n'
                                                         '        TurboPipsShown[player] = 5;\n'
                                                         '    }\n',
                                                         '    meter = &HudDisplayedTurboMeter[player];\n'
                                                         '    pips = &TurboPipsShown[player];\n'
                                                         '    *pips = *meter / 15;\n'
                                                         '    if (*pips > 5) {\n'
                                                         '        *pips = 5;\n'
                                                         '    }\n'),
                                                        ('i < TurboPipsShown[player] && i < 4', 'i < *pips && i < 4'),
                                                        ('if (HudDisplayedTurboMeter[player] >= 75 ||',
                                                         'if (*meter >= 75 ||')],
 'both pointers decl meter pips i assign pips first': [('    static u16 blinkFrames;\n    u32 i;\n',
                                                        '    static u16 blinkFrames;\n'
                                                        '    s32* meter;\n'
                                                        '    s32* pips;\n'
                                                        '    u32 i;\n'),
                                                       ('    TurboPipsShown[player] = HudDisplayedTurboMeter[player] / '
                                                        '15;\n'
                                                        '    if (TurboPipsShown[player] > 5) {\n'
                                                        '        TurboPipsShown[player] = 5;\n'
                                                        '    }\n',
                                                        '    pips = &TurboPipsShown[player];\n'
                                                        '    meter = &HudDisplayedTurboMeter[player];\n'
                                                        '    *pips = *meter / 15;\n'
                                                        '    if (*pips > 5) {\n'
                                                        '        *pips = 5;\n'
                                                        '    }\n'),
                                                       ('i < TurboPipsShown[player] && i < 4', 'i < *pips && i < 4'),
                                                       ('if (HudDisplayedTurboMeter[player] >= 75 ||',
                                                        'if (*meter >= 75 ||')],
 'both pointers decl meter pips i assign meter first': [('    static u16 blinkFrames;\n    u32 i;\n',
                                                         '    static u16 blinkFrames;\n'
                                                         '    s32* meter;\n'
                                                         '    s32* pips;\n'
                                                         '    u32 i;\n'),
                                                        ('    TurboPipsShown[player] = HudDisplayedTurboMeter[player] '
                                                         '/ 15;\n'
                                                         '    if (TurboPipsShown[player] > 5) {\n'
                                                         '        TurboPipsShown[player] = 5;\n'
                                                         '    }\n',
                                                         '    meter = &HudDisplayedTurboMeter[player];\n'
                                                         '    pips = &TurboPipsShown[player];\n'
                                                         '    *pips = *meter / 15;\n'
                                                         '    if (*pips > 5) {\n'
                                                         '        *pips = 5;\n'
                                                         '    }\n'),
                                                        ('i < TurboPipsShown[player] && i < 4', 'i < *pips && i < 4'),
                                                        ('if (HudDisplayedTurboMeter[player] >= 75 ||',
                                                         'if (*meter >= 75 ||')],
 'both pointers decl i pips meter assign pips first': [('    static u16 blinkFrames;\n    u32 i;\n',
                                                        '    static u16 blinkFrames;\n'
                                                        '    u32 i;\n'
                                                        '    s32* pips;\n'
                                                        '    s32* meter;\n'),
                                                       ('    TurboPipsShown[player] = HudDisplayedTurboMeter[player] / '
                                                        '15;\n'
                                                        '    if (TurboPipsShown[player] > 5) {\n'
                                                        '        TurboPipsShown[player] = 5;\n'
                                                        '    }\n',
                                                        '    pips = &TurboPipsShown[player];\n'
                                                        '    meter = &HudDisplayedTurboMeter[player];\n'
                                                        '    *pips = *meter / 15;\n'
                                                        '    if (*pips > 5) {\n'
                                                        '        *pips = 5;\n'
                                                        '    }\n'),
                                                       ('i < TurboPipsShown[player] && i < 4', 'i < *pips && i < 4'),
                                                       ('if (HudDisplayedTurboMeter[player] >= 75 ||',
                                                        'if (*meter >= 75 ||')],
 'both pointers decl i pips meter assign meter first': [('    static u16 blinkFrames;\n    u32 i;\n',
                                                         '    static u16 blinkFrames;\n'
                                                         '    u32 i;\n'
                                                         '    s32* pips;\n'
                                                         '    s32* meter;\n'),
                                                        ('    TurboPipsShown[player] = HudDisplayedTurboMeter[player] '
                                                         '/ 15;\n'
                                                         '    if (TurboPipsShown[player] > 5) {\n'
                                                         '        TurboPipsShown[player] = 5;\n'
                                                         '    }\n',
                                                         '    meter = &HudDisplayedTurboMeter[player];\n'
                                                         '    pips = &TurboPipsShown[player];\n'
                                                         '    *pips = *meter / 15;\n'
                                                         '    if (*pips > 5) {\n'
                                                         '        *pips = 5;\n'
                                                         '    }\n'),
                                                        ('i < TurboPipsShown[player] && i < 4', 'i < *pips && i < 4'),
                                                        ('if (HudDisplayedTurboMeter[player] >= 75 ||',
                                                         'if (*meter >= 75 ||')],
 'both pointers decl i meter pips assign pips first': [('    static u16 blinkFrames;\n    u32 i;\n',
                                                        '    static u16 blinkFrames;\n'
                                                        '    u32 i;\n'
                                                        '    s32* meter;\n'
                                                        '    s32* pips;\n'),
                                                       ('    TurboPipsShown[player] = HudDisplayedTurboMeter[player] / '
                                                        '15;\n'
                                                        '    if (TurboPipsShown[player] > 5) {\n'
                                                        '        TurboPipsShown[player] = 5;\n'
                                                        '    }\n',
                                                        '    pips = &TurboPipsShown[player];\n'
                                                        '    meter = &HudDisplayedTurboMeter[player];\n'
                                                        '    *pips = *meter / 15;\n'
                                                        '    if (*pips > 5) {\n'
                                                        '        *pips = 5;\n'
                                                        '    }\n'),
                                                       ('i < TurboPipsShown[player] && i < 4', 'i < *pips && i < 4'),
                                                       ('if (HudDisplayedTurboMeter[player] >= 75 ||',
                                                        'if (*meter >= 75 ||')],
 'both pointers decl i meter pips assign meter first': [('    static u16 blinkFrames;\n    u32 i;\n',
                                                         '    static u16 blinkFrames;\n'
                                                         '    u32 i;\n'
                                                         '    s32* meter;\n'
                                                         '    s32* pips;\n'),
                                                        ('    TurboPipsShown[player] = HudDisplayedTurboMeter[player] '
                                                         '/ 15;\n'
                                                         '    if (TurboPipsShown[player] > 5) {\n'
                                                         '        TurboPipsShown[player] = 5;\n'
                                                         '    }\n',
                                                         '    meter = &HudDisplayedTurboMeter[player];\n'
                                                         '    pips = &TurboPipsShown[player];\n'
                                                         '    *pips = *meter / 15;\n'
                                                         '    if (*pips > 5) {\n'
                                                         '        *pips = 5;\n'
                                                         '    }\n'),
                                                        ('i < TurboPipsShown[player] && i < 4', 'i < *pips && i < 4'),
                                                        ('if (HudDisplayedTurboMeter[player] >= 75 ||',
                                                         'if (*meter >= 75 ||')],
 'shown array base local': [('    static u16 blinkFrames;\n    u32 i;\n',
                             '    static u16 blinkFrames;\n    u32 i;\n    s32* shown = TurboPipsShown;\n'),
                            ('    TurboPipsShown[player] = HudDisplayedTurboMeter[player] / 15;\n'
                             '    if (TurboPipsShown[player] > 5) {\n'
                             '        TurboPipsShown[player] = 5;\n'
                             '    }\n'
                             '    MessageSpritePtr->descriptor = 41;\n'
                             '    for (i = 0; i < TurboPipsShown[player] && i < 4; i++) {\n',
                             '    shown[player] = HudDisplayedTurboMeter[player] / 15;\n'
                             '    if (shown[player] > 5) {\n'
                             '        shown[player] = 5;\n'
                             '    }\n'
                             '    MessageSpritePtr->descriptor = 41;\n'
                             '    for (i = 0; i < shown[player] && i < 4; i++) {\n')],
 'meters array base local': [('    static u16 blinkFrames;\n    u32 i;\n',
                              '    static u16 blinkFrames;\n    u32 i;\n    s32* meters = HudDisplayedTurboMeter;\n'),
                             ('    TurboPipsShown[player] = HudDisplayedTurboMeter[player] / 15;\n'
                              '    if (TurboPipsShown[player] > 5) {\n'
                              '        TurboPipsShown[player] = 5;\n'
                              '    }\n'
                              '    MessageSpritePtr->descriptor = 41;\n'
                              '    for (i = 0; i < TurboPipsShown[player] && i < 4; i++) {\n',
                              '    TurboPipsShown[player] = meters[player] / 15;\n'
                              '    if (TurboPipsShown[player] > 5) {\n'
                              '        TurboPipsShown[player] = 5;\n'
                              '    }\n'
                              '    MessageSpritePtr->descriptor = 41;\n'
                              '    for (i = 0; i < TurboPipsShown[player] && i < 4; i++) {\n'),
                             ('    if (HudDisplayedTurboMeter[player] >= 75 || JetSkis[player].turboFramesLeft',
                              '    if (meters[player] >= 75 || JetSkis[player].turboFramesLeft')],
 'both array base locals': [('    static u16 blinkFrames;\n    u32 i;\n',
                             '    static u16 blinkFrames;\n'
                             '    u32 i;\n'
                             '    s32* shown = TurboPipsShown;\n'
                             '    s32* meters = HudDisplayedTurboMeter;\n'),
                            ('    TurboPipsShown[player] = HudDisplayedTurboMeter[player] / 15;\n'
                             '    if (TurboPipsShown[player] > 5) {\n'
                             '        TurboPipsShown[player] = 5;\n'
                             '    }\n'
                             '    MessageSpritePtr->descriptor = 41;\n'
                             '    for (i = 0; i < TurboPipsShown[player] && i < 4; i++) {\n',
                             '    shown[player] = meters[player] / 15;\n'
                             '    if (shown[player] > 5) {\n'
                             '        shown[player] = 5;\n'
                             '    }\n'
                             '    MessageSpritePtr->descriptor = 41;\n'
                             '    for (i = 0; i < shown[player] && i < 4; i++) {\n'),
                            ('    if (HudDisplayedTurboMeter[player] >= 75 || JetSkis[player].turboFramesLeft',
                             '    if (meters[player] >= 75 || JetSkis[player].turboFramesLeft')],
 'shown base local assigned after if': [('    static u16 blinkFrames;\n    u32 i;\n',
                                         '    static u16 blinkFrames;\n    u32 i;\n    s32* shown;\n'),
                                        ('    TurboPipsShown[player] = HudDisplayedTurboMeter[player] / 15;\n'
                                         '    if (TurboPipsShown[player] > 5) {\n'
                                         '        TurboPipsShown[player] = 5;\n'
                                         '    }\n'
                                         '    MessageSpritePtr->descriptor = 41;\n'
                                         '    for (i = 0; i < TurboPipsShown[player] && i < 4; i++) {\n',
                                         '    shown = TurboPipsShown;\n'
                                         '    shown[player] = HudDisplayedTurboMeter[player] / 15;\n'
                                         '    if (shown[player] > 5) {\n'
                                         '        shown[player] = 5;\n'
                                         '    }\n'
                                         '    MessageSpritePtr->descriptor = 41;\n'
                                         '    for (i = 0; i < shown[player] && i < 4; i++) {\n')],
 'player local copy': [('void DrawTurboHUD(s32 player) {', 'void DrawTurboHUD(s32 p) {'),
                       ('    static u16 blinkFrames;\n    u32 i;\n',
                        '    static u16 blinkFrames;\n    u32 i;\n    s32 player = p;\n')]}

TRIED = {'pips pointer local': "2026-12-04: 17/0 against the source's 17/0",
 'pips pointer local first decl': "2026-12-04: 17/0 against the source's 17/0",
 'meter pointer local': "2026-12-04: 17/0 against the source's 17/0",
 'pos pointer in loop': "2026-12-04: 26/8 against the source's 17/0",
 'explicit f32 casts': "2026-12-04: 17/0 against the source's 17/0",
 'while loop': "2026-12-04: 17/0 against the source's 17/0",
 's32 i with u32 cast': "2026-12-04: 17/0 against the source's 17/0",
 'descriptor 41 before pips': "2026-12-04: 26/11 against the source's 17/0",
 'loop 4 first': "2026-12-04: 21/4 against the source's 17/0",
 'x y f32 locals': "2026-12-04: 26/8 against the source's 17/0",
 'clamp ternary': "2026-12-04: 24/9 against the source's 17/0",
 'clamp >= 6': "2026-12-04: 19/2 against the source's 17/0",
 'pips at 841 loop uses meter/15': "2026-12-04: 33/9 against the source's 17/0",
 'loop index s32 TurboPipsShown u32 cast': "2026-12-04: 17/0 against the source's 17/0",
 'both pointers decl pips meter i assign pips first': "2026-12-04: 17/0 against the source's 17/0",
 'both pointers decl pips meter i assign meter first': "2026-12-04: 17/0 against the source's 17/0",
 'both pointers decl meter pips i assign pips first': "2026-12-04: 17/0 against the source's 17/0",
 'both pointers decl meter pips i assign meter first': "2026-12-04: 17/0 against the source's 17/0",
 'both pointers decl i pips meter assign pips first': "2026-12-04: 17/0 against the source's 17/0",
 'both pointers decl i pips meter assign meter first': "2026-12-04: 17/0 against the source's 17/0",
 'both pointers decl i meter pips assign pips first': "2026-12-04: 17/0 against the source's 17/0",
 'both pointers decl i meter pips assign meter first': "2026-12-04: 17/0 against the source's 17/0",
 'shown array base local': "2026-12-05: 26/4 against the source's 17/0",
 'meters array base local': "2026-12-05: 22/4 against the source's 17/0",
 'both array base locals': "2026-12-05: 29/7 against the source's 17/0",
 'shown base local assigned after if': "2026-12-05: 20/4 against the source's 17/0",
 'player local copy': "2026-12-05: 17/0 against the source's 17/0"}
