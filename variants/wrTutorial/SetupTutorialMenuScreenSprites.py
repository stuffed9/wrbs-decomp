# Spellings tried on wrTutorial:SetupTutorialMenuScreenSprites, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'int_n': [('    s32 group;\n    s32 i;\n    s32 n;\n\n    if (screen == 0) {',
            '    s32 group;\n    s32 i;\n    int n;\n\n    if (screen == 0) {')],
 'int_i': [('    s32 group;\n    s32 i;\n    s32 n;\n\n    if (screen == 0) {',
            '    s32 group;\n    int i;\n    s32 n;\n\n    if (screen == 0) {')],
 'int_both': [('    s32 group;\n    s32 i;\n    s32 n;\n\n    if (screen == 0) {',
               '    s32 group;\n    int i;\n    int n;\n\n    if (screen == 0) {')],
 'u32_n': [('    s32 group;\n    s32 i;\n    s32 n;\n\n    if (screen == 0) {',
            '    s32 group;\n    s32 i;\n    u32 n;\n\n    if (screen == 0) {')],
 'int_group': [('    s32 group;\n    s32 i;\n    s32 n;\n\n    if (screen == 0) {',
                '    int group;\n    s32 i;\n    s32 n;\n\n    if (screen == 0) {')],
 'cast_bound': [('        for (i = 0; i < TutorialLessonsPerGroup[group]; i++) {\n'
                 '            if (TutorialReplayDemoFromPause == 0) {',
                 '        for (i = 0; i < (int)TutorialLessonsPerGroup[group]; i++) {\n'
                 '            if (TutorialReplayDemoFromPause == 0) {')],
 'no_n': [('        n = TutorialLessonsPerGroup[group];\n'
           '        for (i = n; i <= n + n - 1; i++) {\n'
           '            TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;\n'
           '        }\n'
           '        TutorialCurrentLessonGroup = group;',
           '        for (i = TutorialLessonsPerGroup[group]; i <= TutorialLessonsPerGroup[group] + '
           'TutorialLessonsPerGroup[group] - 1; i++) {\n'
           '            TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;\n'
           '        }\n'
           '        TutorialCurrentLessonGroup = group;')],
 'no_n_paren': [('        n = TutorialLessonsPerGroup[group];\n'
                 '        for (i = n; i <= n + n - 1; i++) {\n'
                 '            TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;\n'
                 '        }\n'
                 '        TutorialCurrentLessonGroup = group;',
                 '        for (i = TutorialLessonsPerGroup[group]; i <= TutorialLessonsPerGroup[group] + '
                 '(TutorialLessonsPerGroup[group] - 1); i++) {\n'
                 '            TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;\n'
                 '        }\n'
                 '        TutorialCurrentLessonGroup = group;')],
 'n_paren': [('        n = TutorialLessonsPerGroup[group];\n'
              '        for (i = n; i <= n + n - 1; i++) {\n'
              '            TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;\n'
              '        }\n'
              '        TutorialCurrentLessonGroup = group;',
              '        n = TutorialLessonsPerGroup[group];\n'
              '        for (i = n; i <= n + (n - 1); i++) {\n'
              '            TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;\n'
              '        }\n'
              '        TutorialCurrentLessonGroup = group;')],
 'group_set_first': [('        n = TutorialLessonsPerGroup[group];\n'
                      '        for (i = n; i <= n + n - 1; i++) {\n'
                      '            TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;\n'
                      '        }\n'
                      '        TutorialCurrentLessonGroup = group;',
                      '        TutorialCurrentLessonGroup = group;\n'
                      '        n = TutorialLessonsPerGroup[group];\n'
                      '        for (i = n; i <= n + n - 1; i++) {\n'
                      '            TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;\n'
                      '        }')],
 'n_from_cur': [('        n = TutorialLessonsPerGroup[group];\n'
                 '        for (i = n; i <= n + n - 1; i++) {\n'
                 '            TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;\n'
                 '        }\n'
                 '        TutorialCurrentLessonGroup = group;',
                 '        TutorialCurrentLessonGroup = group;\n'
                 '        n = TutorialLessonsPerGroup[TutorialCurrentLessonGroup];\n'
                 '        for (i = n; i <= n + n - 1; i++) {\n'
                 '            TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;\n'
                 '        }')],
 'while': [('        n = TutorialLessonsPerGroup[group];\n'
            '        for (i = n; i <= n + n - 1; i++) {\n'
            '            TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;\n'
            '        }\n'
            '        TutorialCurrentLessonGroup = group;',
            '        n = TutorialLessonsPerGroup[group];\n'
            '        i = n;\n'
            '        while (i <= n + n - 1) {\n'
            '            TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;\n'
            '            i++;\n'
            '        }\n'
            '        TutorialCurrentLessonGroup = group;')],
 'i_eq_n_assign': [('        n = TutorialLessonsPerGroup[group];\n'
                    '        for (i = n; i <= n + n - 1; i++) {\n'
                    '            TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;\n'
                    '        }\n'
                    '        TutorialCurrentLessonGroup = group;',
                    '        for (i = n = TutorialLessonsPerGroup[group]; i <= n + n - 1; i++) {\n'
                    '            TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;\n'
                    '        }\n'
                    '        TutorialCurrentLessonGroup = group;')],
 'n_after_i': [('        n = TutorialLessonsPerGroup[group];\n'
                '        for (i = n; i <= n + n - 1; i++) {\n'
                '            TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;\n'
                '        }\n'
                '        TutorialCurrentLessonGroup = group;',
                '        i = TutorialLessonsPerGroup[group];\n'
                '        n = i;\n'
                '        for (; i <= n + n - 1; i++) {\n'
                '            TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;\n'
                '        }\n'
                '        TutorialCurrentLessonGroup = group;')],
 'ptr': [('        n = TutorialLessonsPerGroup[group];\n'
          '        for (i = n; i <= n + n - 1; i++) {\n'
          '            TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;\n'
          '        }\n'
          '        TutorialCurrentLessonGroup = group;',
          '        n = TutorialLessonsPerGroup[group];\n'
          '        for (i = n; i <= n + n - 1; i++) {\n'
          '            (TutorialCurrentLessonSprites + i)->flags = SPRITE_HIDDEN;\n'
          '        }\n'
          '        TutorialCurrentLessonGroup = group;')],
 'n first decl': [('    s32 group;\n    s32 i;\n    s32 n;\n', '    s32 n;\n    s32 group;\n    s32 i;\n')],
 'n before i': [('    s32 group;\n    s32 i;\n    s32 n;\n', '    s32 group;\n    s32 n;\n    s32 i;\n')],
 'group last': [('    s32 group;\n    s32 i;\n    s32 n;\n', '    s32 i;\n    s32 n;\n    s32 group;\n')],
 'hidden first loop flip': [('            if (TutorialReplayDemoFromPause == 0) {\n'
                             '                TutorialCurrentLessonSprites[i].flags = 0;\n'
                             '                TutorialCurrentLessonSprites[i].color = white;\n'
                             '                TutorialCurrentLessonSprites[i].color.a = '
                             'TutorialFadeInAlphaRamp[TutorialFadeInFrame];\n'
                             '            } else {\n'
                             '                TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;\n'
                             '            }\n',
                             '            if (TutorialReplayDemoFromPause != 0) {\n'
                             '                TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;\n'
                             '            } else {\n'
                             '                TutorialCurrentLessonSprites[i].flags = 0;\n'
                             '                TutorialCurrentLessonSprites[i].color = white;\n'
                             '                TutorialCurrentLessonSprites[i].color.a = '
                             'TutorialFadeInAlphaRamp[TutorialFadeInFrame];\n'
                             '            }\n')],
 'n block1 top': [('    s32 group;\n    s32 i;\n    s32 n;\n', '    s32 group;\n    s32 i;\n'),
                  ('    } else if (screen == 1) {\n        TutorialHighlightColor.a = 255;\n',
                   '    } else if (screen == 1) {\n        s32 n;\n\n        TutorialHighlightColor.a = 255;\n'),
                  ('            n = TutorialLessonsPerGroup[screen];',
                   '            s32 n = TutorialLessonsPerGroup[screen];')],
 'group block1': [('    s32 group;\n    s32 i;\n    s32 n;\n', '    s32 i;\n    s32 n;\n'),
                  ('    } else if (screen == 1) {\n        TutorialHighlightColor.a = 255;\n',
                   '    } else if (screen == 1) {\n        s32 group;\n\n        TutorialHighlightColor.a = 255;\n')],
 'j hide loop': [('    s32 group;\n    s32 i;\n    s32 n;\n', '    s32 group;\n    s32 i;\n    s32 j;\n    s32 n;\n'),
                 ('        n = TutorialLessonsPerGroup[group];\n'
                  '        for (i = n; i <= n + n - 1; i++) {\n'
                  '            TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;\n'
                  '        }\n'
                  '        TutorialCurrentLessonGroup = group;\n',
                  '        n = TutorialLessonsPerGroup[group];\n'
                  '        for (j = n; j <= n + n - 1; j++) {\n'
                  '            TutorialCurrentLessonSprites[j].flags = SPRITE_HIDDEN;\n'
                  '        }\n'
                  '        TutorialCurrentLessonGroup = group;\n')],
 'group cast': [('        n = TutorialLessonsPerGroup[group];\n'
                 '        for (i = n; i <= n + n - 1; i++) {\n'
                 '            TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;\n'
                 '        }\n'
                 '        TutorialCurrentLessonGroup = group;\n',
                 '        n = TutorialLessonsPerGroup[TutorialCurrentLessonGroup = group];\n'
                 '        for (i = n; i <= n + n - 1; i++) {\n'
                 '            TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;\n'
                 '        }\n'
                 '        TutorialCurrentLessonGroup = group;\n')],
 'hide n*2': [('        n = TutorialLessonsPerGroup[group];\n'
               '        for (i = n; i <= n + n - 1; i++) {\n'
               '            TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;\n'
               '        }\n'
               '        TutorialCurrentLessonGroup = group;\n',
               '        n = TutorialLessonsPerGroup[group];\n'
               '        for (i = n; i < n * 2; i++) {\n'
               '            TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;\n'
               '        }\n'
               '        TutorialCurrentLessonGroup = group;\n')],
 'hide 2n-1': [('        n = TutorialLessonsPerGroup[group];\n'
                '        for (i = n; i <= n + n - 1; i++) {\n'
                '            TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;\n'
                '        }\n'
                '        TutorialCurrentLessonGroup = group;\n',
                '        n = TutorialLessonsPerGroup[group];\n'
                '        for (i = n; i <= n * 2 - 1; i++) {\n'
                '            TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;\n'
                '        }\n'
                '        TutorialCurrentLessonGroup = group;\n')],
 'continue i': [('        n = TutorialLessonsPerGroup[group];\n'
                 '        for (i = n; i <= n + n - 1; i++) {\n'
                 '            TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;\n'
                 '        }\n'
                 '        TutorialCurrentLessonGroup = group;\n',
                 '        n = TutorialLessonsPerGroup[group];\n'
                 '        for (; i <= n + n - 1; i++) {\n'
                 '            TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;\n'
                 '        }\n'
                 '        TutorialCurrentLessonGroup = group;\n')],
 'group after n': [('        n = TutorialLessonsPerGroup[group];\n'
                    '        for (i = n; i <= n + n - 1; i++) {\n'
                    '            TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;\n'
                    '        }\n'
                    '        TutorialCurrentLessonGroup = group;\n',
                    '        n = TutorialLessonsPerGroup[group];\n'
                    '        TutorialCurrentLessonGroup = group;\n'
                    '        for (i = n; i <= n + n - 1; i++) {\n'
                    '            TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;\n'
                    '        }\n')],
 'i = n first': [('        n = TutorialLessonsPerGroup[group];\n'
                  '        for (i = n; i <= n + n - 1; i++) {\n'
                  '            TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;\n'
                  '        }\n'
                  '        TutorialCurrentLessonGroup = group;\n',
                  '        i = TutorialLessonsPerGroup[group];\n'
                  '        for (n = i; i <= n + n - 1; i++) {\n'
                  '            TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;\n'
                  '        }\n'
                  '        TutorialCurrentLessonGroup = group;\n')],
 '2n-1 paren': [('        n = TutorialLessonsPerGroup[group];\n'
                 '        for (i = n; i <= n + n - 1; i++) {\n'
                 '            TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;\n'
                 '        }\n'
                 '        TutorialCurrentLessonGroup = group;\n',
                 '        n = TutorialLessonsPerGroup[group];\n'
                 '        for (i = n; i < n + n; i++) {\n'
                 '            TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;\n'
                 '        }\n'
                 '        TutorialCurrentLessonGroup = group;\n')],
 'n declared in block': [('        n = TutorialLessonsPerGroup[group];\n'
                          '        for (i = n; i <= n + n - 1; i++) {\n'
                          '            TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;\n'
                          '        }\n'
                          '        TutorialCurrentLessonGroup = group;\n',
                          '        {\n'
                          '            s32 n;\n'
                          '\n'
                          '            n = TutorialLessonsPerGroup[group];\n'
                          '            for (i = n; i <= n + n - 1; i++) {\n'
                          '                TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;\n'
                          '            }\n'
                          '            TutorialCurrentLessonGroup = group;\n'
                          '        }\n')],
 'no n x2': [('        n = TutorialLessonsPerGroup[group];\n        for (i = n; i <= n + n - 1; i++) {\n',
              '        for (i = TutorialLessonsPerGroup[group]; i <= TutorialLessonsPerGroup[group] * 2 - 1; i++) '
              '{\n')],
 'n bound only': [('        n = TutorialLessonsPerGroup[group];\n        for (i = n; i <= n + n - 1; i++) {\n',
                   '        n = TutorialLessonsPerGroup[group];\n'
                   '        for (i = TutorialLessonsPerGroup[group]; i <= n + n - 1; i++) {\n')],
 'n init only': [('        n = TutorialLessonsPerGroup[group];\n        for (i = n; i <= n + n - 1; i++) {\n',
                  '        n = TutorialLessonsPerGroup[group];\n'
                  '        for (i = n; i <= TutorialLessonsPerGroup[group] + TutorialLessonsPerGroup[group] - 1; i++) '
                  '{\n')],
 'n = i': [('        n = TutorialLessonsPerGroup[group];\n        for (i = n; i <= n + n - 1; i++) {\n',
            '        n = i;\n        for (i = n; i <= n + n - 1; i++) {\n')],
 'inline hide (n, n)': [('static void SetupTutorialMenuScreenSprites(s32 screen, s32 cursor) {\n',
                         'static inline void HideLessonSprites(s32 first, s32 count) {\n'
                         '    s32 i;\n'
                         '\n'
                         '    for (i = first; i <= first + count - 1; i++) {\n'
                         '        TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;\n'
                         '    }\n'
                         '}\n'
                         '\n'
                         'static void SetupTutorialMenuScreenSprites(s32 screen, s32 cursor) {\n'),
                        ('        n = TutorialLessonsPerGroup[group];\n'
                         '        for (i = n; i <= n + n - 1; i++) {\n'
                         '            TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;\n'
                         '        }\n',
                         '        n = TutorialLessonsPerGroup[group];\n        HideLessonSprites(n, n);\n')],
 'inline hide both': [('static void SetupTutorialMenuScreenSprites(s32 screen, s32 cursor) {\n',
                       'static inline void HideLessonSprites(s32 first, s32 count) {\n'
                       '    s32 i;\n'
                       '\n'
                       '    for (i = first; i <= first + count - 1; i++) {\n'
                       '        TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;\n'
                       '    }\n'
                       '}\n'
                       '\n'
                       'static void SetupTutorialMenuScreenSprites(s32 screen, s32 cursor) {\n'),
                      ('        n = TutorialLessonsPerGroup[group];\n'
                       '        for (i = n; i <= n + n - 1; i++) {\n'
                       '            TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;\n'
                       '        }\n',
                       '        n = TutorialLessonsPerGroup[group];\n        HideLessonSprites(n, n);\n'),
                      ('            n = TutorialLessonsPerGroup[screen];\n'
                       '            for (i = n; i <= n + n - 1; i++) {\n'
                       '                TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;\n'
                       '            }\n',
                       '            n = TutorialLessonsPerGroup[screen];\n            HideLessonSprites(n, n);\n')],
 'inline hide direct args': [('static void SetupTutorialMenuScreenSprites(s32 screen, s32 cursor) {\n',
                              'static inline void HideLessonSprites(s32 first, s32 count) {\n'
                              '    s32 i;\n'
                              '\n'
                              '    for (i = first; i <= first + count - 1; i++) {\n'
                              '        TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;\n'
                              '    }\n'
                              '}\n'
                              '\n'
                              'static void SetupTutorialMenuScreenSprites(s32 screen, s32 cursor) {\n'),
                             ('        n = TutorialLessonsPerGroup[group];\n'
                              '        for (i = n; i <= n + n - 1; i++) {\n'
                              '            TutorialCurrentLessonSprites[i].flags = SPRITE_HIDDEN;\n'
                              '        }\n',
                              '        HideLessonSprites(TutorialLessonsPerGroup[group], '
                              'TutorialLessonsPerGroup[group]);\n')],
 'count local n = count': [('    s32 n;\n\n    if (screen == 0) {\n',
                            '    s32 n;\n    s32 count;\n\n    if (screen == 0) {\n'),
                           ('        n = TutorialLessonsPerGroup[group];\n        for (i = n; i <= n + n - 1; i++) {\n',
                            '        count = TutorialLessonsPerGroup[group];\n'
                            '        n = count;\n'
                            '        for (i = n; i <= n + count - 1; i++) {\n')],
 'count ptr': [('    s32 n;\n\n    if (screen == 0) {\n', '    s32 n;\n    s32* count;\n\n    if (screen == 0) {\n'),
               ('        for (i = 0; i < TutorialLessonsPerGroup[group]; i++) {\n'
                '            if (TutorialReplayDemoFromPause == 0) {\n',
                '        count = &TutorialLessonsPerGroup[group];\n'
                '        for (i = 0; i < *count; i++) {\n'
                '            if (TutorialReplayDemoFromPause == 0) {\n'),
               ('        n = TutorialLessonsPerGroup[group];\n        for (i = n; i <= n + n - 1; i++) {\n',
                '        n = *count;\n        for (i = n; i <= n + n - 1; i++) {\n')],
 'cond assign n': [('        for (i = 0; i < TutorialLessonsPerGroup[group]; i++) {\n'
                    '            if (TutorialReplayDemoFromPause == 0) {\n',
                    '        for (i = 0; i < (n = TutorialLessonsPerGroup[group]); i++) {\n'
                    '            if (TutorialReplayDemoFromPause == 0) {\n'),
                   ('        n = TutorialLessonsPerGroup[group];\n        for (i = n; i <= n + n - 1; i++) {\n',
                    '        for (i = n; i <= n + n - 1; i++) {\n')],
 'inline count in cond': [('static void SetupTutorialMenuScreenSprites(s32 screen, s32 cursor) {\n',
                           'static inline s32 GetLessonCount(s32 group) {\n'
                           '    return TutorialLessonsPerGroup[group];\n'
                           '}\n'
                           '\n'
                           'static void SetupTutorialMenuScreenSprites(s32 screen, s32 cursor) {\n'),
                          ('        for (i = 0; i < TutorialLessonsPerGroup[group]; i++) {\n'
                           '            if (TutorialReplayDemoFromPause == 0) {\n',
                           '        for (i = 0; i < GetLessonCount(group); i++) {\n'
                           '            if (TutorialReplayDemoFromPause == 0) {\n')],
 'inline count both': [('static void SetupTutorialMenuScreenSprites(s32 screen, s32 cursor) {\n',
                        'static inline s32 GetLessonCount(s32 group) {\n'
                        '    return TutorialLessonsPerGroup[group];\n'
                        '}\n'
                        '\n'
                        'static void SetupTutorialMenuScreenSprites(s32 screen, s32 cursor) {\n'),
                       ('        for (i = 0; i < TutorialLessonsPerGroup[group]; i++) {\n'
                        '            if (TutorialReplayDemoFromPause == 0) {\n',
                        '        for (i = 0; i < GetLessonCount(group); i++) {\n'
                        '            if (TutorialReplayDemoFromPause == 0) {\n'),
                       ('        n = TutorialLessonsPerGroup[group];\n        for (i = n; i <= n + n - 1; i++) {\n',
                        '        n = GetLessonCount(group);\n        for (i = n; i <= n + n - 1; i++) {\n')],
 'inline count hide': [('static void SetupTutorialMenuScreenSprites(s32 screen, s32 cursor) {\n',
                        'static inline s32 GetLessonCount(s32 group) {\n'
                        '    return TutorialLessonsPerGroup[group];\n'
                        '}\n'
                        '\n'
                        'static void SetupTutorialMenuScreenSprites(s32 screen, s32 cursor) {\n'),
                       ('        n = TutorialLessonsPerGroup[group];\n        for (i = n; i <= n + n - 1; i++) {\n',
                        '        n = GetLessonCount(group);\n        for (i = n; i <= n + n - 1; i++) {\n')]}

