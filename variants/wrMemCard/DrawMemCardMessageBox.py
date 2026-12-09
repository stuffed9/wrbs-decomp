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
                                   '            GXColor* c;\n            GXColor color;\n')],
 'afterB 10 - pulse': [('#include <wr/wrMemCard.h>\n', '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                       ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                        '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n'
                        '    DEBUG_PRINT("%d", 10 - pulse);\n')],
 'afterA 10 - pulse': [('#include <wr/wrMemCard.h>\n', '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                       ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                        '    highlight1.a = (highlight1.a * alpha) >> 8;\n    DEBUG_PRINT("%d", 10 - pulse);\n')],
 'afterP 10 - pulse': [('#include <wr/wrMemCard.h>\n', '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                       ('    pulse = ABS(MemCardHighlightPulse);\n',
                        '    pulse = ABS(MemCardHighlightPulse);\n    DEBUG_PRINT("%d", 10 - pulse);\n')],
 'afterB pulse': [('#include <wr/wrMemCard.h>\n', '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                  ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                   '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n'
                   '    DEBUG_PRINT("%d", pulse);\n')],
 'afterA pulse': [('#include <wr/wrMemCard.h>\n', '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                  ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                   '    highlight1.a = (highlight1.a * alpha) >> 8;\n    DEBUG_PRINT("%d", pulse);\n')],
 'afterP pulse': [('#include <wr/wrMemCard.h>\n', '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                  ('    pulse = ABS(MemCardHighlightPulse);\n',
                   '    pulse = ABS(MemCardHighlightPulse);\n    DEBUG_PRINT("%d", pulse);\n')],
 'afterB (10 - pulse) * 100 / 10': [('#include <wr/wrMemCard.h>\n',
                                     '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                    ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                                     '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n'
                                     '    DEBUG_PRINT("%d", (10 - pulse) * 100 / 10);\n')],
 'afterA (10 - pulse) * 100 / 10': [('#include <wr/wrMemCard.h>\n',
                                     '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                    ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                                     '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                                     '    DEBUG_PRINT("%d", (10 - pulse) * 100 / 10);\n')],
 'afterP (10 - pulse) * 100 / 10': [('#include <wr/wrMemCard.h>\n',
                                     '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                    ('    pulse = ABS(MemCardHighlightPulse);\n',
                                     '    pulse = ABS(MemCardHighlightPulse);\n'
                                     '    DEBUG_PRINT("%d", (10 - pulse) * 100 / 10);\n')],
 'afterB pulse * 100 / 10': [('#include <wr/wrMemCard.h>\n', '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                             ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                              '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n'
                              '    DEBUG_PRINT("%d", pulse * 100 / 10);\n')],
 'afterA pulse * 100 / 10': [('#include <wr/wrMemCard.h>\n', '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                             ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                              '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                              '    DEBUG_PRINT("%d", pulse * 100 / 10);\n')],
 'afterP pulse * 100 / 10': [('#include <wr/wrMemCard.h>\n', '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                             ('    pulse = ABS(MemCardHighlightPulse);\n',
                              '    pulse = ABS(MemCardHighlightPulse);\n    DEBUG_PRINT("%d", pulse * 100 / 10);\n')],
 'afterB pulse * 255 / 10': [('#include <wr/wrMemCard.h>\n', '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                             ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                              '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n'
                              '    DEBUG_PRINT("%d", pulse * 255 / 10);\n')],
 'afterA pulse * 255 / 10': [('#include <wr/wrMemCard.h>\n', '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                             ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                              '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                              '    DEBUG_PRINT("%d", pulse * 255 / 10);\n')],
 'afterP pulse * 255 / 10': [('#include <wr/wrMemCard.h>\n', '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                             ('    pulse = ABS(MemCardHighlightPulse);\n',
                              '    pulse = ABS(MemCardHighlightPulse);\n    DEBUG_PRINT("%d", pulse * 255 / 10);\n')],
 'afterB pulse / 2': [('#include <wr/wrMemCard.h>\n', '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                      ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                       '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n'
                       '    DEBUG_PRINT("%d", pulse / 2);\n')],
 'afterA pulse / 2': [('#include <wr/wrMemCard.h>\n', '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                      ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                       '    highlight1.a = (highlight1.a * alpha) >> 8;\n    DEBUG_PRINT("%d", pulse / 2);\n')],
 'afterP pulse / 2': [('#include <wr/wrMemCard.h>\n', '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                      ('    pulse = ABS(MemCardHighlightPulse);\n',
                       '    pulse = ABS(MemCardHighlightPulse);\n    DEBUG_PRINT("%d", pulse / 2);\n')],
 'afterB MemCardHighlightPulse / 2': [('#include <wr/wrMemCard.h>\n',
                                       '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                      ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / '
                                       '10;\n',
                                       '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n'
                                       '    DEBUG_PRINT("%d", MemCardHighlightPulse / 2);\n')],
 'afterA MemCardHighlightPulse / 2': [('#include <wr/wrMemCard.h>\n',
                                       '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                      ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                                       '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                                       '    DEBUG_PRINT("%d", MemCardHighlightPulse / 2);\n')],
 'afterP MemCardHighlightPulse / 2': [('#include <wr/wrMemCard.h>\n',
                                       '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                      ('    pulse = ABS(MemCardHighlightPulse);\n',
                                       '    pulse = ABS(MemCardHighlightPulse);\n'
                                       '    DEBUG_PRINT("%d", MemCardHighlightPulse / 2);\n')],
 'afterB MemCardHighlightPulse': [('#include <wr/wrMemCard.h>\n',
                                   '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                  ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                                   '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n'
                                   '    DEBUG_PRINT("%d", MemCardHighlightPulse);\n')],
 'afterA MemCardHighlightPulse': [('#include <wr/wrMemCard.h>\n',
                                   '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                  ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                                   '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                                   '    DEBUG_PRINT("%d", MemCardHighlightPulse);\n')],
 'afterP MemCardHighlightPulse': [('#include <wr/wrMemCard.h>\n',
                                   '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                  ('    pulse = ABS(MemCardHighlightPulse);\n',
                                   '    pulse = ABS(MemCardHighlightPulse);\n'
                                   '    DEBUG_PRINT("%d", MemCardHighlightPulse);\n')],
 'afterB alpha / 2': [('#include <wr/wrMemCard.h>\n', '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                      ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                       '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n'
                       '    DEBUG_PRINT("%d", alpha / 2);\n')],
 'afterA alpha / 2': [('#include <wr/wrMemCard.h>\n', '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                      ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                       '    highlight1.a = (highlight1.a * alpha) >> 8;\n    DEBUG_PRINT("%d", alpha / 2);\n')],
 'afterP alpha / 2': [('#include <wr/wrMemCard.h>\n', '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                      ('    pulse = ABS(MemCardHighlightPulse);\n',
                       '    pulse = ABS(MemCardHighlightPulse);\n    DEBUG_PRINT("%d", alpha / 2);\n')],
 'afterB fadeAlpha / 2': [('#include <wr/wrMemCard.h>\n', '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                          ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                           '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n'
                           '    DEBUG_PRINT("%d", fadeAlpha / 2);\n')],
 'afterA fadeAlpha / 2': [('#include <wr/wrMemCard.h>\n', '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                          ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                           '    highlight1.a = (highlight1.a * alpha) >> 8;\n    DEBUG_PRINT("%d", fadeAlpha / 2);\n')],
 'afterP fadeAlpha / 2': [('#include <wr/wrMemCard.h>\n', '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                          ('    pulse = ABS(MemCardHighlightPulse);\n',
                           '    pulse = ABS(MemCardHighlightPulse);\n    DEBUG_PRINT("%d", fadeAlpha / 2);\n')],
 'afterB alpha * 100 / 255': [('#include <wr/wrMemCard.h>\n',
                               '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                              ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                               '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n'
                               '    DEBUG_PRINT("%d", alpha * 100 / 255);\n')],
 'afterA alpha * 100 / 255': [('#include <wr/wrMemCard.h>\n',
                               '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                              ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                               '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                               '    DEBUG_PRINT("%d", alpha * 100 / 255);\n')],
 'afterP alpha * 100 / 255': [('#include <wr/wrMemCard.h>\n',
                               '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                              ('    pulse = ABS(MemCardHighlightPulse);\n',
                               '    pulse = ABS(MemCardHighlightPulse);\n    DEBUG_PRINT("%d", alpha * 100 / 255);\n')],
 'afterB fadeAlpha * 100 / 255': [('#include <wr/wrMemCard.h>\n',
                                   '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                  ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                                   '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n'
                                   '    DEBUG_PRINT("%d", fadeAlpha * 100 / 255);\n')],
 'afterA fadeAlpha * 100 / 255': [('#include <wr/wrMemCard.h>\n',
                                   '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                  ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                                   '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                                   '    DEBUG_PRINT("%d", fadeAlpha * 100 / 255);\n')],
 'afterP fadeAlpha * 100 / 255': [('#include <wr/wrMemCard.h>\n',
                                   '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                  ('    pulse = ABS(MemCardHighlightPulse);\n',
                                   '    pulse = ABS(MemCardHighlightPulse);\n'
                                   '    DEBUG_PRINT("%d", fadeAlpha * 100 / 255);\n')],
 'afterB highlight0.r / 2': [('#include <wr/wrMemCard.h>\n', '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                             ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                              '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n'
                              '    DEBUG_PRINT("%d", highlight0.r / 2);\n')],
 'afterA highlight0.r / 2': [('#include <wr/wrMemCard.h>\n', '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                             ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                              '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                              '    DEBUG_PRINT("%d", highlight0.r / 2);\n')],
 'afterP highlight0.r / 2': [('#include <wr/wrMemCard.h>\n', '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                             ('    pulse = ABS(MemCardHighlightPulse);\n',
                              '    pulse = ABS(MemCardHighlightPulse);\n    DEBUG_PRINT("%d", highlight0.r / 2);\n')],
 'afterB (s32)highlight0.r - 255': [('#include <wr/wrMemCard.h>\n',
                                     '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                    ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                                     '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n'
                                     '    DEBUG_PRINT("%d", (s32)highlight0.r - 255);\n')],
 'afterA (s32)highlight0.r - 255': [('#include <wr/wrMemCard.h>\n',
                                     '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                    ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                                     '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                                     '    DEBUG_PRINT("%d", (s32)highlight0.r - 255);\n')],
 'afterP (s32)highlight0.r - 255': [('#include <wr/wrMemCard.h>\n',
                                     '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                    ('    pulse = ABS(MemCardHighlightPulse);\n',
                                     '    pulse = ABS(MemCardHighlightPulse);\n'
                                     '    DEBUG_PRINT("%d", (s32)highlight0.r - 255);\n')],
 'afterB 255 - highlight0.r': [('#include <wr/wrMemCard.h>\n',
                                '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                               ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                                '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n'
                                '    DEBUG_PRINT("%d", 255 - highlight0.r);\n')],
 'afterA 255 - highlight0.r': [('#include <wr/wrMemCard.h>\n',
                                '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                               ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                                '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                                '    DEBUG_PRINT("%d", 255 - highlight0.r);\n')],
 'afterP 255 - highlight0.r': [('#include <wr/wrMemCard.h>\n',
                                '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                               ('    pulse = ABS(MemCardHighlightPulse);\n',
                                '    pulse = ABS(MemCardHighlightPulse);\n'
                                '    DEBUG_PRINT("%d", 255 - highlight0.r);\n')],
 'afterB pulse * 10': [('#include <wr/wrMemCard.h>\n', '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                       ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                        '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n'
                        '    DEBUG_PRINT("%d", pulse * 10);\n')],
 'afterA pulse * 10': [('#include <wr/wrMemCard.h>\n', '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                       ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                        '    highlight1.a = (highlight1.a * alpha) >> 8;\n    DEBUG_PRINT("%d", pulse * 10);\n')],
 'afterP pulse * 10': [('#include <wr/wrMemCard.h>\n', '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                       ('    pulse = ABS(MemCardHighlightPulse);\n',
                        '    pulse = ABS(MemCardHighlightPulse);\n    DEBUG_PRINT("%d", pulse * 10);\n')],
 'afterB (10 - pulse) * highlight0.r / 10': [('#include <wr/wrMemCard.h>\n',
                                              '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                             ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) '
                                              '/ 10;\n',
                                              '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) '
                                              '/ 10;\n'
                                              '    DEBUG_PRINT("%d", (10 - pulse) * highlight0.r / 10);\n')],
 'afterA (10 - pulse) * highlight0.r / 10': [('#include <wr/wrMemCard.h>\n',
                                              '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                             ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                                              '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                                              '    DEBUG_PRINT("%d", (10 - pulse) * highlight0.r / 10);\n')],
 'afterP (10 - pulse) * highlight0.r / 10': [('#include <wr/wrMemCard.h>\n',
                                              '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                             ('    pulse = ABS(MemCardHighlightPulse);\n',
                                              '    pulse = ABS(MemCardHighlightPulse);\n'
                                              '    DEBUG_PRINT("%d", (10 - pulse) * highlight0.r / 10);\n')],
 'afterA highlight0.r, highlight0.g, highlight0.b': [('#include <wr/wrMemCard.h>\n',
                                                      '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                                     ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                                                      '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                                                      '    DEBUG_PRINT("%d", highlight0.r, highlight0.g, '
                                                      'highlight0.b);\n')],
 'afterB highlight0.r, highlight0.g, highlight0.b': [('#include <wr/wrMemCard.h>\n',
                                                      '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                                     ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * '
                                                      'highlight1.b) / 10;\n',
                                                      '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * '
                                                      'highlight1.b) / 10;\n'
                                                      '    DEBUG_PRINT("%d", highlight0.r, highlight0.g, '
                                                      'highlight0.b);\n')],
 'afterA highlight0.r, highlight0.g, highlight0.b, highlight0.a': [('#include <wr/wrMemCard.h>\n',
                                                                    '#include <wr/wrMemCard.h>\n'
                                                                    '#include <wr/debugprint.h>\n'),
                                                                   ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                                                                    '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                                                                    '    DEBUG_PRINT("%d", highlight0.r, highlight0.g, '
                                                                    'highlight0.b, highlight0.a);\n')],
 'afterB highlight0.r, highlight0.g, highlight0.b, highlight0.a': [('#include <wr/wrMemCard.h>\n',
                                                                    '#include <wr/wrMemCard.h>\n'
                                                                    '#include <wr/debugprint.h>\n'),
                                                                   ('    highlight0.b = ((10 - pulse) * highlight0.b + '
                                                                    'pulse * highlight1.b) / 10;\n',
                                                                    '    highlight0.b = ((10 - pulse) * highlight0.b + '
                                                                    'pulse * highlight1.b) / 10;\n'
                                                                    '    DEBUG_PRINT("%d", highlight0.r, highlight0.g, '
                                                                    'highlight0.b, highlight0.a);\n')],
 'afterA pulse, 10 - pulse': [('#include <wr/wrMemCard.h>\n',
                               '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                              ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                               '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                               '    DEBUG_PRINT("%d", pulse, 10 - pulse);\n')],
 'afterB pulse, 10 - pulse': [('#include <wr/wrMemCard.h>\n',
                               '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                              ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                               '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n'
                               '    DEBUG_PRINT("%d", pulse, 10 - pulse);\n')],
 'afterA 10 - pulse, pulse': [('#include <wr/wrMemCard.h>\n',
                               '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                              ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                               '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                               '    DEBUG_PRINT("%d", 10 - pulse, pulse);\n')],
 'afterB 10 - pulse, pulse': [('#include <wr/wrMemCard.h>\n',
                               '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                              ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                               '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n'
                               '    DEBUG_PRINT("%d", 10 - pulse, pulse);\n')],
 'afterA pulse, highlight0.r, highlight0.g, highlight0.b': [('#include <wr/wrMemCard.h>\n',
                                                             '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                                            ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                                                             '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                                                             '    DEBUG_PRINT("%d", pulse, highlight0.r, highlight0.g, '
                                                             'highlight0.b);\n')],
 'afterB pulse, highlight0.r, highlight0.g, highlight0.b': [('#include <wr/wrMemCard.h>\n',
                                                             '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                                            ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse '
                                                             '* highlight1.b) / 10;\n',
                                                             '    highlight0.b = ((10 - pulse) * highlight0.b + pulse '
                                                             '* highlight1.b) / 10;\n'
                                                             '    DEBUG_PRINT("%d", pulse, highlight0.r, highlight0.g, '
                                                             'highlight0.b);\n')],
 'afterA highlight0.g / 2': [('#include <wr/wrMemCard.h>\n', '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                             ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                              '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                              '    DEBUG_PRINT("%d", highlight0.g / 2);\n')],
 'afterB highlight0.g / 2': [('#include <wr/wrMemCard.h>\n', '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                             ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                              '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n'
                              '    DEBUG_PRINT("%d", highlight0.g / 2);\n')],
 'afterA highlight0.b / 2': [('#include <wr/wrMemCard.h>\n', '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                             ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                              '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                              '    DEBUG_PRINT("%d", highlight0.b / 2);\n')],
 'afterB highlight0.b / 2': [('#include <wr/wrMemCard.h>\n', '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                             ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                              '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n'
                              '    DEBUG_PRINT("%d", highlight0.b / 2);\n')],
 'afterA highlight0.a / 2': [('#include <wr/wrMemCard.h>\n', '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                             ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                              '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                              '    DEBUG_PRINT("%d", highlight0.a / 2);\n')],
 'afterB highlight0.a / 2': [('#include <wr/wrMemCard.h>\n', '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                             ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                              '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n'
                              '    DEBUG_PRINT("%d", highlight0.a / 2);\n')],
 'afterA textColor.a / 2': [('#include <wr/wrMemCard.h>\n', '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                            ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                             '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                             '    DEBUG_PRINT("%d", textColor.a / 2);\n')],
 'afterB textColor.a / 2': [('#include <wr/wrMemCard.h>\n', '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                            ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                             '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n'
                             '    DEBUG_PRINT("%d", textColor.a / 2);\n')],
 'afterA highlight1.a / 2': [('#include <wr/wrMemCard.h>\n', '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                             ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                              '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                              '    DEBUG_PRINT("%d", highlight1.a / 2);\n')],
 'afterB highlight1.a / 2': [('#include <wr/wrMemCard.h>\n', '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                             ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                              '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n'
                              '    DEBUG_PRINT("%d", highlight1.a / 2);\n')],
 'afterA 255 - highlight0.g': [('#include <wr/wrMemCard.h>\n',
                                '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                               ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                                '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                                '    DEBUG_PRINT("%d", 255 - highlight0.g);\n')],
 'afterB 255 - highlight0.g': [('#include <wr/wrMemCard.h>\n',
                                '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                               ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                                '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n'
                                '    DEBUG_PRINT("%d", 255 - highlight0.g);\n')],
 'afterA 255 - highlight0.a': [('#include <wr/wrMemCard.h>\n',
                                '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                               ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                                '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                                '    DEBUG_PRINT("%d", 255 - highlight0.a);\n')],
 'afterB 255 - highlight0.a': [('#include <wr/wrMemCard.h>\n',
                                '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                               ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                                '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n'
                                '    DEBUG_PRINT("%d", 255 - highlight0.a);\n')],
 'afterA 255 - textColor.a': [('#include <wr/wrMemCard.h>\n',
                               '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                              ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                               '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                               '    DEBUG_PRINT("%d", 255 - textColor.a);\n')],
 'afterB 255 - textColor.a': [('#include <wr/wrMemCard.h>\n',
                               '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                              ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                               '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n'
                               '    DEBUG_PRINT("%d", 255 - textColor.a);\n')],
 'afterA 256 - alpha': [('#include <wr/wrMemCard.h>\n', '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                        ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                         '    highlight1.a = (highlight1.a * alpha) >> 8;\n    DEBUG_PRINT("%d", 256 - alpha);\n')],
 'afterB 256 - alpha': [('#include <wr/wrMemCard.h>\n', '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                        ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                         '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n'
                         '    DEBUG_PRINT("%d", 256 - alpha);\n')],
 'afterA 255 - alpha': [('#include <wr/wrMemCard.h>\n', '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                        ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                         '    highlight1.a = (highlight1.a * alpha) >> 8;\n    DEBUG_PRINT("%d", 255 - alpha);\n')],
 'afterB 255 - alpha': [('#include <wr/wrMemCard.h>\n', '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                        ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                         '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n'
                         '    DEBUG_PRINT("%d", 255 - alpha);\n')],
 'afterA alpha >> 1': [('#include <wr/wrMemCard.h>\n', '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                       ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                        '    highlight1.a = (highlight1.a * alpha) >> 8;\n    DEBUG_PRINT("%d", alpha >> 1);\n')],
 'afterB alpha >> 1': [('#include <wr/wrMemCard.h>\n', '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                       ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                        '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n'
                        '    DEBUG_PRINT("%d", alpha >> 1);\n')],
 'afterA highlight0.r / 10': [('#include <wr/wrMemCard.h>\n',
                               '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                              ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                               '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                               '    DEBUG_PRINT("%d", highlight0.r / 10);\n')],
 'afterB highlight0.r / 10': [('#include <wr/wrMemCard.h>\n',
                               '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                              ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                               '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n'
                               '    DEBUG_PRINT("%d", highlight0.r / 10);\n')],
 'afterA highlight0.r * 100 / 255': [('#include <wr/wrMemCard.h>\n',
                                      '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                     ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                                      '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                                      '    DEBUG_PRINT("%d", highlight0.r * 100 / 255);\n')],
 'afterB highlight0.r * 100 / 255': [('#include <wr/wrMemCard.h>\n',
                                      '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                     ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                                      '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n'
                                      '    DEBUG_PRINT("%d", highlight0.r * 100 / 255);\n')],
 'afterA alpha * 100 / 256': [('#include <wr/wrMemCard.h>\n',
                               '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                              ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                               '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                               '    DEBUG_PRINT("%d", alpha * 100 / 256);\n')],
 'afterB alpha * 100 / 256': [('#include <wr/wrMemCard.h>\n',
                               '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                              ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                               '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n'
                               '    DEBUG_PRINT("%d", alpha * 100 / 256);\n')],
 'afterA (s32)highlight0.r - highlight1.r': [('#include <wr/wrMemCard.h>\n',
                                              '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                             ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                                              '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                                              '    DEBUG_PRINT("%d", (s32)highlight0.r - highlight1.r);\n')],
 'afterB (s32)highlight0.r - highlight1.r': [('#include <wr/wrMemCard.h>\n',
                                              '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                             ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) '
                                              '/ 10;\n',
                                              '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) '
                                              '/ 10;\n'
                                              '    DEBUG_PRINT("%d", (s32)highlight0.r - highlight1.r);\n')],
 'afterA highlight1.r - highlight0.r': [('#include <wr/wrMemCard.h>\n',
                                         '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                        ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                                         '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                                         '    DEBUG_PRINT("%d", highlight1.r - highlight0.r);\n')],
 'afterB highlight1.r - highlight0.r': [('#include <wr/wrMemCard.h>\n',
                                         '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                        ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / '
                                         '10;\n',
                                         '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / '
                                         '10;\n'
                                         '    DEBUG_PRINT("%d", highlight1.r - highlight0.r);\n')],
 'afterA highlight0.r - highlight1.r': [('#include <wr/wrMemCard.h>\n',
                                         '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                        ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                                         '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                                         '    DEBUG_PRINT("%d", highlight0.r - highlight1.r);\n')],
 'afterB highlight0.r - highlight1.r': [('#include <wr/wrMemCard.h>\n',
                                         '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                        ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / '
                                         '10;\n',
                                         '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / '
                                         '10;\n'
                                         '    DEBUG_PRINT("%d", highlight0.r - highlight1.r);\n')],
 'afterA (highlight1.a * alpha) >> 8': [('#include <wr/wrMemCard.h>\n',
                                         '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                        ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                                         '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                                         '    DEBUG_PRINT("%d", (highlight1.a * alpha) >> 8);\n')],
 'afterTA (highlight1.a * alpha) >> 8': [('#include <wr/wrMemCard.h>\n',
                                          '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                         ('    textColor.a = (textColor.a * alpha) >> 8;\n',
                                          '    textColor.a = (textColor.a * alpha) >> 8;\n'
                                          '    DEBUG_PRINT("%d", (highlight1.a * alpha) >> 8);\n')],
 'afterH0A (highlight1.a * alpha) >> 8': [('#include <wr/wrMemCard.h>\n',
                                           '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                          ('    highlight0.a = (highlight0.a * alpha) >> 8;\n',
                                           '    highlight0.a = (highlight0.a * alpha) >> 8;\n'
                                           '    DEBUG_PRINT("%d", (highlight1.a * alpha) >> 8);\n')],
 'afterB (highlight1.a * alpha) >> 8': [('#include <wr/wrMemCard.h>\n',
                                         '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                        ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / '
                                         '10;\n',
                                         '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / '
                                         '10;\n'
                                         '    DEBUG_PRINT("%d", (highlight1.a * alpha) >> 8);\n')],
 'afterA (highlight0.a * alpha) >> 8': [('#include <wr/wrMemCard.h>\n',
                                         '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                        ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                                         '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                                         '    DEBUG_PRINT("%d", (highlight0.a * alpha) >> 8);\n')],
 'afterTA (highlight0.a * alpha) >> 8': [('#include <wr/wrMemCard.h>\n',
                                          '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                         ('    textColor.a = (textColor.a * alpha) >> 8;\n',
                                          '    textColor.a = (textColor.a * alpha) >> 8;\n'
                                          '    DEBUG_PRINT("%d", (highlight0.a * alpha) >> 8);\n')],
 'afterH0A (highlight0.a * alpha) >> 8': [('#include <wr/wrMemCard.h>\n',
                                           '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                          ('    highlight0.a = (highlight0.a * alpha) >> 8;\n',
                                           '    highlight0.a = (highlight0.a * alpha) >> 8;\n'
                                           '    DEBUG_PRINT("%d", (highlight0.a * alpha) >> 8);\n')],
 'afterB (highlight0.a * alpha) >> 8': [('#include <wr/wrMemCard.h>\n',
                                         '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                        ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / '
                                         '10;\n',
                                         '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / '
                                         '10;\n'
                                         '    DEBUG_PRINT("%d", (highlight0.a * alpha) >> 8);\n')],
 'afterA (textColor.a * alpha) >> 8': [('#include <wr/wrMemCard.h>\n',
                                        '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                       ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                                        '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                                        '    DEBUG_PRINT("%d", (textColor.a * alpha) >> 8);\n')],
 'afterTA (textColor.a * alpha) >> 8': [('#include <wr/wrMemCard.h>\n',
                                         '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                        ('    textColor.a = (textColor.a * alpha) >> 8;\n',
                                         '    textColor.a = (textColor.a * alpha) >> 8;\n'
                                         '    DEBUG_PRINT("%d", (textColor.a * alpha) >> 8);\n')],
 'afterH0A (textColor.a * alpha) >> 8': [('#include <wr/wrMemCard.h>\n',
                                          '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                         ('    highlight0.a = (highlight0.a * alpha) >> 8;\n',
                                          '    highlight0.a = (highlight0.a * alpha) >> 8;\n'
                                          '    DEBUG_PRINT("%d", (textColor.a * alpha) >> 8);\n')],
 'afterB (textColor.a * alpha) >> 8': [('#include <wr/wrMemCard.h>\n',
                                        '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                       ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / '
                                        '10;\n',
                                        '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / '
                                        '10;\n'
                                        '    DEBUG_PRINT("%d", (textColor.a * alpha) >> 8);\n')],
 'afterA (255 * alpha) >> 8': [('#include <wr/wrMemCard.h>\n',
                                '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                               ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                                '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                                '    DEBUG_PRINT("%d", (255 * alpha) >> 8);\n')],
 'afterTA (255 * alpha) >> 8': [('#include <wr/wrMemCard.h>\n',
                                 '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                ('    textColor.a = (textColor.a * alpha) >> 8;\n',
                                 '    textColor.a = (textColor.a * alpha) >> 8;\n'
                                 '    DEBUG_PRINT("%d", (255 * alpha) >> 8);\n')],
 'afterH0A (255 * alpha) >> 8': [('#include <wr/wrMemCard.h>\n',
                                  '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                 ('    highlight0.a = (highlight0.a * alpha) >> 8;\n',
                                  '    highlight0.a = (highlight0.a * alpha) >> 8;\n'
                                  '    DEBUG_PRINT("%d", (255 * alpha) >> 8);\n')],
 'afterB (255 * alpha) >> 8': [('#include <wr/wrMemCard.h>\n',
                                '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                               ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                                '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n'
                                '    DEBUG_PRINT("%d", (255 * alpha) >> 8);\n')],
 'afterA (int)highlight0.r': [('#include <wr/wrMemCard.h>\n',
                               '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                              ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                               '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                               '    DEBUG_PRINT("%d", (int)highlight0.r);\n')],
 'afterTA (int)highlight0.r': [('#include <wr/wrMemCard.h>\n',
                                '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                               ('    textColor.a = (textColor.a * alpha) >> 8;\n',
                                '    textColor.a = (textColor.a * alpha) >> 8;\n'
                                '    DEBUG_PRINT("%d", (int)highlight0.r);\n')],
 'afterH0A (int)highlight0.r': [('#include <wr/wrMemCard.h>\n',
                                 '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                ('    highlight0.a = (highlight0.a * alpha) >> 8;\n',
                                 '    highlight0.a = (highlight0.a * alpha) >> 8;\n'
                                 '    DEBUG_PRINT("%d", (int)highlight0.r);\n')],
 'afterB (int)highlight0.r': [('#include <wr/wrMemCard.h>\n',
                               '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                              ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                               '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n'
                               '    DEBUG_PRINT("%d", (int)highlight0.r);\n')],
 'afterA (int)highlight0.a': [('#include <wr/wrMemCard.h>\n',
                               '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                              ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                               '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                               '    DEBUG_PRINT("%d", (int)highlight0.a);\n')],
 'afterTA (int)highlight0.a': [('#include <wr/wrMemCard.h>\n',
                                '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                               ('    textColor.a = (textColor.a * alpha) >> 8;\n',
                                '    textColor.a = (textColor.a * alpha) >> 8;\n'
                                '    DEBUG_PRINT("%d", (int)highlight0.a);\n')],
 'afterH0A (int)highlight0.a': [('#include <wr/wrMemCard.h>\n',
                                 '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                ('    highlight0.a = (highlight0.a * alpha) >> 8;\n',
                                 '    highlight0.a = (highlight0.a * alpha) >> 8;\n'
                                 '    DEBUG_PRINT("%d", (int)highlight0.a);\n')],
 'afterB (int)highlight0.a': [('#include <wr/wrMemCard.h>\n',
                               '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                              ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                               '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n'
                               '    DEBUG_PRINT("%d", (int)highlight0.a);\n')],
 'afterA (s32)textColor.a': [('#include <wr/wrMemCard.h>\n', '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                             ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                              '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                              '    DEBUG_PRINT("%d", (s32)textColor.a);\n')],
 'afterTA (s32)textColor.a': [('#include <wr/wrMemCard.h>\n',
                               '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                              ('    textColor.a = (textColor.a * alpha) >> 8;\n',
                               '    textColor.a = (textColor.a * alpha) >> 8;\n'
                               '    DEBUG_PRINT("%d", (s32)textColor.a);\n')],
 'afterH0A (s32)textColor.a': [('#include <wr/wrMemCard.h>\n',
                                '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                               ('    highlight0.a = (highlight0.a * alpha) >> 8;\n',
                                '    highlight0.a = (highlight0.a * alpha) >> 8;\n'
                                '    DEBUG_PRINT("%d", (s32)textColor.a);\n')],
 'afterB (s32)textColor.a': [('#include <wr/wrMemCard.h>\n', '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                             ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                              '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n'
                              '    DEBUG_PRINT("%d", (s32)textColor.a);\n')],
 'afterA textColor.a >> 1': [('#include <wr/wrMemCard.h>\n', '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                             ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                              '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                              '    DEBUG_PRINT("%d", textColor.a >> 1);\n')],
 'afterTA textColor.a >> 1': [('#include <wr/wrMemCard.h>\n',
                               '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                              ('    textColor.a = (textColor.a * alpha) >> 8;\n',
                               '    textColor.a = (textColor.a * alpha) >> 8;\n'
                               '    DEBUG_PRINT("%d", textColor.a >> 1);\n')],
 'afterH0A textColor.a >> 1': [('#include <wr/wrMemCard.h>\n',
                                '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                               ('    highlight0.a = (highlight0.a * alpha) >> 8;\n',
                                '    highlight0.a = (highlight0.a * alpha) >> 8;\n'
                                '    DEBUG_PRINT("%d", textColor.a >> 1);\n')],
 'afterB textColor.a >> 1': [('#include <wr/wrMemCard.h>\n', '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                             ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                              '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n'
                              '    DEBUG_PRINT("%d", textColor.a >> 1);\n')],
 'afterA highlight1.a >> 1': [('#include <wr/wrMemCard.h>\n',
                               '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                              ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                               '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                               '    DEBUG_PRINT("%d", highlight1.a >> 1);\n')],
 'afterTA highlight1.a >> 1': [('#include <wr/wrMemCard.h>\n',
                                '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                               ('    textColor.a = (textColor.a * alpha) >> 8;\n',
                                '    textColor.a = (textColor.a * alpha) >> 8;\n'
                                '    DEBUG_PRINT("%d", highlight1.a >> 1);\n')],
 'afterH0A highlight1.a >> 1': [('#include <wr/wrMemCard.h>\n',
                                 '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                ('    highlight0.a = (highlight0.a * alpha) >> 8;\n',
                                 '    highlight0.a = (highlight0.a * alpha) >> 8;\n'
                                 '    DEBUG_PRINT("%d", highlight1.a >> 1);\n')],
 'afterB highlight1.a >> 1': [('#include <wr/wrMemCard.h>\n',
                               '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                              ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                               '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n'
                               '    DEBUG_PRINT("%d", highlight1.a >> 1);\n')],
 'afterA ((10 - pulse) * highlight0.r + pulse * highlight1.r) / 10': [('#include <wr/wrMemCard.h>\n',
                                                                       '#include <wr/wrMemCard.h>\n'
                                                                       '#include <wr/debugprint.h>\n'),
                                                                      ('    highlight1.a = (highlight1.a * alpha) >> '
                                                                       '8;\n',
                                                                       '    highlight1.a = (highlight1.a * alpha) >> '
                                                                       '8;\n'
                                                                       '    DEBUG_PRINT("%d", ((10 - pulse) * '
                                                                       'highlight0.r + pulse * highlight1.r) / '
                                                                       '10);\n')],
 'afterTA ((10 - pulse) * highlight0.r + pulse * highlight1.r) / 10': [('#include <wr/wrMemCard.h>\n',
                                                                        '#include <wr/wrMemCard.h>\n'
                                                                        '#include <wr/debugprint.h>\n'),
                                                                       ('    textColor.a = (textColor.a * alpha) >> '
                                                                        '8;\n',
                                                                        '    textColor.a = (textColor.a * alpha) >> '
                                                                        '8;\n'
                                                                        '    DEBUG_PRINT("%d", ((10 - pulse) * '
                                                                        'highlight0.r + pulse * highlight1.r) / '
                                                                        '10);\n')],
 'afterH0A ((10 - pulse) * highlight0.r + pulse * highlight1.r) / 10': [('#include <wr/wrMemCard.h>\n',
                                                                         '#include <wr/wrMemCard.h>\n'
                                                                         '#include <wr/debugprint.h>\n'),
                                                                        ('    highlight0.a = (highlight0.a * alpha) >> '
                                                                         '8;\n',
                                                                         '    highlight0.a = (highlight0.a * alpha) >> '
                                                                         '8;\n'
                                                                         '    DEBUG_PRINT("%d", ((10 - pulse) * '
                                                                         'highlight0.r + pulse * highlight1.r) / '
                                                                         '10);\n')],
 'afterB ((10 - pulse) * highlight0.r + pulse * highlight1.r) / 10': [('#include <wr/wrMemCard.h>\n',
                                                                       '#include <wr/wrMemCard.h>\n'
                                                                       '#include <wr/debugprint.h>\n'),
                                                                      ('    highlight0.b = ((10 - pulse) * '
                                                                       'highlight0.b + pulse * highlight1.b) / 10;\n',
                                                                       '    highlight0.b = ((10 - pulse) * '
                                                                       'highlight0.b + pulse * highlight1.b) / 10;\n'
                                                                       '    DEBUG_PRINT("%d", ((10 - pulse) * '
                                                                       'highlight0.r + pulse * highlight1.r) / '
                                                                       '10);\n')],
 'afterA (color1.a * alpha) >> 8': [('#include <wr/wrMemCard.h>\n',
                                     '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                    ('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                                     '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                                     '    DEBUG_PRINT("%d", (color1.a * alpha) >> 8);\n')],
 'afterTA (color1.a * alpha) >> 8': [('#include <wr/wrMemCard.h>\n',
                                      '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                     ('    textColor.a = (textColor.a * alpha) >> 8;\n',
                                      '    textColor.a = (textColor.a * alpha) >> 8;\n'
                                      '    DEBUG_PRINT("%d", (color1.a * alpha) >> 8);\n')],
 'afterH0A (color1.a * alpha) >> 8': [('#include <wr/wrMemCard.h>\n',
                                       '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                      ('    highlight0.a = (highlight0.a * alpha) >> 8;\n',
                                       '    highlight0.a = (highlight0.a * alpha) >> 8;\n'
                                       '    DEBUG_PRINT("%d", (color1.a * alpha) >> 8);\n')],
 'afterB (color1.a * alpha) >> 8': [('#include <wr/wrMemCard.h>\n',
                                     '#include <wr/wrMemCard.h>\n#include <wr/debugprint.h>\n'),
                                    ('    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                                     '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n'
                                     '    DEBUG_PRINT("%d", (color1.a * alpha) >> 8);\n')],
 'fade_ptr': [('void DrawMemCardMessageBox(s32* lines, s32 highlighted, s32 fadeAlpha) {',
               'static inline void FadeColor(GXColor* c, s32 alpha) {\n'
               '    c->a = (c->a * alpha) >> 8;\n'
               '}\n'
               '\n'
               'void DrawMemCardMessageBox(s32* lines, s32 highlighted, s32 fadeAlpha) {'),
              ('    textColor.a = (textColor.a * alpha) >> 8;\n'
               '    highlight0.a = (highlight0.a * alpha) >> 8;\n'
               '    highlight1.a = (highlight1.a * alpha) >> 8;\n',
               '    FadeColor(&textColor, alpha);\n'
               '    FadeColor(&highlight0, alpha);\n'
               '    FadeColor(&highlight1, alpha);\n')],
 'fade_ptr_c1': [('void DrawMemCardMessageBox(s32* lines, s32 highlighted, s32 fadeAlpha) {',
                  'static inline void FadeColor(GXColor* c, s32 alpha) {\n'
                  '    c->a = (c->a * alpha) >> 8;\n'
                  '}\n'
                  '\n'
                  'void DrawMemCardMessageBox(s32* lines, s32 highlighted, s32 fadeAlpha) {'),
                 ('    textColor.a = (textColor.a * alpha) >> 8;\n'
                  '    highlight0.a = (highlight0.a * alpha) >> 8;\n'
                  '    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                  '    FadeColor(&textColor, alpha);\n'
                  '    FadeColor(&highlight0, alpha);\n'
                  '    FadeColor(&highlight1, alpha);\n'),
                 ('        color1.a = (color1.a * alpha) >> 8;\n', '        FadeColor(&color1, alpha);\n')],
 'fade_u8': [('void DrawMemCardMessageBox(s32* lines, s32 highlighted, s32 fadeAlpha) {',
              'static inline u8 FadeAlpha(u8 a, s32 alpha) {\n'
              '    return (a * alpha) >> 8;\n'
              '}\n'
              '\n'
              'void DrawMemCardMessageBox(s32* lines, s32 highlighted, s32 fadeAlpha) {'),
             ('    textColor.a = (textColor.a * alpha) >> 8;\n'
              '    highlight0.a = (highlight0.a * alpha) >> 8;\n'
              '    highlight1.a = (highlight1.a * alpha) >> 8;\n',
              '    textColor.a = FadeAlpha(textColor.a, alpha);\n'
              '    highlight0.a = FadeAlpha(highlight0.a, alpha);\n'
              '    highlight1.a = FadeAlpha(highlight1.a, alpha);\n')],
 'fade_u8_c1': [('void DrawMemCardMessageBox(s32* lines, s32 highlighted, s32 fadeAlpha) {',
                 'static inline u8 FadeAlpha(u8 a, s32 alpha) {\n'
                 '    return (a * alpha) >> 8;\n'
                 '}\n'
                 '\n'
                 'void DrawMemCardMessageBox(s32* lines, s32 highlighted, s32 fadeAlpha) {'),
                ('    textColor.a = (textColor.a * alpha) >> 8;\n'
                 '    highlight0.a = (highlight0.a * alpha) >> 8;\n'
                 '    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                 '    textColor.a = FadeAlpha(textColor.a, alpha);\n'
                 '    highlight0.a = FadeAlpha(highlight0.a, alpha);\n'
                 '    highlight1.a = FadeAlpha(highlight1.a, alpha);\n'),
                ('        color1.a = (color1.a * alpha) >> 8;\n', '        color1.a = FadeAlpha(color1.a, alpha);\n')],
 'fade_s32': [('void DrawMemCardMessageBox(s32* lines, s32 highlighted, s32 fadeAlpha) {',
               'static inline s32 FadeAlpha(s32 a, s32 alpha) {\n'
               '    return (a * alpha) >> 8;\n'
               '}\n'
               '\n'
               'void DrawMemCardMessageBox(s32* lines, s32 highlighted, s32 fadeAlpha) {'),
              ('    textColor.a = (textColor.a * alpha) >> 8;\n'
               '    highlight0.a = (highlight0.a * alpha) >> 8;\n'
               '    highlight1.a = (highlight1.a * alpha) >> 8;\n',
               '    textColor.a = FadeAlpha(textColor.a, alpha);\n'
               '    highlight0.a = FadeAlpha(highlight0.a, alpha);\n'
               '    highlight1.a = FadeAlpha(highlight1.a, alpha);\n')],
 'fade_s32_c1': [('void DrawMemCardMessageBox(s32* lines, s32 highlighted, s32 fadeAlpha) {',
                  'static inline s32 FadeAlpha(s32 a, s32 alpha) {\n'
                  '    return (a * alpha) >> 8;\n'
                  '}\n'
                  '\n'
                  'void DrawMemCardMessageBox(s32* lines, s32 highlighted, s32 fadeAlpha) {'),
                 ('    textColor.a = (textColor.a * alpha) >> 8;\n'
                  '    highlight0.a = (highlight0.a * alpha) >> 8;\n'
                  '    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                  '    textColor.a = FadeAlpha(textColor.a, alpha);\n'
                  '    highlight0.a = FadeAlpha(highlight0.a, alpha);\n'
                  '    highlight1.a = FadeAlpha(highlight1.a, alpha);\n'),
                 ('        color1.a = (color1.a * alpha) >> 8;\n', '        color1.a = FadeAlpha(color1.a, alpha);\n')],
 'lerp_ptr': [('void DrawMemCardMessageBox(s32* lines, s32 highlighted, s32 fadeAlpha) {',
               'static inline void LerpColor(GXColor* c, GXColor* to, s32 t) {\n'
               '    c->r = ((10 - t) * c->r + t * to->r) / 10;\n'
               '    c->g = ((10 - t) * c->g + t * to->g) / 10;\n'
               '    c->b = ((10 - t) * c->b + t * to->b) / 10;\n'
               '}\n'
               '\n'
               'void DrawMemCardMessageBox(s32* lines, s32 highlighted, s32 fadeAlpha) {'),
              ('    highlight0.r = ((10 - pulse) * highlight0.r + pulse * highlight1.r) / 10;\n'
               '    highlight0.g = ((10 - pulse) * highlight0.g + pulse * highlight1.g) / 10;\n'
               '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
               '    LerpColor(&highlight0, &highlight1, pulse);\n')],
 'lerp_ptr_fade_ptr': [('void DrawMemCardMessageBox(s32* lines, s32 highlighted, s32 fadeAlpha) {',
                        'static inline void LerpColor(GXColor* c, GXColor* to, s32 t) {\n'
                        '    c->r = ((10 - t) * c->r + t * to->r) / 10;\n'
                        '    c->g = ((10 - t) * c->g + t * to->g) / 10;\n'
                        '    c->b = ((10 - t) * c->b + t * to->b) / 10;\n'
                        '}\n'
                        '\n'
                        'static inline void FadeColor(GXColor* c, s32 alpha) {\n'
                        '    c->a = (c->a * alpha) >> 8;\n'
                        '}\n'
                        '\n'
                        'void DrawMemCardMessageBox(s32* lines, s32 highlighted, s32 fadeAlpha) {'),
                       ('    highlight0.r = ((10 - pulse) * highlight0.r + pulse * highlight1.r) / 10;\n'
                        '    highlight0.g = ((10 - pulse) * highlight0.g + pulse * highlight1.g) / 10;\n'
                        '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                        '    LerpColor(&highlight0, &highlight1, pulse);\n'),
                       ('    textColor.a = (textColor.a * alpha) >> 8;\n'
                        '    highlight0.a = (highlight0.a * alpha) >> 8;\n'
                        '    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                        '    FadeColor(&textColor, alpha);\n'
                        '    FadeColor(&highlight0, alpha);\n'
                        '    FadeColor(&highlight1, alpha);\n')],
 'draw_line': [('void DrawMemCardMessageBox(s32* lines, s32 highlighted, s32 fadeAlpha) {',
                'static inline void DrawMessageLine(s32 tex, s32 line, GXColor color0, GXColor color) {\n'
                '    DrawTintedTextureAt(tex, 100, line * 20 + 160, color0, color);\n'
                '}\n'
                '\n'
                'void DrawMemCardMessageBox(s32* lines, s32 highlighted, s32 fadeAlpha) {'),
               ('            DrawTintedTextureAt(lines[i], 100, i * 20 + 160, color0, *c);\n',
                '            DrawMessageLine(lines[i], i, color0, *c);\n')],
 'static_all': [('void DrawMemCardMessageBox(s32* lines, s32 highlighted, s32 fadeAlpha) {',
                 'static const GXColor MsgTextColor = { 0xFF, 0xFF, 0xFF, 0xFF };\n'
                 'static const GXColor MsgHighlight0 = { 0xFF, 0xDC, 0x00, 0xFF };\n'
                 'static const GXColor MsgHighlight1 = { 0x80, 0x80, 0x80, 0xFF };\n'
                 'static const GXColor MsgColor0 = { 0x00, 0x00, 0x00, 0x00 };\n'
                 'static const GXColor MsgColor1 = { 0xFF, 0xFF, 0xFF, 0xFF };\n'
                 '\n'
                 'void DrawMemCardMessageBox(s32* lines, s32 highlighted, s32 fadeAlpha) {'),
                ('    GXColor textColor = { 0xFF, 0xFF, 0xFF, 0xFF };\n'
                 '    GXColor highlight0 = { 0xFF, 0xDC, 0x00, 0xFF };\n'
                 '    GXColor highlight1 = { 0x80, 0x80, 0x80, 0xFF };\n'
                 '    GXColor color0 = { 0x00, 0x00, 0x00, 0x00 };\n'
                 '    GXColor color1 = { 0xFF, 0xFF, 0xFF, 0xFF };\n',
                 '    GXColor textColor = MsgTextColor;\n'
                 '    GXColor highlight0 = MsgHighlight0;\n'
                 '    GXColor highlight1 = MsgHighlight1;\n'
                 '    GXColor color0 = MsgColor0;\n'
                 '    GXColor color1 = MsgColor1;\n')],
 'static_hl': [('void DrawMemCardMessageBox(s32* lines, s32 highlighted, s32 fadeAlpha) {',
                'static const GXColor MsgTextColor = { 0xFF, 0xFF, 0xFF, 0xFF };\n'
                'static const GXColor MsgHighlight0 = { 0xFF, 0xDC, 0x00, 0xFF };\n'
                'static const GXColor MsgHighlight1 = { 0x80, 0x80, 0x80, 0xFF };\n'
                'static const GXColor MsgColor0 = { 0x00, 0x00, 0x00, 0x00 };\n'
                'static const GXColor MsgColor1 = { 0xFF, 0xFF, 0xFF, 0xFF };\n'
                '\n'
                'void DrawMemCardMessageBox(s32* lines, s32 highlighted, s32 fadeAlpha) {'),
               ('    GXColor textColor = { 0xFF, 0xFF, 0xFF, 0xFF };\n'
                '    GXColor highlight0 = { 0xFF, 0xDC, 0x00, 0xFF };\n'
                '    GXColor highlight1 = { 0x80, 0x80, 0x80, 0xFF };\n'
                '    GXColor color0 = { 0x00, 0x00, 0x00, 0x00 };\n'
                '    GXColor color1 = { 0xFF, 0xFF, 0xFF, 0xFF };\n',
                '    GXColor textColor = { 0xFF, 0xFF, 0xFF, 0xFF };\n'
                '    GXColor highlight0 = MsgHighlight0;\n'
                '    GXColor highlight1 = MsgHighlight1;\n'
                '    GXColor color0 = { 0x00, 0x00, 0x00, 0x00 };\n'
                '    GXColor color1 = { 0xFF, 0xFF, 0xFF, 0xFF };\n')],
 'static_all_lerp_from_static': [('void DrawMemCardMessageBox(s32* lines, s32 highlighted, s32 fadeAlpha) {',
                                  'static const GXColor MsgTextColor = { 0xFF, 0xFF, 0xFF, 0xFF };\n'
                                  'static const GXColor MsgHighlight0 = { 0xFF, 0xDC, 0x00, 0xFF };\n'
                                  'static const GXColor MsgHighlight1 = { 0x80, 0x80, 0x80, 0xFF };\n'
                                  'static const GXColor MsgColor0 = { 0x00, 0x00, 0x00, 0x00 };\n'
                                  'static const GXColor MsgColor1 = { 0xFF, 0xFF, 0xFF, 0xFF };\n'
                                  '\n'
                                  'void DrawMemCardMessageBox(s32* lines, s32 highlighted, s32 fadeAlpha) {'),
                                 ('    GXColor textColor = { 0xFF, 0xFF, 0xFF, 0xFF };\n'
                                  '    GXColor highlight0 = { 0xFF, 0xDC, 0x00, 0xFF };\n'
                                  '    GXColor highlight1 = { 0x80, 0x80, 0x80, 0xFF };\n'
                                  '    GXColor color0 = { 0x00, 0x00, 0x00, 0x00 };\n'
                                  '    GXColor color1 = { 0xFF, 0xFF, 0xFF, 0xFF };\n',
                                  '    GXColor textColor = MsgTextColor;\n'
                                  '    GXColor highlight0 = MsgHighlight0;\n'
                                  '    GXColor highlight1 = MsgHighlight1;\n'
                                  '    GXColor color0 = MsgColor0;\n'
                                  '    GXColor color1 = MsgColor1;\n'),
                                 ('    highlight0.r = ((10 - pulse) * highlight0.r + pulse * highlight1.r) / 10;\n'
                                  '    highlight0.g = ((10 - pulse) * highlight0.g + pulse * highlight1.g) / 10;\n'
                                  '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                                  '    highlight0.r = ((10 - pulse) * MsgHighlight0.r + pulse * MsgHighlight1.r) / '
                                  '10;\n'
                                  '    highlight0.g = ((10 - pulse) * MsgHighlight0.g + pulse * MsgHighlight1.g) / '
                                  '10;\n'
                                  '    highlight0.b = ((10 - pulse) * MsgHighlight0.b + pulse * MsgHighlight1.b) / '
                                  '10;\n')],
 'static_hl_lerp_from_static': [('void DrawMemCardMessageBox(s32* lines, s32 highlighted, s32 fadeAlpha) {',
                                 'static const GXColor MsgTextColor = { 0xFF, 0xFF, 0xFF, 0xFF };\n'
                                 'static const GXColor MsgHighlight0 = { 0xFF, 0xDC, 0x00, 0xFF };\n'
                                 'static const GXColor MsgHighlight1 = { 0x80, 0x80, 0x80, 0xFF };\n'
                                 'static const GXColor MsgColor0 = { 0x00, 0x00, 0x00, 0x00 };\n'
                                 'static const GXColor MsgColor1 = { 0xFF, 0xFF, 0xFF, 0xFF };\n'
                                 '\n'
                                 'void DrawMemCardMessageBox(s32* lines, s32 highlighted, s32 fadeAlpha) {'),
                                ('    GXColor textColor = { 0xFF, 0xFF, 0xFF, 0xFF };\n'
                                 '    GXColor highlight0 = { 0xFF, 0xDC, 0x00, 0xFF };\n'
                                 '    GXColor highlight1 = { 0x80, 0x80, 0x80, 0xFF };\n'
                                 '    GXColor color0 = { 0x00, 0x00, 0x00, 0x00 };\n'
                                 '    GXColor color1 = { 0xFF, 0xFF, 0xFF, 0xFF };\n',
                                 '    GXColor textColor = { 0xFF, 0xFF, 0xFF, 0xFF };\n'
                                 '    GXColor highlight0 = MsgHighlight0;\n'
                                 '    GXColor highlight1 = MsgHighlight1;\n'
                                 '    GXColor color0 = { 0x00, 0x00, 0x00, 0x00 };\n'
                                 '    GXColor color1 = { 0xFF, 0xFF, 0xFF, 0xFF };\n'),
                                ('    highlight0.r = ((10 - pulse) * highlight0.r + pulse * highlight1.r) / 10;\n'
                                 '    highlight0.g = ((10 - pulse) * highlight0.g + pulse * highlight1.g) / 10;\n'
                                 '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                                 '    highlight0.r = ((10 - pulse) * MsgHighlight0.r + pulse * MsgHighlight1.r) / 10;\n'
                                 '    highlight0.g = ((10 - pulse) * MsgHighlight0.g + pulse * MsgHighlight1.g) / 10;\n'
                                 '    highlight0.b = ((10 - pulse) * MsgHighlight0.b + pulse * MsgHighlight1.b) / '
                                 '10;\n')],
 'fade_pct': [('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
               '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
               '    DEBUG_PRINT("fade %d%%\\n", alpha * 100 / 255);\n')],
 'fadeArg_pct': [('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                  '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                  '    DEBUG_PRINT("fade %d%%\\n", fadeAlpha * 100 / 255);\n')],
 'pulse_pct': [('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                '    DEBUG_PRINT("pulse %d%%\\n", pulse * 100 / 10);\n')],
 'alpha_shift': [('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                  '    highlight1.a = (highlight1.a * alpha) >> 8;\n    DEBUG_PRINT("alpha %d\\n", alpha >> 8);\n')],
 'p_fade_pct': [('    pulse = ABS(MemCardHighlightPulse);\n',
                 '    pulse = ABS(MemCardHighlightPulse);\n    DEBUG_PRINT("fade %d%%\\n", alpha * 100 / 255);\n')],
 'arr_ptr': [('    GXColor textColor = { 0xFF, 0xFF, 0xFF, 0xFF };\n'
              '    GXColor highlight0 = { 0xFF, 0xDC, 0x00, 0xFF };\n'
              '    GXColor highlight1 = { 0x80, 0x80, 0x80, 0xFF };\n'
              '    GXColor color0 = { 0x00, 0x00, 0x00, 0x00 };\n'
              '    GXColor color1 = { 0xFF, 0xFF, 0xFF, 0xFF };\n',
              '    GXColor colors[3] = {\n'
              '        { 0x80, 0x80, 0x80, 0xFF },\n'
              '        { 0xFF, 0xDC, 0x00, 0xFF },\n'
              '        { 0xFF, 0xFF, 0xFF, 0xFF },\n'
              '    };\n'
              '    GXColor color0 = { 0x00, 0x00, 0x00, 0x00 };\n'
              '    GXColor color1 = { 0xFF, 0xFF, 0xFF, 0xFF };\n'),
             ('    highlight0.r = ((10 - pulse) * highlight0.r + pulse * highlight1.r) / 10;\n'
              '    highlight0.g = ((10 - pulse) * highlight0.g + pulse * highlight1.g) / 10;\n'
              '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
              '    colors[1].r = ((10 - pulse) * colors[1].r + pulse * colors[0].r) / 10;\n'
              '    colors[1].g = ((10 - pulse) * colors[1].g + pulse * colors[0].g) / 10;\n'
              '    colors[1].b = ((10 - pulse) * colors[1].b + pulse * colors[0].b) / 10;\n'),
             ('    textColor.a = (textColor.a * alpha) >> 8;\n'
              '    highlight0.a = (highlight0.a * alpha) >> 8;\n'
              '    highlight1.a = (highlight1.a * alpha) >> 8;\n',
              '    colors[2].a = (colors[2].a * alpha) >> 8;\n'
              '    colors[1].a = (colors[1].a * alpha) >> 8;\n'
              '    colors[0].a = (colors[0].a * alpha) >> 8;\n'),
             ('            GXColor* c;\n'
              '\n'
              '            if (i < 2) {\n'
              '                c = &textColor;\n'
              '            } else if (highlighted == i) {\n'
              '                c = &highlight0;\n'
              '            } else {\n'
              '                c = &highlight1;\n'
              '            }\n'
              '            DrawTintedTextureAt(lines[i], 100, i * 20 + 160, color0, *c);\n',
              '            GXColor* c;\n'
              '\n'
              '            if (i < 2) {\n'
              '                c = &colors[2];\n'
              '            } else if (highlighted == i) {\n'
              '                c = &colors[1];\n'
              '            } else {\n'
              '                c = &colors[0];\n'
              '            }\n'
              '            DrawTintedTextureAt(lines[i], 100, i * 20 + 160, color0, *c);\n')],
 'arr_idx': [('    GXColor textColor = { 0xFF, 0xFF, 0xFF, 0xFF };\n'
              '    GXColor highlight0 = { 0xFF, 0xDC, 0x00, 0xFF };\n'
              '    GXColor highlight1 = { 0x80, 0x80, 0x80, 0xFF };\n'
              '    GXColor color0 = { 0x00, 0x00, 0x00, 0x00 };\n'
              '    GXColor color1 = { 0xFF, 0xFF, 0xFF, 0xFF };\n',
              '    GXColor colors[3] = {\n'
              '        { 0x80, 0x80, 0x80, 0xFF },\n'
              '        { 0xFF, 0xDC, 0x00, 0xFF },\n'
              '        { 0xFF, 0xFF, 0xFF, 0xFF },\n'
              '    };\n'
              '    GXColor color0 = { 0x00, 0x00, 0x00, 0x00 };\n'
              '    GXColor color1 = { 0xFF, 0xFF, 0xFF, 0xFF };\n'),
             ('    highlight0.r = ((10 - pulse) * highlight0.r + pulse * highlight1.r) / 10;\n'
              '    highlight0.g = ((10 - pulse) * highlight0.g + pulse * highlight1.g) / 10;\n'
              '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
              '    colors[1].r = ((10 - pulse) * colors[1].r + pulse * colors[0].r) / 10;\n'
              '    colors[1].g = ((10 - pulse) * colors[1].g + pulse * colors[0].g) / 10;\n'
              '    colors[1].b = ((10 - pulse) * colors[1].b + pulse * colors[0].b) / 10;\n'),
             ('    textColor.a = (textColor.a * alpha) >> 8;\n'
              '    highlight0.a = (highlight0.a * alpha) >> 8;\n'
              '    highlight1.a = (highlight1.a * alpha) >> 8;\n',
              '    colors[2].a = (colors[2].a * alpha) >> 8;\n'
              '    colors[1].a = (colors[1].a * alpha) >> 8;\n'
              '    colors[0].a = (colors[0].a * alpha) >> 8;\n'),
             ('            GXColor* c;\n'
              '\n'
              '            if (i < 2) {\n'
              '                c = &textColor;\n'
              '            } else if (highlighted == i) {\n'
              '                c = &highlight0;\n'
              '            } else {\n'
              '                c = &highlight1;\n'
              '            }\n'
              '            DrawTintedTextureAt(lines[i], 100, i * 20 + 160, color0, *c);\n',
              '            s32 c;\n'
              '\n'
              '            if (i < 2) {\n'
              '                c = 2;\n'
              '            } else if (highlighted == i) {\n'
              '                c = 1;\n'
              '            } else {\n'
              '                c = 0;\n'
              '            }\n'
              '            DrawTintedTextureAt(lines[i], 100, i * 20 + 160, color0, colors[c]);\n')],
 'arr_tern': [('    GXColor textColor = { 0xFF, 0xFF, 0xFF, 0xFF };\n'
               '    GXColor highlight0 = { 0xFF, 0xDC, 0x00, 0xFF };\n'
               '    GXColor highlight1 = { 0x80, 0x80, 0x80, 0xFF };\n'
               '    GXColor color0 = { 0x00, 0x00, 0x00, 0x00 };\n'
               '    GXColor color1 = { 0xFF, 0xFF, 0xFF, 0xFF };\n',
               '    GXColor colors[3] = {\n'
               '        { 0x80, 0x80, 0x80, 0xFF },\n'
               '        { 0xFF, 0xDC, 0x00, 0xFF },\n'
               '        { 0xFF, 0xFF, 0xFF, 0xFF },\n'
               '    };\n'
               '    GXColor color0 = { 0x00, 0x00, 0x00, 0x00 };\n'
               '    GXColor color1 = { 0xFF, 0xFF, 0xFF, 0xFF };\n'),
              ('    highlight0.r = ((10 - pulse) * highlight0.r + pulse * highlight1.r) / 10;\n'
               '    highlight0.g = ((10 - pulse) * highlight0.g + pulse * highlight1.g) / 10;\n'
               '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
               '    colors[1].r = ((10 - pulse) * colors[1].r + pulse * colors[0].r) / 10;\n'
               '    colors[1].g = ((10 - pulse) * colors[1].g + pulse * colors[0].g) / 10;\n'
               '    colors[1].b = ((10 - pulse) * colors[1].b + pulse * colors[0].b) / 10;\n'),
              ('    textColor.a = (textColor.a * alpha) >> 8;\n'
               '    highlight0.a = (highlight0.a * alpha) >> 8;\n'
               '    highlight1.a = (highlight1.a * alpha) >> 8;\n',
               '    colors[2].a = (colors[2].a * alpha) >> 8;\n'
               '    colors[1].a = (colors[1].a * alpha) >> 8;\n'
               '    colors[0].a = (colors[0].a * alpha) >> 8;\n'),
              ('            GXColor* c;\n'
               '\n'
               '            if (i < 2) {\n'
               '                c = &textColor;\n'
               '            } else if (highlighted == i) {\n'
               '                c = &highlight0;\n'
               '            } else {\n'
               '                c = &highlight1;\n'
               '            }\n'
               '            DrawTintedTextureAt(lines[i], 100, i * 20 + 160, color0, *c);\n',
               '            DrawTintedTextureAt(lines[i], 100, i * 20 + 160, color0,\n'
               '                                colors[i < 2 ? 2 : highlighted == i ? 1 : 0]);\n')],
 'arr_loop_ptr': [('    GXColor textColor = { 0xFF, 0xFF, 0xFF, 0xFF };\n'
                   '    GXColor highlight0 = { 0xFF, 0xDC, 0x00, 0xFF };\n'
                   '    GXColor highlight1 = { 0x80, 0x80, 0x80, 0xFF };\n'
                   '    GXColor color0 = { 0x00, 0x00, 0x00, 0x00 };\n'
                   '    GXColor color1 = { 0xFF, 0xFF, 0xFF, 0xFF };\n',
                   '    GXColor colors[3] = {\n'
                   '        { 0x80, 0x80, 0x80, 0xFF },\n'
                   '        { 0xFF, 0xDC, 0x00, 0xFF },\n'
                   '        { 0xFF, 0xFF, 0xFF, 0xFF },\n'
                   '    };\n'
                   '    GXColor color0 = { 0x00, 0x00, 0x00, 0x00 };\n'
                   '    GXColor color1 = { 0xFF, 0xFF, 0xFF, 0xFF };\n'
                   '    s32 j;\n'),
                  ('    highlight0.r = ((10 - pulse) * highlight0.r + pulse * highlight1.r) / 10;\n'
                   '    highlight0.g = ((10 - pulse) * highlight0.g + pulse * highlight1.g) / 10;\n'
                   '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                   '    colors[1].r = ((10 - pulse) * colors[1].r + pulse * colors[0].r) / 10;\n'
                   '    colors[1].g = ((10 - pulse) * colors[1].g + pulse * colors[0].g) / 10;\n'
                   '    colors[1].b = ((10 - pulse) * colors[1].b + pulse * colors[0].b) / 10;\n'),
                  ('    textColor.a = (textColor.a * alpha) >> 8;\n'
                   '    highlight0.a = (highlight0.a * alpha) >> 8;\n'
                   '    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                   '    for (j = 0; j < 3; j++) {\n        colors[j].a = (colors[j].a * alpha) >> 8;\n    }\n'),
                  ('            GXColor* c;\n'
                   '\n'
                   '            if (i < 2) {\n'
                   '                c = &textColor;\n'
                   '            } else if (highlighted == i) {\n'
                   '                c = &highlight0;\n'
                   '            } else {\n'
                   '                c = &highlight1;\n'
                   '            }\n'
                   '            DrawTintedTextureAt(lines[i], 100, i * 20 + 160, color0, *c);\n',
                   '            GXColor* c;\n'
                   '\n'
                   '            if (i < 2) {\n'
                   '                c = &colors[2];\n'
                   '            } else if (highlighted == i) {\n'
                   '                c = &colors[1];\n'
                   '            } else {\n'
                   '                c = &colors[0];\n'
                   '            }\n'
                   '            DrawTintedTextureAt(lines[i], 100, i * 20 + 160, color0, *c);\n')],
 'arr_loop_idx': [('    GXColor textColor = { 0xFF, 0xFF, 0xFF, 0xFF };\n'
                   '    GXColor highlight0 = { 0xFF, 0xDC, 0x00, 0xFF };\n'
                   '    GXColor highlight1 = { 0x80, 0x80, 0x80, 0xFF };\n'
                   '    GXColor color0 = { 0x00, 0x00, 0x00, 0x00 };\n'
                   '    GXColor color1 = { 0xFF, 0xFF, 0xFF, 0xFF };\n',
                   '    GXColor colors[3] = {\n'
                   '        { 0x80, 0x80, 0x80, 0xFF },\n'
                   '        { 0xFF, 0xDC, 0x00, 0xFF },\n'
                   '        { 0xFF, 0xFF, 0xFF, 0xFF },\n'
                   '    };\n'
                   '    GXColor color0 = { 0x00, 0x00, 0x00, 0x00 };\n'
                   '    GXColor color1 = { 0xFF, 0xFF, 0xFF, 0xFF };\n'
                   '    s32 j;\n'),
                  ('    highlight0.r = ((10 - pulse) * highlight0.r + pulse * highlight1.r) / 10;\n'
                   '    highlight0.g = ((10 - pulse) * highlight0.g + pulse * highlight1.g) / 10;\n'
                   '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                   '    colors[1].r = ((10 - pulse) * colors[1].r + pulse * colors[0].r) / 10;\n'
                   '    colors[1].g = ((10 - pulse) * colors[1].g + pulse * colors[0].g) / 10;\n'
                   '    colors[1].b = ((10 - pulse) * colors[1].b + pulse * colors[0].b) / 10;\n'),
                  ('    textColor.a = (textColor.a * alpha) >> 8;\n'
                   '    highlight0.a = (highlight0.a * alpha) >> 8;\n'
                   '    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                   '    for (j = 0; j < 3; j++) {\n        colors[j].a = (colors[j].a * alpha) >> 8;\n    }\n'),
                  ('            GXColor* c;\n'
                   '\n'
                   '            if (i < 2) {\n'
                   '                c = &textColor;\n'
                   '            } else if (highlighted == i) {\n'
                   '                c = &highlight0;\n'
                   '            } else {\n'
                   '                c = &highlight1;\n'
                   '            }\n'
                   '            DrawTintedTextureAt(lines[i], 100, i * 20 + 160, color0, *c);\n',
                   '            s32 c;\n'
                   '\n'
                   '            if (i < 2) {\n'
                   '                c = 2;\n'
                   '            } else if (highlighted == i) {\n'
                   '                c = 1;\n'
                   '            } else {\n'
                   '                c = 0;\n'
                   '            }\n'
                   '            DrawTintedTextureAt(lines[i], 100, i * 20 + 160, color0, colors[c]);\n')],
 'struct': [('    GXColor textColor = { 0xFF, 0xFF, 0xFF, 0xFF };\n'
             '    GXColor highlight0 = { 0xFF, 0xDC, 0x00, 0xFF };\n'
             '    GXColor highlight1 = { 0x80, 0x80, 0x80, 0xFF };\n'
             '    GXColor color0 = { 0x00, 0x00, 0x00, 0x00 };\n'
             '    GXColor color1 = { 0xFF, 0xFF, 0xFF, 0xFF };\n',
             '    struct {\n'
             '        GXColor dim;\n'
             '        GXColor highlight;\n'
             '        GXColor text;\n'
             '    } colors = {\n'
             '        { 0x80, 0x80, 0x80, 0xFF },\n'
             '        { 0xFF, 0xDC, 0x00, 0xFF },\n'
             '        { 0xFF, 0xFF, 0xFF, 0xFF },\n'
             '    };\n'
             '    GXColor color0 = { 0x00, 0x00, 0x00, 0x00 };\n'
             '    GXColor color1 = { 0xFF, 0xFF, 0xFF, 0xFF };\n'),
            ('    highlight0.r = ((10 - pulse) * highlight0.r + pulse * highlight1.r) / 10;\n'
             '    highlight0.g = ((10 - pulse) * highlight0.g + pulse * highlight1.g) / 10;\n'
             '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
             '    colors.highlight.r = ((10 - pulse) * colors.highlight.r + pulse * colors.dim.r) / 10;\n'
             '    colors.highlight.g = ((10 - pulse) * colors.highlight.g + pulse * colors.dim.g) / 10;\n'
             '    colors.highlight.b = ((10 - pulse) * colors.highlight.b + pulse * colors.dim.b) / 10;\n'),
            ('    textColor.a = (textColor.a * alpha) >> 8;\n'
             '    highlight0.a = (highlight0.a * alpha) >> 8;\n'
             '    highlight1.a = (highlight1.a * alpha) >> 8;\n',
             '    colors.text.a = (colors.text.a * alpha) >> 8;\n'
             '    colors.highlight.a = (colors.highlight.a * alpha) >> 8;\n'
             '    colors.dim.a = (colors.dim.a * alpha) >> 8;\n'),
            ('            GXColor* c;\n'
             '\n'
             '            if (i < 2) {\n'
             '                c = &textColor;\n'
             '            } else if (highlighted == i) {\n'
             '                c = &highlight0;\n'
             '            } else {\n'
             '                c = &highlight1;\n'
             '            }\n'
             '            DrawTintedTextureAt(lines[i], 100, i * 20 + 160, color0, *c);\n',
             '            GXColor* c;\n'
             '\n'
             '            if (i < 2) {\n'
             '                c = &colors.text;\n'
             '            } else if (highlighted == i) {\n'
             '                c = &colors.highlight;\n'
             '            } else {\n'
             '                c = &colors.dim;\n'
             '            }\n'
             '            DrawTintedTextureAt(lines[i], 100, i * 20 + 160, color0, *c);\n')],
 'self_copy_text': [('    textColor.a = (textColor.a * alpha) >> 8;\n'
                     '    highlight0.a = (highlight0.a * alpha) >> 8;\n'
                     '    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                     '    textColor.a = (textColor.a * alpha) >> 8;\n'
                     '    highlight0.a = (highlight0.a * alpha) >> 8;\n'
                     '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                     '    textColor = textColor;\n')],
 'self_store_a': [('    textColor.a = (textColor.a * alpha) >> 8;\n'
                   '    highlight0.a = (highlight0.a * alpha) >> 8;\n'
                   '    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                   '    textColor.a = (textColor.a * alpha) >> 8;\n'
                   '    highlight0.a = (highlight0.a * alpha) >> 8;\n'
                   '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                   '    highlight1.a = highlight1.a;\n')],
 'color0_a': [('    textColor.a = (textColor.a * alpha) >> 8;\n'
               '    highlight0.a = (highlight0.a * alpha) >> 8;\n'
               '    highlight1.a = (highlight1.a * alpha) >> 8;\n',
               '    textColor.a = (textColor.a * alpha) >> 8;\n'
               '    highlight0.a = (highlight0.a * alpha) >> 8;\n'
               '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
               '    color0.a = (color0.a * alpha) >> 8;\n')],
 'color1_a_always': [('    textColor.a = (textColor.a * alpha) >> 8;\n'
                      '    highlight0.a = (highlight0.a * alpha) >> 8;\n'
                      '    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                      '    textColor.a = (textColor.a * alpha) >> 8;\n'
                      '    highlight0.a = (highlight0.a * alpha) >> 8;\n'
                      '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                      '    color1.a = (color1.a * alpha) >> 8;\n')],
 'if0_override': [('    textColor.a = (textColor.a * alpha) >> 8;\n'
                   '    highlight0.a = (highlight0.a * alpha) >> 8;\n'
                   '    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                   '    textColor.a = (textColor.a * alpha) >> 8;\n'
                   '    highlight0.a = (highlight0.a * alpha) >> 8;\n'
                   '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                   '    if (0) {\n'
                   '        highlight0 = textColor;\n'
                   '    }\n')],
 'sarr_ptr': [('void DrawMemCardMessageBox(s32* lines, s32 highlighted, s32 fadeAlpha) {',
               'static const GXColor MsgTextColor = { 0xFF, 0xFF, 0xFF, 0xFF };\n'
               'static const GXColor MsgHighlight0 = { 0xFF, 0xDC, 0x00, 0xFF };\n'
               'static const GXColor MsgHighlight1 = { 0x80, 0x80, 0x80, 0xFF };\n'
               '\n'
               'void DrawMemCardMessageBox(s32* lines, s32 highlighted, s32 fadeAlpha) {'),
              ('    GXColor textColor = { 0xFF, 0xFF, 0xFF, 0xFF };\n'
               '    GXColor highlight0 = { 0xFF, 0xDC, 0x00, 0xFF };\n'
               '    GXColor highlight1 = { 0x80, 0x80, 0x80, 0xFF };\n'
               '    GXColor color0 = { 0x00, 0x00, 0x00, 0x00 };\n'
               '    GXColor color1 = { 0xFF, 0xFF, 0xFF, 0xFF };\n',
               '    GXColor colors[3];\n'
               '    GXColor color0 = { 0x00, 0x00, 0x00, 0x00 };\n'
               '    GXColor color1 = { 0xFF, 0xFF, 0xFF, 0xFF };\n'),
              ('    if (MemCardBoxFadeFlags & 1) {\n',
               '    colors[2] = MsgTextColor;\n'
               '    colors[1] = MsgHighlight0;\n'
               '    colors[0] = MsgHighlight1;\n'
               '    if (MemCardBoxFadeFlags & 1) {\n'),
              ('    highlight0.r = ((10 - pulse) * highlight0.r + pulse * highlight1.r) / 10;\n'
               '    highlight0.g = ((10 - pulse) * highlight0.g + pulse * highlight1.g) / 10;\n'
               '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
               '    colors[1].r = ((10 - pulse) * colors[1].r + pulse * colors[0].r) / 10;\n'
               '    colors[1].g = ((10 - pulse) * colors[1].g + pulse * colors[0].g) / 10;\n'
               '    colors[1].b = ((10 - pulse) * colors[1].b + pulse * colors[0].b) / 10;\n'),
              ('    textColor.a = (textColor.a * alpha) >> 8;\n'
               '    highlight0.a = (highlight0.a * alpha) >> 8;\n'
               '    highlight1.a = (highlight1.a * alpha) >> 8;\n',
               '    colors[2].a = (colors[2].a * alpha) >> 8;\n'
               '    colors[1].a = (colors[1].a * alpha) >> 8;\n'
               '    colors[0].a = (colors[0].a * alpha) >> 8;\n'),
              ('            GXColor* c;\n'
               '\n'
               '            if (i < 2) {\n'
               '                c = &textColor;\n'
               '            } else if (highlighted == i) {\n'
               '                c = &highlight0;\n'
               '            } else {\n'
               '                c = &highlight1;\n'
               '            }\n'
               '            DrawTintedTextureAt(lines[i], 100, i * 20 + 160, color0, *c);\n',
               '            GXColor* c;\n'
               '\n'
               '            if (i < 2) {\n'
               '                c = &colors[2];\n'
               '            } else if (highlighted == i) {\n'
               '                c = &colors[1];\n'
               '            } else {\n'
               '                c = &colors[0];\n'
               '            }\n'
               '            DrawTintedTextureAt(lines[i], 100, i * 20 + 160, color0, *c);\n')],
 'sarr_idx': [('void DrawMemCardMessageBox(s32* lines, s32 highlighted, s32 fadeAlpha) {',
               'static const GXColor MsgTextColor = { 0xFF, 0xFF, 0xFF, 0xFF };\n'
               'static const GXColor MsgHighlight0 = { 0xFF, 0xDC, 0x00, 0xFF };\n'
               'static const GXColor MsgHighlight1 = { 0x80, 0x80, 0x80, 0xFF };\n'
               '\n'
               'void DrawMemCardMessageBox(s32* lines, s32 highlighted, s32 fadeAlpha) {'),
              ('    GXColor textColor = { 0xFF, 0xFF, 0xFF, 0xFF };\n'
               '    GXColor highlight0 = { 0xFF, 0xDC, 0x00, 0xFF };\n'
               '    GXColor highlight1 = { 0x80, 0x80, 0x80, 0xFF };\n'
               '    GXColor color0 = { 0x00, 0x00, 0x00, 0x00 };\n'
               '    GXColor color1 = { 0xFF, 0xFF, 0xFF, 0xFF };\n',
               '    GXColor colors[3];\n'
               '    GXColor color0 = { 0x00, 0x00, 0x00, 0x00 };\n'
               '    GXColor color1 = { 0xFF, 0xFF, 0xFF, 0xFF };\n'),
              ('    if (MemCardBoxFadeFlags & 1) {\n',
               '    colors[2] = MsgTextColor;\n'
               '    colors[1] = MsgHighlight0;\n'
               '    colors[0] = MsgHighlight1;\n'
               '    if (MemCardBoxFadeFlags & 1) {\n'),
              ('    highlight0.r = ((10 - pulse) * highlight0.r + pulse * highlight1.r) / 10;\n'
               '    highlight0.g = ((10 - pulse) * highlight0.g + pulse * highlight1.g) / 10;\n'
               '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
               '    colors[1].r = ((10 - pulse) * colors[1].r + pulse * colors[0].r) / 10;\n'
               '    colors[1].g = ((10 - pulse) * colors[1].g + pulse * colors[0].g) / 10;\n'
               '    colors[1].b = ((10 - pulse) * colors[1].b + pulse * colors[0].b) / 10;\n'),
              ('    textColor.a = (textColor.a * alpha) >> 8;\n'
               '    highlight0.a = (highlight0.a * alpha) >> 8;\n'
               '    highlight1.a = (highlight1.a * alpha) >> 8;\n',
               '    colors[2].a = (colors[2].a * alpha) >> 8;\n'
               '    colors[1].a = (colors[1].a * alpha) >> 8;\n'
               '    colors[0].a = (colors[0].a * alpha) >> 8;\n'),
              ('            GXColor* c;\n'
               '\n'
               '            if (i < 2) {\n'
               '                c = &textColor;\n'
               '            } else if (highlighted == i) {\n'
               '                c = &highlight0;\n'
               '            } else {\n'
               '                c = &highlight1;\n'
               '            }\n'
               '            DrawTintedTextureAt(lines[i], 100, i * 20 + 160, color0, *c);\n',
               '            s32 c;\n'
               '\n'
               '            if (i < 2) {\n'
               '                c = 2;\n'
               '            } else if (highlighted == i) {\n'
               '                c = 1;\n'
               '            } else {\n'
               '                c = 0;\n'
               '            }\n'
               '            DrawTintedTextureAt(lines[i], 100, i * 20 + 160, color0, colors[c]);\n')],
 'sarr_tern': [('void DrawMemCardMessageBox(s32* lines, s32 highlighted, s32 fadeAlpha) {',
                'static const GXColor MsgTextColor = { 0xFF, 0xFF, 0xFF, 0xFF };\n'
                'static const GXColor MsgHighlight0 = { 0xFF, 0xDC, 0x00, 0xFF };\n'
                'static const GXColor MsgHighlight1 = { 0x80, 0x80, 0x80, 0xFF };\n'
                '\n'
                'void DrawMemCardMessageBox(s32* lines, s32 highlighted, s32 fadeAlpha) {'),
               ('    GXColor textColor = { 0xFF, 0xFF, 0xFF, 0xFF };\n'
                '    GXColor highlight0 = { 0xFF, 0xDC, 0x00, 0xFF };\n'
                '    GXColor highlight1 = { 0x80, 0x80, 0x80, 0xFF };\n'
                '    GXColor color0 = { 0x00, 0x00, 0x00, 0x00 };\n'
                '    GXColor color1 = { 0xFF, 0xFF, 0xFF, 0xFF };\n',
                '    GXColor colors[3];\n'
                '    GXColor color0 = { 0x00, 0x00, 0x00, 0x00 };\n'
                '    GXColor color1 = { 0xFF, 0xFF, 0xFF, 0xFF };\n'),
               ('    if (MemCardBoxFadeFlags & 1) {\n',
                '    colors[2] = MsgTextColor;\n'
                '    colors[1] = MsgHighlight0;\n'
                '    colors[0] = MsgHighlight1;\n'
                '    if (MemCardBoxFadeFlags & 1) {\n'),
               ('    highlight0.r = ((10 - pulse) * highlight0.r + pulse * highlight1.r) / 10;\n'
                '    highlight0.g = ((10 - pulse) * highlight0.g + pulse * highlight1.g) / 10;\n'
                '    highlight0.b = ((10 - pulse) * highlight0.b + pulse * highlight1.b) / 10;\n',
                '    colors[1].r = ((10 - pulse) * colors[1].r + pulse * colors[0].r) / 10;\n'
                '    colors[1].g = ((10 - pulse) * colors[1].g + pulse * colors[0].g) / 10;\n'
                '    colors[1].b = ((10 - pulse) * colors[1].b + pulse * colors[0].b) / 10;\n'),
               ('    textColor.a = (textColor.a * alpha) >> 8;\n'
                '    highlight0.a = (highlight0.a * alpha) >> 8;\n'
                '    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                '    colors[2].a = (colors[2].a * alpha) >> 8;\n'
                '    colors[1].a = (colors[1].a * alpha) >> 8;\n'
                '    colors[0].a = (colors[0].a * alpha) >> 8;\n'),
               ('            GXColor* c;\n'
                '\n'
                '            if (i < 2) {\n'
                '                c = &textColor;\n'
                '            } else if (highlighted == i) {\n'
                '                c = &highlight0;\n'
                '            } else {\n'
                '                c = &highlight1;\n'
                '            }\n'
                '            DrawTintedTextureAt(lines[i], 100, i * 20 + 160, color0, *c);\n',
                '            DrawTintedTextureAt(lines[i], 100, i * 20 + 160, color0,\n'
                '                                colors[i < 2 ? 2 : highlighted == i ? 1 : 0]);\n')],
 'if_text_a0': [('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                 '    highlight1.a = (highlight1.a * alpha) >> 8;\n    if (textColor.a == 0) {\n    }\n')],
 'if_text_a0_ret': [('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                     '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                     '    if (textColor.a == 0) {\n'
                     '        return;\n'
                     '    }\n')],
 'if_h0_a0': [('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
               '    highlight1.a = (highlight1.a * alpha) >> 8;\n    if (highlight0.a == 0) {\n    }\n')],
 'print_text_a0': [('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                    '    highlight1.a = (highlight1.a * alpha) >> 8;\n'
                    '    if (textColor.a == 0) {\n'
                    '        DEBUG_PRINT("message box invisible\\n");\n'
                    '    }\n')],
 'print_cmp': [('    highlight1.a = (highlight1.a * alpha) >> 8;\n',
                '    highlight1.a = (highlight1.a * alpha) >> 8;\n    DEBUG_PRINT("%d\\n", textColor.a == 0);\n')],
 'T_if_text_a0': [('    textColor.a = (textColor.a * alpha) >> 8;\n',
                   '    textColor.a = (textColor.a * alpha) >> 8;\n    if (textColor.a == 0) {\n    }\n')]}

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
 'DrawTinted c then color0 tmp': "2026-12-06: 65/36 against the source's 24/4",
 'afterB 10 - pulse': "2026-12-07: 26/4 against the source's 24/4; fakematch",
 'afterA 10 - pulse': "2026-12-07: 2/0 against the source's 24/4; fakematch",
 'afterP 10 - pulse': "2026-12-07: 24/4 against the source's 24/4; fakematch",
 'afterB pulse': "2026-12-07: 24/4 against the source's 24/4; fakematch",
 'afterA pulse': "2026-12-07: 24/4 against the source's 24/4; fakematch",
 'afterP pulse': "2026-12-07: 24/4 against the source's 24/4; fakematch",
 'afterB (10 - pulse) * 100 / 10': "2026-12-07: 72/13 against the source's 24/4; fakematch",
 'afterA (10 - pulse) * 100 / 10': "2026-12-07: 80/9 against the source's 24/4; fakematch",
 'afterP (10 - pulse) * 100 / 10': "2026-12-07: 64/6 against the source's 24/4; fakematch",
 'afterB pulse * 100 / 10': "2026-12-07: 72/13 against the source's 24/4; fakematch",
 'afterA pulse * 100 / 10': "2026-12-07: 80/9 against the source's 24/4; fakematch",
 'afterP pulse * 100 / 10': "2026-12-07: 39/6 against the source's 24/4; fakematch",
 'afterB pulse * 255 / 10': "2026-12-07: 72/13 against the source's 24/4; fakematch",
 'afterA pulse * 255 / 10': "2026-12-07: 80/9 against the source's 24/4; fakematch",
 'afterP pulse * 255 / 10': "2026-12-07: 39/6 against the source's 24/4; fakematch",
 'afterB pulse / 2': "2026-12-07: 26/4 against the source's 24/4; fakematch",
 'afterA pulse / 2': "2026-12-07: 4/0 against the source's 24/4; fakematch",
 'afterP pulse / 2': "2026-12-07: 24/4 against the source's 24/4; fakematch",
 'afterB MemCardHighlightPulse / 2': "2026-12-07: 67/4 against the source's 24/4; fakematch",
 'afterA MemCardHighlightPulse / 2': "2026-12-07: 57/0 against the source's 24/4; fakematch",
 'afterP MemCardHighlightPulse / 2': "2026-12-07: 29/4 against the source's 24/4; fakematch",
 'afterB MemCardHighlightPulse': "2026-12-07: 24/4 against the source's 24/4; fakematch",
 'afterA MemCardHighlightPulse': "2026-12-07: 24/4 against the source's 24/4; fakematch",
 'afterP MemCardHighlightPulse': "2026-12-07: 24/4 against the source's 24/4; fakematch",
 'afterB alpha / 2': "2026-12-07: 24/4 against the source's 24/4; fakematch",
 'afterA alpha / 2': "2026-12-07: 26/4 against the source's 24/4; fakematch",
 'afterP alpha / 2': "2026-12-07: 29/4 against the source's 24/4; fakematch",
 'afterB fadeAlpha / 2': "2026-12-07: 32/11 against the source's 24/4; fakematch",
 'afterA fadeAlpha / 2': "2026-12-07: 13/8 against the source's 24/4; fakematch",
 'afterP fadeAlpha / 2': "2026-12-07: 41/13 against the source's 24/4; fakematch",
 'afterB alpha * 100 / 255': "2026-12-07: 77/13 against the source's 24/4; fakematch",
 'afterA alpha * 100 / 255': "2026-12-07: 85/13 against the source's 24/4; fakematch",
 'afterP alpha * 100 / 255': "2026-12-07: 30/11 against the source's 24/4; fakematch",
 'afterB fadeAlpha * 100 / 255': "2026-12-07: 85/22 against the source's 24/4; fakematch",
 'afterA fadeAlpha * 100 / 255': "2026-12-07: 93/22 against the source's 24/4; fakematch",
 'afterP fadeAlpha * 100 / 255': "2026-12-07: 38/18 against the source's 24/4; fakematch",
 'afterB highlight0.r / 2': "2026-12-07: 24/4 against the source's 24/4; fakematch",
 'afterA highlight0.r / 2': "2026-12-07: 0/0 against the source's 24/4; fakematch",
 'afterP highlight0.r / 2': "2026-12-07: 31/4 against the source's 24/4; fakematch",
 'afterB (s32)highlight0.r - 255': "2026-12-07: 24/4 against the source's 24/4; fakematch",
 'afterA (s32)highlight0.r - 255': "2026-12-07: 24/4 against the source's 24/4; fakematch",
 'afterP (s32)highlight0.r - 255': "2026-12-07: 24/4 against the source's 24/4; fakematch",
 'afterB 255 - highlight0.r': "2026-12-07: 24/4 against the source's 24/4; fakematch",
 'afterA 255 - highlight0.r': "2026-12-07: 0/0 against the source's 24/4; fakematch",
 'afterP 255 - highlight0.r': "2026-12-07: 24/4 against the source's 24/4; fakematch",
 'afterB pulse * 10': "2026-12-07: 24/4 against the source's 24/4; fakematch",
 'afterA pulse * 10': "2026-12-07: 24/4 against the source's 24/4; fakematch",
 'afterP pulse * 10': "2026-12-07: 24/4 against the source's 24/4; fakematch",
 'afterB (10 - pulse) * highlight0.r / 10': "2026-12-07: 70/4 against the source's 24/4; fakematch",
 'afterA (10 - pulse) * highlight0.r / 10': "2026-12-07: 60/0 against the source's 24/4; fakematch",
 'afterP (10 - pulse) * highlight0.r / 10': "2026-12-07: 64/6 against the source's 24/4; fakematch",
 'afterA highlight0.r, highlight0.g, highlight0.b': "2026-12-07: 24/4 against the source's 24/4; fakematch",
 'afterB highlight0.r, highlight0.g, highlight0.b': "2026-12-07: 24/4 against the source's 24/4; fakematch",
 'afterA highlight0.r, highlight0.g, highlight0.b, highlight0.a': "2026-12-07: 24/4 against the source's 24/4; "
                                                                  'fakematch',
 'afterB highlight0.r, highlight0.g, highlight0.b, highlight0.a': "2026-12-07: 24/4 against the source's 24/4; "
                                                                  'fakematch',
 'afterA pulse, 10 - pulse': "2026-12-07: 2/0 against the source's 24/4; fakematch",
 'afterB pulse, 10 - pulse': "2026-12-07: 26/4 against the source's 24/4; fakematch",
 'afterA 10 - pulse, pulse': "2026-12-07: 2/0 against the source's 24/4; fakematch",
 'afterB 10 - pulse, pulse': "2026-12-07: 26/4 against the source's 24/4; fakematch",
 'afterA pulse, highlight0.r, highlight0.g, highlight0.b': "2026-12-07: 24/4 against the source's 24/4; fakematch",
 'afterB pulse, highlight0.r, highlight0.g, highlight0.b': "2026-12-07: 24/4 against the source's 24/4; fakematch",
 'afterA highlight0.g / 2': "2026-12-07: 0/0 against the source's 24/4; fakematch",
 'afterB highlight0.g / 2': "2026-12-07: 24/4 against the source's 24/4; fakematch",
 'afterA highlight0.b / 2': "2026-12-07: 0/0 against the source's 24/4; fakematch",
 'afterB highlight0.b / 2': "2026-12-07: 24/4 against the source's 24/4; fakematch",
 'afterA highlight0.a / 2': "2026-12-07: 0/0 against the source's 24/4; fakematch",
 'afterB highlight0.a / 2': "2026-12-07: 27/7 against the source's 24/4; fakematch",
 'afterA textColor.a / 2': "2026-12-07: 0/0 against the source's 24/4; fakematch",
 'afterB textColor.a / 2': "2026-12-07: 24/4 against the source's 24/4; fakematch",
 'afterA highlight1.a / 2': "2026-12-07: 0/0 against the source's 24/4; fakematch",
 'afterB highlight1.a / 2': "2026-12-07: 36/13 against the source's 24/4; fakematch",
 'afterA 255 - highlight0.g': "2026-12-07: 0/0 against the source's 24/4; fakematch",
 'afterB 255 - highlight0.g': "2026-12-07: 24/4 against the source's 24/4; fakematch",
 'afterA 255 - highlight0.a': "2026-12-07: 0/0 against the source's 24/4; fakematch",
 'afterB 255 - highlight0.a': "2026-12-07: 28/7 against the source's 24/4; fakematch",
 'afterA 255 - textColor.a': "2026-12-07: 0/0 against the source's 24/4; fakematch",
 'afterB 255 - textColor.a': "2026-12-07: 25/4 against the source's 24/4; fakematch",
 'afterA 256 - alpha': "2026-12-07: 24/4 against the source's 24/4; fakematch",
 'afterB 256 - alpha': "2026-12-07: 24/4 against the source's 24/4; fakematch",
 'afterA 255 - alpha': "2026-12-07: 24/4 against the source's 24/4; fakematch",
 'afterB 255 - alpha': "2026-12-07: 24/4 against the source's 24/4; fakematch",
 'afterA alpha >> 1': "2026-12-07: 24/4 against the source's 24/4; fakematch",
 'afterB alpha >> 1': "2026-12-07: 24/4 against the source's 24/4; fakematch",
 'afterA highlight0.r / 10': "2026-12-07: 57/0 against the source's 24/4; fakematch",
 'afterB highlight0.r / 10': "2026-12-07: 68/4 against the source's 24/4; fakematch",
 'afterA highlight0.r * 100 / 255': "2026-12-07: 24/0 against the source's 24/4; fakematch",
 'afterB highlight0.r * 100 / 255': "2026-12-07: 72/4 against the source's 24/4; fakematch",
 'afterA alpha * 100 / 256': "2026-12-07: 36/7 against the source's 24/4; fakematch",
 'afterB alpha * 100 / 256': "2026-12-07: 33/4 against the source's 24/4; fakematch",
 'afterA (s32)highlight0.r - highlight1.r': "2026-12-07: 24/4 against the source's 24/4; fakematch",
 'afterB (s32)highlight0.r - highlight1.r': "2026-12-07: 28/4 against the source's 24/4; fakematch",
 'afterA highlight1.r - highlight0.r': "2026-12-07: 24/4 against the source's 24/4; fakematch",
 'afterB highlight1.r - highlight0.r': "2026-12-07: 28/4 against the source's 24/4; fakematch",
 'afterA highlight0.r - highlight1.r': "2026-12-07: 24/4 against the source's 24/4; fakematch",
 'afterB highlight0.r - highlight1.r': "2026-12-07: 28/4 against the source's 24/4; fakematch",
 'afterA (highlight1.a * alpha) >> 8': "2026-12-07: 0/0 against the source's 24/4; fakematch",
 'afterTA (highlight1.a * alpha) >> 8': "2026-12-07: 28/8 against the source's 24/4; fakematch",
 'afterH0A (highlight1.a * alpha) >> 8': "2026-12-07: 25/4 against the source's 24/4; fakematch",
 'afterB (highlight1.a * alpha) >> 8': "2026-12-07: 29/7 against the source's 24/4; fakematch",
 'afterA (highlight0.a * alpha) >> 8': "2026-12-07: 0/0 against the source's 24/4; fakematch",
 'afterTA (highlight0.a * alpha) >> 8': "2026-12-07: 25/4 against the source's 24/4; fakematch",
 'afterH0A (highlight0.a * alpha) >> 8': "2026-12-07: 0/0 against the source's 24/4; fakematch",
 'afterB (highlight0.a * alpha) >> 8': "2026-12-07: 28/7 against the source's 24/4; fakematch",
 'afterA (textColor.a * alpha) >> 8': "2026-12-07: 0/0 against the source's 24/4; fakematch",
 'afterTA (textColor.a * alpha) >> 8': "2026-12-07: 0/0 against the source's 24/4; fakematch",
 'afterH0A (textColor.a * alpha) >> 8': "2026-12-07: 0/0 against the source's 24/4; fakematch",
 'afterB (textColor.a * alpha) >> 8': "2026-12-07: 25/4 against the source's 24/4; fakematch",
 'afterA (255 * alpha) >> 8': "2026-12-07: 34/7 against the source's 24/4; fakematch",
 'afterTA (255 * alpha) >> 8': "2026-12-07: 33/4 against the source's 24/4; fakematch",
 'afterH0A (255 * alpha) >> 8': "2026-12-07: 34/7 against the source's 24/4; fakematch",
 'afterB (255 * alpha) >> 8': "2026-12-07: 33/4 against the source's 24/4; fakematch",
 'afterA (int)highlight0.r': "2026-12-07: 24/4 against the source's 24/4; fakematch",
 'afterTA (int)highlight0.r': "2026-12-07: 24/4 against the source's 24/4; fakematch",
 'afterH0A (int)highlight0.r': "2026-12-07: 24/4 against the source's 24/4; fakematch",
 'afterB (int)highlight0.r': "2026-12-07: 24/4 against the source's 24/4; fakematch",
 'afterA (int)highlight0.a': "2026-12-07: 24/4 against the source's 24/4; fakematch",
 'afterTA (int)highlight0.a': "2026-12-07: 24/4 against the source's 24/4; fakematch",
 'afterH0A (int)highlight0.a': "2026-12-07: 24/4 against the source's 24/4; fakematch",
 'afterB (int)highlight0.a': "2026-12-07: 27/7 against the source's 24/4; fakematch",
 'afterA (s32)textColor.a': "2026-12-07: 24/4 against the source's 24/4; fakematch",
 'afterTA (s32)textColor.a': "2026-12-07: 24/4 against the source's 24/4; fakematch",
 'afterH0A (s32)textColor.a': "2026-12-07: 24/4 against the source's 24/4; fakematch",
 'afterB (s32)textColor.a': "2026-12-07: 24/4 against the source's 24/4; fakematch",
 'afterA textColor.a >> 1': "2026-12-07: 0/0 against the source's 24/4; fakematch",
 'afterTA textColor.a >> 1': "2026-12-07: 0/0 against the source's 24/4; fakematch",
 'afterH0A textColor.a >> 1': "2026-12-07: 0/0 against the source's 24/4; fakematch",
 'afterB textColor.a >> 1': "2026-12-07: 25/4 against the source's 24/4; fakematch",
 'afterA highlight1.a >> 1': "2026-12-07: 0/0 against the source's 24/4; fakematch",
 'afterTA highlight1.a >> 1': "2026-12-07: 28/8 against the source's 24/4; fakematch",
 'afterH0A highlight1.a >> 1': "2026-12-07: 25/4 against the source's 24/4; fakematch",
 'afterB highlight1.a >> 1': "2026-12-07: 36/13 against the source's 24/4; fakematch",
 'afterA ((10 - pulse) * highlight0.r + pulse * highlight1.r) / 10': "2026-12-07: 57/0 against the source's 24/4; "
                                                                     'fakematch',
 'afterTA ((10 - pulse) * highlight0.r + pulse * highlight1.r) / 10': "2026-12-07: 66/0 against the source's 24/4; "
                                                                      'fakematch',
 'afterH0A ((10 - pulse) * highlight0.r + pulse * highlight1.r) / 10': "2026-12-07: 70/0 against the source's 24/4; "
                                                                       'fakematch',
 'afterB ((10 - pulse) * highlight0.r + pulse * highlight1.r) / 10': "2026-12-07: 82/4 against the source's 24/4; "
                                                                     'fakematch',
 'afterA (color1.a * alpha) >> 8': "2026-12-07: 0/0 against the source's 24/4; fakematch",
 'afterTA (color1.a * alpha) >> 8': "2026-12-07: 0/0 against the source's 24/4; fakematch",
 'afterH0A (color1.a * alpha) >> 8': "2026-12-07: 0/0 against the source's 24/4; fakematch",
 'afterB (color1.a * alpha) >> 8': "2026-12-07: 24/4 against the source's 24/4; fakematch",
 'fade_ptr': "2026-12-10: 24/4 against the source's 24/4; 2026-12-09 session",
 'fade_ptr_c1': "2026-12-10: 24/4 against the source's 24/4; 2026-12-09 session",
 'fade_u8': "2026-12-10: 71/52 against the source's 24/4; 2026-12-09 session",
 'fade_u8_c1': "2026-12-10: 71/52 against the source's 24/4; 2026-12-09 session",
 'fade_s32': "2026-12-10: 63/43 against the source's 24/4; 2026-12-09 session",
 'fade_s32_c1': "2026-12-10: 63/43 against the source's 24/4; 2026-12-09 session",
 'lerp_ptr': "2026-12-10: 24/4 against the source's 24/4; 2026-12-09 session",
 'lerp_ptr_fade_ptr': "2026-12-10: 24/4 against the source's 24/4; 2026-12-09 session",
 'draw_line': "2026-12-10: 72/57 against the source's 24/4; 2026-12-09 session",
 'static_all': "2026-12-10: 24/4 against the source's 24/4; 2026-12-09 session",
 'static_hl': "2026-12-10: 24/4 against the source's 24/4; 2026-12-09 session",
 'static_all_lerp_from_static': "2026-12-10: 41/19 against the source's 24/4; 2026-12-09 session",
 'static_hl_lerp_from_static': "2026-12-10: 41/19 against the source's 24/4; 2026-12-09 session",
 'fade_pct': "2026-12-10: 130/24 against the source's 24/4; 2026-12-09 session",
 'fadeArg_pct': "2026-12-10: 134/31 against the source's 24/4; 2026-12-09 session",
 'pulse_pct': "2026-12-10: 84/24 against the source's 24/4; 2026-12-09 session",
 'alpha_shift': "2026-12-10: 71/22 against the source's 24/4; 2026-12-09 session",
 'p_fade_pct': "2026-12-10: 68/32 against the source's 24/4; 2026-12-09 session",
 'arr_ptr': "2026-12-10: 72/35 against the source's 24/4; 2026-12-09 session",
 'arr_idx': "2026-12-10: 67/55 against the source's 24/4; 2026-12-09 session",
 'arr_tern': "2026-12-10: 67/55 against the source's 24/4; 2026-12-09 session",
 'arr_loop_ptr': "2026-12-10: 94/72 against the source's 24/4; 2026-12-09 session",
 'arr_loop_idx': "2026-12-10: 90/72 against the source's 24/4; 2026-12-09 session",
 'struct': "2026-12-10: 72/35 against the source's 24/4; 2026-12-09 session",
 'self_copy_text': "2026-12-10: 24/4 against the source's 24/4; 2026-12-09 session",
 'self_store_a': "2026-12-10: 24/4 against the source's 24/4; 2026-12-09 session",
 'color0_a': "2026-12-10: 26/4 against the source's 24/4; 2026-12-09 session",
 'color1_a_always': "2026-12-10: 24/4 against the source's 24/4; 2026-12-09 session",
 'if0_override': "2026-12-10: 24/4 against the source's 24/4; 2026-12-09 session",
 'sarr_ptr': "2026-12-10: 89/55 against the source's 24/4; 2026-12-09 session",
 'sarr_idx': "2026-12-10: 79/64 against the source's 24/4; 2026-12-09 session",
 'sarr_tern': "2026-12-10: 79/64 against the source's 24/4; 2026-12-09 session",
 'if_text_a0': "2026-12-10: 24/4 against the source's 24/4; 2026-12-09 session",
 'if_text_a0_ret': "2026-12-10: 82/36 against the source's 24/4; 2026-12-09 session",
 'if_h0_a0': "2026-12-10: 24/4 against the source's 24/4; 2026-12-09 session",
 'print_text_a0': "2026-12-10: 84/38 against the source's 24/4; 2026-12-09 session",
 'print_cmp': "2026-12-10: 70/24 against the source's 24/4; 2026-12-09 session",
 'T_if_text_a0': "2026-12-10: 24/4 against the source's 24/4; 2026-12-09 session"}
