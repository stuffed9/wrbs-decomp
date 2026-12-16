# Spellings tried on wrMainMenu:DrawCharacterSelect, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'pad first': [('void DrawCharacterSelect(void) {\n    s32 fadeAlpha;\n',
                'void DrawCharacterSelect(void) {\n    u8 _[4];\n    s32 fadeAlpha;\n')],
 'block pad': [('        u8 alpha = MenuTransitionOpacityR.a;\n'
                '\n'
                '        CopyMovieFrame();\n'
                '        WaveBGDraw();\n'
                '        if (MenuTransitionState == 4 || MenuTransitionState == 6) {',
                '        u8 alpha = MenuTransitionOpacityR.a;\n'
                '        u8 _[4];\n'
                '\n'
                '        CopyMovieFrame();\n'
                '        WaveBGDraw();\n'
                '        if (MenuTransitionState == 4 || MenuTransitionState == 6) {')],
 'pad8': [('    s32 step;\n    PAD_STACK(12);\n', '    s32 step;\n    PAD_STACK(8);\n')],
 'header': [('    s32 step;\n    PAD_STACK(12);\n', '    s32 step;\n    s32 headerAlpha;\n    PAD_STACK(8);\n'),
            ('    DrawMenuHeaderRect(MenuFadeInOutVar * 186 / 255);\n'
             '    CurrentMenuSpritePtr->descriptor = 10;\n'
             '    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);\n'
             '    CurrentMenuSpritePtr->descriptor = MenuModeTitleDescriptors',
             '    headerAlpha = MenuFadeInOutVar * 186 / 255;\n'
             '    DrawMenuHeaderRect(headerAlpha);\n'
             '    CurrentMenuSpritePtr->descriptor = 10;\n'
             '    DrawSpriteUntinted(CurrentMenuSpritePtr, 0.0f, 32.0f);\n'
             '    CurrentMenuSpritePtr->descriptor = MenuModeTitleDescriptors')],
 'dimmed': [('    s32 step;\n    PAD_STACK(12);\n', '    s32 step;\n    s32 dimmed;\n    PAD_STACK(8);\n'),
            ('    MenuFadeAlpha = (f32)(fadeAlpha * MenuMovieDimAlpha) / 255.0f;\n'
             '    CurrentMenuSpritePtr->descriptor = 34;',
             '    dimmed = (f32)(fadeAlpha * MenuMovieDimAlpha) / 255.0f;\n'
             '    MenuFadeAlpha = dimmed;\n'
             '    CurrentMenuSpritePtr->descriptor = 34;')],
 'alpha_s32': [('    u32 color = 0xFFC800FF;\n'
                '\n'
                '    CurrentMenuSpritePtr->descriptor = 13;\n'
                '    CurrentMenuSpritePtr->color1 = color;\n'
                '    CurrentMenuSpritePtr->alpha = 255.0f * MenuArrowTransparencyVal;\n'
                '    DrawSpriteTinted(CurrentMenuSpritePtr, 67, 311);\n',
                '    s32 alpha = 255.0f * MenuArrowTransparencyVal;\n'
                '\n'
                '    CurrentMenuSpritePtr->descriptor = 13;\n'
                '    CurrentMenuSpritePtr->color1 = 0xFFC800FF;\n'
                '    CurrentMenuSpritePtr->alpha = alpha;\n'
                '    DrawSpriteTinted(CurrentMenuSpritePtr, 67, 311);\n')],
 'alpha_u8': [('    u32 color = 0xFFC800FF;\n'
               '\n'
               '    CurrentMenuSpritePtr->descriptor = 13;\n'
               '    CurrentMenuSpritePtr->color1 = color;\n'
               '    CurrentMenuSpritePtr->alpha = 255.0f * MenuArrowTransparencyVal;\n'
               '    DrawSpriteTinted(CurrentMenuSpritePtr, 67, 311);\n',
               '    u8 alpha = 255.0f * MenuArrowTransparencyVal;\n'
               '\n'
               '    CurrentMenuSpritePtr->descriptor = 13;\n'
               '    CurrentMenuSpritePtr->color1 = 0xFFC800FF;\n'
               '    CurrentMenuSpritePtr->alpha = alpha;\n'
               '    DrawSpriteTinted(CurrentMenuSpritePtr, 67, 311);\n')],
 'desc': [('    u32 color = 0xFFC800FF;\n'
           '\n'
           '    CurrentMenuSpritePtr->descriptor = 13;\n'
           '    CurrentMenuSpritePtr->color1 = color;\n'
           '    CurrentMenuSpritePtr->alpha = 255.0f * MenuArrowTransparencyVal;\n'
           '    DrawSpriteTinted(CurrentMenuSpritePtr, 67, 311);\n',
           '    s16 descriptor = 13;\n'
           '\n'
           '    CurrentMenuSpritePtr->descriptor = descriptor;\n'
           '    CurrentMenuSpritePtr->color1 = 0xFFC800FF;\n'
           '    CurrentMenuSpritePtr->alpha = 255.0f * MenuArrowTransparencyVal;\n'
           '    DrawSpriteTinted(CurrentMenuSpritePtr, 67, 311);\n')],
 'color_alpha': [('    u32 color = 0xFFC800FF;\n'
                  '\n'
                  '    CurrentMenuSpritePtr->descriptor = 13;\n'
                  '    CurrentMenuSpritePtr->color1 = color;\n'
                  '    CurrentMenuSpritePtr->alpha = 255.0f * MenuArrowTransparencyVal;\n'
                  '    DrawSpriteTinted(CurrentMenuSpritePtr, 67, 311);\n',
                  '    u32 color = 0xFFC800FF;\n'
                  '    s32 alpha = 255.0f * MenuArrowTransparencyVal;\n'
                  '\n'
                  '    CurrentMenuSpritePtr->descriptor = 13;\n'
                  '    CurrentMenuSpritePtr->color1 = color;\n'
                  '    CurrentMenuSpritePtr->alpha = alpha;\n'
                  '    DrawSpriteTinted(CurrentMenuSpritePtr, 67, 311);\n'),
                 ('    s32 step;\n    PAD_STACK(8);\n', '    s32 step;\n    PAD_STACK(4);\n')],
 'color_alpha0': [('    u32 color = 0xFFC800FF;\n'
                   '\n'
                   '    CurrentMenuSpritePtr->descriptor = 13;\n'
                   '    CurrentMenuSpritePtr->color1 = color;\n'
                   '    CurrentMenuSpritePtr->alpha = 255.0f * MenuArrowTransparencyVal;\n'
                   '    DrawSpriteTinted(CurrentMenuSpritePtr, 67, 311);\n',
                   '    u32 color = 0xFFC800FF;\n'
                   '    s32 alpha = 255.0f * MenuArrowTransparencyVal;\n'
                   '\n'
                   '    CurrentMenuSpritePtr->descriptor = 13;\n'
                   '    CurrentMenuSpritePtr->color1 = color;\n'
                   '    CurrentMenuSpritePtr->alpha = alpha;\n'
                   '    DrawSpriteTinted(CurrentMenuSpritePtr, 67, 311);\n')],
 'alpha_color': [('    u32 color = 0xFFC800FF;\n'
                  '\n'
                  '    CurrentMenuSpritePtr->descriptor = 13;\n'
                  '    CurrentMenuSpritePtr->color1 = color;\n'
                  '    CurrentMenuSpritePtr->alpha = 255.0f * MenuArrowTransparencyVal;\n'
                  '    DrawSpriteTinted(CurrentMenuSpritePtr, 67, 311);\n',
                  '    s32 alpha = 255.0f * MenuArrowTransparencyVal;\n'
                  '    u32 color = 0xFFC800FF;\n'
                  '\n'
                  '    CurrentMenuSpritePtr->descriptor = 13;\n'
                  '    CurrentMenuSpritePtr->color1 = color;\n'
                  '    CurrentMenuSpritePtr->alpha = alpha;\n'
                  '    DrawSpriteTinted(CurrentMenuSpritePtr, 67, 311);\n'),
                 ('    s32 step;\n    PAD_STACK(8);\n', '    s32 step;\n    PAD_STACK(4);\n')],
 'color_desc': [('    u32 color = 0xFFC800FF;\n'
                 '\n'
                 '    CurrentMenuSpritePtr->descriptor = 13;\n'
                 '    CurrentMenuSpritePtr->color1 = color;\n'
                 '    CurrentMenuSpritePtr->alpha = 255.0f * MenuArrowTransparencyVal;\n'
                 '    DrawSpriteTinted(CurrentMenuSpritePtr, 67, 311);\n',
                 '    u32 color = 0xFFC800FF;\n'
                 '    s16 descriptor = 13;\n'
                 '\n'
                 '    CurrentMenuSpritePtr->descriptor = descriptor;\n'
                 '    CurrentMenuSpritePtr->color1 = color;\n'
                 '    CurrentMenuSpritePtr->alpha = 255.0f * MenuArrowTransparencyVal;\n'
                 '    DrawSpriteTinted(CurrentMenuSpritePtr, 67, 311);\n'),
                ('    s32 step;\n    PAD_STACK(8);\n', '    s32 step;\n    PAD_STACK(4);\n')],
 'desc_color': [('    u32 color = 0xFFC800FF;\n'
                 '\n'
                 '    CurrentMenuSpritePtr->descriptor = 13;\n'
                 '    CurrentMenuSpritePtr->color1 = color;\n'
                 '    CurrentMenuSpritePtr->alpha = 255.0f * MenuArrowTransparencyVal;\n'
                 '    DrawSpriteTinted(CurrentMenuSpritePtr, 67, 311);\n',
                 '    s16 descriptor = 13;\n'
                 '    u32 color = 0xFFC800FF;\n'
                 '\n'
                 '    CurrentMenuSpritePtr->descriptor = descriptor;\n'
                 '    CurrentMenuSpritePtr->color1 = color;\n'
                 '    CurrentMenuSpritePtr->alpha = 255.0f * MenuArrowTransparencyVal;\n'
                 '    DrawSpriteTinted(CurrentMenuSpritePtr, 67, 311);\n'),
                ('    s32 step;\n    PAD_STACK(8);\n', '    s32 step;\n    PAD_STACK(4);\n')],
 'color_xy': [('    u32 color = 0xFFC800FF;\n'
               '\n'
               '    CurrentMenuSpritePtr->descriptor = 13;\n'
               '    CurrentMenuSpritePtr->color1 = color;\n'
               '    CurrentMenuSpritePtr->alpha = 255.0f * MenuArrowTransparencyVal;\n'
               '    DrawSpriteTinted(CurrentMenuSpritePtr, 67, 311);\n',
               '    u32 color = 0xFFC800FF;\n'
               '    s32 x = 67;\n'
               '    s32 y = 311;\n'
               '\n'
               '    CurrentMenuSpritePtr->descriptor = 13;\n'
               '    CurrentMenuSpritePtr->color1 = color;\n'
               '    CurrentMenuSpritePtr->alpha = 255.0f * MenuArrowTransparencyVal;\n'
               '    DrawSpriteTinted(CurrentMenuSpritePtr, x, y);\n'),
              ('    s32 step;\n    PAD_STACK(8);\n', '    s32 step;\n')],
 'color_xy4': [('    u32 color = 0xFFC800FF;\n'
                '\n'
                '    CurrentMenuSpritePtr->descriptor = 13;\n'
                '    CurrentMenuSpritePtr->color1 = color;\n'
                '    CurrentMenuSpritePtr->alpha = 255.0f * MenuArrowTransparencyVal;\n'
                '    DrawSpriteTinted(CurrentMenuSpritePtr, 67, 311);\n',
                '    u32 color = 0xFFC800FF;\n'
                '    s32 x = 67;\n'
                '    s32 y = 311;\n'
                '\n'
                '    CurrentMenuSpritePtr->descriptor = 13;\n'
                '    CurrentMenuSpritePtr->color1 = color;\n'
                '    CurrentMenuSpritePtr->alpha = 255.0f * MenuArrowTransparencyVal;\n'
                '    DrawSpriteTinted(CurrentMenuSpritePtr, x, y);\n'),
               ('    s32 step;\n    PAD_STACK(8);\n', '    s32 step;\n    PAD_STACK(4);\n')],
 'helper_color_first': [('    CurrentMenuSpritePtr->descriptor = 13;\n    CurrentMenuSpritePtr->color1 = color;\n',
                         '    CurrentMenuSpritePtr->color1 = color;\n    CurrentMenuSpritePtr->descriptor = 13;\n')],
 'helper_desc_param': [('static void DrawCharacterSelectArrow(void) {',
                        'static void DrawCharacterSelectArrow(s16 descriptor) {'),
                       ('    CurrentMenuSpritePtr->descriptor = 13;\n    CurrentMenuSpritePtr->color1 = color;\n',
                        '    CurrentMenuSpritePtr->descriptor = descriptor;\n'
                        '    CurrentMenuSpritePtr->color1 = color;\n'),
                       ('    DrawCharacterSelectArrow();', '    DrawCharacterSelectArrow(13);')],
 'helper_xy_params': [('static void DrawCharacterSelectArrow(void) {',
                       'static void DrawCharacterSelectArrow(s32 x, s32 y) {'),
                      ('DrawSpriteTinted(CurrentMenuSpritePtr, 67, 311);\n    CurrentMenuSpritePtr->alpha = 255;\n}',
                       'DrawSpriteTinted(CurrentMenuSpritePtr, x, y);\n    CurrentMenuSpritePtr->alpha = 255;\n}'),
                      ('    DrawCharacterSelectArrow();', '    DrawCharacterSelectArrow(67, 311);')],
 'p_color': [('static void DrawCharacterSelectArrow(void) {\n'
              '    u32 color = 0xFFC800FF;\n'
              '\n'
              '    CurrentMenuSpritePtr->descriptor = 13;\n'
              '    CurrentMenuSpritePtr->color1 = color;\n'
              '    CurrentMenuSpritePtr->alpha = 255.0f * MenuArrowTransparencyVal;\n'
              '    DrawSpriteTinted(CurrentMenuSpritePtr, 67, 311);\n'
              '    CurrentMenuSpritePtr->alpha = 255;\n'
              '}',
              'static void DrawCharacterSelectArrow(u32 color) {\n'
              '    CurrentMenuSpritePtr->descriptor = 13;\n'
              '    CurrentMenuSpritePtr->color1 = color;\n'
              '    CurrentMenuSpritePtr->alpha = 255.0f * MenuArrowTransparencyVal;\n'
              '    DrawSpriteTinted(CurrentMenuSpritePtr, 67, 311);\n'
              '    CurrentMenuSpritePtr->alpha = 255;\n'
              '}'),
             ('    DrawCharacterSelectArrow();', '    DrawCharacterSelectArrow(0xFFC800FF);')],
 'p_color_desc': [('static void DrawCharacterSelectArrow(void) {\n'
                   '    u32 color = 0xFFC800FF;\n'
                   '\n'
                   '    CurrentMenuSpritePtr->descriptor = 13;\n'
                   '    CurrentMenuSpritePtr->color1 = color;\n'
                   '    CurrentMenuSpritePtr->alpha = 255.0f * MenuArrowTransparencyVal;\n'
                   '    DrawSpriteTinted(CurrentMenuSpritePtr, 67, 311);\n'
                   '    CurrentMenuSpritePtr->alpha = 255;\n'
                   '}',
                   'static void DrawCharacterSelectArrow(u32 color, s16 descriptor) {\n'
                   '    CurrentMenuSpritePtr->descriptor = descriptor;\n'
                   '    CurrentMenuSpritePtr->color1 = color;\n'
                   '    CurrentMenuSpritePtr->alpha = 255.0f * MenuArrowTransparencyVal;\n'
                   '    DrawSpriteTinted(CurrentMenuSpritePtr, 67, 311);\n'
                   '    CurrentMenuSpritePtr->alpha = 255;\n'
                   '}'),
                  ('    DrawCharacterSelectArrow();', '    DrawCharacterSelectArrow(0xFFC800FF, 13);')],
 'p_desc_color': [('static void DrawCharacterSelectArrow(void) {\n'
                   '    u32 color = 0xFFC800FF;\n'
                   '\n'
                   '    CurrentMenuSpritePtr->descriptor = 13;\n'
                   '    CurrentMenuSpritePtr->color1 = color;\n'
                   '    CurrentMenuSpritePtr->alpha = 255.0f * MenuArrowTransparencyVal;\n'
                   '    DrawSpriteTinted(CurrentMenuSpritePtr, 67, 311);\n'
                   '    CurrentMenuSpritePtr->alpha = 255;\n'
                   '}',
                   'static void DrawCharacterSelectArrow(s16 descriptor, u32 color) {\n'
                   '    CurrentMenuSpritePtr->descriptor = descriptor;\n'
                   '    CurrentMenuSpritePtr->color1 = color;\n'
                   '    CurrentMenuSpritePtr->alpha = 255.0f * MenuArrowTransparencyVal;\n'
                   '    DrawSpriteTinted(CurrentMenuSpritePtr, 67, 311);\n'
                   '    CurrentMenuSpritePtr->alpha = 255;\n'
                   '}'),
                  ('    DrawCharacterSelectArrow();', '    DrawCharacterSelectArrow(13, 0xFFC800FF);')],
 'p_all': [('static void DrawCharacterSelectArrow(void) {\n'
            '    u32 color = 0xFFC800FF;\n'
            '\n'
            '    CurrentMenuSpritePtr->descriptor = 13;\n'
            '    CurrentMenuSpritePtr->color1 = color;\n'
            '    CurrentMenuSpritePtr->alpha = 255.0f * MenuArrowTransparencyVal;\n'
            '    DrawSpriteTinted(CurrentMenuSpritePtr, 67, 311);\n'
            '    CurrentMenuSpritePtr->alpha = 255;\n'
            '}',
            'static void DrawCharacterSelectArrow(s16 descriptor, u32 color, s32 x, s32 y) {\n'
            '    CurrentMenuSpritePtr->descriptor = descriptor;\n'
            '    CurrentMenuSpritePtr->color1 = color;\n'
            '    CurrentMenuSpritePtr->alpha = 255.0f * MenuArrowTransparencyVal;\n'
            '    DrawSpriteTinted(CurrentMenuSpritePtr, x, y);\n'
            '    CurrentMenuSpritePtr->alpha = 255;\n'
            '}'),
           ('    DrawCharacterSelectArrow();', '    DrawCharacterSelectArrow(13, 0xFFC800FF, 67, 311);')],
 'p_all_int': [('static void DrawCharacterSelectArrow(void) {\n'
                '    u32 color = 0xFFC800FF;\n'
                '\n'
                '    CurrentMenuSpritePtr->descriptor = 13;\n'
                '    CurrentMenuSpritePtr->color1 = color;\n'
                '    CurrentMenuSpritePtr->alpha = 255.0f * MenuArrowTransparencyVal;\n'
                '    DrawSpriteTinted(CurrentMenuSpritePtr, 67, 311);\n'
                '    CurrentMenuSpritePtr->alpha = 255;\n'
                '}',
                'static void DrawCharacterSelectArrow(int descriptor, u32 color, int x, int y) {\n'
                '    CurrentMenuSpritePtr->descriptor = descriptor;\n'
                '    CurrentMenuSpritePtr->color1 = color;\n'
                '    CurrentMenuSpritePtr->alpha = 255.0f * MenuArrowTransparencyVal;\n'
                '    DrawSpriteTinted(CurrentMenuSpritePtr, x, y);\n'
                '    CurrentMenuSpritePtr->alpha = 255;\n'
                '}'),
               ('    DrawCharacterSelectArrow();', '    DrawCharacterSelectArrow(13, 0xFFC800FF, 67, 311);')],
 'p_spr_all': [('static void DrawCharacterSelectArrow(void) {\n'
                '    u32 color = 0xFFC800FF;\n'
                '\n'
                '    CurrentMenuSpritePtr->descriptor = 13;\n'
                '    CurrentMenuSpritePtr->color1 = color;\n'
                '    CurrentMenuSpritePtr->alpha = 255.0f * MenuArrowTransparencyVal;\n'
                '    DrawSpriteTinted(CurrentMenuSpritePtr, 67, 311);\n'
                '    CurrentMenuSpritePtr->alpha = 255;\n'
                '}',
                'static void DrawCharacterSelectArrow(Sprite* sprite, s16 descriptor, u32 color, s32 x, s32 y) {\n'
                '    sprite->descriptor = descriptor;\n'
                '    sprite->color1 = color;\n'
                '    sprite->alpha = 255.0f * MenuArrowTransparencyVal;\n'
                '    DrawSpriteTinted(sprite, x, y);\n'
                '    sprite->alpha = 255;\n'
                '}'),
               ('    DrawCharacterSelectArrow();',
                '    DrawCharacterSelectArrow(CurrentMenuSpritePtr, 13, 0xFFC800FF, 67, 311);')],
 'p_color_xy_desc': [('static void DrawCharacterSelectArrow(void) {\n'
                      '    u32 color = 0xFFC800FF;\n'
                      '\n'
                      '    CurrentMenuSpritePtr->descriptor = 13;\n'
                      '    CurrentMenuSpritePtr->color1 = color;\n'
                      '    CurrentMenuSpritePtr->alpha = 255.0f * MenuArrowTransparencyVal;\n'
                      '    DrawSpriteTinted(CurrentMenuSpritePtr, 67, 311);\n'
                      '    CurrentMenuSpritePtr->alpha = 255;\n'
                      '}',
                      'static void DrawCharacterSelectArrow(s32 x, s32 y, s16 descriptor, u32 color) {\n'
                      '    CurrentMenuSpritePtr->descriptor = descriptor;\n'
                      '    CurrentMenuSpritePtr->color1 = color;\n'
                      '    CurrentMenuSpritePtr->alpha = 255.0f * MenuArrowTransparencyVal;\n'
                      '    DrawSpriteTinted(CurrentMenuSpritePtr, x, y);\n'
                      '    CurrentMenuSpritePtr->alpha = 255;\n'
                      '}'),
                     ('    DrawCharacterSelectArrow();', '    DrawCharacterSelectArrow(67, 311, 13, 0xFFC800FF);')],
 'int': [('    u32 color = 0xFFC800FF;\n', '    int color = 0xFFC800FF;\n')],
 's32': [('    u32 color = 0xFFC800FF;\n', '    s32 color = 0xFFC800FF;\n')],
 'ulong': [('    u32 color = 0xFFC800FF;\n', '    unsigned long color = 0xFFC800FF;\n')],
 'const': [('    u32 color = 0xFFC800FF;\n', '    const u32 color = 0xFFC800FF;\n')],
 'assign_later': [('    u32 color = 0xFFC800FF;\n', '    u32 color;\n'),
                  ('    CurrentMenuSpritePtr->descriptor = 13;\n',
                   '    color = 0xFFC800FF;\n    CurrentMenuSpritePtr->descriptor = 13;\n')],
 'assign_after_desc': [('    u32 color = 0xFFC800FF;\n', '    u32 color;\n'),
                       ('    CurrentMenuSpritePtr->descriptor = 13;\n',
                        '    CurrentMenuSpritePtr->descriptor = 13;\n    color = 0xFFC800FF;\n')],
 'arrow_desc_idx': [('    CurrentMenuSpritePtr->descriptor = 13;\n', '    CurrentMenuSpritePtr[0].descriptor = 13;\n')],
 'desc_s32_local': [('    u32 color = 0xFFC800FF;\n', '    u32 color = 0xFFC800FF;\n    s32 descriptor = 13;\n'),
                    ('    CurrentMenuSpritePtr->descriptor = 13;\n',
                     '    CurrentMenuSpritePtr->descriptor = descriptor;\n')],
 'step half tern pad8': [('        if (SmthTopSpeedPoints[i] < CharacterStatBarValues[JetSkis[0].character][i]) {\n'
                          '            step = 1;\n'
                          '        } else if (SmthTopSpeedPoints[i] > CharacterStatBarValues[JetSkis[0].character][i]) '
                          '{\n'
                          '            step = -1;\n'
                          '        } else {\n'
                          '            step = 0;\n'
                          '        }\n',
                          '        if (SmthTopSpeedPoints[i] < CharacterStatBarValues[JetSkis[0].character][i]) {\n'
                          '            step = 1;\n'
                          '        } else {\n'
                          '            step = SmthTopSpeedPoints[i] > CharacterStatBarValues[JetSkis[0].character][i] '
                          '? -1 : 0;\n'
                          '        }\n'),
                         ('    PAD_STACK(8);\n'
                          '\n'
                          '    if (MenuMovieState != 0 && MenuMovieState != 9) {\n'
                          '        u8 alpha',
                          '    PAD_STACK(8);\n'
                          '\n'
                          '    if (MenuMovieState != 0 && MenuMovieState != 9) {\n'
                          '        u8 alpha')],
 'step tern pad4': [('        if (SmthTopSpeedPoints[i] < CharacterStatBarValues[JetSkis[0].character][i]) {\n'
                     '            step = 1;\n'
                     '        } else if (SmthTopSpeedPoints[i] > CharacterStatBarValues[JetSkis[0].character][i]) {\n'
                     '            step = -1;\n'
                     '        } else {\n'
                     '            step = 0;\n'
                     '        }\n',
                     '        step = SmthTopSpeedPoints[i] < CharacterStatBarValues[JetSkis[0].character][i] ? 1 : '
                     'SmthTopSpeedPoints[i] > CharacterStatBarValues[JetSkis[0].character][i] ? -1 : 0;\n'),
                    ('    PAD_STACK(8);\n\n    if (MenuMovieState != 0 && MenuMovieState != 9) {\n        u8 alpha',
                     '    PAD_STACK(4);\n\n    if (MenuMovieState != 0 && MenuMovieState != 9) {\n        u8 alpha')],
 'blk pad8': [('    Setup2DRenderState();\n    DrawCharacterSelectArrow();\n}\n',
               '    Setup2DRenderState();\n'
               '    {\n'
               '        u32 color = 0xFFC800FF;\n'
               '\n'
               '        CurrentMenuSpritePtr->descriptor = 13;\n'
               '        CurrentMenuSpritePtr->color1 = color;\n'
               '        CurrentMenuSpritePtr->alpha = 255.0f * MenuArrowTransparencyVal;\n'
               '        DrawSpriteTinted(CurrentMenuSpritePtr, 67, 311);\n'
               '        CurrentMenuSpritePtr->alpha = 255;\n'
               '    }\n'
               '}\n'),
              ('    PAD_STACK(8);\n\n    if (MenuMovieState', '    PAD_STACK(8);\n\n    if (MenuMovieState')],
 'blk color first pad8': [('    Setup2DRenderState();\n    DrawCharacterSelectArrow();\n}\n',
                           '    Setup2DRenderState();\n'
                           '    {\n'
                           '        u32 color = 0xFFC800FF;\n'
                           '\n'
                           '        CurrentMenuSpritePtr->color1 = color;\n'
                           '        CurrentMenuSpritePtr->descriptor = 13;\n'
                           '        CurrentMenuSpritePtr->alpha = 255.0f * MenuArrowTransparencyVal;\n'
                           '        DrawSpriteTinted(CurrentMenuSpritePtr, 67, 311);\n'
                           '        CurrentMenuSpritePtr->alpha = 255;\n'
                           '    }\n'
                           '}\n'),
                          ('    PAD_STACK(8);\n\n    if (MenuMovieState',
                           '    PAD_STACK(8);\n\n    if (MenuMovieState')],
 'jetski_and_arrow_inline': [('static void DrawCharacterSelectArrow(void) {\n',
                              'static void DrawCharacterSelectArrow(void);\n'
                              '\n'
                              'static void DrawMenuJetSkiAndArrow(void) {\n'
                              '    UpdateMenuJetSki();\n'
                              '    DrawMenuJetSki();\n'
                              '    Setup2DRenderState();\n'
                              '    DrawCharacterSelectArrow();\n'
                              '}\n'
                              '\n'
                              'static void DrawCharacterSelectArrow(void) {\n'),
                             ('    UpdateMenuJetSki();\n'
                              '    DrawMenuJetSki();\n'
                              '    Setup2DRenderState();\n'
                              '    DrawCharacterSelectArrow();\n'
                              '}\n',
                              '    DrawMenuJetSkiAndArrow();\n}\n')],
 'arrow_with_setup': [('static void DrawCharacterSelectArrow(void) {\n    u32 color = 0xFFC800FF;\n\n',
                       'static void DrawCharacterSelectArrow(void) {\n'
                       '    u32 color = 0xFFC800FF;\n'
                       '\n'
                       '    Setup2DRenderState();\n'),
                      ('    UpdateMenuJetSki();\n'
                       '    DrawMenuJetSki();\n'
                       '    Setup2DRenderState();\n'
                       '    DrawCharacterSelectArrow();\n'
                       '}\n',
                       '    UpdateMenuJetSki();\n    DrawMenuJetSki();\n    DrawCharacterSelectArrow();\n}\n')],
 'fresh_rewrite_2026_12_17': [('    s32 step;\n'
                               '    PAD_STACK(8);\n'
                               '\n'
                               '    if (MenuMovieState != 0 && MenuMovieState != 9) {\n'
                               '        u8 alpha = MenuTransitionOpacityR.a;\n'
                               '\n',
                               '    s32 step;\n'
                               '\n'
                               '    if (MenuMovieState != 0 && MenuMovieState != 9) {\n'
                               '        alpha = MenuTransitionOpacityR.a;\n'),
                              ('void DrawCharacterSelect(void) {\n    s32 fadeAlpha;\n',
                               'void DrawCharacterSelect(void) {\n    u8 alpha;\n    s32 fadeAlpha;\n'),
                              ('    Setup2DRenderState();\n    DrawCharacterSelectArrow();\n}\n',
                               '    Setup2DRenderState();\n'
                               '    CurrentMenuSpritePtr->descriptor = 13;\n'
                               '    CurrentMenuSpritePtr->color1 = 0xFFC800FF;\n'
                               '    CurrentMenuSpritePtr->alpha = 255.0f * MenuArrowTransparencyVal;\n'
                               '    DrawSpriteTinted(CurrentMenuSpritePtr, 67, 311);\n'
                               '    CurrentMenuSpritePtr->alpha = 255;\n'
                               '}\n')]}