TRIED = {'int_n': "2026-12-04: 14/0 against the source's 14/0; seeded from an earlier agent's scratch file",
 'int_i': "2026-12-04: 14/0 against the source's 14/0; seeded from an earlier agent's scratch file",
 'int_both': "2026-12-04: 14/0 against the source's 14/0; seeded from an earlier agent's scratch file",
 'u32_n': "2026-12-04: 15/2 against the source's 14/0; seeded from an earlier agent's scratch file",
 'int_group': "2026-12-04: 14/0 against the source's 14/0; seeded from an earlier agent's scratch file",
 'cast_bound': "2026-12-04: 14/0 against the source's 14/0; seeded from an earlier agent's scratch file",
 'no_n': "2026-12-04: 267/260 against the source's 14/0; seeded from an earlier agent's scratch file",
 'no_n_paren': "2026-12-04: 267/260 against the source's 14/0; seeded from an earlier agent's scratch file",
 'n_paren': "2026-12-04: 7/2 against the source's 14/0; seeded from an earlier agent's scratch file",
 'group_set_first': "2026-12-04: 59/52 against the source's 14/0; seeded from an earlier agent's scratch file",
 'n_from_cur': "2026-12-04: 59/52 against the source's 14/0; seeded from an earlier agent's scratch file",
 'while': "2026-12-04: 14/0 against the source's 14/0; seeded from an earlier agent's scratch file",
 'i_eq_n_assign': "2026-12-04: 14/0 against the source's 14/0; seeded from an earlier agent's scratch file",
 'n_after_i': "2026-12-04: 14/0 against the source's 14/0; seeded from an earlier agent's scratch file",
 'ptr': "2026-12-04: 14/0 against the source's 14/0; seeded from an earlier agent's scratch file",
 'n first decl': "2026-12-04: 14/0 against the source's 14/0; seeded from an earlier agent's scratch file",
 'n before i': "2026-12-04: 14/0 against the source's 14/0; seeded from an earlier agent's scratch file",
 'group last': "2026-12-04: 14/0 against the source's 14/0; seeded from an earlier agent's scratch file",
 'hidden first loop flip': "2026-12-04: 32/11 against the source's 14/0; seeded from an earlier agent's scratch file",
 'n block1 top': "2026-12-04: 14/0 against the source's 14/0; seeded from an earlier agent's scratch file",
 'group block1': "2026-12-04: 14/0 against the source's 14/0; seeded from an earlier agent's scratch file",
 'j hide loop': "2026-12-04: 14/0 against the source's 14/0; seeded from an earlier agent's scratch file",
 'group cast': "2026-12-04: 13/6 against the source's 14/0; seeded from an earlier agent's scratch file",
 'hide n*2': "2026-12-04: 9/4 against the source's 14/0; seeded from an earlier agent's scratch file",
 'hide 2n-1': "2026-12-04: 7/2 against the source's 14/0; seeded from an earlier agent's scratch file",
 'continue i': "2026-12-04: 8/0 against the source's 14/0; seeded from an earlier agent's scratch file",
 'group after n': "2026-12-04: 63/49 against the source's 14/0; seeded from an earlier agent's scratch file",
 'i = n first': "2026-12-04: 14/0 against the source's 14/0; seeded from an earlier agent's scratch file",
 '2n-1 paren': "2026-12-04: 9/3 against the source's 14/0; seeded from an earlier agent's scratch file",
 'n declared in block': "2026-12-04: 14/0 against the source's 14/0; seeded from an earlier agent's scratch file",
 'no n x2': "2026-12-04: 267/260 against the source's 14/0; seeded from an earlier agent's scratch file",
 'n bound only': "2026-12-04: 14/0 against the source's 14/0; seeded from an earlier agent's scratch file",
 'n init only': "2026-12-04: 267/260 against the source's 14/0; seeded from an earlier agent's scratch file",
 'n = i': "2026-12-04: 7/0 against the source's 14/0; seeded from an earlier agent's scratch file",
 'inline hide (n, n)': "2026-12-05: 14/0 against the source's 14/0",
 'inline hide both': "2026-12-05: 14/0 against the source's 14/0",
 'inline hide direct args': "2026-12-05: 18/4 against the source's 14/0",
 'count local n = count': "2026-12-05: 14/0 against the source's 14/0",
 'count ptr': "2026-12-05: 7/0 against the source's 14/0",
 'cond assign n': "2026-12-05: 0/0 against the source's 14/0; fakematch",
 'inline count in cond': "2026-12-05: 18/4 against the source's 14/0",
 'inline count both': "2026-12-05: 18/4 against the source's 14/0",
 'inline count hide': "2026-12-05: 14/0 against the source's 14/0"}
