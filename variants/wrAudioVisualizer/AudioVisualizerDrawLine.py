# Spellings tried on wrAudioVisualizer:AudioVisualizerDrawLine, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'s32i': [('    int i;', '    s32 i;')],
 'i_first': [('    s32 stepY = 1;', '    int i;\n    s32 stepY = 1;'), ('    int i;\n    s32 dx', '    s32 dx')],
 'u32': [('    int i;', '    u32 i;')],
 'params': [('    s32 dx = x1 - x0;\n', ''),
            ('    s32 dy;\n', ''),
            ('    if (dx < 0) {\n'
             '        dx = -dx;\n'
             '        stepX = -1;\n'
             '    }\n'
             '    dy = y1 - y0;\n'
             '    if (dy < 0) {\n'
             '        dy = -dy;\n'
             '        stepY = -1;\n'
             '    }',
             '    x1 -= x0;\n'
             '    if (x1 < 0) {\n'
             '        x1 = -x1;\n'
             '        stepX = -1;\n'
             '    }\n'
             '    y1 -= y0;\n'
             '    if (y1 < 0) {\n'
             '        y1 = -y1;\n'
             '        stepY = -1;\n'
             '    }\n'
             '#define dx x1\n'
             '#define dy y1')],
 'dy_init': [('    s32 dy;\n', '    s32 dy = y1 - y0;\n'), ('    dy = y1 - y0;\n', '')],
 'dy_init2': [('    s32 dy;\n', ''),
              ('    s32 dx = x1 - x0;\n', '    s32 dx = x1 - x0;\n    s32 dy = y1 - y0;\n'),
              ('    dy = y1 - y0;\n', '')],
 'i_blocks': [('    int i;\n', ''),
              ('    if (dy > dx) {\n', '    if (dy > dx) {\n        int i;\n'),
              ('    } else {\n        inc', '    } else {\n        int i;\n        inc')],
 'init': [('    int i;\n', '    int i = 0;\n'),
          ('for (i = 0; i != dy; i++) {', 'for (; i != dy; i++) {'),
          ('for (i = 0; i != dx; i++) {', 'for (; i != dx; i++) {')],
 'init_decl': [('    s32 stepY = 1;\n'
                '    s32 c = color << 14;\n'
                '    s32 stepX = 1;\n'
                '    s32 dy;\n'
                '    int i;\n'
                '    s32 dx = x1 - x0;\n',
                '    s32 dx = x1 - x0;\n'
                '    s32 dy;\n'
                '    s32 stepX = 1;\n'
                '    s32 stepY = 1;\n'
                '    s32 c = color << 14;\n'
                '    int i = 0;\n'),
               ('for (i = 0; i != dy; i++) {', 'for (; i != dy; i++) {'),
               ('for (i = 0; i != dx; i++) {', 'for (; i != dx; i++) {')],
 'init_lt': [('    int i;\n', '    int i = 0;\n'),
             ('for (i = 0; i != dy; i++) {', 'for (; i < dy; i++) {'),
             ('for (i = 0; i != dx; i++) {', 'for (; i < dx; i++) {')],
 'init_while': [('    int i;\n', '    int i = 0;\n'),
                ('for (i = 0; i != dy; i++) {', 'while (i++ != dy) {'),
                ('for (i = 0; i != dx; i++) {', 'while (i++ != dx) {')]}

TRIED = {'s32i': "2026-12-04: 79/13 against the source's 79/13; seeded from an earlier agent's scratch file",
 'i_first': "2026-12-04: 79/13 against the source's 79/13; seeded from an earlier agent's scratch file",
 'u32': "2026-12-04: 79/15 against the source's 79/13; seeded from an earlier agent's scratch file",
 'params': "2026-12-04: 79/13 against the source's 79/13; seeded from an earlier agent's scratch file",
 'dy_init': "2026-12-04: 84/15 against the source's 79/13; seeded from an earlier agent's scratch file",
 'dy_init2': "2026-12-04: 84/15 against the source's 79/13; seeded from an earlier agent's scratch file",
 'i_blocks': "2026-12-04: 79/13 against the source's 79/13; seeded from an earlier agent's scratch file",
 'init': "2026-12-04: 79/9 against the source's 79/13; seeded from an earlier agent's scratch file",
 'init_decl': "2026-12-04: 82/7 against the source's 79/13; seeded from an earlier agent's scratch file",
 'init_lt': "2026-12-04: 81/11 against the source's 79/13; seeded from an earlier agent's scratch file",
 'init_while': "2026-12-04: 149/35 against the source's 79/13; seeded from an earlier agent's scratch file"}