TRIED = {'pad first': "2026-12-04: 6/4 against the source's 6/4; seeded from an earlier agent's scratch file",
 'block pad': "2026-12-04: 6/4 against the source's 6/4; seeded from an earlier agent's scratch file",
 'pad8': "2026-12-04: 32/28 against the source's 6/4; seeded from an earlier agent's scratch file",
 'header': "2026-12-04: 32/28 against the source's 6/4; seeded from an earlier agent's scratch file",
 'dimmed': "2026-12-04: 6/4 against the source's 6/4; seeded from an earlier agent's scratch file",
 'alpha_s32': "2026-12-05: 44/47 against the source's 2/0",
 'alpha_u8': "2026-12-05: 44/48 against the source's 2/0",
 'desc': "2026-12-05: 2/0 against the source's 2/0",
 'color_alpha': "2026-12-05: 40/43 against the source's 2/0",
 'color_alpha0': "2026-12-05: 15/19 against the source's 2/0",
 'alpha_color': "2026-12-05: 40/43 against the source's 2/0",
 'color_desc': "2026-12-05: 6/4 against the source's 2/0",
 'desc_color': "2026-12-05: 6/4 against the source's 2/0",
 'color_xy': "2026-12-05: 28/24 against the source's 2/0",
 'color_xy4': "2026-12-05: 28/24 against the source's 2/0",
 'helper_color_first': "2026-12-05: 6/7 against the source's 2/0",
 'helper_desc_param': "2026-12-05: 2/0 against the source's 2/0",
 'helper_xy_params': "2026-12-05: 2/0 against the source's 2/0",
 'p_color': "2026-12-17: 32/28 against the source's 2/0",
 'p_color_desc': "2026-12-17: 32/28 against the source's 2/0",
 'p_desc_color': "2026-12-17: 32/28 against the source's 2/0",
 'p_all': "2026-12-17: 32/28 against the source's 2/0",
 'p_all_int': "2026-12-17: 32/28 against the source's 2/0",
 'p_spr_all': "2026-12-17: 42/35 against the source's 2/0",
 'p_color_xy_desc': "2026-12-17: 32/28 against the source's 2/0",
 'int': "2026-12-17: 2/0 against the source's 2/0",
 's32': "2026-12-17: 2/0 against the source's 2/0",
 'ulong': "2026-12-17: 2/0 against the source's 2/0",
 'const': "2026-12-17: 32/28 against the source's 2/0",
 'assign_later': "2026-12-17: 2/0 against the source's 2/0",
 'assign_after_desc': "2026-12-17: 2/0 against the source's 2/0",
 'arrow_desc_idx': "2026-12-17: 2/0 against the source's 2/0",
 'desc_s32_local': "2026-12-17: 6/4 against the source's 2/0",
 'step half tern pad8': "2026-12-17: 15/11 against the source's 2/0",
 'step tern pad4': "2026-12-17: 2/0 against the source's 2/0",
 'blk pad8': "2026-12-17: 6/4 against the source's 2/0",
 'blk color first pad8': "2026-12-17: 10/11 against the source's 2/0",
 'jetski_and_arrow_inline': "2026-12-17: 2/0 against the source's 2/0",
 'arrow_with_setup': "2026-12-17: 2/0 against the source's 2/0",
 'fresh_rewrite_2026_12_17': "2026-12-17: 32/30 against the source's 2/0"}
