# Spellings tried on wrMainMenu:DrawMultiplayerCharSelectPickPanel, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'x_local': [('    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
              '    x = labelX[port];\n    DrawSpriteUntinted(CurrentMenuSpritePtr, x, labelY[port]);\n')],
 'x_local_before_desc': [('    CurrentMenuSpritePtr->descriptor = 25;\n'
                          '    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
                          '    x = labelX[port];\n'
                          '    CurrentMenuSpritePtr->descriptor = 25;\n'
                          '    DrawSpriteUntinted(CurrentMenuSpritePtr, x, labelY[port]);\n')],
 'step_y': [('    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
             '    step = labelY[port];\n    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], step);\n')],
 'j_y_x': [('    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
            '    x = labelX[port];\n    j = labelY[port];\n    DrawSpriteUntinted(CurrentMenuSpritePtr, x, j);\n')],
 'inl_label': [('void DrawMultiplayerCharSelectPickPanel(s32 port) {\n',
                'static inline void DrawPanelSprite(s32* xs, s32* ys, s32 port) {\n'
                '    DrawSpriteUntinted(CurrentMenuSpritePtr, xs[port], ys[port]);\n'
                '}\n'
                '\n'
                'void DrawMultiplayerCharSelectPickPanel(s32 port) {\n'),
               ('    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
                '    DrawPanelSprite(labelX, labelY, port);\n')],
 'inl_both': [('void DrawMultiplayerCharSelectPickPanel(s32 port) {\n',
               'static inline void DrawPanelSprite(s32* xs, s32* ys, s32 port) {\n'
               '    DrawSpriteUntinted(CurrentMenuSpritePtr, xs[port], ys[port]);\n'
               '}\n'
               '\n'
               'void DrawMultiplayerCharSelectPickPanel(s32 port) {\n'),
              ('    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
               '    DrawPanelSprite(labelX, labelY, port);\n'),
              ('    DrawSpriteUntinted(CurrentMenuSpritePtr, colorX[port], colorY[port]);\n',
               '    DrawPanelSprite(colorX, colorY, port);\n')],
 'inl2_label': [('void DrawMultiplayerCharSelectPickPanel(s32 port) {\n',
                 'static inline void DrawPanelSprite(s32 port, s32* xs, s32* ys) {\n'
                 '    DrawSpriteUntinted(CurrentMenuSpritePtr, xs[port], ys[port]);\n'
                 '}\n'
                 '\n'
                 'void DrawMultiplayerCharSelectPickPanel(s32 port) {\n'),
                ('    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
                 '    DrawPanelSprite(port, labelX, labelY);\n')],
 'ptr_arith': [('    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
                '    DrawSpriteUntinted(CurrentMenuSpritePtr, *(labelX + port), *(labelY + port));\n')],
 'port_rev': [('    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
               '    DrawSpriteUntinted(CurrentMenuSpritePtr, port[labelX], port[labelY]);\n')],
 'swap_decl': [('    s32 labelX[4] = { 189, 499, 189, 499 };\n    s32 labelY[4] = { 97, 97, 280, 280 };\n',
                '    s32 labelY[4] = { 97, 97, 280, 280 };\n    s32 labelX[4] = { 189, 499, 189, 499 };\n')],
 'inl_f32_xy': [('void DrawMultiplayerCharSelectPickPanel(s32 port) {\n',
                 'static inline void DrawPanelLabel(f32 x, f32 y) {\n'
                 '    DrawSpriteUntinted(CurrentMenuSpritePtr, x, y);\n'
                 '}\n'
                 '\n'
                 'void DrawMultiplayerCharSelectPickPanel(s32 port) {\n'),
                ('    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
                 '    DrawPanelLabel(labelX[port], labelY[port]);\n')],
 'inl_yx_params': [('void DrawMultiplayerCharSelectPickPanel(s32 port) {\n',
                    'static inline void DrawPanelLabel(s32 y, s32 x) {\n'
                    '    DrawSpriteUntinted(CurrentMenuSpritePtr, x, y);\n'
                    '}\n'
                    '\n'
                    'void DrawMultiplayerCharSelectPickPanel(s32 port) {\n'),
                   ('    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
                    '    DrawPanelLabel(labelY[port], labelX[port]);\n')],
 'inl_sprite_xy': [('void DrawMultiplayerCharSelectPickPanel(s32 port) {\n',
                    'static inline void DrawPanelLabel(Sprite* s, s32 x, s32 y) {\n'
                    '    DrawSpriteUntinted(s, x, y);\n'
                    '}\n'
                    '\n'
                    'void DrawMultiplayerCharSelectPickPanel(s32 port) {\n'),
                   ('    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
                    '    DrawPanelLabel(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n')],
 'inl_desc_xy': [('void DrawMultiplayerCharSelectPickPanel(s32 port) {\n',
                  'static inline void DrawPanelLabel(s32 desc, s32 x, s32 y) {\n'
                  '    CurrentMenuSpritePtr->descriptor = desc;\n'
                  '    DrawSpriteUntinted(CurrentMenuSpritePtr, x, y);\n'
                  '}\n'
                  '\n'
                  'void DrawMultiplayerCharSelectPickPanel(s32 port) {\n'),
                 ('    CurrentMenuSpritePtr->descriptor = 25;\n'
                  '    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
                  '    DrawPanelLabel(25, labelX[port], labelY[port]);\n')],
 'cast_y_only': [('    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
                  '    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], (f32)labelY[port]);\n')],
 'cast_x_only': [('    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
                  '    DrawSpriteUntinted(CurrentMenuSpritePtr, (f32)labelX[port], labelY[port]);\n')],
 'x_labelY': [('    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
               '    x = labelY[port];\n    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], x);\n')],
 'x_color_and_label': [('    DrawSpriteUntinted(CurrentMenuSpritePtr, colorX[port], colorY[port]);\n',
                        '    x = colorX[port];\n    DrawSpriteUntinted(CurrentMenuSpritePtr, x, colorY[port]);\n'),
                       ('    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
                        '    x = labelX[port];\n    DrawSpriteUntinted(CurrentMenuSpritePtr, x, labelY[port]);\n')],
 'print_y_after': [('    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
                    '    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n'
                    '    DEBUG_PRINT("label y %d\\n", labelY[port]);\n')],
 'print_xy_after': [('    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
                     '    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n'
                     '    DEBUG_PRINT("label %d %d\\n", labelX[port], labelY[port]);\n')],
 'print_y_before': [('    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
                     '    DEBUG_PRINT("label y %d\\n", labelY[port]);\n'
                     '    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n')],
 'print_xy_before': [('    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
                      '    DEBUG_PRINT("label %d %d\\n", labelX[port], labelY[port]);\n'
                      '    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n')],
 'print_yx_before': [('    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
                      '    DEBUG_PRINT("label %d %d\\n", labelY[port], labelX[port]);\n'
                      '    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n')],
 'print_y_top': [('    CurrentMenuSpritePtr->descriptor = MultiplayerCharNameDescriptors',
                  '    DEBUG_PRINT("label y %d\\n", labelY[port]);\n'
                  '    CurrentMenuSpritePtr->descriptor = MultiplayerCharNameDescriptors')],
 'y_after_x+xy': [('    s32 x;\n    s32 step;\n', '    s32 x;\n    s32 y;\n    s32 step;\n'),
                  ('    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
                   '    x = labelX[port];\n'
                   '    y = labelY[port];\n'
                   '    DrawSpriteUntinted(CurrentMenuSpritePtr, x, y);\n')],
 'y_after_x+y': [('    s32 x;\n    s32 step;\n', '    s32 x;\n    s32 y;\n    s32 step;\n'),
                 ('    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
                  '    y = labelY[port];\n    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], y);\n')],
 'y_after_x+xy+cxy': [('    s32 x;\n    s32 step;\n', '    s32 x;\n    s32 y;\n    s32 step;\n'),
                      ('    DrawSpriteUntinted(CurrentMenuSpritePtr, colorX[port], colorY[port]);\n',
                       '    x = colorX[port];\n'
                       '    y = colorY[port];\n'
                       '    DrawSpriteUntinted(CurrentMenuSpritePtr, x, y);\n'),
                      ('    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
                       '    x = labelX[port];\n'
                       '    y = labelY[port];\n'
                       '    DrawSpriteUntinted(CurrentMenuSpritePtr, x, y);\n')],
 'y_before_x+xy': [('    s32 x;\n    s32 step;\n', '    s32 y;\n    s32 x;\n    s32 step;\n'),
                   ('    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
                    '    x = labelX[port];\n'
                    '    y = labelY[port];\n'
                    '    DrawSpriteUntinted(CurrentMenuSpritePtr, x, y);\n')],
 'y_before_x+y': [('    s32 x;\n    s32 step;\n', '    s32 y;\n    s32 x;\n    s32 step;\n'),
                  ('    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
                   '    y = labelY[port];\n    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], y);\n')],
 'y_before_x+xy+cxy': [('    s32 x;\n    s32 step;\n', '    s32 y;\n    s32 x;\n    s32 step;\n'),
                       ('    DrawSpriteUntinted(CurrentMenuSpritePtr, colorX[port], colorY[port]);\n',
                        '    x = colorX[port];\n'
                        '    y = colorY[port];\n'
                        '    DrawSpriteUntinted(CurrentMenuSpritePtr, x, y);\n'),
                       ('    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
                        '    x = labelX[port];\n'
                        '    y = labelY[port];\n'
                        '    DrawSpriteUntinted(CurrentMenuSpritePtr, x, y);\n')],
 'y_last+xy': [('    s32 x;\n    s32 step;\n', '    s32 x;\n    s32 step;\n    s32 y;\n'),
               ('    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
                '    x = labelX[port];\n    y = labelY[port];\n    DrawSpriteUntinted(CurrentMenuSpritePtr, x, y);\n')],
 'y_last+y': [('    s32 x;\n    s32 step;\n', '    s32 x;\n    s32 step;\n    s32 y;\n'),
              ('    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
               '    y = labelY[port];\n    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], y);\n')],
 'y_last+xy+cxy': [('    s32 x;\n    s32 step;\n', '    s32 x;\n    s32 step;\n    s32 y;\n'),
                   ('    DrawSpriteUntinted(CurrentMenuSpritePtr, colorX[port], colorY[port]);\n',
                    '    x = colorX[port];\n'
                    '    y = colorY[port];\n'
                    '    DrawSpriteUntinted(CurrentMenuSpritePtr, x, y);\n'),
                   ('    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
                    '    x = labelX[port];\n'
                    '    y = labelY[port];\n'
                    '    DrawSpriteUntinted(CurrentMenuSpritePtr, x, y);\n')],
 'y_first+xy': [('    s32 i;\n    s32 j;\n', '    s32 y;\n    s32 i;\n    s32 j;\n'),
                ('    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
                 '    x = labelX[port];\n'
                 '    y = labelY[port];\n'
                 '    DrawSpriteUntinted(CurrentMenuSpritePtr, x, y);\n')],
 'y_first+y': [('    s32 i;\n    s32 j;\n', '    s32 y;\n    s32 i;\n    s32 j;\n'),
               ('    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
                '    y = labelY[port];\n    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], y);\n')],
 'y_first+xy+cxy': [('    s32 i;\n    s32 j;\n', '    s32 y;\n    s32 i;\n    s32 j;\n'),
                    ('    DrawSpriteUntinted(CurrentMenuSpritePtr, colorX[port], colorY[port]);\n',
                     '    x = colorX[port];\n'
                     '    y = colorY[port];\n'
                     '    DrawSpriteUntinted(CurrentMenuSpritePtr, x, y);\n'),
                    ('    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
                     '    x = labelX[port];\n'
                     '    y = labelY[port];\n'
                     '    DrawSpriteUntinted(CurrentMenuSpritePtr, x, y);\n')],
 'inl_xy': [('void DrawMultiplayerCharSelectPickPanel(s32 port) {\n',
             'static inline void DrawPanelSprite(s32 x, s32 y) {\n'
             '    DrawSpriteUntinted(CurrentMenuSpritePtr, x, y);\n'
             '}\n'
             '\n'
             'void DrawMultiplayerCharSelectPickPanel(s32 port) {\n'),
            ('    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
             '    DrawPanelSprite(labelX[port], labelY[port]);\n')],
 'inl_x_ys': [('void DrawMultiplayerCharSelectPickPanel(s32 port) {\n',
               'static inline void DrawPanelSprite(s32 x, s32* ys, s32 port) {\n'
               '    DrawSpriteUntinted(CurrentMenuSpritePtr, x, ys[port]);\n'
               '}\n'
               '\n'
               'void DrawMultiplayerCharSelectPickPanel(s32 port) {\n'),
              ('    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
               '    DrawPanelSprite(labelX[port], labelY, port);\n')],
 'inl_xs_y': [('void DrawMultiplayerCharSelectPickPanel(s32 port) {\n',
               'static inline void DrawPanelSprite(s32* xs, s32 port, s32 y) {\n'
               '    DrawSpriteUntinted(CurrentMenuSpritePtr, xs[port], y);\n'
               '}\n'
               '\n'
               'void DrawMultiplayerCharSelectPickPanel(s32 port) {\n'),
              ('    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
               '    DrawPanelSprite(labelX, port, labelY[port]);\n')],
 'ptr_y': [('    s32 step;\n', '    s32 step;\n    s32* ys;\n'),
           ('    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
            '    ys = labelY;\n    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], ys[port]);\n')],
 'ptr_x': [('    s32 step;\n', '    s32 step;\n    s32* xs;\n'),
           ('    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
            '    xs = labelX;\n    DrawSpriteUntinted(CurrentMenuSpritePtr, xs[port], labelY[port]);\n')],
 'ptr_xy': [('    s32 step;\n', '    s32 step;\n    s32* xs;\n    s32* ys;\n'),
            ('    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
             '    xs = labelX;\n'
             '    ys = labelY;\n'
             '    DrawSpriteUntinted(CurrentMenuSpritePtr, xs[port], ys[port]);\n')],
 'ptr_y_elem': [('    s32 step;\n', '    s32 step;\n    s32* ys;\n'),
                ('    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
                 '    ys = &labelY[port];\n    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], *ys);\n')],
 'ptr_x_elem': [('    s32 step;\n', '    s32 step;\n    s32* xs;\n'),
                ('    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
                 '    xs = &labelX[port];\n    DrawSpriteUntinted(CurrentMenuSpritePtr, *xs, labelY[port]);\n')],
 'ptr_y_before_desc': [('    s32 step;\n', '    s32 step;\n    s32* ys;\n'),
                       ('    CurrentMenuSpritePtr->descriptor = 25;\n'
                        '    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
                        '    ys = &labelY[port];\n'
                        '    CurrentMenuSpritePtr->descriptor = 25;\n'
                        '    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], *ys);\n')],
 'inl_xy_spr': [('void DrawMultiplayerCharSelectPickPanel(s32 port) {\n',
                 'static inline void DrawPanelSprite(s32 x, s32 y, Sprite* sprite) {\n'
                 '    DrawSpriteUntinted(sprite, x, y);\n'
                 '}\n'
                 '\n'
                 'void DrawMultiplayerCharSelectPickPanel(s32 port) {\n'),
                ('    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
                 '    DrawPanelSprite(labelX[port], labelY[port], CurrentMenuSpritePtr);\n')],
 'inl_x_only': [('void DrawMultiplayerCharSelectPickPanel(s32 port) {\n',
                 'static inline void DrawPanelSprite(s32 x, f32 y) {\n'
                 '    DrawSpriteUntinted(CurrentMenuSpritePtr, x, y);\n'
                 '}\n'
                 '\n'
                 'void DrawMultiplayerCharSelectPickPanel(s32 port) {\n'),
                ('    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
                 '    DrawPanelSprite(labelX[port], labelY[port]);\n')],
 'inl_y_only': [('void DrawMultiplayerCharSelectPickPanel(s32 port) {\n',
                 'static inline void DrawPanelSprite(f32 x, s32 y) {\n'
                 '    DrawSpriteUntinted(CurrentMenuSpritePtr, x, y);\n'
                 '}\n'
                 '\n'
                 'void DrawMultiplayerCharSelectPickPanel(s32 port) {\n'),
                ('    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
                 '    DrawPanelSprite(labelX[port], labelY[port]);\n')],
 'inl_desc_after': [('void DrawMultiplayerCharSelectPickPanel(s32 port) {\n',
                     'static inline void DrawPanelSprite(s32 x, s32 y, s16 desc) {\n'
                     '    CurrentMenuSpritePtr->descriptor = desc;\n'
                     '    DrawSpriteUntinted(CurrentMenuSpritePtr, x, y);\n'
                     '}\n'
                     '\n'
                     'void DrawMultiplayerCharSelectPickPanel(s32 port) {\n'),
                    ('    CurrentMenuSpritePtr->descriptor = 25;\n'
                     '    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
                     '    DrawPanelSprite(labelX[port], labelY[port], 25);\n')],
 'stmt then block': [('    s32 portraitX[4] = { 10, 320, 10, 320 };\n',
                      '\n'
                      '    CurrentMenuSpritePtr->descriptor = '
                      'MultiplayerCharNameDescriptors[JetSkis[port].character];\n'
                      '    {\n'
                      '    s32 portraitX[4] = { 10, 320, 10, 320 };\n'),
                     ('    s32 cursorY[4] = { 154, 154, 337, 337 };\n'
                      '\n'
                      '    CurrentMenuSpritePtr->descriptor = '
                      'MultiplayerCharNameDescriptors[JetSkis[port].character];\n',
                      '    s32 cursorY[4] = { 154, 154, 337, 337 };\n\n'),
                     ('                DrawSpriteUntinted(CurrentMenuSpritePtr, x, barYBottom[i]);\n'
                      '            }\n'
                      '        }\n'
                      '    }\n'
                      '}\n',
                      '                DrawSpriteUntinted(CurrentMenuSpritePtr, x, barYBottom[i]);\n'
                      '            }\n'
                      '        }\n'
                      '    }\n'
                      '    }\n'
                      '}\n')],
 'label block': [('    s32 labelX[4] = { 189, 499, 189, 499 };\n    s32 labelY[4] = { 97, 97, 280, 280 };\n', ''),
                 ('    CurrentMenuSpritePtr->descriptor = 25;\n'
                  '    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
                  '    {\n'
                  '        s32 labelX[4] = { 189, 499, 189, 499 };\n'
                  '        s32 labelY[4] = { 97, 97, 280, 280 };\n'
                  '\n'
                  '        CurrentMenuSpritePtr->descriptor = 25;\n'
                  '        DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n'
                  '    }\n')],
 'label y first loop-ish': [('    CurrentMenuSpritePtr->descriptor = 25;\n'
                             '    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
                             '    {\n'
                             '        s32 y = labelY[port];\n'
                             '\n'
                             '        CurrentMenuSpritePtr->descriptor = 25;\n'
                             '        DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], y);\n'
                             '    }\n')],
 'Co:y': [('    s32 x;\n    s32 step;\n', '    s32 x;\n    s32 y;\n    s32 step;\n'),
          ('    DrawSpriteUntinted(CurrentMenuSpritePtr, colorX[port], colorY[port]);\n',
           '    y = colorY[port];\n    DrawSpriteUntinted(CurrentMenuSpritePtr, colorX[port], y);\n')],
 'Cu:y': [('    s32 x;\n    s32 step;\n', '    s32 x;\n    s32 y;\n    s32 step;\n'),
          ('    DrawSpriteTinted(CurrentMenuSpritePtr, cursorX[port], cursorY[port]);\n',
           '    y = cursorY[port];\n    DrawSpriteTinted(CurrentMenuSpritePtr, cursorX[port], y);\n')],
 'P:y': [('    s32 x;\n    s32 step;\n', '    s32 x;\n    s32 y;\n    s32 step;\n'),
         ('    DrawSpriteUntinted(CurrentMenuSpritePtr, portraitX[port], portraitY[port]);\n',
          '    y = portraitY[port];\n    DrawSpriteUntinted(CurrentMenuSpritePtr, portraitX[port], y);\n')],
 'P:x Co:x L:xy': [('    s32 x;\n    s32 step;\n', '    s32 x;\n    s32 y;\n    s32 step;\n'),
                   ('    DrawSpriteUntinted(CurrentMenuSpritePtr, portraitX[port], portraitY[port]);\n',
                    '    x = portraitX[port];\n    DrawSpriteUntinted(CurrentMenuSpritePtr, x, portraitY[port]);\n'),
                   ('    DrawSpriteUntinted(CurrentMenuSpritePtr, colorX[port], colorY[port]);\n',
                    '    x = colorX[port];\n    DrawSpriteUntinted(CurrentMenuSpritePtr, x, colorY[port]);\n'),
                   ('    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
                    '    x = labelX[port];\n'
                    '    y = labelY[port];\n'
                    '    DrawSpriteUntinted(CurrentMenuSpritePtr, x, y);\n')],
 'inl_stats_port_first': [('void DrawMultiplayerCharSelectPickPanel(s32 port) {\n',
                           'static inline void DrawMultiplayerStatBars(s32 port, s32* labelX, s32* labelY, s32* barX, '
                           's32* barYTop, s32* barYBottom) {\n'
                           '    s32 i;\n'
                           '    s32 j;\n'
                           '    s32 x;\n'
                           '    s32 step;\n'
                           '\n'
                           '    CurrentMenuSpritePtr->descriptor = 25;\n'
                           '    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n'
                           '    CurrentMenuSpritePtr->descriptor = 37;\n'
                           '    for (i = 0; i < 5; i++) {\n'
                           '        step = MultiplayerCharSelectStatBarsShown[port][i] < '
                           'CharacterStatBarValues[JetSkis[port].character][i] ? 1\n'
                           '             : MultiplayerCharSelectStatBarsShown[port][i] > '
                           'CharacterStatBarValues[JetSkis[port].character][i] ? -1\n'
                           '             : 0;\n'
                           '        MultiplayerCharSelectStatBarsShown[port][i] += step;\n'
                           '        for (j = 0, x = barX[port]; j < MultiplayerCharSelectStatBarsShown[port][i]; j++, '
                           'x += 10) {\n'
                           '            if (port <= 1) {\n'
                           '                DrawSpriteUntinted(CurrentMenuSpritePtr, x, barYTop[i]);\n'
                           '            } else {\n'
                           '                DrawSpriteUntinted(CurrentMenuSpritePtr, x, barYBottom[i]);\n'
                           '            }\n'
                           '        }\n'
                           '    }\n'
                           '}\n'
                           '\n'
                           'void DrawMultiplayerCharSelectPickPanel(s32 port) {\n'),
                          ('    CurrentMenuSpritePtr->descriptor = 25;\n'
                           '    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n'
                           '    CurrentMenuSpritePtr->descriptor = 37;\n'
                           '    for (i = 0; i < 5; i++) {\n'
                           '        step = MultiplayerCharSelectStatBarsShown[port][i] < '
                           'CharacterStatBarValues[JetSkis[port].character][i] ? 1\n'
                           '             : MultiplayerCharSelectStatBarsShown[port][i] > '
                           'CharacterStatBarValues[JetSkis[port].character][i] ? -1\n'
                           '             : 0;\n'
                           '        MultiplayerCharSelectStatBarsShown[port][i] += step;\n'
                           '        for (j = 0, x = barX[port]; j < MultiplayerCharSelectStatBarsShown[port][i]; j++, '
                           'x += 10) {\n'
                           '            if (port <= 1) {\n'
                           '                DrawSpriteUntinted(CurrentMenuSpritePtr, x, barYTop[i]);\n'
                           '            } else {\n'
                           '                DrawSpriteUntinted(CurrentMenuSpritePtr, x, barYBottom[i]);\n'
                           '            }\n'
                           '        }\n'
                           '    }\n',
                           '    DrawMultiplayerStatBars(port, labelX, labelY, barX, barYTop, barYBottom);\n')],
 'inl_stats_port_last': [('void DrawMultiplayerCharSelectPickPanel(s32 port) {\n',
                          'static inline void DrawMultiplayerStatBars(s32* labelX, s32* labelY, s32* barX, s32* '
                          'barYTop, s32* barYBottom, s32 port) {\n'
                          '    s32 i;\n'
                          '    s32 j;\n'
                          '    s32 x;\n'
                          '    s32 step;\n'
                          '\n'
                          '    CurrentMenuSpritePtr->descriptor = 25;\n'
                          '    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n'
                          '    CurrentMenuSpritePtr->descriptor = 37;\n'
                          '    for (i = 0; i < 5; i++) {\n'
                          '        step = MultiplayerCharSelectStatBarsShown[port][i] < '
                          'CharacterStatBarValues[JetSkis[port].character][i] ? 1\n'
                          '             : MultiplayerCharSelectStatBarsShown[port][i] > '
                          'CharacterStatBarValues[JetSkis[port].character][i] ? -1\n'
                          '             : 0;\n'
                          '        MultiplayerCharSelectStatBarsShown[port][i] += step;\n'
                          '        for (j = 0, x = barX[port]; j < MultiplayerCharSelectStatBarsShown[port][i]; j++, x '
                          '+= 10) {\n'
                          '            if (port <= 1) {\n'
                          '                DrawSpriteUntinted(CurrentMenuSpritePtr, x, barYTop[i]);\n'
                          '            } else {\n'
                          '                DrawSpriteUntinted(CurrentMenuSpritePtr, x, barYBottom[i]);\n'
                          '            }\n'
                          '        }\n'
                          '    }\n'
                          '}\n'
                          '\n'
                          'void DrawMultiplayerCharSelectPickPanel(s32 port) {\n'),
                         ('    CurrentMenuSpritePtr->descriptor = 25;\n'
                          '    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n'
                          '    CurrentMenuSpritePtr->descriptor = 37;\n'
                          '    for (i = 0; i < 5; i++) {\n'
                          '        step = MultiplayerCharSelectStatBarsShown[port][i] < '
                          'CharacterStatBarValues[JetSkis[port].character][i] ? 1\n'
                          '             : MultiplayerCharSelectStatBarsShown[port][i] > '
                          'CharacterStatBarValues[JetSkis[port].character][i] ? -1\n'
                          '             : 0;\n'
                          '        MultiplayerCharSelectStatBarsShown[port][i] += step;\n'
                          '        for (j = 0, x = barX[port]; j < MultiplayerCharSelectStatBarsShown[port][i]; j++, x '
                          '+= 10) {\n'
                          '            if (port <= 1) {\n'
                          '                DrawSpriteUntinted(CurrentMenuSpritePtr, x, barYTop[i]);\n'
                          '            } else {\n'
                          '                DrawSpriteUntinted(CurrentMenuSpritePtr, x, barYBottom[i]);\n'
                          '            }\n'
                          '        }\n'
                          '    }\n',
                          '    DrawMultiplayerStatBars(labelX, labelY, barX, barYTop, barYBottom, port);\n')],
 'label_xy_locals_block': [('    CurrentMenuSpritePtr->descriptor = 25;\n'
                            '    DrawSpriteUntinted(CurrentMenuSpritePtr, labelX[port], labelY[port]);\n',
                            '    {\n'
                            '        s32 lx = labelX[port];\n'
                            '        s32 ly = labelY[port];\n'
                            '\n'
                            '        CurrentMenuSpritePtr->descriptor = 25;\n'
                            '        DrawSpriteUntinted(CurrentMenuSpritePtr, lx, ly);\n'
                            '    }\n')],
 'if_chain': [('        step = MultiplayerCharSelectStatBarsShown[port][i] < '
               'CharacterStatBarValues[JetSkis[port].character][i] ? 1\n'
               '             : MultiplayerCharSelectStatBarsShown[port][i] > '
               'CharacterStatBarValues[JetSkis[port].character][i] ? -1\n'
               '             : 0;\n',
               '        if (MultiplayerCharSelectStatBarsShown[port][i] < '
               'CharacterStatBarValues[JetSkis[port].character][i]) {\n'
               '            step = 1;\n'
               '        } else if (MultiplayerCharSelectStatBarsShown[port][i] > '
               'CharacterStatBarValues[JetSkis[port].character][i]) {\n'
               '            step = -1;\n'
               '        } else {\n'
               '            step = 0;\n'
               '        }\n')],
 'ski_local': [('    s32 step;\n', '    s32 step;\n    JetSki* ski = &JetSkis[port];\n'),
               ('JetSkis[port].character * 4 + JetSkis[port].customColorIdx',
                'ski->character * 4 + ski->customColorIdx')],
 'fresh_rewrite_2026_12_17': [('    s32 i;\n    s32 j;\n    s32 x;\n    s32 step;\n    s32 portraitX[4]',
                               '    s32 portraitX[4]'),
                              ('    s32 cursorY[4] = { 154, 154, 337, 337 };\n',
                               '    s32 cursorY[4] = { 154, 154, 337, 337 };\n'
                               '    s32 i;\n'
                               '    s32 j;\n'
                               '    s32 x;\n'
                               '    s32 step;\n'),
                              ('        step = MultiplayerCharSelectStatBarsShown[port][i] < '
                               'CharacterStatBarValues[JetSkis[port].character][i] ? 1\n'
                               '             : MultiplayerCharSelectStatBarsShown[port][i] > '
                               'CharacterStatBarValues[JetSkis[port].character][i] ? -1\n'
                               '             : 0;\n',
                               '        if (MultiplayerCharSelectStatBarsShown[port][i] < '
                               'CharacterStatBarValues[JetSkis[port].character][i]) {\n'
                               '            step = 1;\n'
                               '        } else if (MultiplayerCharSelectStatBarsShown[port][i] > '
                               'CharacterStatBarValues[JetSkis[port].character][i]) {\n'
                               '            step = -1;\n'
                               '        } else {\n'
                               '            step = 0;\n'
                               '        }\n')],
 'scalars_after_arrays': [('    s32 i;\n    s32 j;\n    s32 x;\n    s32 step;\n    s32 portraitX[4]',
                           '    s32 portraitX[4]'),
                          ('    s32 cursorY[4] = { 154, 154, 337, 337 };\n',
                           '    s32 cursorY[4] = { 154, 154, 337, 337 };\n'
                           '    s32 i;\n'
                           '    s32 j;\n'
                           '    s32 x;\n'
                           '    s32 step;\n')]}

