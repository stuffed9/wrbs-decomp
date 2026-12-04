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
            '    x = labelX[port];\n    j = labelY[port];\n    DrawSpriteUntinted(CurrentMenuSpritePtr, x, j);\n')]}

TRIED = {'x_local': "2026-12-04: 15/0 against the source's 4/0; seeded from an earlier agent's scratch file",
 'x_local_before_desc': "2026-12-04: 35/8 against the source's 4/0; seeded from an earlier agent's scratch file",
 'step_y': "2026-12-04: 7/8 against the source's 4/0; seeded from an earlier agent's scratch file",
 'j_y_x': "2026-12-04: 12/0 against the source's 4/0; seeded from an earlier agent's scratch file"}
