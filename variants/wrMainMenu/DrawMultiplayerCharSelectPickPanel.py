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
                '    s32 labelY[4] = { 97, 97, 280, 280 };\n    s32 labelX[4] = { 189, 499, 189, 499 };\n')]}

TRIED = {'x_local': "2026-12-04: 15/0 against the source's 4/0; seeded from an earlier agent's scratch file",
 'x_local_before_desc': "2026-12-04: 35/8 against the source's 4/0; seeded from an earlier agent's scratch file",
 'step_y': "2026-12-04: 7/8 against the source's 4/0; seeded from an earlier agent's scratch file",
 'j_y_x': "2026-12-04: 12/0 against the source's 4/0; seeded from an earlier agent's scratch file",
 'inl_label': "2026-12-04: 4/0 against the source's 4/0",
 'inl_both': "2026-12-04: 4/0 against the source's 4/0",
 'inl2_label': "2026-12-04: 4/0 against the source's 4/0",
 'ptr_arith': "2026-12-04: 4/0 against the source's 4/0",
 'port_rev': "2026-12-04: 4/0 against the source's 4/0",
 'swap_decl': "2026-12-04: 6/4 against the source's 4/0"}