TRIED = {'x_local': "2026-12-08: 15/0 against the source's 4/0",
 'x_local_before_desc': "2026-12-08: 35/8 against the source's 4/0",
 'step_y': "2026-12-08: 7/8 against the source's 4/0",
 'j_y_x': "2026-12-04: 12/0 against the source's 4/0; seeded from an earlier agent's scratch file",
 'inl_label': "2026-12-04: 4/0 against the source's 4/0",
 'inl_both': "2026-12-04: 4/0 against the source's 4/0",
 'inl2_label': "2026-12-04: 4/0 against the source's 4/0",
 'ptr_arith': "2026-12-04: 4/0 against the source's 4/0",
 'port_rev': "2026-12-04: 4/0 against the source's 4/0",
 'swap_decl': "2026-12-04: 6/4 against the source's 4/0",
 'inl_f32_xy': "2026-12-05: 11/6 against the source's 4/0",
 'inl_yx_params': "2026-12-05: 4/0 against the source's 4/0",
 'inl_sprite_xy': "2026-12-05: 6/8 against the source's 4/0",
 'inl_desc_xy': "2026-12-05: 26/13 against the source's 4/0",
 'cast_y_only': "2026-12-05: 4/0 against the source's 4/0",
 'cast_x_only': "2026-12-05: 4/0 against the source's 4/0",
 'x_labelY': "2026-12-08: 18/8 against the source's 4/0",
 'x_color_and_label': "2026-12-08: 15/0 against the source's 4/0",
 'print_y_after': "2026-12-08: 4/0 against the source's 4/0; fakematch",
 'print_xy_after': "2026-12-08: 4/0 against the source's 4/0; fakematch",
 'print_y_before': "2026-12-08: 6/4 against the source's 4/0; fakematch",
 'print_xy_before': "2026-12-08: 8/0 against the source's 4/0; fakematch",
 'print_yx_before': "2026-12-08: 6/4 against the source's 4/0; fakematch",
 'print_y_top': "2026-12-08: 70/7 against the source's 4/0; fakematch",
 'y_after_x+xy': "2026-12-17: 11/0 against the source's 4/0",
 'y_after_x+y': "2026-12-17: 7/8 against the source's 4/0",
 'y_after_x+xy+cxy': "2026-12-17: 15/0 against the source's 4/0",
 'y_before_x+xy': "2026-12-17: 15/0 against the source's 4/0",
 'y_before_x+y': "2026-12-17: 7/8 against the source's 4/0",
 'y_before_x+xy+cxy': "2026-12-17: 11/0 against the source's 4/0",
 'y_last+xy': "2026-12-17: 11/0 against the source's 4/0",
 'y_last+y': "2026-12-17: 7/8 against the source's 4/0",
 'y_last+xy+cxy': "2026-12-17: 15/0 against the source's 4/0",
 'y_first+xy': "2026-12-17: 15/0 against the source's 4/0",
 'y_first+y': "2026-12-17: 7/8 against the source's 4/0",
 'y_first+xy+cxy': "2026-12-17: 11/0 against the source's 4/0",
 'inl_xy': "2026-12-17: 7/8 against the source's 4/0",
 'inl_x_ys': "2026-12-17: 4/0 against the source's 4/0",
 'inl_xs_y': "2026-12-17: 7/8 against the source's 4/0",
 'ptr_y': "2026-12-17: 6/4 against the source's 4/0",
 'ptr_x': "2026-12-17: 4/0 against the source's 4/0",
 'ptr_xy': "2026-12-17: 5/0 against the source's 4/0",
 'ptr_y_elem': "2026-12-17: 7/6 against the source's 4/0",
 'ptr_x_elem': "2026-12-17: 5/2 against the source's 4/0",
 'ptr_y_before_desc': "2026-12-17: 7/6 against the source's 4/0",
 'inl_xy_spr': "2026-12-17: 6/8 against the source's 4/0",
 'inl_x_only': "2026-12-17: 12/10 against the source's 4/0",
 'inl_y_only': "2026-12-17: 25/6 against the source's 4/0",
 'inl_desc_after': "2026-12-17: 26/13 against the source's 4/0",
 'stmt then block': "2026-12-17: 199/20 against the source's 4/0",
 'label block': "2026-12-17: 127/85 against the source's 4/0",
 'label y first loop-ish': "2026-12-17: 24/6 against the source's 4/0",
 'Co:y': "2026-12-17: 12/6 against the source's 4/0",
 'Cu:y': "2026-12-17: 13/6 against the source's 4/0",
 'P:y': "2026-12-17: 12/6 against the source's 4/0",
 'P:x Co:x L:xy': "2026-12-17: 11/0 against the source's 4/0",
 'inl_stats_port_first': "2026-12-17: 4/0 against the source's 4/0",
 'inl_stats_port_last': "2026-12-17: 4/0 against the source's 4/0",
 'label_xy_locals_block': "2026-12-17: 26/12 against the source's 4/0",
 'if_chain': "2026-12-17: 116/0 against the source's 4/0",
 'ski_local': "2026-12-17: 285/24 against the source's 4/0",
 'fresh_rewrite_2026_12_17': "2026-12-17: 116/0 against the source's 4/0",
 'scalars_after_arrays': "2026-12-17: 61/57 against the source's 4/0"}
