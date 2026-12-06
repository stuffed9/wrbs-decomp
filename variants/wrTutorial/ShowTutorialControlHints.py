# Spellings tried on wrTutorial:ShowTutorialControlHints, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'sprite_in_loop': [('    TutorialControlHint* hint;\n'
                     '    SpriteDrawEntry* sprite;\n'
                     '    s32 i;\n'
                     '    s32 frame;\n'
                     '    s32 phase;\n',
                     '    TutorialControlHint* hint;\n    s32 i;\n    s32 frame;\n    s32 phase;\n'),
                    ('            hint = &TutorialControlHints[lesson][i];',
                     '            SpriteDrawEntry* sprite;\n            hint = &TutorialControlHints[lesson][i];')],
 'frame_phase_in_if': [('    TutorialControlHint* hint;\n'
                        '    SpriteDrawEntry* sprite;\n'
                        '    s32 i;\n'
                        '    s32 frame;\n'
                        '    s32 phase;\n',
                        '    TutorialControlHint* hint;\n    SpriteDrawEntry* sprite;\n    s32 i;\n'),
                       ('    if (lesson != -1) {\n'
                        '        frame = TutorialMovieFrame;\n'
                        '        phase = TutorialPhase;\n',
                        '    if (lesson != -1) {\n'
                        '        s32 frame = TutorialMovieFrame;\n'
                        '        s32 phase = TutorialPhase;\n')],
 'all_in_if': [('    TutorialControlHint* hint;\n'
                '    SpriteDrawEntry* sprite;\n'
                '    s32 i;\n'
                '    s32 frame;\n'
                '    s32 phase;\n',
                '    s32 i;\n'),
               ('    if (lesson != -1) {\n        frame = TutorialMovieFrame;\n        phase = TutorialPhase;\n',
                '    if (lesson != -1) {\n'
                '        s32 frame = TutorialMovieFrame;\n'
                '        s32 phase = TutorialPhase;\n'
                '        TutorialControlHint* hint;\n'
                '        SpriteDrawEntry* sprite;\n')],
 'all_in_if2': [('    TutorialControlHint* hint;\n'
                 '    SpriteDrawEntry* sprite;\n'
                 '    s32 i;\n'
                 '    s32 frame;\n'
                 '    s32 phase;\n',
                 '    s32 i;\n'),
                ('    if (lesson != -1) {\n        frame = TutorialMovieFrame;\n        phase = TutorialPhase;\n',
                 '    if (lesson != -1) {\n'
                 '        TutorialControlHint* hint;\n'
                 '        SpriteDrawEntry* sprite;\n'
                 '        s32 frame = TutorialMovieFrame;\n'
                 '        s32 phase = TutorialPhase;\n')],
 'all_in_if_sprite_loop': [('    TutorialControlHint* hint;\n'
                            '    SpriteDrawEntry* sprite;\n'
                            '    s32 i;\n'
                            '    s32 frame;\n'
                            '    s32 phase;\n',
                            '    s32 i;\n'),
                           ('    if (lesson != -1) {\n'
                            '        frame = TutorialMovieFrame;\n'
                            '        phase = TutorialPhase;\n',
                            '    if (lesson != -1) {\n'
                            '        TutorialControlHint* hint;\n'
                            '        s32 frame = TutorialMovieFrame;\n'
                            '        s32 phase = TutorialPhase;\n'),
                           ('            hint = &TutorialControlHints[lesson][i];',
                            '            SpriteDrawEntry* sprite;\n'
                            '            hint = &TutorialControlHints[lesson][i];')],
 'hint_sprite_in_loop': [('    TutorialControlHint* hint;\n'
                          '    SpriteDrawEntry* sprite;\n'
                          '    s32 i;\n'
                          '    s32 frame;\n'
                          '    s32 phase;\n',
                          '    s32 i;\n    s32 frame;\n    s32 phase;\n'),
                         ('            hint = &TutorialControlHints[lesson][i];\n'
                          '            if (hint->startFrame == -1) {\n'
                          '                break;\n'
                          '            }\n'
                          '            sprite = &TutorialControlSprites[hint->spriteIdx];',
                          '            TutorialControlHint* hint = &TutorialControlHints[lesson][i];\n'
                          '            SpriteDrawEntry* sprite;\n'
                          '            if (hint->startFrame == -1) {\n'
                          '                break;\n'
                          '            }\n'
                          '            sprite = &TutorialControlSprites[hint->spriteIdx];')],
 'arr_then_ptr': [('            sprite = &TutorialControlSprites[hint->spriteIdx];\n'
                   '            sprite->x = hint->x;\n'
                   '            sprite->y = hint->y;\n'
                   '            sprite->flags = 0;\n',
                   '            TutorialControlSprites[hint->spriteIdx].x = hint->x;\n'
                   '            sprite = &TutorialControlSprites[hint->spriteIdx];\n'
                   '            sprite->y = hint->y;\n'
                   '            sprite->flags = 0;\n')],
 'arr_xy_then_ptr': [('            sprite = &TutorialControlSprites[hint->spriteIdx];\n'
                      '            sprite->x = hint->x;\n'
                      '            sprite->y = hint->y;\n'
                      '            sprite->flags = 0;\n',
                      '            TutorialControlSprites[hint->spriteIdx].x = hint->x;\n'
                      '            TutorialControlSprites[hint->spriteIdx].y = hint->y;\n'
                      '            TutorialControlSprites[hint->spriteIdx].flags = 0;\n'
                      '            sprite = &TutorialControlSprites[hint->spriteIdx];\n')],
 'flags_first': [('            sprite = &TutorialControlSprites[hint->spriteIdx];\n'
                  '            sprite->x = hint->x;\n'
                  '            sprite->y = hint->y;\n'
                  '            sprite->flags = 0;\n',
                  '            sprite = &TutorialControlSprites[hint->spriteIdx];\n'
                  '            sprite->flags = 0;\n'
                  '            sprite->x = hint->x;\n'
                  '            sprite->y = hint->y;\n')],
 'y_first': [('            sprite = &TutorialControlSprites[hint->spriteIdx];\n'
              '            sprite->x = hint->x;\n'
              '            sprite->y = hint->y;\n'
              '            sprite->flags = 0;\n',
              '            sprite = &TutorialControlSprites[hint->spriteIdx];\n'
              '            sprite->y = hint->y;\n'
              '            sprite->x = hint->x;\n'
              '            sprite->flags = 0;\n')],
 'alpha from array': [('                u8* alpha = &sprite->color.a;\n',
                       '                u8* alpha = &TutorialControlSprites[hint->spriteIdx].color.a;\n')],
 's16 x temp': [('            sprite = &TutorialControlSprites[hint->spriteIdx];\n            sprite->x = hint->x;\n',
                 '            x = hint->x;\n'
                 '            sprite = &TutorialControlSprites[hint->spriteIdx];\n'
                 '            sprite->x = x;\n'),
                ('    s32 phase;\n', '    s32 phase;\n    s16 x;\n')],
 'alpha from hints global': [('                u8* alpha = &sprite->color.a;\n',
                              '                u8* alpha = '
                              '&TutorialControlSprites[TutorialControlHints[lesson][i].spriteIdx].color.a;\n')],
 'alpha reffed': [('                u8* alpha = &sprite->color.a;\n                s32 a = *alpha + 16;\n',
                   '                u8* alpha;\n                s32 a = *(alpha = &sprite->color.a) + 16;\n')],
 'alpha read twice': [('                s32 a = *alpha + 16;\n'
                       '                if (a < 255) {\n'
                       '                    *alpha = a;\n',
                       '                s32 a;\n'
                       '                if (*alpha + 16 < 255) {\n'
                       '                    *alpha = *alpha + 16;\n')],
 'sprite noreg probe': [('    SpriteDrawEntry* sprite;\n', '    SpriteDrawEntry* volatile sprite;\n')],
 'void read probe': [('                u8* alpha = &sprite->color.a;\n                s32 a = *alpha + 16;\n',
                      '                u8* alpha = &sprite->color.a;\n'
                      '                s32 a;\n'
                      '                (void)alpha;\n'
                      '                a = *alpha + 16;\n')],
 'addr taken probe': [('                u8* alpha = &sprite->color.a;\n                s32 a = *alpha + 16;\n',
                       '                u8* alpha = &sprite->color.a;\n'
                       '                s32 a = *alpha + 16;\n'
                       '                (void)&alpha;\n')],
 'alpha top, set in if': [('    s32 phase;\n', '    s32 phase;\n    u8* alpha;\n'),
                          ('                u8* alpha = &sprite->color.a;\n                s32 a = *alpha + 16;\n',
                           '                s32 a;\n'
                           '                alpha = &sprite->color.a;\n'
                           '                a = *alpha + 16;\n')],
 'pos helper A': [('static void ShowTutorialControlHints(s32 lesson) {',
                   'static inline void ShowSpriteAt(SpriteDrawEntry* sprite, s32 x, s32 y) {\n'
                   '    sprite->x = x;\n'
                   '    sprite->y = y;\n'
                   '    sprite->flags = 0;\n'
                   '}\n'
                   '\n'
                   'static void ShowTutorialControlHints(s32 lesson) {'),
                  ('            sprite = &TutorialControlSprites[hint->spriteIdx];\n'
                   '            sprite->x = hint->x;\n'
                   '            sprite->y = hint->y;\n'
                   '            sprite->flags = 0;\n',
                   '            sprite = &TutorialControlSprites[hint->spriteIdx];\n'
                   '            ShowSpriteAt(sprite, hint->x, hint->y);\n')],
 'pos helper B': [('static void ShowTutorialControlHints(s32 lesson) {',
                   'static inline void ShowSpriteAt(SpriteDrawEntry* sprite, s32 x, s32 y) {\n'
                   '    sprite->x = x;\n'
                   '    sprite->y = y;\n'
                   '    sprite->flags = 0;\n'
                   '}\n'
                   '\n'
                   'static void ShowTutorialControlHints(s32 lesson) {'),
                  ('            sprite = &TutorialControlSprites[hint->spriteIdx];\n'
                   '            sprite->x = hint->x;\n'
                   '            sprite->y = hint->y;\n'
                   '            sprite->flags = 0;\n',
                   '            ShowSpriteAt(sprite = &TutorialControlSprites[hint->spriteIdx], hint->x, hint->y);\n')],
 'fade step': [('static void ShowTutorialControlHints(s32 lesson) {',
                'static inline void FadeInAlpha(u8* alpha, s32 step) {\n'
                '    s32 a = *alpha + step;\n'
                '    if (a < 255) {\n'
                '        *alpha = a;\n'
                '    } else {\n'
                '        *alpha = 255;\n'
                '    }\n'
                '}\n'
                '\n'
                'static void ShowTutorialControlHints(s32 lesson) {'),
               ('                u8* alpha = &sprite->color.a;\n'
                '                s32 a = *alpha + 16;\n'
                '                if (a < 255) {\n'
                '                    *alpha = a;\n'
                '                } else {\n'
                '                    *alpha = 255;\n'
                '                }\n',
                '                FadeInAlpha(&sprite->color.a, 16);\n')],
 'accessor': [('static void ShowTutorialControlHints(s32 lesson) {',
               'static inline u8* SpriteAlpha(SpriteDrawEntry* sprite) {\n'
               '    return &sprite->color.a;\n'
               '}\n'
               '\n'
               'static void ShowTutorialControlHints(s32 lesson) {'),
              ('                u8* alpha = &sprite->color.a;\n',
               '                u8* alpha = SpriteAlpha(sprite);\n')],
 'accessor2': [('static void ShowTutorialControlHints(s32 lesson) {',
                'static inline u8* SpriteAlpha(SpriteDrawEntry* sprite) {\n'
                '    u8* alpha = &sprite->color.a;\n'
                '    return alpha;\n'
                '}\n'
                '\n'
                'static void ShowTutorialControlHints(s32 lesson) {'),
               ('                u8* alpha = &sprite->color.a;\n',
                '                u8* alpha = SpriteAlpha(sprite);\n')],
 'goto label probe': [('                u8* alpha = &sprite->color.a;\n',
                       '                u8* alpha = &sprite->color.a;\n            label__:\n')],
 'idx local': [('    s32 phase;\n', '    s32 phase;\n    s32 idx;\n'),
               ('            sprite = &TutorialControlSprites[hint->spriteIdx];\n'
                '            sprite->x = hint->x;\n'
                '            sprite->y = hint->y;\n'
                '            sprite->flags = 0;\n',
                '            idx = hint->spriteIdx;\n'
                '            sprite = &TutorialControlSprites[idx];\n'
                '            sprite->x = hint->x;\n'
                '            sprite->y = hint->y;\n'
                '            sprite->flags = 0;\n')],
 'globals': [('    s32 frame;\n    s32 phase;\n', ''),
             ('        frame = TutorialMovieFrame;\n        phase = TutorialPhase;\n', ''),
             ('            if (hint->startFrame <= frame || phase != 0) {\n',
              '            if (hint->startFrame <= TutorialMovieFrame || TutorialPhase != 0) {\n')],
 'c1': [('        for (i = 0; i < 5; i++) {\n            hint = &TutorialControlHints[lesson][i];\n',
         '        hint = TutorialControlHints[lesson];\n        for (i = 0; i < 5; i++, hint++) {\n')],
 'int a': [('                s32 a = *alpha + 16;\n', '                int a = *alpha + 16;\n')],
 's32 a assigned apart': [('                s32 a = *alpha + 16;\n',
                           '                s32 a;\n                a = *alpha + 16;\n')],
 'print *alpha+16 after a': [('#include <dolphin.h>\n', '#include <dolphin.h>\n#include <wr/debugprint.h>\n'),
                             ('                u8* alpha = &sprite->color.a;\n                s32 a = *alpha + 16;\n',
                              '                u8* alpha;\n'
                              '                s32 a;\n'
                              '\n'
                              '                alpha = &sprite->color.a;\n'
                              '                a = *alpha + 16;\n'
                              '                DEBUG_PRINT("alpha %d\\n", *alpha + 16);\n')],
 'print *alpha+16 before a': [('#include <dolphin.h>\n', '#include <dolphin.h>\n#include <wr/debugprint.h>\n'),
                              ('                u8* alpha = &sprite->color.a;\n                s32 a = *alpha + 16;\n',
                               '                u8* alpha;\n'
                               '                s32 a;\n'
                               '\n'
                               '                alpha = &sprite->color.a;\n'
                               '                DEBUG_PRINT("alpha %d\\n", *alpha + 16);\n'
                               '                a = *alpha + 16;\n')],
 'print *alpha before a': [('#include <dolphin.h>\n', '#include <dolphin.h>\n#include <wr/debugprint.h>\n'),
                           ('                u8* alpha = &sprite->color.a;\n                s32 a = *alpha + 16;\n',
                            '                u8* alpha;\n'
                            '                s32 a;\n'
                            '\n'
                            '                alpha = &sprite->color.a;\n'
                            '                DEBUG_PRINT("alpha %d\\n", *alpha);\n'
                            '                a = *alpha + 16;\n')],
 'print sprite alpha after a': [('#include <dolphin.h>\n', '#include <dolphin.h>\n#include <wr/debugprint.h>\n'),
                                ('                u8* alpha = &sprite->color.a;\n'
                                 '                s32 a = *alpha + 16;\n',
                                 '                u8* alpha;\n'
                                 '                s32 a;\n'
                                 '\n'
                                 '                alpha = &sprite->color.a;\n'
                                 '                a = *alpha + 16;\n'
                                 '                DEBUG_PRINT("alpha %d\\n", sprite->color.a);\n')]}

