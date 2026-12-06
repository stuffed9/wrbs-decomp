# Spellings tried on wrMemCard:DrawMemCardMessageBox, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'swap all': [('    highlight0.r = ((10 - pulse) * highlight0.r + pulse * highlight1.r) / 10;\n'
               '    highlight0.g = ((10 - pulse) * highlight0.g + pulse * highlight1.g) / 10;\n'
               '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
               '    highlight0.r = (pulse * highlight1.r + (10 - pulse) * highlight0.r) / 10;\n'
               '    highlight0.g = (pulse * highlight1.g + (10 - pulse) * highlight0.g) / 10;\n'
               '    highlight0.b = (pulse * highlight1.b + (10 - pulse) * highlight0.b) / 10;\n')],
 'rev all': [('    highlight0.r = ((10 - pulse) * highlight0.r + pulse * highlight1.r) / 10;\n'
              '    highlight0.g = ((10 - pulse) * highlight0.g + pulse * highlight1.g) / 10;\n'
              '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
              '    highlight0.r = (highlight0.r * (10 - pulse) + highlight1.r * pulse) / 10;\n'
              '    highlight0.g = (highlight0.g * (10 - pulse) + highlight1.g * pulse) / 10;\n'
              '    highlight0.b = (highlight0.b * (10 - pulse) + highlight1.b * pulse) / 10;\n')],
 'a before rgb': [('    highlight0.r = ((10 - pulse) * highlight0.r + pulse * highlight1.r) / 10;\n'
                   '    highlight0.g = ((10 - pulse) * highlight0.g + pulse * highlight1.g) / 10;\n'
                   '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n'
                   '    textColor.a = (textColor.a * alpha) >> 8;\n'
                   '    highlight0.a = (highlight0.a * alpha) >> 8;\n'
                   '    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                   '    textColor.a = (textColor.a * alpha) >> 8;\n'
                   '    highlight0.a = (highlight0.a * alpha) >> 8;\n'
                   '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                   '    highlight0.r = ((10 - pulse) * highlight0.r + pulse * highlight1.r) / 10;\n'
                   '    highlight0.g = ((10 - pulse) * highlight0.g + pulse * highlight1.g) / 10;\n'
                   '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n')],
 'a alpha first': [('    textColor.a = (textColor.a * alpha) >> 8;\n'
                    '    highlight0.a = (highlight0.a * alpha) >> 8;\n'
                    '    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                    '    textColor.a = (alpha * textColor.a) >> 8;\n'
                    '    highlight0.a = (alpha * highlight0.a) >> 8;\n'
                    '    highlight1.a = (alpha * highlight1.a) >> 8;\n')],
 'highlight1.a before': [('    textColor.a = (textColor.a * alpha) >> 8;\n'
                          '    highlight0.a = (highlight0.a * alpha) >> 8;\n'
                          '    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                          '    textColor.a = (textColor.a * alpha) >> 8;\n'
                          '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                          '    highlight0.a = (highlight0.a * alpha) >> 8;\n')],
 '160 + i*20': [('            DrawTintedTextureAt(lines[i], 100, i * 20 + 160, color0, *c);\n',
                 '            DrawTintedTextureAt(lines[i], 100, 160 + i * 20, color0, *c);\n')],
 '160 + 20*i': [('            DrawTintedTextureAt(lines[i], 100, i * 20 + 160, color0, *c);\n',
                 '            DrawTintedTextureAt(lines[i], 100, 160 + 20 * i, color0, *c);\n')],
 '(i+8)*20': [('            DrawTintedTextureAt(lines[i], 100, i * 20 + 160, color0, *c);\n',
               '            DrawTintedTextureAt(lines[i], 100, (i + 8) * 20, color0, *c);\n')],
 '20*i + 160': [('            DrawTintedTextureAt(lines[i], 100, i * 20 + 160, color0, *c);\n',
                 '            DrawTintedTextureAt(lines[i], 100, 20 * i + 160, color0, *c);\n')],
 'highlighted == i -> i == highlighted': [('} else if (highlighted == i) {\n                c = &highlight0;',
                                           '} else if (i == highlighted) {\n                c = &highlight0;')],
 'c decl top': [('            GXColor* c;\n\n', ''),
                ('    s32 pulse;\n    s32 i;\n', '    s32 pulse;\n    s32 i;\n    GXColor* c;\n')],
 'c decl top first': [('            GXColor* c;\n\n', ''),
                      ('    s32 alpha = CLAMP_BYTE(fadeAlpha);\n',
                       '    GXColor* c;\n    s32 alpha = CLAMP_BYTE(fadeAlpha);\n')],
 'unsigned i': [('    s32 i;\n', '    u32 i;\n')],
 'line local': [('            DrawTintedTextureAt(lines[i], 100, i * 20 + 160, color0, *c);\n',
                 '            DrawTintedTextureAt(line, 100, i * 20 + 160, color0, *c);\n'),
                ('        if (lines[i] >= 0) {\n            GXColor* c;\n',
                 '        s32 line = lines[i];\n        if (line >= 0) {\n            GXColor* c;\n')],
 'if line < 0 continue': [('        if (lines[i] >= 0) {\n',
                           '        if (lines[i] < 0) {\n            continue;\n        }\n        {\n')],
 'swap r': [('    highlight0.r = ((10 - pulse) * highlight0.r + pulse * highlight1.r) / 10;\n',
             '    highlight0.r = (pulse * highlight1.r + (10 - pulse) * highlight0.r) / 10;\n')],
 'rev r': [('    highlight0.r = ((10 - pulse) * highlight0.r + pulse * highlight1.r) / 10;\n',
            '    highlight0.r = (highlight0.r * (10 - pulse) + highlight1.r * pulse) / 10;\n')],
 'rev2 r': [('    highlight0.r = ((10 - pulse) * highlight0.r + pulse * highlight1.r) / 10;\n',
             '    highlight0.r = ((10 - pulse) * highlight0.r + highlight1.r * pulse) / 10;\n')],
 'rev3 r': [('    highlight0.r = ((10 - pulse) * highlight0.r + pulse * highlight1.r) / 10;\n',
             '    highlight0.r = (highlight0.r * (10 - pulse) + pulse * highlight1.r) / 10;\n')],
 'swap g': [('    highlight0.g = ((10 - pulse) * highlight0.g + pulse * highlight1.g) / 10;\n',
             '    highlight0.g = (pulse * highlight1.g + (10 - pulse) * highlight0.g) / 10;\n')],
 'rev g': [('    highlight0.g = ((10 - pulse) * highlight0.g + pulse * highlight1.g) / 10;\n',
            '    highlight0.g = (highlight0.g * (10 - pulse) + highlight1.g * pulse) / 10;\n')],
 'rev2 g': [('    highlight0.g = ((10 - pulse) * highlight0.g + pulse * highlight1.g) / 10;\n',
             '    highlight0.g = ((10 - pulse) * highlight0.g + highlight1.g * pulse) / 10;\n')],
 'rev3 g': [('    highlight0.g = ((10 - pulse) * highlight0.g + pulse * highlight1.g) / 10;\n',
             '    highlight0.g = (highlight0.g * (10 - pulse) + pulse * highlight1.g) / 10;\n')],
 'swap b': [('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
             '    highlight0.b = (pulse * highlight1.b + (10 - pulse) * highlight0.b) / 10;\n')],
 'rev b': [('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
            '    highlight0.b = (highlight0.b * (10 - pulse) + highlight1.b * pulse) / 10;\n')],
 'rev2 b': [('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
             '    highlight0.b = ((10 - pulse) * highlight0.b + highlight1.b * pulse) / 10;\n')],
 'rev3 b': [('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
             '    highlight0.b = (highlight0.b * (10 - pulse) + pulse * highlight1.b) / 10;\n')],
 'continue': [('        if (lines[i] >= 0) {\n            GXColor* c;\n',
               '        GXColor* c;\n\n        if (lines[i] < 0) {\n            continue;\n        }\n        {\n')],
 'pulse_local_abs': [('    pulse = ABS(MemCardHighlightPulse);\n',
                      '    pulse = MemCardHighlightPulse;\n    pulse = ABS(pulse);\n')],
 'pulse_if_neg': [('    pulse = ABS(MemCardHighlightPulse);\n',
                   '    pulse = MemCardHighlightPulse;\n    if (pulse < 0) {\n        pulse = -pulse;\n    }\n')],
 'pulse_s16': [('    s32 pulse;\n    s32 i;\n\n    if (MemCardBoxFadeFlags',
                '    s16 pulse;\n    s32 i;\n\n    if (MemCardBoxFadeFlags')],
 'alpha_u8': [('    s32 alpha = CLAMP_BYTE(fadeAlpha);\n    s32 pulse;\n    s32 i;\n\n    if (MemCardBoxFadeFlags',
               '    u8 alpha = CLAMP_BYTE(fadeAlpha);\n    s32 pulse;\n    s32 i;\n\n    if (MemCardBoxFadeFlags')],
 'i_le_1': [('if (i < 2)', 'if (i <= 1)')],
 'lines_neq': [('if (lines[i] >= 0)', 'if (lines[i] != -1)')],
 'abs_ternary_local': [('    pulse = ABS(MemCardHighlightPulse);\n',
                        '    pulse = MemCardHighlightPulse < 0 ? -MemCardHighlightPulse : MemCardHighlightPulse;\n')],
 'abs_intrinsic': [('    pulse = ABS(MemCardHighlightPulse);\n', '    pulse = __abs(MemCardHighlightPulse);\n')],
 'r u8s32': [('    highlight0.r = ((10 - pulse) * highlight0.r + pulse * highlight1.r) / 10;',
              '    highlight0.r = (u8)(s32)(((10 - pulse) * highlight0.r + pulse * highlight1.r) / 10);')],
 'r s16 h1': [('    highlight0.r = ((10 - pulse) * highlight0.r + pulse * highlight1.r) / 10;',
               '    highlight0.r = ((10 - pulse) * highlight0.r + pulse * (s16)(s32)highlight1.r) / 10;')],
 'r s16 h0': [('    highlight0.r = ((10 - pulse) * highlight0.r + pulse * highlight1.r) / 10;',
               '    highlight0.r = ((10 - pulse) * (s16)(s32)highlight0.r + pulse * highlight1.r) / 10;')],
 'g s16 h1': [('    highlight0.g = ((10 - pulse) * highlight0.g + pulse * highlight1.g) / 10;',
               '    highlight0.g = ((10 - pulse) * highlight0.g + pulse * (s16)(s32)highlight1.g) / 10;')],
 'g s16 h0': [('    highlight0.g = ((10 - pulse) * highlight0.g + pulse * highlight1.g) / 10;',
               '    highlight0.g = ((10 - pulse) * (s16)(s32)highlight0.g + pulse * highlight1.g) / 10;')],
 'g u8 h0': [('    highlight0.g = ((10 - pulse) * highlight0.g + pulse * highlight1.g) / 10;',
              '    highlight0.g = ((10 - pulse) * (u8)(s32)highlight0.g + pulse * highlight1.g) / 10;')],
 'g u8 h1': [('    highlight0.g = ((10 - pulse) * highlight0.g + pulse * highlight1.g) / 10;',
              '    highlight0.g = ((10 - pulse) * highlight0.g + pulse * (u8)(s32)highlight1.g) / 10;')],
 'r u8 h0': [('    highlight0.r = ((10 - pulse) * highlight0.r + pulse * highlight1.r) / 10;',
              '    highlight0.r = ((10 - pulse) * (u8)(s32)highlight0.r + pulse * highlight1.r) / 10;')],
 'r u8 h1': [('    highlight0.r = ((10 - pulse) * highlight0.r + pulse * highlight1.r) / 10;',
              '    highlight0.r = ((10 - pulse) * highlight0.r + pulse * (u8)(s32)highlight1.r) / 10;')],
 'pulse s16': [('    pulse = ABS(MemCardHighlightPulse);', '    pulse = (s16)(s32)ABS(MemCardHighlightPulse);')],
 'pulse s16b': [('    pulse = ABS(MemCardHighlightPulse);', '    pulse = ABS((s16)(s32)MemCardHighlightPulse);')],
 'helper s32': [('void DrawMemCardMessageBox(s32* lines, s32 highlighted, s32 fadeAlpha) {',
                 'static inline s32 LerpColorChannel(s32 from, s32 to, s32 t) {\n'
                 '    return ((10 - t) * from + t * to) / 10;\n'
                 '}\n'
                 '\n'
                 'void DrawMemCardMessageBox(s32* lines, s32 highlighted, s32 fadeAlpha) {'),
                ('    highlight0.r = ((10 - pulse) * highlight0.r + pulse * highlight1.r) / 10;\n'
                 '    highlight0.g = ((10 - pulse) * highlight0.g + pulse * highlight1.g) / 10;\n'
                 '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                 '    highlight0.r = LerpColorChannel(highlight0.r, highlight1.r, pulse);\n'
                 '    highlight0.g = LerpColorChannel(highlight0.g, highlight1.g, pulse);\n'
                 '    highlight0.b = LerpColorChannel(highlight0.b, highlight1.b, pulse);\n')],
 'helper u8': [('void DrawMemCardMessageBox(s32* lines, s32 highlighted, s32 fadeAlpha) {',
                'static inline u8 LerpColorChannel(u8 from, u8 to, s32 t) {\n'
                '    return ((10 - t) * from + t * to) / 10;\n'
                '}\n'
                '\n'
                'void DrawMemCardMessageBox(s32* lines, s32 highlighted, s32 fadeAlpha) {'),
               ('    highlight0.r = ((10 - pulse) * highlight0.r + pulse * highlight1.r) / 10;\n'
                '    highlight0.g = ((10 - pulse) * highlight0.g + pulse * highlight1.g) / 10;\n'
                '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                '    highlight0.r = LerpColorChannel(highlight0.r, highlight1.r, pulse);\n'
                '    highlight0.g = LerpColorChannel(highlight0.g, highlight1.g, pulse);\n'
                '    highlight0.b = LerpColorChannel(highlight0.b, highlight1.b, pulse);\n')],
 'rgb locals': [('    s32 pulse;\n', '    s32 pulse;\n    s32 r, g, b;\n'),
                ('    highlight0.r = ((10 - pulse) * highlight0.r + pulse * highlight1.r) / 10;\n'
                 '    highlight0.g = ((10 - pulse) * highlight0.g + pulse * highlight1.g) / 10;\n'
                 '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                 '    r = ((10 - pulse) * highlight0.r + pulse * highlight1.r) / 10;\n'
                 '    g = ((10 - pulse) * highlight0.g + pulse * highlight1.g) / 10;\n'
                 '    b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n'
                 '    highlight0.r = r;\n'
                 '    highlight0.g = g;\n'
                 '    highlight0.b = b;\n')],
 'base color': [('    GXColor highlight0 = { 0xFF, 0xDC, 0x00, 0xFF };\n',
                 '    GXColor highlight0;\n    GXColor base = { 0xFF, 0xDC, 0x00, 0xFF };\n'),
                ('    highlight0.r = ((10 - pulse) * highlight0.r + pulse * highlight1.r) / 10;\n'
                 '    highlight0.g = ((10 - pulse) * highlight0.g + pulse * highlight1.g) / 10;\n'
                 '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                 '    highlight0.r = ((10 - pulse) * base.r + pulse * highlight1.r) / 10;\n'
                 '    highlight0.g = ((10 - pulse) * base.g + pulse * highlight1.g) / 10;\n'
                 '    highlight0.b = ((10 - pulse) * base.b + pulse * highlight1.b) / 10;\n'),
                ('    highlight0.a = (highlight0.a * alpha) >> 8;\n', '    highlight0.a = (base.a * alpha) >> 8;\n')],
 'channel loop': [('    highlight0.r = ((10 - pulse) * highlight0.r + pulse * highlight1.r) / 10;\n'
                   '    highlight0.g = ((10 - pulse) * highlight0.g + pulse * highlight1.g) / 10;\n'
                   '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                   '    for (i = 0; i < 3; i++) {\n'
                   '        (&highlight0.r)[i] = ((10 - pulse) * (&highlight0.r)[i] + pulse * (&highlight1.r)[i]) / '
                   '10;\n'
                   '    }\n')],
 'h pointer': [('    highlight0.r = ((10 - pulse) * highlight0.r + pulse * highlight1.r) / 10;\n'
                '    highlight0.g = ((10 - pulse) * highlight0.g + pulse * highlight1.g) / 10;\n'
                '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                '    h = &highlight0;\n'
                '    h->r = ((10 - pulse) * h->r + pulse * highlight1.r) / 10;\n'
                '    h->g = ((10 - pulse) * h->g + pulse * highlight1.g) / 10;\n'
                '    h->b = ((10 - pulse) * h->b + pulse * highlight1.b) / 10;\n'),
               ('    s32 pulse;\n    s32 i;\n', '    s32 pulse;\n    s32 i;\n    GXColor* h;\n')],
 'line pointer walk': [('    for (i = 0; i < 8; i++) {\n        if (lines[i] >= 0) {\n',
                        '    for (i = 0; i < 8; i++, lines++) {\n        if (*lines >= 0) {\n'),
                       ('            DrawTintedTextureAt(lines[i], 100, i * 20 + 160, color0, *c);\n',
                        '            DrawTintedTextureAt(*lines, 100, i * 20 + 160, color0, *c);\n')],
 'lerp result struct': [('    highlight0.r = ((10 - pulse) * highlight0.r + pulse * highlight1.r) / 10;\n'
                         '    highlight0.g = ((10 - pulse) * highlight0.g + pulse * highlight1.g) / 10;\n'
                         '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                         '    lerp = highlight0;\n'
                         '    lerp.r = ((10 - pulse) * highlight0.r + pulse * highlight1.r) / 10;\n'
                         '    lerp.g = ((10 - pulse) * highlight0.g + pulse * highlight1.g) / 10;\n'
                         '    lerp.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n'
                         '    highlight0 = lerp;\n'),
                        ('    s32 pulse;\n    s32 i;\n', '    s32 pulse;\n    s32 i;\n    GXColor lerp;\n')],
 'lines u32 cmp': [('        if (lines[i] >= 0) {\n', '        if (lines[i] > -1) {\n')],
 'DrawTinted c then color0 tmp': [('            DrawTintedTextureAt(lines[i], 100, i * 20 + 160, color0, *c);\n',
                                   '            color = *c;\n'
                                   '            DrawTintedTextureAt(lines[i], 100, i * 20 + 160, color0, color);\n'),
                                  ('            GXColor* c;\n',
                                   '            GXColor* c;\n            GXColor color;\n')]}

TRIED = {'swap all': "2026-12-04: 36/8 against the source's 24/4; seeded from an earlier agent's scratch file",
 'rev all': "2026-12-04: 30/4 against the source's 24/4; seeded from an earlier agent's scratch file",
 'a before rgb': "2026-12-04: 94/52 against the source's 24/4; seeded from an earlier agent's scratch file",
 'a alpha first': "2026-12-04: 24/4 against the source's 24/4; seeded from an earlier agent's scratch file",
 'highlight1.a before': "2026-12-04: 31/12 against the source's 24/4; seeded from an earlier agent's scratch file",
 '160 + i*20': "2026-12-04: 24/4 against the source's 24/4; seeded from an earlier agent's scratch file",
 '160 + 20*i': "2026-12-04: 24/4 against the source's 24/4; seeded from an earlier agent's scratch file",
 '(i+8)*20': "2026-12-04: 90/23 against the source's 24/4; seeded from an earlier agent's scratch file",
 '20*i + 160': "2026-12-04: 24/4 against the source's 24/4; seeded from an earlier agent's scratch file",
 'highlighted == i -> i == highlighted': "2026-12-04: 24/4 against the source's 24/4; seeded from an earlier agent's "
                                         'scratch file',
 'c decl top': "2026-12-04: 24/4 against the source's 24/4; seeded from an earlier agent's scratch file",
 'c decl top first': "2026-12-04: 24/4 against the source's 24/4; seeded from an earlier agent's scratch file",
 'unsigned i': "2026-12-04: 24/7 against the source's 24/4; seeded from an earlier agent's scratch file",
 'line local': "2026-12-04: 30/6 against the source's 24/4; seeded from an earlier agent's scratch file",
 'if line < 0 continue': "2026-12-04: 24/4 against the source's 24/4; seeded from an earlier agent's scratch file",
 'swap r': "2026-12-04: 28/6 against the source's 24/4; seeded from an earlier agent's scratch file",
 'rev r': "2026-12-04: 26/4 against the source's 24/4; seeded from an earlier agent's scratch file",
 'rev2 r': "2026-12-04: 25/4 against the source's 24/4; seeded from an earlier agent's scratch file",
 'rev3 r': "2026-12-04: 25/4 against the source's 24/4; seeded from an earlier agent's scratch file",
 'swap g': "2026-12-04: 27/4 against the source's 24/4; seeded from an earlier agent's scratch file",
 'rev g': "2026-12-04: 26/4 against the source's 24/4; seeded from an earlier agent's scratch file",
 'rev2 g': "2026-12-04: 25/4 against the source's 24/4; seeded from an earlier agent's scratch file",
 'rev3 g': "2026-12-04: 25/4 against the source's 24/4; seeded from an earlier agent's scratch file",
 'swap b': "2026-12-04: 29/6 against the source's 24/4; seeded from an earlier agent's scratch file",
 'rev b': "2026-12-04: 26/4 against the source's 24/4; seeded from an earlier agent's scratch file",
 'rev2 b': "2026-12-04: 25/4 against the source's 24/4; seeded from an earlier agent's scratch file",
 'rev3 b': "2026-12-04: 25/4 against the source's 24/4; seeded from an earlier agent's scratch file",
 'continue': "2026-12-04: 24/4 against the source's 24/4; seeded from an earlier agent's scratch file",
 'pulse_local_abs': "2026-12-04: 28/4 against the source's 24/4; seeded from an earlier agent's scratch file",
 'pulse_if_neg': "2026-12-04: 54/31 against the source's 24/4; seeded from an earlier agent's scratch file",
 'pulse_s16': "2026-12-04: 26/5 against the source's 24/4; seeded from an earlier agent's scratch file",
 'alpha_u8': "2026-12-04: 34/12 against the source's 24/4; seeded from an earlier agent's scratch file",
 'i_le_1': "2026-12-04: 25/6 against the source's 24/4; seeded from an earlier agent's scratch file",
 'lines_neq': "2026-12-04: 26/6 against the source's 24/4; seeded from an earlier agent's scratch file",
 'abs_ternary_local': "2026-12-04: 59/31 against the source's 24/4; seeded from an earlier agent's scratch file",
 'abs_intrinsic': "2026-12-04: 29/7 against the source's 24/4; seeded from an earlier agent's scratch file",
 'r u8s32': "2026-12-04: 24/4 against the source's 24/4",
 'r s16 h1': "2026-12-04: 27/7 against the source's 24/4",
 'r s16 h0': "2026-12-04: 25/5 against the source's 24/4",
 'g s16 h1': "2026-12-04: 33/10 against the source's 24/4",
 'g s16 h0': "2026-12-04: 25/5 against the source's 24/4",
 'g u8 h0': "2026-12-04: 24/4 against the source's 24/4",
 'g u8 h1': "2026-12-04: 30/8 against the source's 24/4",
 'r u8 h0': "2026-12-04: 24/4 against the source's 24/4",
 'r u8 h1': "2026-12-04: 26/6 against the source's 24/4",
 'pulse s16': "2026-12-04: 34/5 against the source's 24/4",
 'pulse s16b': "2026-12-04: 27/4 against the source's 24/4",
 'helper s32': "2026-12-05: 63/43 against the source's 24/4",
 'helper u8': "2026-12-05: 63/44 against the source's 24/4",
 'rgb locals': "2026-12-05: 94/66 against the source's 24/4",
 'base color': "2026-12-05: 78/48 against the source's 24/4",
 'channel loop': "2026-12-06: 96/68 against the source's 24/4",
 'h pointer': "2026-12-06: 65/36 against the source's 24/4",
 'line pointer walk': "2026-12-06: 23/6 against the source's 24/4",
 'lerp result struct': "2026-12-06: 102/63 against the source's 24/4",
 'lines u32 cmp': "2026-12-06: 26/6 against the source's 24/4",
 'DrawTinted c then color0 tmp': "2026-12-06: 65/36 against the source's 24/4"}
