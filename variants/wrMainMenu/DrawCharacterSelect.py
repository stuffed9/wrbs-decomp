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
             '    CurrentMenuSpritePtr->descriptor = 34;')]}

TRIED = {'pad first': "2026-12-04: 6/4 against the source's 6/4; seeded from an earlier agent's scratch file",
 'block pad': "2026-12-04: 6/4 against the source's 6/4; seeded from an earlier agent's scratch file",
 'pad8': "2026-12-04: 32/28 against the source's 6/4; seeded from an earlier agent's scratch file",
 'header': "2026-12-04: 32/28 against the source's 6/4; seeded from an earlier agent's scratch file",
 'dimmed': "2026-12-04: 6/4 against the source's 6/4; seeded from an earlier agent's scratch file"}