TRIED = {'sprite_in_loop': "2026-12-04: 11/2 against the source's 11/2; seeded from an earlier agent's scratch file",
 'frame_phase_in_if': "2026-12-04: 11/2 against the source's 11/2; seeded from an earlier agent's scratch file",
 'all_in_if': "2026-12-04: 11/2 against the source's 11/2; seeded from an earlier agent's scratch file",
 'all_in_if2': "2026-12-04: 11/2 against the source's 11/2; seeded from an earlier agent's scratch file",
 'all_in_if_sprite_loop': "2026-12-04: 11/2 against the source's 11/2; seeded from an earlier agent's scratch file",
 'hint_sprite_in_loop': "2026-12-04: 11/2 against the source's 11/2; seeded from an earlier agent's scratch file",
 'arr_then_ptr': "2026-12-04: 11/7 against the source's 11/2; seeded from an earlier agent's scratch file",
 'arr_xy_then_ptr': "2026-12-04: 48/20 against the source's 11/2; seeded from an earlier agent's scratch file",
 'flags_first': "2026-12-04: 20/6 against the source's 11/2; seeded from an earlier agent's scratch file",
 'y_first': "2026-12-04: 16/9 against the source's 11/2; seeded from an earlier agent's scratch file",
 'alpha from array': "2026-12-04: 14/6 against the source's 11/2; seeded from an earlier agent's scratch file",
 's16 x temp': "2026-12-04: 11/2 against the source's 11/2; seeded from an earlier agent's scratch file",
 'alpha from hints global': "2026-12-04: 14/6 against the source's 11/2; seeded from an earlier agent's scratch file",
 'alpha reffed': "2026-12-04: 11/2 against the source's 11/2; seeded from an earlier agent's scratch file",
 'alpha read twice': "2026-12-04: 13/4 against the source's 11/2; seeded from an earlier agent's scratch file",
 'sprite noreg probe': "2026-12-04: 32/27 against the source's 11/2; seeded from an earlier agent's scratch file",
 'void read probe': "2026-12-04: 11/2 against the source's 11/2; seeded from an earlier agent's scratch file",
 'addr taken probe': "2026-12-04: 29/19 against the source's 11/2; seeded from an earlier agent's scratch file",
 'alpha top, set in if': "2026-12-04: 11/2 against the source's 11/2; seeded from an earlier agent's scratch file",
 'pos helper A': "2026-12-04: 23/4 against the source's 11/2; seeded from an earlier agent's scratch file",
 'pos helper B': "2026-12-04: 23/4 against the source's 11/2; seeded from an earlier agent's scratch file",
 'fade step': "2026-12-04: 13/3 against the source's 11/2; seeded from an earlier agent's scratch file",
 'accessor': "2026-12-04: 11/2 against the source's 11/2; seeded from an earlier agent's scratch file",
 'accessor2': "2026-12-04: 11/2 against the source's 11/2; seeded from an earlier agent's scratch file",
 'goto label probe': "2026-12-04: did not compile against the source's 11/2; seeded from an earlier agent's scratch "
                     'file',
 'idx local': "2026-12-04: 11/2 against the source's 11/2; seeded from an earlier agent's scratch file",
 'globals': "2026-12-04: 18/6 against the source's 11/2; seeded from an earlier agent's scratch file",
 'c1': "2026-12-04: 11/2 against the source's 11/2; seeded from an earlier agent's scratch file",
 'int a': "2026-12-05: 11/2 against the source's 11/2",
 's32 a assigned apart': "2026-12-05: 11/2 against the source's 11/2",
 'print *alpha+16 after a': "2026-12-06: 11/2 against the source's 11/2",
 'print *alpha+16 before a': "2026-12-06: 11/2 against the source's 11/2",
 'print *alpha before a': "2026-12-06: 11/2 against the source's 11/2",
 'print sprite alpha after a': "2026-12-06: 11/2 against the source's 11/2"}
