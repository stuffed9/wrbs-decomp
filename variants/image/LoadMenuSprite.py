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
                             '        UnpackTexPalette_image((*sprite)->texPalette);\n')]}

TRIED = {'i=0 at top': "2026-12-04: 140/82 against the source's 65/16; seeded from an earlier agent's scratch file",
 'i=0 at top, file local': "2026-12-04: 140/82 against the source's 65/16; seeded from an earlier agent's scratch file"}
