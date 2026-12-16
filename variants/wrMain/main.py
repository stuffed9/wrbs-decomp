# Spellings tried on wrMain:main, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'diag_ptrstore': [('                GameStateDrawFunc = RaceStateDraw;\n'
                    '            }\n'
                    '            GameStateEndFunc = DefaultStateEnd;\n'
                    '            CurrentGameState = NextGameState;\n'
                    '            CurrentGameStateName = "RACE STATE";',
                    '                *(void (**)(void))&GameStateDrawFunc = RaceStateDraw;\n'
                    '            }\n'
                    '            GameStateEndFunc = DefaultStateEnd;\n'
                    '            CurrentGameState = NextGameState;\n'
                    '            CurrentGameStateName = "RACE STATE";')],
 'boolhelper': [('void main(void) {\n',
                 'static BOOL IsSinglePlayer(void) {\n    return GameKind.numPlayers == 1;\n}\n\nvoid main(void) {\n'),
                ('if (GameKind.numPlayers == 1)', 'if (IsSinglePlayer())'),
                ('if (GameKind.numPlayers == 1)', 'if (IsSinglePlayer())')],
 'numhelper': [('void main(void) {\n',
                'static s16 GetNumPlayers(void) {\n    return GameKind.numPlayers;\n}\n\nvoid main(void) {\n'),
               ('if (GameKind.numPlayers == 1)', 'if (GetNumPlayers() == 1)'),
               ('if (GameKind.numPlayers == 1)', 'if (GetNumPlayers() == 1)')],
 'init_after_if': [('            GameStateInitFunc = RaceStateInit;\n'
                    '            if (GameKind.numPlayers == 1) {\n'
                    '                GameStateUpdateFunc = RaceStateUpdate;\n'
                    '                GameStateDrawFunc = DefaultStateDraw;\n'
                    '            } else {\n'
                    '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                    '                GameStateDrawFunc = RaceStateDraw;\n'
                    '            }\n',
                    '            if (GameKind.numPlayers == 1) {\n'
                    '                GameStateUpdateFunc = RaceStateUpdate;\n'
                    '                GameStateDrawFunc = DefaultStateDraw;\n'
                    '            } else {\n'
                    '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                    '                GameStateDrawFunc = RaceStateDraw;\n'
                    '            }\n'
                    '            GameStateInitFunc = RaceStateInit;\n'),
                   ('            GameStateInitFunc = RaceStateInit;\n'
                    '            if (GameKind.numPlayers == 1) {\n'
                    '                GameStateUpdateFunc = RaceStateUpdate;\n'
                    '                GameStateDrawFunc = DefaultStateDraw;\n'
                    '            } else {\n'
                    '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                    '                GameStateDrawFunc = RaceStateDraw;\n'
                    '            }\n',
                    '            if (GameKind.numPlayers == 1) {\n'
                    '                GameStateUpdateFunc = RaceStateUpdate;\n'
                    '                GameStateDrawFunc = DefaultStateDraw;\n'
                    '            } else {\n'
                    '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                    '                GameStateDrawFunc = RaceStateDraw;\n'
                    '            }\n'
                    '            GameStateInitFunc = RaceStateInit;\n')],
 'local_fnptrs': [('            if (GameKind.numPlayers == 1) {\n'
                   '                GameStateUpdateFunc = RaceStateUpdate;\n'
                   '                GameStateDrawFunc = DefaultStateDraw;\n'
                   '            } else {\n'
                   '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                   '                GameStateDrawFunc = RaceStateDraw;\n'
                   '            }\n',
                   '            {\n'
                   '                void (*update)(void);\n'
                   '                void (*draw)(void);\n'
                   '                if (GameKind.numPlayers == 1) {\n'
                   '                    update = RaceStateUpdate;\n'
                   '                    draw = DefaultStateDraw;\n'
                   '                } else {\n'
                   '                    update = DefaultStateUpdate;\n'
                   '                    draw = RaceStateDraw;\n'
                   '                }\n'
                   '                GameStateUpdateFunc = update;\n'
                   '                GameStateDrawFunc = draw;\n'
                   '            }\n'),
                  ('            if (GameKind.numPlayers == 1) {\n'
                   '                GameStateUpdateFunc = RaceStateUpdate;\n'
                   '                GameStateDrawFunc = DefaultStateDraw;\n'
                   '            } else {\n'
                   '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                   '                GameStateDrawFunc = RaceStateDraw;\n'
                   '            }\n',
                   '            {\n'
                   '                void (*update)(void);\n'
                   '                void (*draw)(void);\n'
                   '                if (GameKind.numPlayers == 1) {\n'
                   '                    update = RaceStateUpdate;\n'
                   '                    draw = DefaultStateDraw;\n'
                   '                } else {\n'
                   '                    update = DefaultStateUpdate;\n'
                   '                    draw = RaceStateDraw;\n'
                   '                }\n'
                   '                GameStateUpdateFunc = update;\n'
                   '                GameStateDrawFunc = draw;\n'
                   '            }\n')],
 'voidptr': [('                GameStateDrawFunc = RaceStateDraw;\n'
              '            }\n'
              '            GameStateEndFunc = DefaultStateEnd;\n'
              '            CurrentGameState = NextGameState;\n'
              '            CurrentGameStateName = "RACE STATE";',
              '                *(void**)&GameStateDrawFunc = (void*)RaceStateDraw;\n'
              '            }\n'
              '            GameStateEndFunc = DefaultStateEnd;\n'
              '            CurrentGameState = NextGameState;\n'
              '            CurrentGameStateName = "RACE STATE";')],
 'bytes': [('                GameStateDrawFunc = RaceStateDraw;\n'
            '            }\n'
            '            GameStateEndFunc = DefaultStateEnd;\n'
            '            CurrentGameState = NextGameState;\n'
            '            CurrentGameStateName = "RACE STATE";',
            '                *(void (**)(void))((u8*)&GameStateDrawFunc + 0) = RaceStateDraw;\n'
            '            }\n'
            '            GameStateEndFunc = DefaultStateEnd;\n'
            '            CurrentGameState = NextGameState;\n'
            '            CurrentGameStateName = "RACE STATE";')],
 'idx0': [('                GameStateDrawFunc = RaceStateDraw;\n'
           '            }\n'
           '            GameStateEndFunc = DefaultStateEnd;\n'
           '            CurrentGameState = NextGameState;\n'
           '            CurrentGameStateName = "RACE STATE";',
           '                (&GameStateDrawFunc)[0] = RaceStateDraw;\n'
           '            }\n'
           '            GameStateEndFunc = DefaultStateEnd;\n'
           '            CurrentGameState = NextGameState;\n'
           '            CurrentGameStateName = "RACE STATE";')],
 'derefaddr': [('                GameStateDrawFunc = RaceStateDraw;\n'
                '            }\n'
                '            GameStateEndFunc = DefaultStateEnd;\n'
                '            CurrentGameState = NextGameState;\n'
                '            CurrentGameStateName = "RACE STATE";',
                '                *&GameStateDrawFunc = RaceStateDraw;\n'
                '            }\n'
                '            GameStateEndFunc = DefaultStateEnd;\n'
                '            CurrentGameState = NextGameState;\n'
                '            CurrentGameStateName = "RACE STATE";')],
 'rhscast': [('                GameStateDrawFunc = RaceStateDraw;\n'
              '            }\n'
              '            GameStateEndFunc = DefaultStateEnd;\n'
              '            CurrentGameState = NextGameState;\n'
              '            CurrentGameStateName = "RACE STATE";',
              '                GameStateDrawFunc = (void (*)(void))RaceStateDraw;\n'
              '            }\n'
              '            GameStateEndFunc = DefaultStateEnd;\n'
              '            CurrentGameState = NextGameState;\n'
              '            CurrentGameStateName = "RACE STATE";')],
 's32cast': [('                GameStateDrawFunc = RaceStateDraw;\n'
              '            }\n'
              '            GameStateEndFunc = DefaultStateEnd;\n'
              '            CurrentGameState = NextGameState;\n'
              '            CurrentGameStateName = "RACE STATE";',
              '                *(s32*)&GameStateDrawFunc = (s32)RaceStateDraw;\n'
              '            }\n'
              '            GameStateEndFunc = DefaultStateEnd;\n'
              '            CurrentGameState = NextGameState;\n'
              '            CurrentGameStateName = "RACE STATE";')],
 'ptrlocal': [('                GameStateDrawFunc = RaceStateDraw;\n'
               '            }\n'
               '            GameStateEndFunc = DefaultStateEnd;\n'
               '            CurrentGameState = NextGameState;\n'
               '            CurrentGameStateName = "RACE STATE";',
               '                { void (**p)(void) = &GameStateDrawFunc; *p = RaceStateDraw; }\n'
               '            }\n'
               '            GameStateEndFunc = DefaultStateEnd;\n'
               '            CurrentGameState = NextGameState;\n'
               '            CurrentGameStateName = "RACE STATE";')],
 'ptrlocal_cast': [('                GameStateDrawFunc = RaceStateDraw;\n'
                    '            }\n'
                    '            GameStateEndFunc = DefaultStateEnd;\n'
                    '            CurrentGameState = NextGameState;\n'
                    '            CurrentGameStateName = "RACE STATE";',
                    '                { void** p = (void**)&GameStateDrawFunc; *p = (void*)RaceStateDraw; }\n'
                    '            }\n'
                    '            GameStateEndFunc = DefaultStateEnd;\n'
                    '            CurrentGameState = NextGameState;\n'
                    '            CurrentGameStateName = "RACE STATE";')],
 'helper': [('void main(void) {\n',
             'static void SetFunc(void (**slot)(void), void (*f)(void)) {\n    *slot = f;\n}\n\nvoid main(void) {\n'),
            ('                GameStateDrawFunc = RaceStateDraw;\n'
             '            }\n'
             '            GameStateEndFunc = DefaultStateEnd;\n'
             '            CurrentGameState = NextGameState;\n'
             '            CurrentGameStateName = "RACE STATE";',
             '                SetFunc(&GameStateDrawFunc, RaceStateDraw);\n'
             '            }\n'
             '            GameStateEndFunc = DefaultStateEnd;\n'
             '            CurrentGameState = NextGameState;\n'
             '            CurrentGameStateName = "RACE STATE";')],
 'dowhile0': [('                GameStateDrawFunc = RaceStateDraw;\n'
               '            }\n'
               '            GameStateEndFunc = DefaultStateEnd;\n'
               '            CurrentGameState = NextGameState;\n'
               '            CurrentGameStateName = "RACE STATE";',
               '                do { GameStateDrawFunc = RaceStateDraw; } while (0);\n'
               '            }\n'
               '            GameStateEndFunc = DefaultStateEnd;\n'
               '            CurrentGameState = NextGameState;\n'
               '            CurrentGameStateName = "RACE STATE";')],
 'dowhile0brk': [('                GameStateDrawFunc = RaceStateDraw;\n'
                  '            }\n'
                  '            GameStateEndFunc = DefaultStateEnd;\n'
                  '            CurrentGameState = NextGameState;\n'
                  '            CurrentGameStateName = "RACE STATE";',
                  '                do { GameStateDrawFunc = RaceStateDraw; break; } while (0);\n'
                  '            }\n'
                  '            GameStateEndFunc = DefaultStateEnd;\n'
                  '            CurrentGameState = NextGameState;\n'
                  '            CurrentGameStateName = "RACE STATE";')],
 'gotoskip': [('                GameStateDrawFunc = RaceStateDraw;\n'
               '            }\n'
               '            GameStateEndFunc = DefaultStateEnd;\n'
               '            CurrentGameState = NextGameState;\n'
               '            CurrentGameStateName = "RACE STATE";',
               '                GameStateDrawFunc = RaceStateDraw;\n'
               '                goto skip;\n'
               '            }\n'
               '            skip:\n'
               '            GameStateEndFunc = DefaultStateEnd;\n'
               '            CurrentGameState = NextGameState;\n'
               '            CurrentGameStateName = "RACE STATE";')],
 'deadafter': [('                GameStateDrawFunc = RaceStateDraw;\n'
                '            }\n'
                '            GameStateEndFunc = DefaultStateEnd;\n'
                '            CurrentGameState = NextGameState;\n'
                '            CurrentGameStateName = "RACE STATE";',
                '                GameStateDrawFunc = RaceStateDraw;\n'
                '                goto skip;\n'
                '                GameStateDrawFunc = RaceStateDraw;\n'
                '            }\n'
                '            skip:\n'
                '            GameStateEndFunc = DefaultStateEnd;\n'
                '            CurrentGameState = NextGameState;\n'
                '            CurrentGameStateName = "RACE STATE";')],
 'local_straight': [('void main(void) {\n    BootInit();\n', 'void main(void) {\n    s32 state;\n\n    BootInit();\n'),
                    ('        switch (NextGameState) {\n',
                     '        state = NextGameState;\n        switch (state) {\n'),
                    ('        case WAVE_STATE:\n'
                     '            GameStateInitFunc = WaveBGInit;\n'
                     '            GameStateUpdateFunc = WaveBGUpdate;\n'
                     '            GameStateDrawFunc = WaveBGDraw;\n'
                     '            GameStateEndFunc = WaveBGEnd;\n'
                     '            CurrentGameState = NextGameState;\n',
                     '        case WAVE_STATE:\n'
                     '            GameStateInitFunc = WaveBGInit;\n'
                     '            GameStateUpdateFunc = WaveBGUpdate;\n'
                     '            GameStateDrawFunc = WaveBGDraw;\n'
                     '            GameStateEndFunc = WaveBGEnd;\n'
                     '            CurrentGameState = state;\n'),
                    ('        case MEMORY_CARD_STATE:\n'
                     '            GameStateInitFunc = MemCardInit;\n'
                     '            GameStateUpdateFunc = MemCardUpdate;\n'
                     '            GameStateDrawFunc = MemCardDraw;\n'
                     '            GameStateEndFunc = MemCardEnd;\n'
                     '            CurrentGameState = NextGameState;\n',
                     '        case MEMORY_CARD_STATE:\n'
                     '            GameStateInitFunc = MemCardInit;\n'
                     '            GameStateUpdateFunc = MemCardUpdate;\n'
                     '            GameStateDrawFunc = MemCardDraw;\n'
                     '            GameStateEndFunc = MemCardEnd;\n'
                     '            CurrentGameState = state;\n'),
                    ('        case INTRO_MOVIE_STATE:\n'
                     '            GameStateInitFunc = IntroMovieInit;\n'
                     '            GameStateUpdateFunc = IntroMovieUpdate;\n'
                     '            GameStateDrawFunc = IntroMovieDraw;\n'
                     '            GameStateEndFunc = IntroMovieEnd;\n'
                     '            CurrentGameState = NextGameState;\n',
                     '        case INTRO_MOVIE_STATE:\n'
                     '            GameStateInitFunc = IntroMovieInit;\n'
                     '            GameStateUpdateFunc = IntroMovieUpdate;\n'
                     '            GameStateDrawFunc = IntroMovieDraw;\n'
                     '            GameStateEndFunc = IntroMovieEnd;\n'
                     '            CurrentGameState = state;\n'),
                    ('        case MENU_STATE:\n'
                     '            GameStateInitFunc = InitCourseMenu;\n'
                     '            GameStateUpdateFunc = MenuUpdate;\n'
                     '            GameStateDrawFunc = MenuDraw;\n'
                     '            GameStateEndFunc = CourseMenuEnd;\n'
                     '            CurrentGameState = NextGameState;\n',
                     '        case MENU_STATE:\n'
                     '            GameStateInitFunc = InitCourseMenu;\n'
                     '            GameStateUpdateFunc = MenuUpdate;\n'
                     '            GameStateDrawFunc = MenuDraw;\n'
                     '            GameStateEndFunc = CourseMenuEnd;\n'
                     '            CurrentGameState = state;\n'),
                    ('        case TUTORIAL_STATE_MAYBE:\n'
                     '            GameStateInitFunc = RaceStateInit;\n'
                     '            GameStateUpdateFunc = RaceStateUpdate;\n'
                     '            GameStateDrawFunc = DefaultStateDraw;\n'
                     '            GameStateEndFunc = DefaultStateEnd;\n'
                     '            CurrentGameState = NextGameState;\n',
                     '        case TUTORIAL_STATE_MAYBE:\n'
                     '            GameStateInitFunc = RaceStateInit;\n'
                     '            GameStateUpdateFunc = RaceStateUpdate;\n'
                     '            GameStateDrawFunc = DefaultStateDraw;\n'
                     '            GameStateEndFunc = DefaultStateEnd;\n'
                     '            CurrentGameState = state;\n'),
                    ('        case RESULT_STATE:\n'
                     '            GameStateInitFunc = ResultStateInit;\n'
                     '            GameStateUpdateFunc = ResultStateUpdate;\n'
                     '            GameStateDrawFunc = ResultStateDraw;\n'
                     '            GameStateEndFunc = ResultStateEnd;\n'
                     '            CurrentGameState = NextGameState;\n',
                     '        case RESULT_STATE:\n'
                     '            GameStateInitFunc = ResultStateInit;\n'
                     '            GameStateUpdateFunc = ResultStateUpdate;\n'
                     '            GameStateDrawFunc = ResultStateDraw;\n'
                     '            GameStateEndFunc = ResultStateEnd;\n'
                     '            CurrentGameState = state;\n'),
                    ('        case OPENING_STATE:\n'
                     '            GameStateInitFunc = OpeningStateInit;\n'
                     '            GameStateUpdateFunc = OpeningStateUpdate;\n'
                     '            GameStateDrawFunc = OpeningStateDraw;\n'
                     '            GameStateEndFunc = OpeningStateEnd;\n'
                     '            CurrentGameState = NextGameState;\n',
                     '        case OPENING_STATE:\n'
                     '            GameStateInitFunc = OpeningStateInit;\n'
                     '            GameStateUpdateFunc = OpeningStateUpdate;\n'
                     '            GameStateDrawFunc = OpeningStateDraw;\n'
                     '            GameStateEndFunc = OpeningStateEnd;\n'
                     '            CurrentGameState = state;\n'),
                    ('        case DEMO_STATE:\n'
                     '            GameStateInitFunc = RaceStateInit;\n'
                     '            GameStateUpdateFunc = RaceStateUpdate;\n'
                     '            GameStateDrawFunc = DefaultStateDraw;\n'
                     '            GameStateEndFunc = DefaultStateEnd;\n'
                     '            CurrentGameState = NextGameState;\n',
                     '        case DEMO_STATE:\n'
                     '            GameStateInitFunc = RaceStateInit;\n'
                     '            GameStateUpdateFunc = RaceStateUpdate;\n'
                     '            GameStateDrawFunc = DefaultStateDraw;\n'
                     '            GameStateEndFunc = DefaultStateEnd;\n'
                     '            CurrentGameState = state;\n'),
                    ('        case REWARD_STATE:\n'
                     '            GameStateInitFunc = RewardStateInit;\n'
                     '            GameStateUpdateFunc = RewardStateUpdate;\n'
                     '            GameStateDrawFunc = RewardStateDraw;\n'
                     '            GameStateEndFunc = RewardStateEnd;\n'
                     '            CurrentGameState = NextGameState;\n',
                     '        case REWARD_STATE:\n'
                     '            GameStateInitFunc = RewardStateInit;\n'
                     '            GameStateUpdateFunc = RewardStateUpdate;\n'
                     '            GameStateDrawFunc = RewardStateDraw;\n'
                     '            GameStateEndFunc = RewardStateEnd;\n'
                     '            CurrentGameState = state;\n'),
                    ('        case CREDITS_STATE:\n'
                     '            GameStateInitFunc = CreditsStateInit;\n'
                     '            GameStateUpdateFunc = CreditsStateUpdate;\n'
                     '            GameStateDrawFunc = CreditsStateDraw;\n'
                     '            GameStateEndFunc = CreditsStateEnd;\n'
                     '            CurrentGameState = NextGameState;\n',
                     '        case CREDITS_STATE:\n'
                     '            GameStateInitFunc = CreditsStateInit;\n'
                     '            GameStateUpdateFunc = CreditsStateUpdate;\n'
                     '            GameStateDrawFunc = CreditsStateDraw;\n'
                     '            GameStateEndFunc = CreditsStateEnd;\n'
                     '            CurrentGameState = state;\n'),
                    ('        case CREDITS2_STATE:\n'
                     '            GameStateInitFunc = CreditsStateInit;\n'
                     '            GameStateUpdateFunc = CreditsStateUpdate;\n'
                     '            GameStateDrawFunc = CreditsStateDraw;\n'
                     '            GameStateEndFunc = CreditsStateEnd;\n'
                     '            CurrentGameState = NextGameState;\n',
                     '        case CREDITS2_STATE:\n'
                     '            GameStateInitFunc = CreditsStateInit;\n'
                     '            GameStateUpdateFunc = CreditsStateUpdate;\n'
                     '            GameStateDrawFunc = CreditsStateDraw;\n'
                     '            GameStateEndFunc = CreditsStateEnd;\n'
                     '            CurrentGameState = state;\n'),
                    ('        case PASSWORD_STATE:\n'
                     '            GameStateInitFunc = PasswordEntryInit;\n'
                     '            GameStateUpdateFunc = PasswordEntryUpdate;\n'
                     '            GameStateDrawFunc = PasswordEntryDraw;\n'
                     '            GameStateEndFunc = PasswordEntryEnd;\n'
                     '            CurrentGameState = NextGameState;\n',
                     '        case PASSWORD_STATE:\n'
                     '            GameStateInitFunc = PasswordEntryInit;\n'
                     '            GameStateUpdateFunc = PasswordEntryUpdate;\n'
                     '            GameStateDrawFunc = PasswordEntryDraw;\n'
                     '            GameStateEndFunc = PasswordEntryEnd;\n'
                     '            CurrentGameState = state;\n')],
 'cseoff_local_straight': [('void main(void) {\n    BootInit();\n',
                            '#pragma opt_common_subs off\nvoid main(void) {\n    BootInit();\n'),
                           ('void RunGameState(void) {\n',
                            '#pragma opt_common_subs reset\n\nvoid RunGameState(void) {\n'),
                           ('void main(void) {\n    BootInit();\n',
                            'void main(void) {\n    s32 state;\n\n    BootInit();\n'),
                           ('        switch (NextGameState) {\n',
                            '        state = NextGameState;\n        switch (state) {\n'),
                           ('        case WAVE_STATE:\n'
                            '            GameStateInitFunc = WaveBGInit;\n'
                            '            GameStateUpdateFunc = WaveBGUpdate;\n'
                            '            GameStateDrawFunc = WaveBGDraw;\n'
                            '            GameStateEndFunc = WaveBGEnd;\n'
                            '            CurrentGameState = NextGameState;\n',
                            '        case WAVE_STATE:\n'
                            '            GameStateInitFunc = WaveBGInit;\n'
                            '            GameStateUpdateFunc = WaveBGUpdate;\n'
                            '            GameStateDrawFunc = WaveBGDraw;\n'
                            '            GameStateEndFunc = WaveBGEnd;\n'
                            '            CurrentGameState = state;\n'),
                           ('        case MEMORY_CARD_STATE:\n'
                            '            GameStateInitFunc = MemCardInit;\n'
                            '            GameStateUpdateFunc = MemCardUpdate;\n'
                            '            GameStateDrawFunc = MemCardDraw;\n'
                            '            GameStateEndFunc = MemCardEnd;\n'
                            '            CurrentGameState = NextGameState;\n',
                            '        case MEMORY_CARD_STATE:\n'
                            '            GameStateInitFunc = MemCardInit;\n'
                            '            GameStateUpdateFunc = MemCardUpdate;\n'
                            '            GameStateDrawFunc = MemCardDraw;\n'
                            '            GameStateEndFunc = MemCardEnd;\n'
                            '            CurrentGameState = state;\n'),
                           ('        case INTRO_MOVIE_STATE:\n'
                            '            GameStateInitFunc = IntroMovieInit;\n'
                            '            GameStateUpdateFunc = IntroMovieUpdate;\n'
                            '            GameStateDrawFunc = IntroMovieDraw;\n'
                            '            GameStateEndFunc = IntroMovieEnd;\n'
                            '            CurrentGameState = NextGameState;\n',
                            '        case INTRO_MOVIE_STATE:\n'
                            '            GameStateInitFunc = IntroMovieInit;\n'
                            '            GameStateUpdateFunc = IntroMovieUpdate;\n'
                            '            GameStateDrawFunc = IntroMovieDraw;\n'
                            '            GameStateEndFunc = IntroMovieEnd;\n'
                            '            CurrentGameState = state;\n'),
                           ('        case MENU_STATE:\n'
                            '            GameStateInitFunc = InitCourseMenu;\n'
                            '            GameStateUpdateFunc = MenuUpdate;\n'
                            '            GameStateDrawFunc = MenuDraw;\n'
                            '            GameStateEndFunc = CourseMenuEnd;\n'
                            '            CurrentGameState = NextGameState;\n',
                            '        case MENU_STATE:\n'
                            '            GameStateInitFunc = InitCourseMenu;\n'
                            '            GameStateUpdateFunc = MenuUpdate;\n'
                            '            GameStateDrawFunc = MenuDraw;\n'
                            '            GameStateEndFunc = CourseMenuEnd;\n'
                            '            CurrentGameState = state;\n'),
                           ('        case TUTORIAL_STATE_MAYBE:\n'
                            '            GameStateInitFunc = RaceStateInit;\n'
                            '            GameStateUpdateFunc = RaceStateUpdate;\n'
                            '            GameStateDrawFunc = DefaultStateDraw;\n'
                            '            GameStateEndFunc = DefaultStateEnd;\n'
                            '            CurrentGameState = NextGameState;\n',
                            '        case TUTORIAL_STATE_MAYBE:\n'
                            '            GameStateInitFunc = RaceStateInit;\n'
                            '            GameStateUpdateFunc = RaceStateUpdate;\n'
                            '            GameStateDrawFunc = DefaultStateDraw;\n'
                            '            GameStateEndFunc = DefaultStateEnd;\n'
                            '            CurrentGameState = state;\n'),
                           ('        case RESULT_STATE:\n'
                            '            GameStateInitFunc = ResultStateInit;\n'
                            '            GameStateUpdateFunc = ResultStateUpdate;\n'
                            '            GameStateDrawFunc = ResultStateDraw;\n'
                            '            GameStateEndFunc = ResultStateEnd;\n'
                            '            CurrentGameState = NextGameState;\n',
                            '        case RESULT_STATE:\n'
                            '            GameStateInitFunc = ResultStateInit;\n'
                            '            GameStateUpdateFunc = ResultStateUpdate;\n'
                            '            GameStateDrawFunc = ResultStateDraw;\n'
                            '            GameStateEndFunc = ResultStateEnd;\n'
                            '            CurrentGameState = state;\n'),
                           ('        case OPENING_STATE:\n'
                            '            GameStateInitFunc = OpeningStateInit;\n'
                            '            GameStateUpdateFunc = OpeningStateUpdate;\n'
                            '            GameStateDrawFunc = OpeningStateDraw;\n'
                            '            GameStateEndFunc = OpeningStateEnd;\n'
                            '            CurrentGameState = NextGameState;\n',
                            '        case OPENING_STATE:\n'
                            '            GameStateInitFunc = OpeningStateInit;\n'
                            '            GameStateUpdateFunc = OpeningStateUpdate;\n'
                            '            GameStateDrawFunc = OpeningStateDraw;\n'
                            '            GameStateEndFunc = OpeningStateEnd;\n'
                            '            CurrentGameState = state;\n'),
                           ('        case DEMO_STATE:\n'
                            '            GameStateInitFunc = RaceStateInit;\n'
                            '            GameStateUpdateFunc = RaceStateUpdate;\n'
                            '            GameStateDrawFunc = DefaultStateDraw;\n'
                            '            GameStateEndFunc = DefaultStateEnd;\n'
                            '            CurrentGameState = NextGameState;\n',
                            '        case DEMO_STATE:\n'
                            '            GameStateInitFunc = RaceStateInit;\n'
                            '            GameStateUpdateFunc = RaceStateUpdate;\n'
                            '            GameStateDrawFunc = DefaultStateDraw;\n'
                            '            GameStateEndFunc = DefaultStateEnd;\n'
                            '            CurrentGameState = state;\n'),
                           ('        case REWARD_STATE:\n'
                            '            GameStateInitFunc = RewardStateInit;\n'
                            '            GameStateUpdateFunc = RewardStateUpdate;\n'
                            '            GameStateDrawFunc = RewardStateDraw;\n'
                            '            GameStateEndFunc = RewardStateEnd;\n'
                            '            CurrentGameState = NextGameState;\n',
                            '        case REWARD_STATE:\n'
                            '            GameStateInitFunc = RewardStateInit;\n'
                            '            GameStateUpdateFunc = RewardStateUpdate;\n'
                            '            GameStateDrawFunc = RewardStateDraw;\n'
                            '            GameStateEndFunc = RewardStateEnd;\n'
                            '            CurrentGameState = state;\n'),
                           ('        case CREDITS_STATE:\n'
                            '            GameStateInitFunc = CreditsStateInit;\n'
                            '            GameStateUpdateFunc = CreditsStateUpdate;\n'
                            '            GameStateDrawFunc = CreditsStateDraw;\n'
                            '            GameStateEndFunc = CreditsStateEnd;\n'
                            '            CurrentGameState = NextGameState;\n',
                            '        case CREDITS_STATE:\n'
                            '            GameStateInitFunc = CreditsStateInit;\n'
                            '            GameStateUpdateFunc = CreditsStateUpdate;\n'
                            '            GameStateDrawFunc = CreditsStateDraw;\n'
                            '            GameStateEndFunc = CreditsStateEnd;\n'
                            '            CurrentGameState = state;\n'),
                           ('        case CREDITS2_STATE:\n'
                            '            GameStateInitFunc = CreditsStateInit;\n'
                            '            GameStateUpdateFunc = CreditsStateUpdate;\n'
                            '            GameStateDrawFunc = CreditsStateDraw;\n'
                            '            GameStateEndFunc = CreditsStateEnd;\n'
                            '            CurrentGameState = NextGameState;\n',
                            '        case CREDITS2_STATE:\n'
                            '            GameStateInitFunc = CreditsStateInit;\n'
                            '            GameStateUpdateFunc = CreditsStateUpdate;\n'
                            '            GameStateDrawFunc = CreditsStateDraw;\n'
                            '            GameStateEndFunc = CreditsStateEnd;\n'
                            '            CurrentGameState = state;\n'),
                           ('        case PASSWORD_STATE:\n'
                            '            GameStateInitFunc = PasswordEntryInit;\n'
                            '            GameStateUpdateFunc = PasswordEntryUpdate;\n'
                            '            GameStateDrawFunc = PasswordEntryDraw;\n'
                            '            GameStateEndFunc = PasswordEntryEnd;\n'
                            '            CurrentGameState = NextGameState;\n',
                            '        case PASSWORD_STATE:\n'
                            '            GameStateInitFunc = PasswordEntryInit;\n'
                            '            GameStateUpdateFunc = PasswordEntryUpdate;\n'
                            '            GameStateDrawFunc = PasswordEntryDraw;\n'
                            '            GameStateEndFunc = PasswordEntryEnd;\n'
                            '            CurrentGameState = state;\n')],
 'u32local_switch': [('void main(void) {\n    BootInit();\n', 'void main(void) {\n    u32 state;\n\n    BootInit();\n'),
                     ('        switch (NextGameState) {\n',
                      '        state = NextGameState;\n        switch (state) {\n')],
 'enumlocal_switch': [('void main(void) {\n    BootInit();\n',
                       'void main(void) {\n    GameState state;\n\n    BootInit();\n'),
                      ('        switch (NextGameState) {\n',
                       '        state = NextGameState;\n        switch (state) {\n')],
 'cast_u32_switch': [('        switch (NextGameState) {\n', '        switch ((u32)NextGameState) {\n')],
 'cast_enum_switch': [('        switch (NextGameState) {\n', '        switch ((GameState)NextGameState) {\n')],
 'block_extern': [('            CurrentGameState = NextGameState;\n            CurrentGameStateName = "RACE STATE";\n',
                   '            {\n'
                   '                extern s32 NextGameState;\n'
                   '                CurrentGameState = NextGameState;\n'
                   '            }\n'
                   '            CurrentGameStateName = "RACE STATE";\n')],
 'castlvalue': [('                GameStateDrawFunc = RaceStateDraw;\n'
                 '            }\n'
                 '            GameStateEndFunc = DefaultStateEnd;\n'
                 '            CurrentGameState = NextGameState;\n'
                 '            CurrentGameStateName = "RACE STATE";',
                 '                (void*)GameStateDrawFunc = (void*)RaceStateDraw;\n'
                 '            }\n'
                 '            GameStateEndFunc = DefaultStateEnd;\n'
                 '            CurrentGameState = NextGameState;\n'
                 '            CurrentGameStateName = "RACE STATE";')],
 'cur_in': [('            if (GameKind.numPlayers == 1) {\n'
             '                GameStateUpdateFunc = RaceStateUpdate;\n'
             '                GameStateDrawFunc = DefaultStateDraw;\n'
             '            } else {\n'
             '                GameStateUpdateFunc = DefaultStateUpdate;\n'
             '                GameStateDrawFunc = RaceStateDraw;\n'
             '            }\n'
             '            GameStateEndFunc = DefaultStateEnd;\n'
             '            CurrentGameState = NextGameState;\n'
             '            CurrentGameStateName = "RACE STATE";\n'
             '            RunGameState();\n'
             '            break;\n',
             '            if (GameKind.numPlayers == 1) {\n'
             '                GameStateUpdateFunc = RaceStateUpdate;\n'
             '                GameStateDrawFunc = DefaultStateDraw;\n'
             '                CurrentGameState = NextGameState;\n'
             '            } else {\n'
             '                GameStateUpdateFunc = DefaultStateUpdate;\n'
             '                GameStateDrawFunc = RaceStateDraw;\n'
             '                CurrentGameState = NextGameState;\n'
             '            }\n'
             '            GameStateEndFunc = DefaultStateEnd;\n'
             '            CurrentGameStateName = "RACE STATE";\n'
             '            RunGameState();\n'
             '            break;\n')],
 'tail_in': [('            if (GameKind.numPlayers == 1) {\n'
              '                GameStateUpdateFunc = RaceStateUpdate;\n'
              '                GameStateDrawFunc = DefaultStateDraw;\n'
              '            } else {\n'
              '                GameStateUpdateFunc = DefaultStateUpdate;\n'
              '                GameStateDrawFunc = RaceStateDraw;\n'
              '            }\n'
              '            GameStateEndFunc = DefaultStateEnd;\n'
              '            CurrentGameState = NextGameState;\n'
              '            CurrentGameStateName = "RACE STATE";\n'
              '            RunGameState();\n'
              '            break;\n',
              '            if (GameKind.numPlayers == 1) {\n'
              '                GameStateUpdateFunc = RaceStateUpdate;\n'
              '                GameStateDrawFunc = DefaultStateDraw;\n'
              '                GameStateEndFunc = DefaultStateEnd;\n'
              '                CurrentGameState = NextGameState;\n'
              '                CurrentGameStateName = "RACE STATE";\n'
              '                RunGameState();\n'
              '            } else {\n'
              '                GameStateUpdateFunc = DefaultStateUpdate;\n'
              '                GameStateDrawFunc = RaceStateDraw;\n'
              '                GameStateEndFunc = DefaultStateEnd;\n'
              '                CurrentGameState = NextGameState;\n'
              '                CurrentGameStateName = "RACE STATE";\n'
              '                RunGameState();\n'
              '            }\n'
              '            break;\n')],
 'if0_report': [('            GameStateEndFunc = DefaultStateEnd;\n'
                 '            CurrentGameState = NextGameState;\n'
                 '            CurrentGameStateName = "RACE STATE";\n',
                 '            if (0) {\n'
                 '                OSReport("race\\n");\n'
                 '            }\n'
                 '            GameStateEndFunc = DefaultStateEnd;\n'
                 '            CurrentGameState = NextGameState;\n'
                 '            CurrentGameStateName = "RACE STATE";\n')],
 'static_const': [('void main(void) {\n', 'static const BOOL DebugMain = FALSE;\n\nvoid main(void) {\n'),
                  ('            GameStateEndFunc = DefaultStateEnd;\n'
                   '            CurrentGameState = NextGameState;\n'
                   '            CurrentGameStateName = "RACE STATE";\n',
                   '            if (DebugMain) {\n'
                   '                OSReport("race\\n");\n'
                   '            }\n'
                   '            GameStateEndFunc = DefaultStateEnd;\n'
                   '            CurrentGameState = NextGameState;\n'
                   '            CurrentGameStateName = "RACE STATE";\n')],
 'while0': [('            GameStateEndFunc = DefaultStateEnd;\n'
             '            CurrentGameState = NextGameState;\n'
             '            CurrentGameStateName = "RACE STATE";\n',
             '            while (0) {\n'
             '                OSReport("race\\n");\n'
             '            }\n'
             '            GameStateEndFunc = DefaultStateEnd;\n'
             '            CurrentGameState = NextGameState;\n'
             '            CurrentGameStateName = "RACE STATE";\n')],
 'const_local': [('void main(void) {\n    BootInit();\n',
                  'void main(void) {\n    const BOOL debug = FALSE;\n\n    BootInit();\n'),
                 ('            GameStateEndFunc = DefaultStateEnd;\n'
                  '            CurrentGameState = NextGameState;\n'
                  '            CurrentGameStateName = "RACE STATE";\n',
                  '            if (debug) {\n'
                  '                OSReport("race\\n");\n'
                  '            }\n'
                  '            GameStateEndFunc = DefaultStateEnd;\n'
                  '            CurrentGameState = NextGameState;\n'
                  '            CurrentGameStateName = "RACE STATE";\n')],
 'loop_if': [('void main(void) {\n    BootInit();\n', 'void main(void) {\n    s32 i;\n\n    BootInit();\n'),
             ('            if (GameKind.numPlayers == 1) {\n'
              '                GameStateUpdateFunc = RaceStateUpdate;\n'
              '                GameStateDrawFunc = DefaultStateDraw;\n'
              '            } else {\n'
              '                GameStateUpdateFunc = DefaultStateUpdate;\n'
              '                GameStateDrawFunc = RaceStateDraw;\n'
              '            }\n'
              '            GameStateEndFunc = DefaultStateEnd;\n'
              '            CurrentGameState = NextGameState;\n'
              '            CurrentGameStateName = "RACE STATE";\n',
              '            for (i = 0; i < 1; i++) {\n'
              '                if (GameKind.numPlayers == 1) {\n'
              '                    GameStateUpdateFunc = RaceStateUpdate;\n'
              '                    GameStateDrawFunc = DefaultStateDraw;\n'
              '                } else {\n'
              '                    GameStateUpdateFunc = DefaultStateUpdate;\n'
              '                    GameStateDrawFunc = RaceStateDraw;\n'
              '                }\n'
              '            }\n'
              '            GameStateEndFunc = DefaultStateEnd;\n'
              '            CurrentGameState = NextGameState;\n'
              '            CurrentGameStateName = "RACE STATE";\n')],
 'fnnull': [('            GameStateEndFunc = DefaultStateEnd;\n'
             '            CurrentGameState = NextGameState;\n'
             '            CurrentGameStateName = "RACE STATE";\n',
             '            if (RaceStateDraw == NULL) {\n'
             '                OSReport("x\\n");\n'
             '            }\n'
             '            GameStateEndFunc = DefaultStateEnd;\n'
             '            CurrentGameState = NextGameState;\n'
             '            CurrentGameStateName = "RACE STATE";\n')],
 'globaloptoff_local_straight': [('void main(void) {\n    BootInit();\n',
                                  '#pragma global_optimizer off\nvoid main(void) {\n    BootInit();\n'),
                                 ('void RunGameState(void) {\n',
                                  '#pragma global_optimizer reset\n\nvoid RunGameState(void) {\n'),
                                 ('void main(void) {\n    BootInit();\n',
                                  'void main(void) {\n    s32 state;\n\n    BootInit();\n'),
                                 ('        switch (NextGameState) {\n',
                                  '        state = NextGameState;\n        switch (state) {\n'),
                                 ('        case WAVE_STATE:\n'
                                  '            GameStateInitFunc = WaveBGInit;\n'
                                  '            GameStateUpdateFunc = WaveBGUpdate;\n'
                                  '            GameStateDrawFunc = WaveBGDraw;\n'
                                  '            GameStateEndFunc = WaveBGEnd;\n'
                                  '            CurrentGameState = NextGameState;\n',
                                  '        case WAVE_STATE:\n'
                                  '            GameStateInitFunc = WaveBGInit;\n'
                                  '            GameStateUpdateFunc = WaveBGUpdate;\n'
                                  '            GameStateDrawFunc = WaveBGDraw;\n'
                                  '            GameStateEndFunc = WaveBGEnd;\n'
                                  '            CurrentGameState = state;\n'),
                                 ('        case MEMORY_CARD_STATE:\n'
                                  '            GameStateInitFunc = MemCardInit;\n'
                                  '            GameStateUpdateFunc = MemCardUpdate;\n'
                                  '            GameStateDrawFunc = MemCardDraw;\n'
                                  '            GameStateEndFunc = MemCardEnd;\n'
                                  '            CurrentGameState = NextGameState;\n',
                                  '        case MEMORY_CARD_STATE:\n'
                                  '            GameStateInitFunc = MemCardInit;\n'
                                  '            GameStateUpdateFunc = MemCardUpdate;\n'
                                  '            GameStateDrawFunc = MemCardDraw;\n'
                                  '            GameStateEndFunc = MemCardEnd;\n'
                                  '            CurrentGameState = state;\n'),
                                 ('        case INTRO_MOVIE_STATE:\n'
                                  '            GameStateInitFunc = IntroMovieInit;\n'
                                  '            GameStateUpdateFunc = IntroMovieUpdate;\n'
                                  '            GameStateDrawFunc = IntroMovieDraw;\n'
                                  '            GameStateEndFunc = IntroMovieEnd;\n'
                                  '            CurrentGameState = NextGameState;\n',
                                  '        case INTRO_MOVIE_STATE:\n'
                                  '            GameStateInitFunc = IntroMovieInit;\n'
                                  '            GameStateUpdateFunc = IntroMovieUpdate;\n'
                                  '            GameStateDrawFunc = IntroMovieDraw;\n'
                                  '            GameStateEndFunc = IntroMovieEnd;\n'
                                  '            CurrentGameState = state;\n'),
                                 ('        case MENU_STATE:\n'
                                  '            GameStateInitFunc = InitCourseMenu;\n'
                                  '            GameStateUpdateFunc = MenuUpdate;\n'
                                  '            GameStateDrawFunc = MenuDraw;\n'
                                  '            GameStateEndFunc = CourseMenuEnd;\n'
                                  '            CurrentGameState = NextGameState;\n',
                                  '        case MENU_STATE:\n'
                                  '            GameStateInitFunc = InitCourseMenu;\n'
                                  '            GameStateUpdateFunc = MenuUpdate;\n'
                                  '            GameStateDrawFunc = MenuDraw;\n'
                                  '            GameStateEndFunc = CourseMenuEnd;\n'
                                  '            CurrentGameState = state;\n'),
                                 ('        case TUTORIAL_STATE_MAYBE:\n'
                                  '            GameStateInitFunc = RaceStateInit;\n'
                                  '            GameStateUpdateFunc = RaceStateUpdate;\n'
                                  '            GameStateDrawFunc = DefaultStateDraw;\n'
                                  '            GameStateEndFunc = DefaultStateEnd;\n'
                                  '            CurrentGameState = NextGameState;\n',
                                  '        case TUTORIAL_STATE_MAYBE:\n'
                                  '            GameStateInitFunc = RaceStateInit;\n'
                                  '            GameStateUpdateFunc = RaceStateUpdate;\n'
                                  '            GameStateDrawFunc = DefaultStateDraw;\n'
                                  '            GameStateEndFunc = DefaultStateEnd;\n'
                                  '            CurrentGameState = state;\n'),
                                 ('        case RESULT_STATE:\n'
                                  '            GameStateInitFunc = ResultStateInit;\n'
                                  '            GameStateUpdateFunc = ResultStateUpdate;\n'
                                  '            GameStateDrawFunc = ResultStateDraw;\n'
                                  '            GameStateEndFunc = ResultStateEnd;\n'
                                  '            CurrentGameState = NextGameState;\n',
                                  '        case RESULT_STATE:\n'
                                  '            GameStateInitFunc = ResultStateInit;\n'
                                  '            GameStateUpdateFunc = ResultStateUpdate;\n'
                                  '            GameStateDrawFunc = ResultStateDraw;\n'
                                  '            GameStateEndFunc = ResultStateEnd;\n'
                                  '            CurrentGameState = state;\n'),
                                 ('        case OPENING_STATE:\n'
                                  '            GameStateInitFunc = OpeningStateInit;\n'
                                  '            GameStateUpdateFunc = OpeningStateUpdate;\n'
                                  '            GameStateDrawFunc = OpeningStateDraw;\n'
                                  '            GameStateEndFunc = OpeningStateEnd;\n'
                                  '            CurrentGameState = NextGameState;\n',
                                  '        case OPENING_STATE:\n'
                                  '            GameStateInitFunc = OpeningStateInit;\n'
                                  '            GameStateUpdateFunc = OpeningStateUpdate;\n'
                                  '            GameStateDrawFunc = OpeningStateDraw;\n'
                                  '            GameStateEndFunc = OpeningStateEnd;\n'
                                  '            CurrentGameState = state;\n'),
                                 ('        case DEMO_STATE:\n'
                                  '            GameStateInitFunc = RaceStateInit;\n'
                                  '            GameStateUpdateFunc = RaceStateUpdate;\n'
                                  '            GameStateDrawFunc = DefaultStateDraw;\n'
                                  '            GameStateEndFunc = DefaultStateEnd;\n'
                                  '            CurrentGameState = NextGameState;\n',
                                  '        case DEMO_STATE:\n'
                                  '            GameStateInitFunc = RaceStateInit;\n'
                                  '            GameStateUpdateFunc = RaceStateUpdate;\n'
                                  '            GameStateDrawFunc = DefaultStateDraw;\n'
                                  '            GameStateEndFunc = DefaultStateEnd;\n'
                                  '            CurrentGameState = state;\n'),
                                 ('        case REWARD_STATE:\n'
                                  '            GameStateInitFunc = RewardStateInit;\n'
                                  '            GameStateUpdateFunc = RewardStateUpdate;\n'
                                  '            GameStateDrawFunc = RewardStateDraw;\n'
                                  '            GameStateEndFunc = RewardStateEnd;\n'
                                  '            CurrentGameState = NextGameState;\n',
                                  '        case REWARD_STATE:\n'
                                  '            GameStateInitFunc = RewardStateInit;\n'
                                  '            GameStateUpdateFunc = RewardStateUpdate;\n'
                                  '            GameStateDrawFunc = RewardStateDraw;\n'
                                  '            GameStateEndFunc = RewardStateEnd;\n'
                                  '            CurrentGameState = state;\n'),
                                 ('        case CREDITS_STATE:\n'
                                  '            GameStateInitFunc = CreditsStateInit;\n'
                                  '            GameStateUpdateFunc = CreditsStateUpdate;\n'
                                  '            GameStateDrawFunc = CreditsStateDraw;\n'
                                  '            GameStateEndFunc = CreditsStateEnd;\n'
                                  '            CurrentGameState = NextGameState;\n',
                                  '        case CREDITS_STATE:\n'
                                  '            GameStateInitFunc = CreditsStateInit;\n'
                                  '            GameStateUpdateFunc = CreditsStateUpdate;\n'
                                  '            GameStateDrawFunc = CreditsStateDraw;\n'
                                  '            GameStateEndFunc = CreditsStateEnd;\n'
                                  '            CurrentGameState = state;\n'),
                                 ('        case CREDITS2_STATE:\n'
                                  '            GameStateInitFunc = CreditsStateInit;\n'
                                  '            GameStateUpdateFunc = CreditsStateUpdate;\n'
                                  '            GameStateDrawFunc = CreditsStateDraw;\n'
                                  '            GameStateEndFunc = CreditsStateEnd;\n'
                                  '            CurrentGameState = NextGameState;\n',
                                  '        case CREDITS2_STATE:\n'
                                  '            GameStateInitFunc = CreditsStateInit;\n'
                                  '            GameStateUpdateFunc = CreditsStateUpdate;\n'
                                  '            GameStateDrawFunc = CreditsStateDraw;\n'
                                  '            GameStateEndFunc = CreditsStateEnd;\n'
                                  '            CurrentGameState = state;\n'),
                                 ('        case PASSWORD_STATE:\n'
                                  '            GameStateInitFunc = PasswordEntryInit;\n'
                                  '            GameStateUpdateFunc = PasswordEntryUpdate;\n'
                                  '            GameStateDrawFunc = PasswordEntryDraw;\n'
                                  '            GameStateEndFunc = PasswordEntryEnd;\n'
                                  '            CurrentGameState = NextGameState;\n',
                                  '        case PASSWORD_STATE:\n'
                                  '            GameStateInitFunc = PasswordEntryInit;\n'
                                  '            GameStateUpdateFunc = PasswordEntryUpdate;\n'
                                  '            GameStateDrawFunc = PasswordEntryDraw;\n'
                                  '            GameStateEndFunc = PasswordEntryEnd;\n'
                                  '            CurrentGameState = state;\n')],
 'c_u32': [('            GameStateEndFunc = DefaultStateEnd;\n'
            '            CurrentGameState = NextGameState;\n'
            '            CurrentGameStateName = "RACE STATE";',
            '            GameStateEndFunc = DefaultStateEnd;\n'
            '            CurrentGameState = (u32)NextGameState;\n'
            '            CurrentGameStateName = "RACE STATE";'),
           ('            GameStateEndFunc = DefaultStateEnd;\n'
            '            CurrentGameState = NextGameState;\n'
            '            CurrentGameStateName = "REPLAY STATE";',
            '            GameStateEndFunc = DefaultStateEnd;\n'
            '            CurrentGameState = (u32)NextGameState;\n'
            '            CurrentGameStateName = "REPLAY STATE";')],
 'c_enum': [('            GameStateEndFunc = DefaultStateEnd;\n'
             '            CurrentGameState = NextGameState;\n'
             '            CurrentGameStateName = "RACE STATE";',
             '            GameStateEndFunc = DefaultStateEnd;\n'
             '            CurrentGameState = (GameState)NextGameState;\n'
             '            CurrentGameStateName = "RACE STATE";'),
            ('            GameStateEndFunc = DefaultStateEnd;\n'
             '            CurrentGameState = NextGameState;\n'
             '            CurrentGameStateName = "REPLAY STATE";',
             '            GameStateEndFunc = DefaultStateEnd;\n'
             '            CurrentGameState = (GameState)NextGameState;\n'
             '            CurrentGameStateName = "REPLAY STATE";')],
 'c_int': [('            GameStateEndFunc = DefaultStateEnd;\n'
            '            CurrentGameState = NextGameState;\n'
            '            CurrentGameStateName = "RACE STATE";',
            '            GameStateEndFunc = DefaultStateEnd;\n'
            '            CurrentGameState = (int)NextGameState;\n'
            '            CurrentGameStateName = "RACE STATE";'),
           ('            GameStateEndFunc = DefaultStateEnd;\n'
            '            CurrentGameState = NextGameState;\n'
            '            CurrentGameStateName = "REPLAY STATE";',
            '            GameStateEndFunc = DefaultStateEnd;\n'
            '            CurrentGameState = (int)NextGameState;\n'
            '            CurrentGameStateName = "REPLAY STATE";')],
 'c_long': [('            GameStateEndFunc = DefaultStateEnd;\n'
             '            CurrentGameState = NextGameState;\n'
             '            CurrentGameStateName = "RACE STATE";',
             '            GameStateEndFunc = DefaultStateEnd;\n'
             '            CurrentGameState = (long)NextGameState;\n'
             '            CurrentGameStateName = "RACE STATE";'),
            ('            GameStateEndFunc = DefaultStateEnd;\n'
             '            CurrentGameState = NextGameState;\n'
             '            CurrentGameStateName = "REPLAY STATE";',
             '            GameStateEndFunc = DefaultStateEnd;\n'
             '            CurrentGameState = (long)NextGameState;\n'
             '            CurrentGameStateName = "REPLAY STATE";')],
 'c_ulong': [('            GameStateEndFunc = DefaultStateEnd;\n'
              '            CurrentGameState = NextGameState;\n'
              '            CurrentGameStateName = "RACE STATE";',
              '            GameStateEndFunc = DefaultStateEnd;\n'
              '            CurrentGameState = (unsigned long)NextGameState;\n'
              '            CurrentGameStateName = "RACE STATE";'),
             ('            GameStateEndFunc = DefaultStateEnd;\n'
              '            CurrentGameState = NextGameState;\n'
              '            CurrentGameStateName = "REPLAY STATE";',
              '            GameStateEndFunc = DefaultStateEnd;\n'
              '            CurrentGameState = (unsigned long)NextGameState;\n'
              '            CurrentGameStateName = "REPLAY STATE";')],
 'l_for1': [('            if (GameKind.numPlayers == 1) {\n'
             '                GameStateUpdateFunc = RaceStateUpdate;\n'
             '                GameStateDrawFunc = DefaultStateDraw;\n'
             '            } else {\n'
             '                GameStateUpdateFunc = DefaultStateUpdate;\n'
             '                GameStateDrawFunc = RaceStateDraw;\n'
             '            }\n',
             '            { s32 i; for (i = 0; i < 1; i++) {\n'
             '            if (GameKind.numPlayers == 1) {\n'
             '                GameStateUpdateFunc = RaceStateUpdate;\n'
             '                GameStateDrawFunc = DefaultStateDraw;\n'
             '            } else {\n'
             '                GameStateUpdateFunc = DefaultStateUpdate;\n'
             '                GameStateDrawFunc = RaceStateDraw;\n'
             '            }\n'
             '            } }\n')],
 'l_for1_both': [('            if (GameKind.numPlayers == 1) {\n'
                  '                GameStateUpdateFunc = RaceStateUpdate;\n'
                  '                GameStateDrawFunc = DefaultStateDraw;\n'
                  '            } else {\n'
                  '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                  '                GameStateDrawFunc = RaceStateDraw;\n'
                  '            }\n',
                  '            { s32 i; for (i = 0; i < 1; i++) {\n'
                  '            if (GameKind.numPlayers == 1) {\n'
                  '                GameStateUpdateFunc = RaceStateUpdate;\n'
                  '                GameStateDrawFunc = DefaultStateDraw;\n'
                  '            } else {\n'
                  '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                  '                GameStateDrawFunc = RaceStateDraw;\n'
                  '            }\n'
                  '            } }\n'),
                 ('            if (GameKind.numPlayers == 1) {\n'
                  '                GameStateUpdateFunc = RaceStateUpdate;\n'
                  '                GameStateDrawFunc = DefaultStateDraw;\n'
                  '            } else {\n'
                  '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                  '                GameStateDrawFunc = RaceStateDraw;\n'
                  '            }\n',
                  '            { s32 i; for (i = 0; i < 1; i++) {\n'
                  '            if (GameKind.numPlayers == 1) {\n'
                  '                GameStateUpdateFunc = RaceStateUpdate;\n'
                  '                GameStateDrawFunc = DefaultStateDraw;\n'
                  '            } else {\n'
                  '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                  '                GameStateDrawFunc = RaceStateDraw;\n'
                  '            }\n'
                  '            } }\n')],
 'l_for2_brk': [('            if (GameKind.numPlayers == 1) {\n'
                 '                GameStateUpdateFunc = RaceStateUpdate;\n'
                 '                GameStateDrawFunc = DefaultStateDraw;\n'
                 '            } else {\n'
                 '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                 '                GameStateDrawFunc = RaceStateDraw;\n'
                 '            }\n',
                 '            { s32 i; for (i = 0; i < 2; i++) {\n'
                 '            if (GameKind.numPlayers == 1) {\n'
                 '                GameStateUpdateFunc = RaceStateUpdate;\n'
                 '                GameStateDrawFunc = DefaultStateDraw;\n'
                 '            } else {\n'
                 '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                 '                GameStateDrawFunc = RaceStateDraw;\n'
                 '            }\n'
                 '            break; } }\n')],
 'l_while1_brk': [('            if (GameKind.numPlayers == 1) {\n'
                   '                GameStateUpdateFunc = RaceStateUpdate;\n'
                   '                GameStateDrawFunc = DefaultStateDraw;\n'
                   '            } else {\n'
                   '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                   '                GameStateDrawFunc = RaceStateDraw;\n'
                   '            }\n',
                   '            while (1) {\n'
                   '            if (GameKind.numPlayers == 1) {\n'
                   '                GameStateUpdateFunc = RaceStateUpdate;\n'
                   '                GameStateDrawFunc = DefaultStateDraw;\n'
                   '            } else {\n'
                   '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                   '                GameStateDrawFunc = RaceStateDraw;\n'
                   '            }\n'
                   '            break; }\n')],
 'l_for_ever_brk': [('            if (GameKind.numPlayers == 1) {\n'
                     '                GameStateUpdateFunc = RaceStateUpdate;\n'
                     '                GameStateDrawFunc = DefaultStateDraw;\n'
                     '            } else {\n'
                     '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                     '                GameStateDrawFunc = RaceStateDraw;\n'
                     '            }\n',
                     '            for (;;) {\n'
                     '            if (GameKind.numPlayers == 1) {\n'
                     '                GameStateUpdateFunc = RaceStateUpdate;\n'
                     '                GameStateDrawFunc = DefaultStateDraw;\n'
                     '            } else {\n'
                     '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                     '                GameStateDrawFunc = RaceStateDraw;\n'
                     '            }\n'
                     '            break; }\n')],
 'l_dead_after_loop': [('            if (GameKind.numPlayers == 1) {\n'
                        '                GameStateUpdateFunc = RaceStateUpdate;\n'
                        '                GameStateDrawFunc = DefaultStateDraw;\n'
                        '            } else {\n'
                        '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                        '                GameStateDrawFunc = RaceStateDraw;\n'
                        '            }\n',
                        '            { s32 i; for (i = 0; i < 1; i++) { }\n'
                        '            if (GameKind.numPlayers == 1) {\n'
                        '                GameStateUpdateFunc = RaceStateUpdate;\n'
                        '                GameStateDrawFunc = DefaultStateDraw;\n'
                        '            } else {\n'
                        '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                        '                GameStateDrawFunc = RaceStateDraw;\n'
                        '            }\n'
                        '            }\n')],
 'l_trip_after': [('            if (GameKind.numPlayers == 1) {\n'
                   '                GameStateUpdateFunc = RaceStateUpdate;\n'
                   '                GameStateDrawFunc = DefaultStateDraw;\n'
                   '            } else {\n'
                   '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                   '                GameStateDrawFunc = RaceStateDraw;\n'
                   '            }\n',
                   '            if (GameKind.numPlayers == 1) {\n'
                   '                GameStateUpdateFunc = RaceStateUpdate;\n'
                   '                GameStateDrawFunc = DefaultStateDraw;\n'
                   '            } else {\n'
                   '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                   '                GameStateDrawFunc = RaceStateDraw;\n'
                   '            }\n'
                   '            { s32 i; for (i = 0; i < 1; i++) { DEBUG_PRINT("%d", i); } }\n')],
 'p_localflag': [('            GameStateEndFunc = DefaultStateEnd;\n'
                  '            CurrentGameState = NextGameState;\n'
                  '            CurrentGameStateName = "RACE STATE";',
                  '            { s32 dbg = 0; if (dbg) { OSReport("race\\n"); } }\n'
                  '            GameStateEndFunc = DefaultStateEnd;\n'
                  '            CurrentGameState = NextGameState;\n'
                  '            CurrentGameStateName = "RACE STATE";')],
 'p_chain': [('            GameStateEndFunc = DefaultStateEnd;\n'
              '            CurrentGameState = NextGameState;\n'
              '            CurrentGameStateName = "RACE STATE";',
              '            { s32 a = 0; s32 b; b = a; if (b) { OSReport("race\\n"); } }\n'
              '            GameStateEndFunc = DefaultStateEnd;\n'
              '            CurrentGameState = NextGameState;\n'
              '            CurrentGameStateName = "RACE STATE";')],
 'p_outerflag': [('    BootInit();\n', '    BOOL debug;\n    debug = FALSE;\n    BootInit();\n'),
                 ('            GameStateEndFunc = DefaultStateEnd;\n'
                  '            CurrentGameState = NextGameState;\n'
                  '            CurrentGameStateName = "RACE STATE";',
                  '            if (debug) { OSReport("race\\n"); }\n'
                  '            GameStateEndFunc = DefaultStateEnd;\n'
                  '            CurrentGameState = NextGameState;\n'
                  '            CurrentGameStateName = "RACE STATE";')],
 'p_selfcmp': [('            GameStateEndFunc = DefaultStateEnd;\n'
                '            CurrentGameState = NextGameState;\n'
                '            CurrentGameStateName = "RACE STATE";',
                '            if (GameKind.numPlayers != GameKind.numPlayers) { OSReport("race\\n"); }\n'
                '            GameStateEndFunc = DefaultStateEnd;\n'
                '            CurrentGameState = NextGameState;\n'
                '            CurrentGameStateName = "RACE STATE";')],
 'p_addr': [('            GameStateEndFunc = DefaultStateEnd;\n'
             '            CurrentGameState = NextGameState;\n'
             '            CurrentGameStateName = "RACE STATE";',
             '            if (&GameKind == NULL) { OSReport("race\\n"); }\n'
             '            GameStateEndFunc = DefaultStateEnd;\n'
             '            CurrentGameState = NextGameState;\n'
             '            CurrentGameStateName = "RACE STATE";')],
 'p_mul0': [('            GameStateEndFunc = DefaultStateEnd;\n'
             '            CurrentGameState = NextGameState;\n'
             '            CurrentGameStateName = "RACE STATE";',
             '            if (GameKind.numPlayers * 0) { OSReport("race\\n"); }\n'
             '            GameStateEndFunc = DefaultStateEnd;\n'
             '            CurrentGameState = NextGameState;\n'
             '            CurrentGameStateName = "RACE STATE";')],
 'p_sub': [('            GameStateEndFunc = DefaultStateEnd;\n'
            '            CurrentGameState = NextGameState;\n'
            '            CurrentGameStateName = "RACE STATE";',
            '            if (GameKind.numPlayers - GameKind.numPlayers) { OSReport("race\\n"); }\n'
            '            GameStateEndFunc = DefaultStateEnd;\n'
            '            CurrentGameState = NextGameState;\n'
            '            CurrentGameStateName = "RACE STATE";')],
 'lead_unroll_before': [('            GameStateInitFunc = RaceStateInit;\n'
                         '            if (GameKind.numPlayers == 1) {\n'
                         '                GameStateUpdateFunc = RaceStateUpdate;\n',
                         '            GameStateInitFunc = RaceStateInit;\n'
                         '            { int k; for (k = 0; k < 2; k++) { if (k == 5) RunGameState(); } }\n'
                         '            if (GameKind.numPlayers == 1) {\n'
                         '                GameStateUpdateFunc = RaceStateUpdate;\n')],
 'lead_unroll_else': [('                GameStateDrawFunc = RaceStateDraw;\n'
                       '            }\n'
                       '            GameStateEndFunc = DefaultStateEnd;\n'
                       '            CurrentGameState = NextGameState;\n'
                       '            CurrentGameStateName = "RACE STATE";',
                       '                GameStateDrawFunc = RaceStateDraw;\n'
                       '            { int k; for (k = 0; k < 2; k++) { if (k == 5) RunGameState(); } }\n'
                       '            }\n'
                       '            GameStateEndFunc = DefaultStateEnd;\n'
                       '            CurrentGameState = NextGameState;\n'
                       '            CurrentGameStateName = "RACE STATE";')],
 'lead_unroll3_before': [('            GameStateInitFunc = RaceStateInit;\n'
                          '            if (GameKind.numPlayers == 1) {\n'
                          '                GameStateUpdateFunc = RaceStateUpdate;\n',
                          '            GameStateInitFunc = RaceStateInit;\n'
                          '            { int k; for (k = 0; k < 3; k++) { if (k > 7) RunGameState(); } }\n'
                          '            if (GameKind.numPlayers == 1) {\n'
                          '                GameStateUpdateFunc = RaceStateUpdate;\n')],
 'lead_chain_before': [('            GameStateInitFunc = RaceStateInit;\n'
                        '            if (GameKind.numPlayers == 1) {\n'
                        '                GameStateUpdateFunc = RaceStateUpdate;\n',
                        '            GameStateInitFunc = RaceStateInit;\n'
                        '            { int a = 0; int b; int c; b = a + 1; c = b * 2; if (c == 7) RunGameState(); }\n'
                        '            if (GameKind.numPlayers == 1) {\n'
                        '                GameStateUpdateFunc = RaceStateUpdate;\n')],
 'lead_loopflag_before': [('            GameStateInitFunc = RaceStateInit;\n'
                           '            if (GameKind.numPlayers == 1) {\n'
                           '                GameStateUpdateFunc = RaceStateUpdate;\n',
                           '            GameStateInitFunc = RaceStateInit;\n'
                           '            { int k, f = 0; for (k = 0; k < 2; k++) { f += k; } if (f == 9) '
                           'RunGameState(); }\n'
                           '            if (GameKind.numPlayers == 1) {\n'
                           '                GameStateUpdateFunc = RaceStateUpdate;\n')],
 'lead_loopflag_else': [('                GameStateDrawFunc = RaceStateDraw;\n'
                         '            }\n'
                         '            GameStateEndFunc = DefaultStateEnd;\n'
                         '            CurrentGameState = NextGameState;\n'
                         '            CurrentGameStateName = "RACE STATE";',
                         '                GameStateDrawFunc = RaceStateDraw;\n'
                         '            { int k, f = 0; for (k = 0; k < 2; k++) { f += k; } if (f == 9) RunGameState(); '
                         '}\n'
                         '            }\n'
                         '            GameStateEndFunc = DefaultStateEnd;\n'
                         '            CurrentGameState = NextGameState;\n'
                         '            CurrentGameStateName = "RACE STATE";')],
 'slothelper_proto': [('void main(void) {\n',
                       'static void SetRaceStateFuncs(void (**update)(void), void (**draw)(void)) {\n'
                       '    if (GameKind.numPlayers == 1) {\n'
                       '        *update = RaceStateUpdate;\n'
                       '        *draw = DefaultStateDraw;\n'
                       '    } else {\n'
                       '        *update = DefaultStateUpdate;\n'
                       '        *draw = RaceStateDraw;\n'
                       '    }\n'
                       '}\n'
                       '\n'
                       'void main(void) {\n'),
                      ('            if (GameKind.numPlayers == 1) {\n'
                       '                GameStateUpdateFunc = RaceStateUpdate;\n'
                       '                GameStateDrawFunc = DefaultStateDraw;\n'
                       '            } else {\n'
                       '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                       '                GameStateDrawFunc = RaceStateDraw;\n'
                       '            }\n',
                       '            SetRaceStateFuncs(&GameStateUpdateFunc, &GameStateDrawFunc);\n'),
                      ('            if (GameKind.numPlayers == 1) {\n'
                       '                GameStateUpdateFunc = RaceStateUpdate;\n'
                       '                GameStateDrawFunc = DefaultStateDraw;\n'
                       '            } else {\n'
                       '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                       '                GameStateDrawFunc = RaceStateDraw;\n'
                       '            }\n',
                       '            SetRaceStateFuncs(&GameStateUpdateFunc, &GameStateDrawFunc);\n')],
 'slothelper_unproto': [('void main(void) {\n',
                         'static void SetRaceStateFuncs(void (**update)(), void (**draw)()) {\n'
                         '    if (GameKind.numPlayers == 1) {\n'
                         '        *update = RaceStateUpdate;\n'
                         '        *draw = DefaultStateDraw;\n'
                         '    } else {\n'
                         '        *update = DefaultStateUpdate;\n'
                         '        *draw = RaceStateDraw;\n'
                         '    }\n'
                         '}\n'
                         '\n'
                         'void main(void) {\n'),
                        ('            if (GameKind.numPlayers == 1) {\n'
                         '                GameStateUpdateFunc = RaceStateUpdate;\n'
                         '                GameStateDrawFunc = DefaultStateDraw;\n'
                         '            } else {\n'
                         '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                         '                GameStateDrawFunc = RaceStateDraw;\n'
                         '            }\n',
                         '            SetRaceStateFuncs(&GameStateUpdateFunc, &GameStateDrawFunc);\n'),
                        ('            if (GameKind.numPlayers == 1) {\n'
                         '                GameStateUpdateFunc = RaceStateUpdate;\n'
                         '                GameStateDrawFunc = DefaultStateDraw;\n'
                         '            } else {\n'
                         '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                         '                GameStateDrawFunc = RaceStateDraw;\n'
                         '            }\n',
                         '            SetRaceStateFuncs(&GameStateUpdateFunc, &GameStateDrawFunc);\n')],
 'ptrlocal_both': [('void main(void) {\n', 'void main(void) {\n    void (**update)(void);\n'),
                   ('            GameStateInitFunc = RaceStateInit;\n'
                    '            if (GameKind.numPlayers == 1) {\n'
                    '                GameStateUpdateFunc = RaceStateUpdate;\n'
                    '                GameStateDrawFunc = DefaultStateDraw;\n'
                    '            } else {\n'
                    '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                    '                GameStateDrawFunc = RaceStateDraw;\n'
                    '            }\n',
                    '            GameStateInitFunc = RaceStateInit;\n'
                    '            update = &GameStateUpdateFunc;\n'
                    '            if (GameKind.numPlayers == 1) {\n'
                    '                *update = RaceStateUpdate;\n'
                    '                GameStateDrawFunc = DefaultStateDraw;\n'
                    '            } else {\n'
                    '                *update = DefaultStateUpdate;\n'
                    '                GameStateDrawFunc = RaceStateDraw;\n'
                    '            }\n'),
                   ('            GameStateInitFunc = RaceStateInit;\n'
                    '            if (GameKind.numPlayers == 1) {\n'
                    '                GameStateUpdateFunc = RaceStateUpdate;\n'
                    '                GameStateDrawFunc = DefaultStateDraw;\n'
                    '            } else {\n'
                    '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                    '                GameStateDrawFunc = RaceStateDraw;\n'
                    '            }\n',
                    '            GameStateInitFunc = RaceStateInit;\n'
                    '            update = &GameStateUpdateFunc;\n'
                    '            if (GameKind.numPlayers == 1) {\n'
                    '                *update = RaceStateUpdate;\n'
                    '                GameStateDrawFunc = DefaultStateDraw;\n'
                    '            } else {\n'
                    '                *update = DefaultStateUpdate;\n'
                    '                GameStateDrawFunc = RaceStateDraw;\n'
                    '            }\n')],
 'wt1_sw_int': [('switch (NextGameState) {', 'switch ((int)NextGameState) {')],
 'wt1_sw_s16': [('switch (NextGameState) {', 'switch ((s16)NextGameState) {')],
 'wt1_cur_int': [('extern s32 CurrentGameState;', 'extern int CurrentGameState;')],
 'wt1_cur_enum': [('extern s32 CurrentGameState;', 'extern GameState CurrentGameState;')],
 'wt1_cur_u32': [('extern s32 CurrentGameState;', 'extern u32 CurrentGameState;')],
 'wt1_loc_int': [('void main(void) {\n    BootInit();', 'void main(void) {\n    int state;\n\n    BootInit();'),
                 ('        SmthDvdCheckDiskFailed = 0;\n        switch (NextGameState) {',
                  '        SmthDvdCheckDiskFailed = 0;\n        state = NextGameState;\n        switch (state) {')],
 'wt1_loc_s32': [('void main(void) {\n    BootInit();', 'void main(void) {\n    s32 state;\n\n    BootInit();'),
                 ('        SmthDvdCheckDiskFailed = 0;\n        switch (NextGameState) {',
                  '        SmthDvdCheckDiskFailed = 0;\n        state = NextGameState;\n        switch (state) {')],
 'wt1_loc_s16': [('void main(void) {\n    BootInit();', 'void main(void) {\n    s16 state;\n\n    BootInit();'),
                 ('        SmthDvdCheckDiskFailed = 0;\n        switch (NextGameState) {',
                  '        SmthDvdCheckDiskFailed = 0;\n        state = NextGameState;\n        switch (state) {')],
 'wt1_loc_enum_first': [('void main(void) {\n    BootInit();',
                         'void main(void) {\n    GameState state;\n\n    BootInit();'),
                        ('        SmthDvdCheckDiskFailed = 0;\n        switch (NextGameState) {',
                         '        state = NextGameState;\n'
                         '        SmthDvdCheckDiskFailed = 0;\n'
                         '        switch (state) {')],
 'wt1_loc_int_first': [('void main(void) {\n    BootInit();', 'void main(void) {\n    int state;\n\n    BootInit();'),
                       ('        SmthDvdCheckDiskFailed = 0;\n        switch (NextGameState) {',
                        '        state = NextGameState;\n'
                        '        SmthDvdCheckDiskFailed = 0;\n'
                        '        switch (state) {')],
 'wt1_h_enum': [('void main(void) {\n',
                 'static inline void SetRaceState(GameState state, char* name) {\n'
                 '    GameStateInitFunc = RaceStateInit;\n'
                 '    if (GameKind.numPlayers == 1) {\n'
                 '        GameStateUpdateFunc = RaceStateUpdate;\n'
                 '        GameStateDrawFunc = DefaultStateDraw;\n'
                 '    } else {\n'
                 '        GameStateUpdateFunc = DefaultStateUpdate;\n'
                 '        GameStateDrawFunc = RaceStateDraw;\n'
                 '    }\n'
                 '    GameStateEndFunc = DefaultStateEnd;\n'
                 '    CurrentGameState = state;\n'
                 '    CurrentGameStateName = name;\n'
                 '}\n'
                 '\n'
                 'void main(void) {\n'),
                ('            GameStateInitFunc = RaceStateInit;\n'
                 '            if (GameKind.numPlayers == 1) {\n'
                 '                GameStateUpdateFunc = RaceStateUpdate;\n'
                 '                GameStateDrawFunc = DefaultStateDraw;\n'
                 '            } else {\n'
                 '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                 '                GameStateDrawFunc = RaceStateDraw;\n'
                 '            }\n'
                 '            GameStateEndFunc = DefaultStateEnd;\n'
                 '            CurrentGameState = NextGameState;\n'
                 '            CurrentGameStateName = "RACE STATE";\n'
                 '            RunGameState();\n',
                 '            SetRaceState(NextGameState, "RACE STATE");\n            RunGameState();\n'),
                ('            GameStateInitFunc = RaceStateInit;\n'
                 '            if (GameKind.numPlayers == 1) {\n'
                 '                GameStateUpdateFunc = RaceStateUpdate;\n'
                 '                GameStateDrawFunc = DefaultStateDraw;\n'
                 '            } else {\n'
                 '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                 '                GameStateDrawFunc = RaceStateDraw;\n'
                 '            }\n'
                 '            GameStateEndFunc = DefaultStateEnd;\n'
                 '            CurrentGameState = NextGameState;\n'
                 '            CurrentGameStateName = "REPLAY STATE";\n'
                 '            RunGameState();\n',
                 '            SetRaceState(NextGameState, "REPLAY STATE");\n            RunGameState();\n')],
 'wt1_h_int': [('void main(void) {\n',
                'static inline void SetRaceState(int state, char* name) {\n'
                '    GameStateInitFunc = RaceStateInit;\n'
                '    if (GameKind.numPlayers == 1) {\n'
                '        GameStateUpdateFunc = RaceStateUpdate;\n'
                '        GameStateDrawFunc = DefaultStateDraw;\n'
                '    } else {\n'
                '        GameStateUpdateFunc = DefaultStateUpdate;\n'
                '        GameStateDrawFunc = RaceStateDraw;\n'
                '    }\n'
                '    GameStateEndFunc = DefaultStateEnd;\n'
                '    CurrentGameState = state;\n'
                '    CurrentGameStateName = name;\n'
                '}\n'
                '\n'
                'void main(void) {\n'),
               ('            GameStateInitFunc = RaceStateInit;\n'
                '            if (GameKind.numPlayers == 1) {\n'
                '                GameStateUpdateFunc = RaceStateUpdate;\n'
                '                GameStateDrawFunc = DefaultStateDraw;\n'
                '            } else {\n'
                '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                '                GameStateDrawFunc = RaceStateDraw;\n'
                '            }\n'
                '            GameStateEndFunc = DefaultStateEnd;\n'
                '            CurrentGameState = NextGameState;\n'
                '            CurrentGameStateName = "RACE STATE";\n'
                '            RunGameState();\n',
                '            SetRaceState(NextGameState, "RACE STATE");\n            RunGameState();\n'),
               ('            GameStateInitFunc = RaceStateInit;\n'
                '            if (GameKind.numPlayers == 1) {\n'
                '                GameStateUpdateFunc = RaceStateUpdate;\n'
                '                GameStateDrawFunc = DefaultStateDraw;\n'
                '            } else {\n'
                '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                '                GameStateDrawFunc = RaceStateDraw;\n'
                '            }\n'
                '            GameStateEndFunc = DefaultStateEnd;\n'
                '            CurrentGameState = NextGameState;\n'
                '            CurrentGameStateName = "REPLAY STATE";\n'
                '            RunGameState();\n',
                '            SetRaceState(NextGameState, "REPLAY STATE");\n            RunGameState();\n')],
 'wt1_h_s32': [('void main(void) {\n',
                'static inline void SetRaceState(s32 state, char* name) {\n'
                '    GameStateInitFunc = RaceStateInit;\n'
                '    if (GameKind.numPlayers == 1) {\n'
                '        GameStateUpdateFunc = RaceStateUpdate;\n'
                '        GameStateDrawFunc = DefaultStateDraw;\n'
                '    } else {\n'
                '        GameStateUpdateFunc = DefaultStateUpdate;\n'
                '        GameStateDrawFunc = RaceStateDraw;\n'
                '    }\n'
                '    GameStateEndFunc = DefaultStateEnd;\n'
                '    CurrentGameState = state;\n'
                '    CurrentGameStateName = name;\n'
                '}\n'
                '\n'
                'void main(void) {\n'),
               ('            GameStateInitFunc = RaceStateInit;\n'
                '            if (GameKind.numPlayers == 1) {\n'
                '                GameStateUpdateFunc = RaceStateUpdate;\n'
                '                GameStateDrawFunc = DefaultStateDraw;\n'
                '            } else {\n'
                '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                '                GameStateDrawFunc = RaceStateDraw;\n'
                '            }\n'
                '            GameStateEndFunc = DefaultStateEnd;\n'
                '            CurrentGameState = NextGameState;\n'
                '            CurrentGameStateName = "RACE STATE";\n'
                '            RunGameState();\n',
                '            SetRaceState(NextGameState, "RACE STATE");\n            RunGameState();\n'),
               ('            GameStateInitFunc = RaceStateInit;\n'
                '            if (GameKind.numPlayers == 1) {\n'
                '                GameStateUpdateFunc = RaceStateUpdate;\n'
                '                GameStateDrawFunc = DefaultStateDraw;\n'
                '            } else {\n'
                '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                '                GameStateDrawFunc = RaceStateDraw;\n'
                '            }\n'
                '            GameStateEndFunc = DefaultStateEnd;\n'
                '            CurrentGameState = NextGameState;\n'
                '            CurrentGameStateName = "REPLAY STATE";\n'
                '            RunGameState();\n',
                '            SetRaceState(NextGameState, "REPLAY STATE");\n            RunGameState();\n')],
 'wt1_h_u32': [('void main(void) {\n',
                'static inline void SetRaceState(u32 state, char* name) {\n'
                '    GameStateInitFunc = RaceStateInit;\n'
                '    if (GameKind.numPlayers == 1) {\n'
                '        GameStateUpdateFunc = RaceStateUpdate;\n'
                '        GameStateDrawFunc = DefaultStateDraw;\n'
                '    } else {\n'
                '        GameStateUpdateFunc = DefaultStateUpdate;\n'
                '        GameStateDrawFunc = RaceStateDraw;\n'
                '    }\n'
                '    GameStateEndFunc = DefaultStateEnd;\n'
                '    CurrentGameState = state;\n'
                '    CurrentGameStateName = name;\n'
                '}\n'
                '\n'
                'void main(void) {\n'),
               ('            GameStateInitFunc = RaceStateInit;\n'
                '            if (GameKind.numPlayers == 1) {\n'
                '                GameStateUpdateFunc = RaceStateUpdate;\n'
                '                GameStateDrawFunc = DefaultStateDraw;\n'
                '            } else {\n'
                '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                '                GameStateDrawFunc = RaceStateDraw;\n'
                '            }\n'
                '            GameStateEndFunc = DefaultStateEnd;\n'
                '            CurrentGameState = NextGameState;\n'
                '            CurrentGameStateName = "RACE STATE";\n'
                '            RunGameState();\n',
                '            SetRaceState(NextGameState, "RACE STATE");\n            RunGameState();\n'),
               ('            GameStateInitFunc = RaceStateInit;\n'
                '            if (GameKind.numPlayers == 1) {\n'
                '                GameStateUpdateFunc = RaceStateUpdate;\n'
                '                GameStateDrawFunc = DefaultStateDraw;\n'
                '            } else {\n'
                '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                '                GameStateDrawFunc = RaceStateDraw;\n'
                '            }\n'
                '            GameStateEndFunc = DefaultStateEnd;\n'
                '            CurrentGameState = NextGameState;\n'
                '            CurrentGameStateName = "REPLAY STATE";\n'
                '            RunGameState();\n',
                '            SetRaceState(NextGameState, "REPLAY STATE");\n            RunGameState();\n')],
 'wt1_h_s16': [('void main(void) {\n',
                'static inline void SetRaceState(s16 state, char* name) {\n'
                '    GameStateInitFunc = RaceStateInit;\n'
                '    if (GameKind.numPlayers == 1) {\n'
                '        GameStateUpdateFunc = RaceStateUpdate;\n'
                '        GameStateDrawFunc = DefaultStateDraw;\n'
                '    } else {\n'
                '        GameStateUpdateFunc = DefaultStateUpdate;\n'
                '        GameStateDrawFunc = RaceStateDraw;\n'
                '    }\n'
                '    GameStateEndFunc = DefaultStateEnd;\n'
                '    CurrentGameState = state;\n'
                '    CurrentGameStateName = name;\n'
                '}\n'
                '\n'
                'void main(void) {\n'),
               ('            GameStateInitFunc = RaceStateInit;\n'
                '            if (GameKind.numPlayers == 1) {\n'
                '                GameStateUpdateFunc = RaceStateUpdate;\n'
                '                GameStateDrawFunc = DefaultStateDraw;\n'
                '            } else {\n'
                '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                '                GameStateDrawFunc = RaceStateDraw;\n'
                '            }\n'
                '            GameStateEndFunc = DefaultStateEnd;\n'
                '            CurrentGameState = NextGameState;\n'
                '            CurrentGameStateName = "RACE STATE";\n'
                '            RunGameState();\n',
                '            SetRaceState(NextGameState, "RACE STATE");\n            RunGameState();\n'),
               ('            GameStateInitFunc = RaceStateInit;\n'
                '            if (GameKind.numPlayers == 1) {\n'
                '                GameStateUpdateFunc = RaceStateUpdate;\n'
                '                GameStateDrawFunc = DefaultStateDraw;\n'
                '            } else {\n'
                '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                '                GameStateDrawFunc = RaceStateDraw;\n'
                '            }\n'
                '            GameStateEndFunc = DefaultStateEnd;\n'
                '            CurrentGameState = NextGameState;\n'
                '            CurrentGameStateName = "REPLAY STATE";\n'
                '            RunGameState();\n',
                '            SetRaceState(NextGameState, "REPLAY STATE");\n            RunGameState();\n')],
 'wt1_h_enum_run': [('void main(void) {\n',
                     'static inline void SetRaceState(GameState state, char* name) {\n'
                     '    GameStateInitFunc = RaceStateInit;\n'
                     '    if (GameKind.numPlayers == 1) {\n'
                     '        GameStateUpdateFunc = RaceStateUpdate;\n'
                     '        GameStateDrawFunc = DefaultStateDraw;\n'
                     '    } else {\n'
                     '        GameStateUpdateFunc = DefaultStateUpdate;\n'
                     '        GameStateDrawFunc = RaceStateDraw;\n'
                     '    }\n'
                     '    GameStateEndFunc = DefaultStateEnd;\n'
                     '    CurrentGameState = state;\n'
                     '    CurrentGameStateName = name;\n'
                     '    RunGameState();\n'
                     '}\n'
                     '\n'
                     'void main(void) {\n'),
                    ('            GameStateInitFunc = RaceStateInit;\n'
                     '            if (GameKind.numPlayers == 1) {\n'
                     '                GameStateUpdateFunc = RaceStateUpdate;\n'
                     '                GameStateDrawFunc = DefaultStateDraw;\n'
                     '            } else {\n'
                     '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                     '                GameStateDrawFunc = RaceStateDraw;\n'
                     '            }\n'
                     '            GameStateEndFunc = DefaultStateEnd;\n'
                     '            CurrentGameState = NextGameState;\n'
                     '            CurrentGameStateName = "RACE STATE";\n'
                     '            RunGameState();\n',
                     '            SetRaceState(NextGameState, "RACE STATE");\n'),
                    ('            GameStateInitFunc = RaceStateInit;\n'
                     '            if (GameKind.numPlayers == 1) {\n'
                     '                GameStateUpdateFunc = RaceStateUpdate;\n'
                     '                GameStateDrawFunc = DefaultStateDraw;\n'
                     '            } else {\n'
                     '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                     '                GameStateDrawFunc = RaceStateDraw;\n'
                     '            }\n'
                     '            GameStateEndFunc = DefaultStateEnd;\n'
                     '            CurrentGameState = NextGameState;\n'
                     '            CurrentGameStateName = "REPLAY STATE";\n'
                     '            RunGameState();\n',
                     '            SetRaceState(NextGameState, "REPLAY STATE");\n')],
 'wt1_h_int_run': [('void main(void) {\n',
                    'static inline void SetRaceState(int state, char* name) {\n'
                    '    GameStateInitFunc = RaceStateInit;\n'
                    '    if (GameKind.numPlayers == 1) {\n'
                    '        GameStateUpdateFunc = RaceStateUpdate;\n'
                    '        GameStateDrawFunc = DefaultStateDraw;\n'
                    '    } else {\n'
                    '        GameStateUpdateFunc = DefaultStateUpdate;\n'
                    '        GameStateDrawFunc = RaceStateDraw;\n'
                    '    }\n'
                    '    GameStateEndFunc = DefaultStateEnd;\n'
                    '    CurrentGameState = state;\n'
                    '    CurrentGameStateName = name;\n'
                    '    RunGameState();\n'
                    '}\n'
                    '\n'
                    'void main(void) {\n'),
                   ('            GameStateInitFunc = RaceStateInit;\n'
                    '            if (GameKind.numPlayers == 1) {\n'
                    '                GameStateUpdateFunc = RaceStateUpdate;\n'
                    '                GameStateDrawFunc = DefaultStateDraw;\n'
                    '            } else {\n'
                    '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                    '                GameStateDrawFunc = RaceStateDraw;\n'
                    '            }\n'
                    '            GameStateEndFunc = DefaultStateEnd;\n'
                    '            CurrentGameState = NextGameState;\n'
                    '            CurrentGameStateName = "RACE STATE";\n'
                    '            RunGameState();\n',
                    '            SetRaceState(NextGameState, "RACE STATE");\n'),
                   ('            GameStateInitFunc = RaceStateInit;\n'
                    '            if (GameKind.numPlayers == 1) {\n'
                    '                GameStateUpdateFunc = RaceStateUpdate;\n'
                    '                GameStateDrawFunc = DefaultStateDraw;\n'
                    '            } else {\n'
                    '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                    '                GameStateDrawFunc = RaceStateDraw;\n'
                    '            }\n'
                    '            GameStateEndFunc = DefaultStateEnd;\n'
                    '            CurrentGameState = NextGameState;\n'
                    '            CurrentGameStateName = "REPLAY STATE";\n'
                    '            RunGameState();\n',
                    '            SetRaceState(NextGameState, "REPLAY STATE");\n')],
 'wt1_h_enum_noinl': [('void main(void) {\n',
                       'static void SetRaceState(GameState state, char* name) {\n'
                       '    GameStateInitFunc = RaceStateInit;\n'
                       '    if (GameKind.numPlayers == 1) {\n'
                       '        GameStateUpdateFunc = RaceStateUpdate;\n'
                       '        GameStateDrawFunc = DefaultStateDraw;\n'
                       '    } else {\n'
                       '        GameStateUpdateFunc = DefaultStateUpdate;\n'
                       '        GameStateDrawFunc = RaceStateDraw;\n'
                       '    }\n'
                       '    GameStateEndFunc = DefaultStateEnd;\n'
                       '    CurrentGameState = state;\n'
                       '    CurrentGameStateName = name;\n'
                       '}\n'
                       '\n'
                       'void main(void) {\n'),
                      ('            GameStateInitFunc = RaceStateInit;\n'
                       '            if (GameKind.numPlayers == 1) {\n'
                       '                GameStateUpdateFunc = RaceStateUpdate;\n'
                       '                GameStateDrawFunc = DefaultStateDraw;\n'
                       '            } else {\n'
                       '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                       '                GameStateDrawFunc = RaceStateDraw;\n'
                       '            }\n'
                       '            GameStateEndFunc = DefaultStateEnd;\n'
                       '            CurrentGameState = NextGameState;\n'
                       '            CurrentGameStateName = "RACE STATE";\n'
                       '            RunGameState();\n',
                       '            SetRaceState(NextGameState, "RACE STATE");\n            RunGameState();\n'),
                      ('            GameStateInitFunc = RaceStateInit;\n'
                       '            if (GameKind.numPlayers == 1) {\n'
                       '                GameStateUpdateFunc = RaceStateUpdate;\n'
                       '                GameStateDrawFunc = DefaultStateDraw;\n'
                       '            } else {\n'
                       '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                       '                GameStateDrawFunc = RaceStateDraw;\n'
                       '            }\n'
                       '            GameStateEndFunc = DefaultStateEnd;\n'
                       '            CurrentGameState = NextGameState;\n'
                       '            CurrentGameStateName = "REPLAY STATE";\n'
                       '            RunGameState();\n',
                       '            SetRaceState(NextGameState, "REPLAY STATE");\n            RunGameState();\n')],
 'wt1_h_int_noinl': [('void main(void) {\n',
                      'static void SetRaceState(int state, char* name) {\n'
                      '    GameStateInitFunc = RaceStateInit;\n'
                      '    if (GameKind.numPlayers == 1) {\n'
                      '        GameStateUpdateFunc = RaceStateUpdate;\n'
                      '        GameStateDrawFunc = DefaultStateDraw;\n'
                      '    } else {\n'
                      '        GameStateUpdateFunc = DefaultStateUpdate;\n'
                      '        GameStateDrawFunc = RaceStateDraw;\n'
                      '    }\n'
                      '    GameStateEndFunc = DefaultStateEnd;\n'
                      '    CurrentGameState = state;\n'
                      '    CurrentGameStateName = name;\n'
                      '}\n'
                      '\n'
                      'void main(void) {\n'),
                     ('            GameStateInitFunc = RaceStateInit;\n'
                      '            if (GameKind.numPlayers == 1) {\n'
                      '                GameStateUpdateFunc = RaceStateUpdate;\n'
                      '                GameStateDrawFunc = DefaultStateDraw;\n'
                      '            } else {\n'
                      '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                      '                GameStateDrawFunc = RaceStateDraw;\n'
                      '            }\n'
                      '            GameStateEndFunc = DefaultStateEnd;\n'
                      '            CurrentGameState = NextGameState;\n'
                      '            CurrentGameStateName = "RACE STATE";\n'
                      '            RunGameState();\n',
                      '            SetRaceState(NextGameState, "RACE STATE");\n            RunGameState();\n'),
                     ('            GameStateInitFunc = RaceStateInit;\n'
                      '            if (GameKind.numPlayers == 1) {\n'
                      '                GameStateUpdateFunc = RaceStateUpdate;\n'
                      '                GameStateDrawFunc = DefaultStateDraw;\n'
                      '            } else {\n'
                      '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                      '                GameStateDrawFunc = RaceStateDraw;\n'
                      '            }\n'
                      '            GameStateEndFunc = DefaultStateEnd;\n'
                      '            CurrentGameState = NextGameState;\n'
                      '            CurrentGameStateName = "REPLAY STATE";\n'
                      '            RunGameState();\n',
                      '            SetRaceState(NextGameState, "REPLAY STATE");\n            RunGameState();\n')],
 'wt1_elif_ne1': [('            if (GameKind.numPlayers == 1) {\n'
                   '                GameStateUpdateFunc = RaceStateUpdate;\n'
                   '                GameStateDrawFunc = DefaultStateDraw;\n'
                   '            } else {\n'
                   '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                   '                GameStateDrawFunc = RaceStateDraw;\n'
                   '            }\n',
                   '            if (GameKind.numPlayers == 1) {\n'
                   '                GameStateUpdateFunc = RaceStateUpdate;\n'
                   '                GameStateDrawFunc = DefaultStateDraw;\n'
                   '            } else if (GameKind.numPlayers != 1) {\n'
                   '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                   '                GameStateDrawFunc = RaceStateDraw;\n'
                   '            }\n'),
                  ('            if (GameKind.numPlayers == 1) {\n'
                   '                GameStateUpdateFunc = RaceStateUpdate;\n'
                   '                GameStateDrawFunc = DefaultStateDraw;\n'
                   '            } else {\n'
                   '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                   '                GameStateDrawFunc = RaceStateDraw;\n'
                   '            }\n',
                   '            if (GameKind.numPlayers == 1) {\n'
                   '                GameStateUpdateFunc = RaceStateUpdate;\n'
                   '                GameStateDrawFunc = DefaultStateDraw;\n'
                   '            } else if (GameKind.numPlayers != 1) {\n'
                   '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                   '                GameStateDrawFunc = RaceStateDraw;\n'
                   '            }\n')],
 'wt1_elif_gt1': [('            if (GameKind.numPlayers == 1) {\n'
                   '                GameStateUpdateFunc = RaceStateUpdate;\n'
                   '                GameStateDrawFunc = DefaultStateDraw;\n'
                   '            } else {\n'
                   '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                   '                GameStateDrawFunc = RaceStateDraw;\n'
                   '            }\n',
                   '            if (GameKind.numPlayers == 1) {\n'
                   '                GameStateUpdateFunc = RaceStateUpdate;\n'
                   '                GameStateDrawFunc = DefaultStateDraw;\n'
                   '            } else if (GameKind.numPlayers > 1) {\n'
                   '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                   '                GameStateDrawFunc = RaceStateDraw;\n'
                   '            }\n'),
                  ('            if (GameKind.numPlayers == 1) {\n'
                   '                GameStateUpdateFunc = RaceStateUpdate;\n'
                   '                GameStateDrawFunc = DefaultStateDraw;\n'
                   '            } else {\n'
                   '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                   '                GameStateDrawFunc = RaceStateDraw;\n'
                   '            }\n',
                   '            if (GameKind.numPlayers == 1) {\n'
                   '                GameStateUpdateFunc = RaceStateUpdate;\n'
                   '                GameStateDrawFunc = DefaultStateDraw;\n'
                   '            } else if (GameKind.numPlayers > 1) {\n'
                   '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                   '                GameStateDrawFunc = RaceStateDraw;\n'
                   '            }\n')],
 'wt1_elif_ge2': [('            if (GameKind.numPlayers == 1) {\n'
                   '                GameStateUpdateFunc = RaceStateUpdate;\n'
                   '                GameStateDrawFunc = DefaultStateDraw;\n'
                   '            } else {\n'
                   '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                   '                GameStateDrawFunc = RaceStateDraw;\n'
                   '            }\n',
                   '            if (GameKind.numPlayers == 1) {\n'
                   '                GameStateUpdateFunc = RaceStateUpdate;\n'
                   '                GameStateDrawFunc = DefaultStateDraw;\n'
                   '            } else if (GameKind.numPlayers >= 2) {\n'
                   '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                   '                GameStateDrawFunc = RaceStateDraw;\n'
                   '            }\n'),
                  ('            if (GameKind.numPlayers == 1) {\n'
                   '                GameStateUpdateFunc = RaceStateUpdate;\n'
                   '                GameStateDrawFunc = DefaultStateDraw;\n'
                   '            } else {\n'
                   '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                   '                GameStateDrawFunc = RaceStateDraw;\n'
                   '            }\n',
                   '            if (GameKind.numPlayers == 1) {\n'
                   '                GameStateUpdateFunc = RaceStateUpdate;\n'
                   '                GameStateDrawFunc = DefaultStateDraw;\n'
                   '            } else if (GameKind.numPlayers >= 2) {\n'
                   '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                   '                GameStateDrawFunc = RaceStateDraw;\n'
                   '            }\n')],
 'wt1_two_ne': [('            if (GameKind.numPlayers == 1) {\n'
                 '                GameStateUpdateFunc = RaceStateUpdate;\n'
                 '                GameStateDrawFunc = DefaultStateDraw;\n'
                 '            } else {\n'
                 '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                 '                GameStateDrawFunc = RaceStateDraw;\n'
                 '            }\n',
                 '            if (GameKind.numPlayers == 1) {\n'
                 '                GameStateUpdateFunc = RaceStateUpdate;\n'
                 '                GameStateDrawFunc = DefaultStateDraw;\n'
                 '            }\n'
                 '            if (GameKind.numPlayers != 1) {\n'
                 '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                 '                GameStateDrawFunc = RaceStateDraw;\n'
                 '            }\n'),
                ('            if (GameKind.numPlayers == 1) {\n'
                 '                GameStateUpdateFunc = RaceStateUpdate;\n'
                 '                GameStateDrawFunc = DefaultStateDraw;\n'
                 '            } else {\n'
                 '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                 '                GameStateDrawFunc = RaceStateDraw;\n'
                 '            }\n',
                 '            if (GameKind.numPlayers == 1) {\n'
                 '                GameStateUpdateFunc = RaceStateUpdate;\n'
                 '                GameStateDrawFunc = DefaultStateDraw;\n'
                 '            }\n'
                 '            if (GameKind.numPlayers != 1) {\n'
                 '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                 '                GameStateDrawFunc = RaceStateDraw;\n'
                 '            }\n')],
 'wt1_two_gt': [('            if (GameKind.numPlayers == 1) {\n'
                 '                GameStateUpdateFunc = RaceStateUpdate;\n'
                 '                GameStateDrawFunc = DefaultStateDraw;\n'
                 '            } else {\n'
                 '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                 '                GameStateDrawFunc = RaceStateDraw;\n'
                 '            }\n',
                 '            if (GameKind.numPlayers == 1) {\n'
                 '                GameStateUpdateFunc = RaceStateUpdate;\n'
                 '                GameStateDrawFunc = DefaultStateDraw;\n'
                 '            }\n'
                 '            if (GameKind.numPlayers > 1) {\n'
                 '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                 '                GameStateDrawFunc = RaceStateDraw;\n'
                 '            }\n'),
                ('            if (GameKind.numPlayers == 1) {\n'
                 '                GameStateUpdateFunc = RaceStateUpdate;\n'
                 '                GameStateDrawFunc = DefaultStateDraw;\n'
                 '            } else {\n'
                 '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                 '                GameStateDrawFunc = RaceStateDraw;\n'
                 '            }\n',
                 '            if (GameKind.numPlayers == 1) {\n'
                 '                GameStateUpdateFunc = RaceStateUpdate;\n'
                 '                GameStateDrawFunc = DefaultStateDraw;\n'
                 '            }\n'
                 '            if (GameKind.numPlayers > 1) {\n'
                 '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                 '                GameStateDrawFunc = RaceStateDraw;\n'
                 '            }\n')],
 'wt1_two_ge': [('            if (GameKind.numPlayers == 1) {\n'
                 '                GameStateUpdateFunc = RaceStateUpdate;\n'
                 '                GameStateDrawFunc = DefaultStateDraw;\n'
                 '            } else {\n'
                 '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                 '                GameStateDrawFunc = RaceStateDraw;\n'
                 '            }\n',
                 '            if (GameKind.numPlayers == 1) {\n'
                 '                GameStateUpdateFunc = RaceStateUpdate;\n'
                 '                GameStateDrawFunc = DefaultStateDraw;\n'
                 '            }\n'
                 '            if (GameKind.numPlayers >= 2) {\n'
                 '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                 '                GameStateDrawFunc = RaceStateDraw;\n'
                 '            }\n'),
                ('            if (GameKind.numPlayers == 1) {\n'
                 '                GameStateUpdateFunc = RaceStateUpdate;\n'
                 '                GameStateDrawFunc = DefaultStateDraw;\n'
                 '            } else {\n'
                 '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                 '                GameStateDrawFunc = RaceStateDraw;\n'
                 '            }\n',
                 '            if (GameKind.numPlayers == 1) {\n'
                 '                GameStateUpdateFunc = RaceStateUpdate;\n'
                 '                GameStateDrawFunc = DefaultStateDraw;\n'
                 '            }\n'
                 '            if (GameKind.numPlayers >= 2) {\n'
                 '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                 '                GameStateDrawFunc = RaceStateDraw;\n'
                 '            }\n')],
 'wt1_elif_ne1_race_only': [('            if (GameKind.numPlayers == 1) {\n'
                             '                GameStateUpdateFunc = RaceStateUpdate;\n'
                             '                GameStateDrawFunc = DefaultStateDraw;\n'
                             '            } else {\n'
                             '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                             '                GameStateDrawFunc = RaceStateDraw;\n'
                             '            }\n',
                             '            if (GameKind.numPlayers == 1) {\n'
                             '                GameStateUpdateFunc = RaceStateUpdate;\n'
                             '                GameStateDrawFunc = DefaultStateDraw;\n'
                             '            } else if (GameKind.numPlayers != 1) {\n'
                             '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                             '                GameStateDrawFunc = RaceStateDraw;\n'
                             '            }\n')],
 'wt1_plus0': [('            CurrentGameState = NextGameState;\n'
                '            CurrentGameStateName = "RACE STATE";\n'
                '            RunGameState();\n'
                '            break;\n'
                '        case TUTORIAL',
                '            CurrentGameState = NextGameState + 0;\n'
                '            CurrentGameStateName = "RACE STATE";\n'
                '            RunGameState();\n'
                '            break;\n'
                '        case TUTORIAL')],
 'wt1_or0': [('            CurrentGameState = NextGameState;\n'
              '            CurrentGameStateName = "RACE STATE";\n'
              '            RunGameState();\n'
              '            break;\n'
              '        case TUTORIAL',
              '            CurrentGameState = NextGameState | 0;\n'
              '            CurrentGameStateName = "RACE STATE";\n'
              '            RunGameState();\n'
              '            break;\n'
              '        case TUTORIAL')],
 'wt1_plusWAVE': [('            CurrentGameState = NextGameState;\n'
                   '            CurrentGameStateName = "RACE STATE";\n'
                   '            RunGameState();\n'
                   '            break;\n'
                   '        case TUTORIAL',
                   '            CurrentGameState = NextGameState + WAVE_STATE;\n'
                   '            CurrentGameStateName = "RACE STATE";\n'
                   '            RunGameState();\n'
                   '            break;\n'
                   '        case TUTORIAL')],
 'wt1_castint': [('            CurrentGameState = NextGameState;\n'
                  '            CurrentGameStateName = "RACE STATE";\n'
                  '            RunGameState();\n'
                  '            break;\n'
                  '        case TUTORIAL',
                  '            CurrentGameState = (int)NextGameState;\n'
                  '            CurrentGameStateName = "RACE STATE";\n'
                  '            RunGameState();\n'
                  '            break;\n'
                  '        case TUTORIAL')],
 'wt1_castenum': [('            CurrentGameState = NextGameState;\n'
                   '            CurrentGameStateName = "RACE STATE";\n'
                   '            RunGameState();\n'
                   '            break;\n'
                   '        case TUTORIAL',
                   '            CurrentGameState = (GameState)NextGameState;\n'
                   '            CurrentGameStateName = "RACE STATE";\n'
                   '            RunGameState();\n'
                   '            break;\n'
                   '        case TUTORIAL')],
 'wt1_minus0': [('            CurrentGameState = NextGameState;\n'
                 '            CurrentGameStateName = "RACE STATE";\n'
                 '            RunGameState();\n'
                 '            break;\n'
                 '        case TUTORIAL',
                 '            CurrentGameState = NextGameState - WAVE_STATE;\n'
                 '            CurrentGameStateName = "RACE STATE";\n'
                 '            RunGameState();\n'
                 '            break;\n'
                 '        case TUTORIAL')],
 'fresh_rewrite_wt2': [('            GameStateInitFunc = WaveBGInit;\n'
                        '            CurrentGameState = WAVE_STATE;\n'
                        '            GameStateUpdateFunc = WaveBGUpdate;\n'
                        '            GameStateDrawFunc = WaveBGDraw;\n'
                        '            GameStateEndFunc = WaveBGEnd;\n',
                        '            GameStateInitFunc = WaveBGInit;\n'
                        '            GameStateUpdateFunc = WaveBGUpdate;\n'
                        '            GameStateDrawFunc = WaveBGDraw;\n'
                        '            GameStateEndFunc = WaveBGEnd;\n'
                        '            CurrentGameState = WAVE_STATE;\n')],
 'le1_wt2': [('if (GameKind.numPlayers == 1)', 'if (GameKind.numPlayers <= 1)'),
             ('if (GameKind.numPlayers == 1)', 'if (GameKind.numPlayers <= 1)')],
 'gt1_swapped_wt2': [('            if (GameKind.numPlayers == 1) {\n'
                      '                GameStateUpdateFunc = RaceStateUpdate;\n'
                      '                GameStateDrawFunc = DefaultStateDraw;\n'
                      '            } else {\n'
                      '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                      '                GameStateDrawFunc = RaceStateDraw;\n'
                      '            }\n',
                      '            if (GameKind.numPlayers > 1) {\n'
                      '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                      '                GameStateDrawFunc = RaceStateDraw;\n'
                      '            } else {\n'
                      '                GameStateUpdateFunc = RaceStateUpdate;\n'
                      '                GameStateDrawFunc = DefaultStateDraw;\n'
                      '            }\n')],
 'emptyif_after_wt2': [('#include <wr/wrWeather.h>\n', '#include <wr/wrWeather.h>\n#include <wr/debugprint.h>\n'),
                       ('            if (GameKind.numPlayers == 1) {\n'
                        '                GameStateUpdateFunc = RaceStateUpdate;\n'
                        '                GameStateDrawFunc = DefaultStateDraw;\n'
                        '            } else {\n'
                        '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                        '                GameStateDrawFunc = RaceStateDraw;\n'
                        '            }\n',
                        '            if (GameKind.numPlayers == 1) {\n'
                        '                GameStateUpdateFunc = RaceStateUpdate;\n'
                        '                GameStateDrawFunc = DefaultStateDraw;\n'
                        '            } else {\n'
                        '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                        '                GameStateDrawFunc = RaceStateDraw;\n'
                        '            }\n'
                        '            if (GameKind.numPlayers > 4) {\n'
                        '                DEBUG_PRINT("bad players %d\\n", GameKind.numPlayers);\n'
                        '            }\n'),
                       ('            if (GameKind.numPlayers == 1) {\n'
                        '                GameStateUpdateFunc = RaceStateUpdate;\n'
                        '                GameStateDrawFunc = DefaultStateDraw;\n'
                        '            } else {\n'
                        '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                        '                GameStateDrawFunc = RaceStateDraw;\n'
                        '            }\n',
                        '            if (GameKind.numPlayers == 1) {\n'
                        '                GameStateUpdateFunc = RaceStateUpdate;\n'
                        '                GameStateDrawFunc = DefaultStateDraw;\n'
                        '            } else {\n'
                        '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                        '                GameStateDrawFunc = RaceStateDraw;\n'
                        '            }\n'
                        '            if (GameKind.numPlayers > 4) {\n'
                        '                DEBUG_PRINT("bad players %d\\n", GameKind.numPlayers);\n'
                        '            }\n')],
 'emptyif_before_wt2': [('#include <wr/wrWeather.h>\n', '#include <wr/wrWeather.h>\n#include <wr/debugprint.h>\n'),
                        ('            if (GameKind.numPlayers == 1) {\n'
                         '                GameStateUpdateFunc = RaceStateUpdate;\n'
                         '                GameStateDrawFunc = DefaultStateDraw;\n'
                         '            } else {\n'
                         '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                         '                GameStateDrawFunc = RaceStateDraw;\n'
                         '            }\n',
                         '            if (GameKind.numPlayers > 4) {\n'
                         '                DEBUG_PRINT("bad players %d\\n", GameKind.numPlayers);\n'
                         '            }\n'
                         '            if (GameKind.numPlayers == 1) {\n'
                         '                GameStateUpdateFunc = RaceStateUpdate;\n'
                         '                GameStateDrawFunc = DefaultStateDraw;\n'
                         '            } else {\n'
                         '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                         '                GameStateDrawFunc = RaceStateDraw;\n'
                         '            }\n'),
                        ('            if (GameKind.numPlayers == 1) {\n'
                         '                GameStateUpdateFunc = RaceStateUpdate;\n'
                         '                GameStateDrawFunc = DefaultStateDraw;\n'
                         '            } else {\n'
                         '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                         '                GameStateDrawFunc = RaceStateDraw;\n'
                         '            }\n',
                         '            if (GameKind.numPlayers > 4) {\n'
                         '                DEBUG_PRINT("bad players %d\\n", GameKind.numPlayers);\n'
                         '            }\n'
                         '            if (GameKind.numPlayers == 1) {\n'
                         '                GameStateUpdateFunc = RaceStateUpdate;\n'
                         '                GameStateDrawFunc = DefaultStateDraw;\n'
                         '            } else {\n'
                         '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                         '                GameStateDrawFunc = RaceStateDraw;\n'
                         '            }\n')],
 'emptyif_next_after_wt2': [('#include <wr/wrWeather.h>\n', '#include <wr/wrWeather.h>\n#include <wr/debugprint.h>\n'),
                            ('            if (GameKind.numPlayers == 1) {\n'
                             '                GameStateUpdateFunc = RaceStateUpdate;\n'
                             '                GameStateDrawFunc = DefaultStateDraw;\n'
                             '            } else {\n'
                             '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                             '                GameStateDrawFunc = RaceStateDraw;\n'
                             '            }\n',
                             '            if (GameKind.numPlayers == 1) {\n'
                             '                GameStateUpdateFunc = RaceStateUpdate;\n'
                             '                GameStateDrawFunc = DefaultStateDraw;\n'
                             '            } else {\n'
                             '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                             '                GameStateDrawFunc = RaceStateDraw;\n'
                             '            }\n'
                             '            if (NextGameState == REPLAY_STATE) {\n'
                             '                DEBUG_PRINT("replay\\n");\n'
                             '            }\n'),
                            ('            if (GameKind.numPlayers == 1) {\n'
                             '                GameStateUpdateFunc = RaceStateUpdate;\n'
                             '                GameStateDrawFunc = DefaultStateDraw;\n'
                             '            } else {\n'
                             '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                             '                GameStateDrawFunc = RaceStateDraw;\n'
                             '            }\n',
                             '            if (GameKind.numPlayers == 1) {\n'
                             '                GameStateUpdateFunc = RaceStateUpdate;\n'
                             '                GameStateDrawFunc = DefaultStateDraw;\n'
                             '            } else {\n'
                             '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                             '                GameStateDrawFunc = RaceStateDraw;\n'
                             '            }\n'
                             '            if (NextGameState == REPLAY_STATE) {\n'
                             '                DEBUG_PRINT("replay\\n");\n'
                             '            }\n')],
 'emptyif_semicolon_after_wt2': [('#include <wr/wrWeather.h>\n',
                                  '#include <wr/wrWeather.h>\n#include <wr/debugprint.h>\n'),
                                 ('            if (GameKind.numPlayers == 1) {\n'
                                  '                GameStateUpdateFunc = RaceStateUpdate;\n'
                                  '                GameStateDrawFunc = DefaultStateDraw;\n'
                                  '            } else {\n'
                                  '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                                  '                GameStateDrawFunc = RaceStateDraw;\n'
                                  '            }\n',
                                  '            if (GameKind.numPlayers == 1) {\n'
                                  '                GameStateUpdateFunc = RaceStateUpdate;\n'
                                  '                GameStateDrawFunc = DefaultStateDraw;\n'
                                  '            } else {\n'
                                  '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                                  '                GameStateDrawFunc = RaceStateDraw;\n'
                                  '            }\n'
                                  '            if (GameKind.numPlayers > 4)\n'
                                  '                ;\n'),
                                 ('            if (GameKind.numPlayers == 1) {\n'
                                  '                GameStateUpdateFunc = RaceStateUpdate;\n'
                                  '                GameStateDrawFunc = DefaultStateDraw;\n'
                                  '            } else {\n'
                                  '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                                  '                GameStateDrawFunc = RaceStateDraw;\n'
                                  '            }\n',
                                  '            if (GameKind.numPlayers == 1) {\n'
                                  '                GameStateUpdateFunc = RaceStateUpdate;\n'
                                  '                GameStateDrawFunc = DefaultStateDraw;\n'
                                  '            } else {\n'
                                  '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                                  '                GameStateDrawFunc = RaceStateDraw;\n'
                                  '            }\n'
                                  '            if (GameKind.numPlayers > 4)\n'
                                  '                ;\n')],
 'emptyelse_wt2': [('#include <wr/wrWeather.h>\n', '#include <wr/wrWeather.h>\n#include <wr/debugprint.h>\n'),
                   ('            } else {\n'
                    '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                    '                GameStateDrawFunc = RaceStateDraw;\n'
                    '            }\n',
                    '            } else {\n'
                    '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                    '                GameStateDrawFunc = RaceStateDraw;\n'
                    '                if (GameKind.numPlayers > 2) {\n'
                    '                    DEBUG_PRINT("%d players\\n", GameKind.numPlayers);\n'
                    '                }\n'
                    '            }\n'),
                   ('            } else {\n'
                    '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                    '                GameStateDrawFunc = RaceStateDraw;\n'
                    '            }\n',
                    '            } else {\n'
                    '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                    '                GameStateDrawFunc = RaceStateDraw;\n'
                    '                if (GameKind.numPlayers > 2) {\n'
                    '                    DEBUG_PRINT("%d players\\n", GameKind.numPlayers);\n'
                    '                }\n'
                    '            }\n')],
 'elseif_empty_wt2': [('#include <wr/wrWeather.h>\n', '#include <wr/wrWeather.h>\n#include <wr/debugprint.h>\n'),
                      ('            if (GameKind.numPlayers == 1) {\n'
                       '                GameStateUpdateFunc = RaceStateUpdate;\n'
                       '                GameStateDrawFunc = DefaultStateDraw;\n'
                       '            } else {\n',
                       '            if (GameKind.numPlayers == 1) {\n'
                       '                GameStateUpdateFunc = RaceStateUpdate;\n'
                       '                GameStateDrawFunc = DefaultStateDraw;\n'
                       '            } else if (GameKind.numPlayers == 0) {\n'
                       '                DEBUG_PRINT("no players\\n");\n'
                       '            } else {\n'),
                      ('            if (GameKind.numPlayers == 1) {\n'
                       '                GameStateUpdateFunc = RaceStateUpdate;\n'
                       '                GameStateDrawFunc = DefaultStateDraw;\n'
                       '            } else {\n',
                       '            if (GameKind.numPlayers == 1) {\n'
                       '                GameStateUpdateFunc = RaceStateUpdate;\n'
                       '                GameStateDrawFunc = DefaultStateDraw;\n'
                       '            } else if (GameKind.numPlayers == 0) {\n'
                       '                DEBUG_PRINT("no players\\n");\n'
                       '            } else {\n')],
 'after if print addr wt2b': [('#include <wr/wrWeather.h>\n',
                               '#include <wr/wrWeather.h>\n#include <wr/debugprint.h>\n'),
                              ('                GameStateDrawFunc = RaceStateDraw;\n            }\n',
                               '                GameStateDrawFunc = RaceStateDraw;\n'
                               '            }\n'
                               '            if (GameKind.numPlayers > 4) {\n'
                               '                DEBUG_PRINT("bad players %p\\n", &GameKind);\n'
                               '            }\n'),
                              ('                GameStateDrawFunc = RaceStateDraw;\n            }\n',
                               '                GameStateDrawFunc = RaceStateDraw;\n'
                               '            }\n'
                               '            if (GameKind.numPlayers > 4) {\n'
                               '                DEBUG_PRINT("bad players %p\\n", &GameKind);\n'
                               '            }\n')],
 'after if print func wt2b': [('#include <wr/wrWeather.h>\n',
                               '#include <wr/wrWeather.h>\n#include <wr/debugprint.h>\n'),
                              ('                GameStateDrawFunc = RaceStateDraw;\n            }\n',
                               '                GameStateDrawFunc = RaceStateDraw;\n'
                               '            }\n'
                               '            if (GameKind.numPlayers > 4) {\n'
                               '                DEBUG_PRINT("bad players %p\\n", RaceStateDraw);\n'
                               '            }\n'),
                              ('                GameStateDrawFunc = RaceStateDraw;\n            }\n',
                               '                GameStateDrawFunc = RaceStateDraw;\n'
                               '            }\n'
                               '            if (GameKind.numPlayers > 4) {\n'
                               '                DEBUG_PRINT("bad players %p\\n", RaceStateDraw);\n'
                               '            }\n')],
 'after if print invariant wt2b': [('#include <wr/wrWeather.h>\n',
                                    '#include <wr/wrWeather.h>\n#include <wr/debugprint.h>\n'),
                                   ('                GameStateDrawFunc = RaceStateDraw;\n            }\n',
                                    '                GameStateDrawFunc = RaceStateDraw;\n'
                                    '            }\n'
                                    '            if (GameKind.numPlayers > 4) {\n'
                                    '                DEBUG_PRINT("bad players\\n");\n'
                                    '            }\n'),
                                   ('                GameStateDrawFunc = RaceStateDraw;\n            }\n',
                                    '                GameStateDrawFunc = RaceStateDraw;\n'
                                    '            }\n'
                                    '            if (GameKind.numPlayers > 4) {\n'
                                    '                DEBUG_PRINT("bad players\\n");\n'
                                    '            }\n')],
 'after if print next wt2b': [('#include <wr/wrWeather.h>\n',
                               '#include <wr/wrWeather.h>\n#include <wr/debugprint.h>\n'),
                              ('                GameStateDrawFunc = RaceStateDraw;\n            }\n',
                               '                GameStateDrawFunc = RaceStateDraw;\n'
                               '            }\n'
                               '            if (GameKind.numPlayers > 4) {\n'
                               '                DEBUG_PRINT("bad players %d\\n", NextGameState);\n'
                               '            }\n'),
                              ('                GameStateDrawFunc = RaceStateDraw;\n            }\n',
                               '                GameStateDrawFunc = RaceStateDraw;\n'
                               '            }\n'
                               '            if (GameKind.numPlayers > 4) {\n'
                               '                DEBUG_PRINT("bad players %d\\n", NextGameState);\n'
                               '            }\n')],
 'after print name wt2b': [('#include <wr/wrWeather.h>\n', '#include <wr/wrWeather.h>\n#include <wr/debugprint.h>\n'),
                           ('                GameStateDrawFunc = RaceStateDraw;\n            }\n',
                            '                GameStateDrawFunc = RaceStateDraw;\n'
                            '            }\n'
                            '            DEBUG_PRINT("%s\\n", "RACE STATE");\n'),
                           ('                GameStateDrawFunc = RaceStateDraw;\n            }\n',
                            '                GameStateDrawFunc = RaceStateDraw;\n'
                            '            }\n'
                            '            DEBUG_PRINT("%s\\n", "RACE STATE");\n')],
 'before if print next wt2b': [('#include <wr/wrWeather.h>\n',
                                '#include <wr/wrWeather.h>\n#include <wr/debugprint.h>\n'),
                               ('            if (GameKind.numPlayers == 1) {\n'
                                '                GameStateUpdateFunc = RaceStateUpdate;\n'
                                '                GameStateDrawFunc = DefaultStateDraw;\n'
                                '            } else {\n'
                                '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                                '                GameStateDrawFunc = RaceStateDraw;\n'
                                '            }\n',
                                '            if (GameKind.numPlayers > 4) {\n'
                                '                DEBUG_PRINT("bad players %d\\n", NextGameState);\n'
                                '            }\n'
                                '            if (GameKind.numPlayers == 1) {\n'
                                '                GameStateUpdateFunc = RaceStateUpdate;\n'
                                '                GameStateDrawFunc = DefaultStateDraw;\n'
                                '            } else {\n'
                                '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                                '                GameStateDrawFunc = RaceStateDraw;\n'
                                '            }\n'),
                               ('            if (GameKind.numPlayers == 1) {\n'
                                '                GameStateUpdateFunc = RaceStateUpdate;\n'
                                '                GameStateDrawFunc = DefaultStateDraw;\n'
                                '            } else {\n'
                                '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                                '                GameStateDrawFunc = RaceStateDraw;\n'
                                '            }\n',
                                '            if (GameKind.numPlayers > 4) {\n'
                                '                DEBUG_PRINT("bad players %d\\n", NextGameState);\n'
                                '            }\n'
                                '            if (GameKind.numPlayers == 1) {\n'
                                '                GameStateUpdateFunc = RaceStateUpdate;\n'
                                '                GameStateDrawFunc = DefaultStateDraw;\n'
                                '            } else {\n'
                                '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                                '                GameStateDrawFunc = RaceStateDraw;\n'
                                '            }\n')],
 'block around wt2b': [('            if (GameKind.numPlayers == 1) {\n'
                        '                GameStateUpdateFunc = RaceStateUpdate;\n'
                        '                GameStateDrawFunc = DefaultStateDraw;\n'
                        '            } else {\n'
                        '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                        '                GameStateDrawFunc = RaceStateDraw;\n'
                        '            }\n',
                        '            {\n'
                        '            if (GameKind.numPlayers == 1) {\n'
                        '                GameStateUpdateFunc = RaceStateUpdate;\n'
                        '                GameStateDrawFunc = DefaultStateDraw;\n'
                        '            } else {\n'
                        '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                        '                GameStateDrawFunc = RaceStateDraw;\n'
                        '            }\n'
                        '            }\n'),
                       ('            if (GameKind.numPlayers == 1) {\n'
                        '                GameStateUpdateFunc = RaceStateUpdate;\n'
                        '                GameStateDrawFunc = DefaultStateDraw;\n'
                        '            } else {\n'
                        '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                        '                GameStateDrawFunc = RaceStateDraw;\n'
                        '            }\n',
                        '            {\n'
                        '            if (GameKind.numPlayers == 1) {\n'
                        '                GameStateUpdateFunc = RaceStateUpdate;\n'
                        '                GameStateDrawFunc = DefaultStateDraw;\n'
                        '            } else {\n'
                        '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                        '                GameStateDrawFunc = RaceStateDraw;\n'
                        '            }\n'
                        '            }\n')],
 'comma if wt2b': [('            if (GameKind.numPlayers == 1) {\n'
                    '                GameStateUpdateFunc = RaceStateUpdate;\n'
                    '                GameStateDrawFunc = DefaultStateDraw;\n'
                    '            } else {\n'
                    '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                    '                GameStateDrawFunc = RaceStateDraw;\n'
                    '            }\n',
                    '            if (GameKind.numPlayers == 1)\n'
                    '                GameStateUpdateFunc = RaceStateUpdate, GameStateDrawFunc = DefaultStateDraw;\n'
                    '            else\n'
                    '                GameStateUpdateFunc = DefaultStateUpdate, GameStateDrawFunc = RaceStateDraw;\n'),
                   ('            if (GameKind.numPlayers == 1) {\n'
                    '                GameStateUpdateFunc = RaceStateUpdate;\n'
                    '                GameStateDrawFunc = DefaultStateDraw;\n'
                    '            } else {\n'
                    '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                    '                GameStateDrawFunc = RaceStateDraw;\n'
                    '            }\n',
                    '            if (GameKind.numPlayers == 1)\n'
                    '                GameStateUpdateFunc = RaceStateUpdate, GameStateDrawFunc = DefaultStateDraw;\n'
                    '            else\n'
                    '                GameStateUpdateFunc = DefaultStateUpdate, GameStateDrawFunc = RaceStateDraw;\n')],
 'dead after goto label wt2b': [('            if (GameKind.numPlayers == 1) {\n'
                                 '                GameStateUpdateFunc = RaceStateUpdate;\n'
                                 '                GameStateDrawFunc = DefaultStateDraw;\n'
                                 '            } else {\n'
                                 '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                                 '                GameStateDrawFunc = RaceStateDraw;\n'
                                 '            }\n',
                                 '            if (GameKind.numPlayers == 1) {\n'
                                 '                GameStateUpdateFunc = RaceStateUpdate;\n'
                                 '                GameStateDrawFunc = DefaultStateDraw;\n'
                                 '                goto race_end;\n'
                                 '                ;\n'
                                 '            } else {\n'
                                 '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                                 '                GameStateDrawFunc = RaceStateDraw;\n'
                                 '            }\n'
                                 '        race_end:\n'),
                                ('            if (GameKind.numPlayers == 1) {\n'
                                 '                GameStateUpdateFunc = RaceStateUpdate;\n'
                                 '                GameStateDrawFunc = DefaultStateDraw;\n'
                                 '            } else {\n'
                                 '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                                 '                GameStateDrawFunc = RaceStateDraw;\n'
                                 '            }\n',
                                 '            if (GameKind.numPlayers == 1) {\n'
                                 '                GameStateUpdateFunc = RaceStateUpdate;\n'
                                 '                GameStateDrawFunc = DefaultStateDraw;\n'
                                 '                goto replay_end;\n'
                                 '                ;\n'
                                 '            } else {\n'
                                 '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                                 '                GameStateDrawFunc = RaceStateDraw;\n'
                                 '            }\n'
                                 '        replay_end:\n')],
 'dowhile0 after wt2b': [('            if (GameKind.numPlayers == 1) {\n'
                          '                GameStateUpdateFunc = RaceStateUpdate;\n'
                          '                GameStateDrawFunc = DefaultStateDraw;\n'
                          '            } else {\n'
                          '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                          '                GameStateDrawFunc = RaceStateDraw;\n'
                          '            }\n',
                          '            if (GameKind.numPlayers == 1) {\n'
                          '                GameStateUpdateFunc = RaceStateUpdate;\n'
                          '                GameStateDrawFunc = DefaultStateDraw;\n'
                          '            } else {\n'
                          '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                          '                GameStateDrawFunc = RaceStateDraw;\n'
                          '            }\n'
                          '            do {} while (0);\n'),
                         ('            if (GameKind.numPlayers == 1) {\n'
                          '                GameStateUpdateFunc = RaceStateUpdate;\n'
                          '                GameStateDrawFunc = DefaultStateDraw;\n'
                          '            } else {\n'
                          '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                          '                GameStateDrawFunc = RaceStateDraw;\n'
                          '            }\n',
                          '            if (GameKind.numPlayers == 1) {\n'
                          '                GameStateUpdateFunc = RaceStateUpdate;\n'
                          '                GameStateDrawFunc = DefaultStateDraw;\n'
                          '            } else {\n'
                          '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                          '                GameStateDrawFunc = RaceStateDraw;\n'
                          '            }\n'
                          '            do {} while (0);\n')],
 'else empty after return wt2b': [('            if (GameKind.numPlayers == 1) {\n'
                                   '                GameStateUpdateFunc = RaceStateUpdate;\n'
                                   '                GameStateDrawFunc = DefaultStateDraw;\n'
                                   '            } else {\n'
                                   '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                                   '                GameStateDrawFunc = RaceStateDraw;\n'
                                   '            }\n',
                                   '            if (GameKind.numPlayers == 1) {\n'
                                   '                GameStateUpdateFunc = RaceStateUpdate;\n'
                                   '                GameStateDrawFunc = DefaultStateDraw;\n'
                                   '            } else {\n'
                                   '                ;\n'
                                   '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                                   '                GameStateDrawFunc = RaceStateDraw;\n'
                                   '            }\n'),
                                  ('            if (GameKind.numPlayers == 1) {\n'
                                   '                GameStateUpdateFunc = RaceStateUpdate;\n'
                                   '                GameStateDrawFunc = DefaultStateDraw;\n'
                                   '            } else {\n'
                                   '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                                   '                GameStateDrawFunc = RaceStateDraw;\n'
                                   '            }\n',
                                   '            if (GameKind.numPlayers == 1) {\n'
                                   '                GameStateUpdateFunc = RaceStateUpdate;\n'
                                   '                GameStateDrawFunc = DefaultStateDraw;\n'
                                   '            } else {\n'
                                   '                ;\n'
                                   '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                                   '                GameStateDrawFunc = RaceStateDraw;\n'
                                   '            }\n')],
 'else print str wt2b': [('#include <wr/wrWeather.h>\n', '#include <wr/wrWeather.h>\n#include <wr/debugprint.h>\n'),
                         ('                GameStateDrawFunc = RaceStateDraw;\n            }\n',
                          '                GameStateDrawFunc = RaceStateDraw;\n'
                          '                DEBUG_PRINT("%d players\\n", GameKind.numPlayers);\n'
                          '            }\n'),
                         ('                GameStateDrawFunc = RaceStateDraw;\n            }\n',
                          '                GameStateDrawFunc = RaceStateDraw;\n'
                          '                DEBUG_PRINT("%d players\\n", GameKind.numPlayers);\n'
                          '            }\n')],
 'empty block after wt2b': [('            if (GameKind.numPlayers == 1) {\n'
                             '                GameStateUpdateFunc = RaceStateUpdate;\n'
                             '                GameStateDrawFunc = DefaultStateDraw;\n'
                             '            } else {\n'
                             '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                             '                GameStateDrawFunc = RaceStateDraw;\n'
                             '            }\n',
                             '            if (GameKind.numPlayers == 1) {\n'
                             '                GameStateUpdateFunc = RaceStateUpdate;\n'
                             '                GameStateDrawFunc = DefaultStateDraw;\n'
                             '            } else {\n'
                             '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                             '                GameStateDrawFunc = RaceStateDraw;\n'
                             '            }\n'
                             '            {}\n'),
                            ('            if (GameKind.numPlayers == 1) {\n'
                             '                GameStateUpdateFunc = RaceStateUpdate;\n'
                             '                GameStateDrawFunc = DefaultStateDraw;\n'
                             '            } else {\n'
                             '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                             '                GameStateDrawFunc = RaceStateDraw;\n'
                             '            }\n',
                             '            if (GameKind.numPlayers == 1) {\n'
                             '                GameStateUpdateFunc = RaceStateUpdate;\n'
                             '                GameStateDrawFunc = DefaultStateDraw;\n'
                             '            } else {\n'
                             '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                             '                GameStateDrawFunc = RaceStateDraw;\n'
                             '            }\n'
                             '            {}\n')],
 'empty stmt after wt2b': [('            if (GameKind.numPlayers == 1) {\n'
                            '                GameStateUpdateFunc = RaceStateUpdate;\n'
                            '                GameStateDrawFunc = DefaultStateDraw;\n'
                            '            } else {\n'
                            '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                            '                GameStateDrawFunc = RaceStateDraw;\n'
                            '            }\n',
                            '            if (GameKind.numPlayers == 1) {\n'
                            '                GameStateUpdateFunc = RaceStateUpdate;\n'
                            '                GameStateDrawFunc = DefaultStateDraw;\n'
                            '            } else {\n'
                            '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                            '                GameStateDrawFunc = RaceStateDraw;\n'
                            '            }\n'
                            '            ;\n'),
                           ('            if (GameKind.numPlayers == 1) {\n'
                            '                GameStateUpdateFunc = RaceStateUpdate;\n'
                            '                GameStateDrawFunc = DefaultStateDraw;\n'
                            '            } else {\n'
                            '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                            '                GameStateDrawFunc = RaceStateDraw;\n'
                            '            }\n',
                            '            if (GameKind.numPlayers == 1) {\n'
                            '                GameStateUpdateFunc = RaceStateUpdate;\n'
                            '                GameStateDrawFunc = DefaultStateDraw;\n'
                            '            } else {\n'
                            '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                            '                GameStateDrawFunc = RaceStateDraw;\n'
                            '            }\n'
                            '            ;\n')],
 'for ever break wt2b': [('            if (GameKind.numPlayers == 1) {\n'
                          '                GameStateUpdateFunc = RaceStateUpdate;\n'
                          '                GameStateDrawFunc = DefaultStateDraw;\n'
                          '            } else {\n'
                          '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                          '                GameStateDrawFunc = RaceStateDraw;\n'
                          '            }\n',
                          '            for (;;) {\n'
                          '            if (GameKind.numPlayers == 1) {\n'
                          '                GameStateUpdateFunc = RaceStateUpdate;\n'
                          '                GameStateDrawFunc = DefaultStateDraw;\n'
                          '            } else {\n'
                          '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                          '                GameStateDrawFunc = RaceStateDraw;\n'
                          '            }\n'
                          '                break;\n'
                          '            }\n'),
                         ('            if (GameKind.numPlayers == 1) {\n'
                          '                GameStateUpdateFunc = RaceStateUpdate;\n'
                          '                GameStateDrawFunc = DefaultStateDraw;\n'
                          '            } else {\n'
                          '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                          '                GameStateDrawFunc = RaceStateDraw;\n'
                          '            }\n',
                          '            for (;;) {\n'
                          '            if (GameKind.numPlayers == 1) {\n'
                          '                GameStateUpdateFunc = RaceStateUpdate;\n'
                          '                GameStateDrawFunc = DefaultStateDraw;\n'
                          '            } else {\n'
                          '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                          '                GameStateDrawFunc = RaceStateDraw;\n'
                          '            }\n'
                          '                break;\n'
                          '            }\n')],
 'goto else wt2b': [('            if (GameKind.numPlayers == 1) {\n'
                     '                GameStateUpdateFunc = RaceStateUpdate;\n'
                     '                GameStateDrawFunc = DefaultStateDraw;\n'
                     '            } else {\n'
                     '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                     '                GameStateDrawFunc = RaceStateDraw;\n'
                     '            }\n',
                     '            if (GameKind.numPlayers != 1) goto race_multi;\n'
                     '                GameStateUpdateFunc = RaceStateUpdate;\n'
                     '                GameStateDrawFunc = DefaultStateDraw;\n'
                     '                goto race_end;\n'
                     '        race_multi:\n'
                     '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                     '                GameStateDrawFunc = RaceStateDraw;\n'
                     '        race_end:\n'),
                    ('            if (GameKind.numPlayers == 1) {\n'
                     '                GameStateUpdateFunc = RaceStateUpdate;\n'
                     '                GameStateDrawFunc = DefaultStateDraw;\n'
                     '            } else {\n'
                     '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                     '                GameStateDrawFunc = RaceStateDraw;\n'
                     '            }\n',
                     '            if (GameKind.numPlayers != 1) goto replay_multi;\n'
                     '                GameStateUpdateFunc = RaceStateUpdate;\n'
                     '                GameStateDrawFunc = DefaultStateDraw;\n'
                     '                goto replay_end;\n'
                     '        replay_multi:\n'
                     '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                     '                GameStateDrawFunc = RaceStateDraw;\n'
                     '        replay_end:\n')],
 'goto join wt2b': [('            if (GameKind.numPlayers == 1) {\n'
                     '                GameStateUpdateFunc = RaceStateUpdate;\n'
                     '                GameStateDrawFunc = DefaultStateDraw;\n'
                     '            } else {\n'
                     '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                     '                GameStateDrawFunc = RaceStateDraw;\n'
                     '            }\n',
                     '            if (GameKind.numPlayers == 1) {\n'
                     '                GameStateUpdateFunc = RaceStateUpdate;\n'
                     '                GameStateDrawFunc = DefaultStateDraw;\n'
                     '                goto race_end;\n'
                     '            } else {\n'
                     '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                     '                GameStateDrawFunc = RaceStateDraw;\n'
                     '            }\n'
                     '        race_end:\n'),
                    ('            if (GameKind.numPlayers == 1) {\n'
                     '                GameStateUpdateFunc = RaceStateUpdate;\n'
                     '                GameStateDrawFunc = DefaultStateDraw;\n'
                     '            } else {\n'
                     '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                     '                GameStateDrawFunc = RaceStateDraw;\n'
                     '            }\n',
                     '            if (GameKind.numPlayers == 1) {\n'
                     '                GameStateUpdateFunc = RaceStateUpdate;\n'
                     '                GameStateDrawFunc = DefaultStateDraw;\n'
                     '                goto replay_end;\n'
                     '            } else {\n'
                     '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                     '                GameStateDrawFunc = RaceStateDraw;\n'
                     '            }\n'
                     '        replay_end:\n')],
 'if semicolon else wt2b': [('            if (GameKind.numPlayers == 1) {\n'
                             '                GameStateUpdateFunc = RaceStateUpdate;\n'
                             '                GameStateDrawFunc = DefaultStateDraw;\n'
                             '            } else {\n'
                             '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                             '                GameStateDrawFunc = RaceStateDraw;\n'
                             '            }\n',
                             '            if (GameKind.numPlayers != 1) ; else {\n'
                             '                GameStateUpdateFunc = RaceStateUpdate;\n'
                             '                GameStateDrawFunc = DefaultStateDraw;\n'
                             '            }\n'
                             '            if (GameKind.numPlayers != 1) {\n'
                             '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                             '                GameStateDrawFunc = RaceStateDraw;\n'
                             '            }\n'),
                            ('            if (GameKind.numPlayers == 1) {\n'
                             '                GameStateUpdateFunc = RaceStateUpdate;\n'
                             '                GameStateDrawFunc = DefaultStateDraw;\n'
                             '            } else {\n'
                             '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                             '                GameStateDrawFunc = RaceStateDraw;\n'
                             '            }\n',
                             '            if (GameKind.numPlayers != 1) ; else {\n'
                             '                GameStateUpdateFunc = RaceStateUpdate;\n'
                             '                GameStateDrawFunc = DefaultStateDraw;\n'
                             '            }\n'
                             '            if (GameKind.numPlayers != 1) {\n'
                             '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                             '                GameStateDrawFunc = RaceStateDraw;\n'
                             '            }\n')],
 'if0 after wt2b': [('            if (GameKind.numPlayers == 1) {\n'
                     '                GameStateUpdateFunc = RaceStateUpdate;\n'
                     '                GameStateDrawFunc = DefaultStateDraw;\n'
                     '            } else {\n'
                     '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                     '                GameStateDrawFunc = RaceStateDraw;\n'
                     '            }\n',
                     '            if (GameKind.numPlayers == 1) {\n'
                     '                GameStateUpdateFunc = RaceStateUpdate;\n'
                     '                GameStateDrawFunc = DefaultStateDraw;\n'
                     '            } else {\n'
                     '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                     '                GameStateDrawFunc = RaceStateDraw;\n'
                     '            }\n'
                     '            if (0) {}\n'),
                    ('            if (GameKind.numPlayers == 1) {\n'
                     '                GameStateUpdateFunc = RaceStateUpdate;\n'
                     '                GameStateDrawFunc = DefaultStateDraw;\n'
                     '            } else {\n'
                     '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                     '                GameStateDrawFunc = RaceStateDraw;\n'
                     '            }\n',
                     '            if (GameKind.numPlayers == 1) {\n'
                     '                GameStateUpdateFunc = RaceStateUpdate;\n'
                     '                GameStateDrawFunc = DefaultStateDraw;\n'
                     '            } else {\n'
                     '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                     '                GameStateDrawFunc = RaceStateDraw;\n'
                     '            }\n'
                     '            if (0) {}\n')],
 'if1 wrap wt2b': [('            if (GameKind.numPlayers == 1) {\n'
                    '                GameStateUpdateFunc = RaceStateUpdate;\n'
                    '                GameStateDrawFunc = DefaultStateDraw;\n'
                    '            } else {\n'
                    '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                    '                GameStateDrawFunc = RaceStateDraw;\n'
                    '            }\n',
                    '            if (1) {\n'
                    '            if (GameKind.numPlayers == 1) {\n'
                    '                GameStateUpdateFunc = RaceStateUpdate;\n'
                    '                GameStateDrawFunc = DefaultStateDraw;\n'
                    '            } else {\n'
                    '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                    '                GameStateDrawFunc = RaceStateDraw;\n'
                    '            }\n'
                    '            }\n'),
                   ('            if (GameKind.numPlayers == 1) {\n'
                    '                GameStateUpdateFunc = RaceStateUpdate;\n'
                    '                GameStateDrawFunc = DefaultStateDraw;\n'
                    '            } else {\n'
                    '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                    '                GameStateDrawFunc = RaceStateDraw;\n'
                    '            }\n',
                    '            if (1) {\n'
                    '            if (GameKind.numPlayers == 1) {\n'
                    '                GameStateUpdateFunc = RaceStateUpdate;\n'
                    '                GameStateDrawFunc = DefaultStateDraw;\n'
                    '            } else {\n'
                    '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                    '                GameStateDrawFunc = RaceStateDraw;\n'
                    '            }\n'
                    '            }\n')],
 'label after wt2b': [('            if (GameKind.numPlayers == 1) {\n'
                       '                GameStateUpdateFunc = RaceStateUpdate;\n'
                       '                GameStateDrawFunc = DefaultStateDraw;\n'
                       '            } else {\n'
                       '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                       '                GameStateDrawFunc = RaceStateDraw;\n'
                       '            }\n',
                       '            if (GameKind.numPlayers == 1) {\n'
                       '                GameStateUpdateFunc = RaceStateUpdate;\n'
                       '                GameStateDrawFunc = DefaultStateDraw;\n'
                       '            } else {\n'
                       '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                       '                GameStateDrawFunc = RaceStateDraw;\n'
                       '            }\n'
                       '        race_end:\n'),
                      ('            if (GameKind.numPlayers == 1) {\n'
                       '                GameStateUpdateFunc = RaceStateUpdate;\n'
                       '                GameStateDrawFunc = DefaultStateDraw;\n'
                       '            } else {\n'
                       '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                       '                GameStateDrawFunc = RaceStateDraw;\n'
                       '            }\n',
                       '            if (GameKind.numPlayers == 1) {\n'
                       '                GameStateUpdateFunc = RaceStateUpdate;\n'
                       '                GameStateDrawFunc = DefaultStateDraw;\n'
                       '            } else {\n'
                       '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                       '                GameStateDrawFunc = RaceStateDraw;\n'
                       '            }\n'
                       '        replay_end:\n')],
 'label before if wt2b': [('            if (GameKind.numPlayers == 1) {\n'
                           '                GameStateUpdateFunc = RaceStateUpdate;\n'
                           '                GameStateDrawFunc = DefaultStateDraw;\n'
                           '            } else {\n'
                           '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                           '                GameStateDrawFunc = RaceStateDraw;\n'
                           '            }\n',
                           '        race_top:\n'
                           '            if (GameKind.numPlayers == 1) {\n'
                           '                GameStateUpdateFunc = RaceStateUpdate;\n'
                           '                GameStateDrawFunc = DefaultStateDraw;\n'
                           '            } else {\n'
                           '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                           '                GameStateDrawFunc = RaceStateDraw;\n'
                           '            }\n'),
                          ('            if (GameKind.numPlayers == 1) {\n'
                           '                GameStateUpdateFunc = RaceStateUpdate;\n'
                           '                GameStateDrawFunc = DefaultStateDraw;\n'
                           '            } else {\n'
                           '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                           '                GameStateDrawFunc = RaceStateDraw;\n'
                           '            }\n',
                           '        replay_top:\n'
                           '            if (GameKind.numPlayers == 1) {\n'
                           '                GameStateUpdateFunc = RaceStateUpdate;\n'
                           '                GameStateDrawFunc = DefaultStateDraw;\n'
                           '            } else {\n'
                           '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                           '                GameStateDrawFunc = RaceStateDraw;\n'
                           '            }\n')],
 'switch np wt2b': [('            if (GameKind.numPlayers == 1) {\n'
                     '                GameStateUpdateFunc = RaceStateUpdate;\n'
                     '                GameStateDrawFunc = DefaultStateDraw;\n'
                     '            } else {\n'
                     '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                     '                GameStateDrawFunc = RaceStateDraw;\n'
                     '            }\n',
                     '            switch (GameKind.numPlayers) {\n'
                     '            case 1:\n'
                     '                GameStateUpdateFunc = RaceStateUpdate;\n'
                     '                GameStateDrawFunc = DefaultStateDraw;\n'
                     '                break;\n'
                     '            default:\n'
                     '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                     '                GameStateDrawFunc = RaceStateDraw;\n'
                     '                break;\n'
                     '            }\n'),
                    ('            if (GameKind.numPlayers == 1) {\n'
                     '                GameStateUpdateFunc = RaceStateUpdate;\n'
                     '                GameStateDrawFunc = DefaultStateDraw;\n'
                     '            } else {\n'
                     '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                     '                GameStateDrawFunc = RaceStateDraw;\n'
                     '            }\n',
                     '            switch (GameKind.numPlayers) {\n'
                     '            case 1:\n'
                     '                GameStateUpdateFunc = RaceStateUpdate;\n'
                     '                GameStateDrawFunc = DefaultStateDraw;\n'
                     '                break;\n'
                     '            default:\n'
                     '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                     '                GameStateDrawFunc = RaceStateDraw;\n'
                     '                break;\n'
                     '            }\n')],
 'ternary stmt void wt2b': [('            if (GameKind.numPlayers == 1) {\n'
                             '                GameStateUpdateFunc = RaceStateUpdate;\n'
                             '                GameStateDrawFunc = DefaultStateDraw;\n'
                             '            } else {\n'
                             '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                             '                GameStateDrawFunc = RaceStateDraw;\n'
                             '            }\n',
                             '            (void)(GameKind.numPlayers == 1 ? (GameStateUpdateFunc = RaceStateUpdate, '
                             'GameStateDrawFunc = DefaultStateDraw)\n'
                             '                                     : (GameStateUpdateFunc = DefaultStateUpdate, '
                             'GameStateDrawFunc = RaceStateDraw));\n'),
                            ('            if (GameKind.numPlayers == 1) {\n'
                             '                GameStateUpdateFunc = RaceStateUpdate;\n'
                             '                GameStateDrawFunc = DefaultStateDraw;\n'
                             '            } else {\n'
                             '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                             '                GameStateDrawFunc = RaceStateDraw;\n'
                             '            }\n',
                             '            (void)(GameKind.numPlayers == 1 ? (GameStateUpdateFunc = RaceStateUpdate, '
                             'GameStateDrawFunc = DefaultStateDraw)\n'
                             '                                     : (GameStateUpdateFunc = DefaultStateUpdate, '
                             'GameStateDrawFunc = RaceStateDraw));\n')],
 'ternary stmt wt2b': [('            if (GameKind.numPlayers == 1) {\n'
                        '                GameStateUpdateFunc = RaceStateUpdate;\n'
                        '                GameStateDrawFunc = DefaultStateDraw;\n'
                        '            } else {\n'
                        '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                        '                GameStateDrawFunc = RaceStateDraw;\n'
                        '            }\n',
                        '            GameKind.numPlayers == 1 ? (GameStateUpdateFunc = RaceStateUpdate, '
                        'GameStateDrawFunc = DefaultStateDraw)\n'
                        '                                     : (GameStateUpdateFunc = DefaultStateUpdate, '
                        'GameStateDrawFunc = RaceStateDraw);\n'),
                       ('            if (GameKind.numPlayers == 1) {\n'
                        '                GameStateUpdateFunc = RaceStateUpdate;\n'
                        '                GameStateDrawFunc = DefaultStateDraw;\n'
                        '            } else {\n'
                        '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                        '                GameStateDrawFunc = RaceStateDraw;\n'
                        '            }\n',
                        '            GameKind.numPlayers == 1 ? (GameStateUpdateFunc = RaceStateUpdate, '
                        'GameStateDrawFunc = DefaultStateDraw)\n'
                        '                                     : (GameStateUpdateFunc = DefaultStateUpdate, '
                        'GameStateDrawFunc = RaceStateDraw);\n')],
 'then print str wt2b': [('#include <wr/wrWeather.h>\n', '#include <wr/wrWeather.h>\n#include <wr/debugprint.h>\n'),
                         ('                GameStateDrawFunc = DefaultStateDraw;\n            } else {\n',
                          '                GameStateDrawFunc = DefaultStateDraw;\n'
                          '                DEBUG_PRINT("1 player\\n");\n'
                          '            } else {\n'),
                         ('                GameStateDrawFunc = DefaultStateDraw;\n            } else {\n',
                          '                GameStateDrawFunc = DefaultStateDraw;\n'
                          '                DEBUG_PRINT("1 player\\n");\n'
                          '            } else {\n')],
 'while0 print wt2b': [('            if (GameKind.numPlayers == 1) {\n'
                        '                GameStateUpdateFunc = RaceStateUpdate;\n'
                        '                GameStateDrawFunc = DefaultStateDraw;\n'
                        '            } else {\n'
                        '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                        '                GameStateDrawFunc = RaceStateDraw;\n'
                        '            }\n',
                        '            if (GameKind.numPlayers == 1) {\n'
                        '                GameStateUpdateFunc = RaceStateUpdate;\n'
                        '                GameStateDrawFunc = DefaultStateDraw;\n'
                        '            } else {\n'
                        '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                        '                GameStateDrawFunc = RaceStateDraw;\n'
                        '            }\n'
                        '            while (0) {}\n'),
                       ('            if (GameKind.numPlayers == 1) {\n'
                        '                GameStateUpdateFunc = RaceStateUpdate;\n'
                        '                GameStateDrawFunc = DefaultStateDraw;\n'
                        '            } else {\n'
                        '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                        '                GameStateDrawFunc = RaceStateDraw;\n'
                        '            }\n',
                        '            if (GameKind.numPlayers == 1) {\n'
                        '                GameStateUpdateFunc = RaceStateUpdate;\n'
                        '                GameStateDrawFunc = DefaultStateDraw;\n'
                        '            } else {\n'
                        '                GameStateUpdateFunc = DefaultStateUpdate;\n'
                        '                GameStateDrawFunc = RaceStateDraw;\n'
                        '            }\n'
                        '            while (0) {}\n')]}

TRIED = {'diag_ptrstore': "2026-12-04: 57/55 against the source's 60/56; seeded from an earlier agent's scratch file",
 'boolhelper': "2026-12-04: 60/56 against the source's 60/56; seeded from an earlier agent's scratch file",
 'numhelper': "2026-12-04: 285/304 against the source's 60/56; seeded from an earlier agent's scratch file",
 'init_after_if': "2026-12-05: 11/6 against the source's 8/4",
 'local_fnptrs': "2026-12-05: 344/282 against the source's 8/4",
 'voidptr': "2026-12-06: 5/3 against the source's 8/4; fakematch",
 'bytes': "2026-12-06: 5/3 against the source's 8/4; fakematch",
 'idx0': "2026-12-06: 8/4 against the source's 8/4",
 'derefaddr': "2026-12-06: 8/4 against the source's 8/4",
 'rhscast': "2026-12-06: 8/4 against the source's 8/4",
 's32cast': "2026-12-06: 5/3 against the source's 8/4; fakematch",
 'ptrlocal': "2026-12-06: 170/227 against the source's 8/4",
 'ptrlocal_cast': "2026-12-06: 167/226 against the source's 8/4",
 'helper': "2026-12-06: 8/4 against the source's 8/4",
 'dowhile0': "2026-12-06: 8/4 against the source's 8/4",
 'dowhile0brk': "2026-12-06: 8/4 against the source's 8/4",
 'gotoskip': "2026-12-06: 8/4 against the source's 8/4",
 'deadafter': "2026-12-06: 8/4 against the source's 8/4",
 'local_straight': "2026-12-07: 8/4 against the source's 8/4",
 'cseoff_local_straight': "2026-12-07: 0/0 against the source's 8/4; fakematch",
 'u32local_switch': "2026-12-10: 170/227 against the source's 8/4; 2026-12-10 session",
 'enumlocal_switch': "2026-12-10: 8/4 against the source's 8/4; 2026-12-10 session",
 'cast_u32_switch': "2026-12-10: 8/4 against the source's 8/4; 2026-12-10 session",
 'cast_enum_switch': "2026-12-10: 8/4 against the source's 8/4; 2026-12-10 session",
 'block_extern': "2026-12-10: 8/4 against the source's 8/4; 2026-12-10 session",
 'castlvalue': "2026-12-10: 8/4 against the source's 8/4; 2026-12-10 session",
 'cur_in': "2026-12-10: 11/5 against the source's 8/4; 2026-12-10 session",
 'tail_in': "2026-12-10: 84/19 against the source's 8/4; 2026-12-10 session",
 'if0_report': "2026-12-10: 8/4 against the source's 8/4; 2026-12-10 session",
 'static_const': "2026-12-10: 8/4 against the source's 8/4; 2026-12-10 session",
 'while0': "2026-12-10: 8/4 against the source's 8/4; 2026-12-10 session",
 'const_local': "2026-12-10: 8/4 against the source's 8/4; 2026-12-10 session",
 'loop_if': "2026-12-10: 134/59 against the source's 8/4; 2026-12-10 session",
 'fnnull': "2026-12-10: 35/10 against the source's 8/4; 2026-12-10 session",
 'globaloptoff_local_straight': "2026-12-10: 0/0 against the source's 8/4; matches with #pragma global_optimizer off "
                                'around main; fakematch',
 'c_u32': "2026-12-16: 8/4 against the source's 8/4; 2026-12-16 session",
 'c_enum': "2026-12-16: 8/4 against the source's 8/4; 2026-12-16 session",
 'c_int': "2026-12-16: 8/4 against the source's 8/4; 2026-12-16 session",
 'c_long': "2026-12-16: 8/4 against the source's 8/4; 2026-12-16 session",
 'c_ulong': "2026-12-16: 8/4 against the source's 8/4; 2026-12-16 session",
 'l_for1': "2026-12-16: 134/59 against the source's 8/4; 2026-12-16 session",
 'l_for1_both': "2026-12-16: 143/59 against the source's 8/4; 2026-12-16 session",
 'l_for2_brk': "2026-12-16: 31/8 against the source's 8/4; 2026-12-16 session",
 'l_while1_brk': "2026-12-16: 8/4 against the source's 8/4; 2026-12-16 session",
 'l_for_ever_brk': "2026-12-16: 8/4 against the source's 8/4; 2026-12-16 session",
 'l_dead_after_loop': "2026-12-16: 262/268 against the source's 8/4; 2026-12-16 session",
 'l_trip_after': "2026-12-16: 8/6 against the source's 8/4; 2026-12-16 session",
 'p_localflag': "2026-12-16: 170/227 against the source's 8/4; 2026-12-16 session",
 'p_chain': "2026-12-16: 165/199 against the source's 8/4; 2026-12-16 session",
 'p_outerflag': "2026-12-16: 170/227 against the source's 8/4; 2026-12-16 session",
 'p_selfcmp': "2026-12-16: 8/4 against the source's 8/4; 2026-12-16 session",
 'p_addr': "2026-12-16: 30/10 against the source's 8/4; 2026-12-16 session",
 'p_mul0': "2026-12-16: 8/4 against the source's 8/4; 2026-12-16 session",
 'p_sub': "2026-12-16: 8/4 against the source's 8/4; 2026-12-16 session",
 'lead_unroll_before': "2026-12-16: 390/213 against the source's 8/4; fakematch",
 'lead_unroll_else': "2026-12-16: 387/213 against the source's 8/4; fakematch",
 'lead_unroll3_before': "2026-12-16: 390/213 against the source's 8/4; fakematch",
 'lead_chain_before': "2026-12-16: 262/268 against the source's 8/4; fakematch",
 'lead_loopflag_before': "2026-12-16: 180/211 against the source's 8/4; fakematch",
 'lead_loopflag_else': "2026-12-16: 180/211 against the source's 8/4; fakematch",
 'slothelper_proto': "2026-12-17: 8/4 against the source's 8/4; inline helper taking the two slots' addresses, the if "
                     'inside it: the inliner substitutes &x and folds *&x before the IR, no change (2026-12-17)',
 'slothelper_unproto': "2026-12-17: 8/4 against the source's 8/4; inline helper taking the two slots' addresses, the "
                       'if inside it: the inliner substitutes &x and folds *&x before the IR, no change (2026-12-17)',
 'ptrlocal_both': "2026-12-17: 6/6 against the source's 8/4; pointer local set before the if, stored through in both "
                  'branches: the IR keeps the indirect store (PropagateExpressions folds only within a block), so the '
                  'reload appears, but the backend keeps li rX,sym@sda21; stw 0(rX) (6/6) (2026-12-17); fakematch',
 'wt1_sw_int': "2026-12-17: 8/4 against the source's 8/4",
 'wt1_sw_s16': "2026-12-17: 11/5 against the source's 8/4",
 'wt1_cur_int': "2026-12-17: 8/4 against the source's 8/4",
 'wt1_cur_enum': "2026-12-17: 8/4 against the source's 8/4",
 'wt1_cur_u32': "2026-12-17: 8/4 against the source's 8/4",
 'wt1_loc_int': "2026-12-17: 170/227 against the source's 8/4",
 'wt1_loc_s32': "2026-12-17: 170/227 against the source's 8/4",
 'wt1_loc_s16': "2026-12-17: 173/228 against the source's 8/4",
 'wt1_loc_enum_first': "2026-12-17: 8/4 against the source's 8/4",
 'wt1_loc_int_first': "2026-12-17: 170/227 against the source's 8/4",
 'wt1_h_enum': "2026-12-17: 8/4 against the source's 8/4",
 'wt1_h_int': "2026-12-17: 8/4 against the source's 8/4",
 'wt1_h_s32': "2026-12-17: 165/199 against the source's 8/4",
 'wt1_h_u32': "2026-12-17: 8/4 against the source's 8/4",
 'wt1_h_s16': "2026-12-17: 7/5 against the source's 8/4",
 'wt1_h_enum_run': "2026-12-17: 8/4 against the source's 8/4",
 'wt1_h_int_run': "2026-12-17: 8/4 against the source's 8/4",
 'wt1_h_enum_noinl': "2026-12-17: 8/4 against the source's 8/4",
 'wt1_h_int_noinl': "2026-12-17: 8/4 against the source's 8/4",
 'wt1_elif_ne1': "2026-12-17: 10/6 against the source's 8/4",
 'wt1_elif_gt1': "2026-12-17: 10/6 against the source's 8/4",
 'wt1_elif_ge2': "2026-12-17: 12/8 against the source's 8/4",
 'wt1_two_ne': "2026-12-17: 14/8 against the source's 8/4",
 'wt1_two_gt': "2026-12-17: 14/8 against the source's 8/4",
 'wt1_two_ge': "2026-12-17: 14/8 against the source's 8/4",
 'wt1_elif_ne1_race_only': "2026-12-17: 9/5 against the source's 8/4",
 'wt1_plus0': "2026-12-17: 8/4 against the source's 8/4",
 'wt1_or0': "2026-12-17: 8/4 against the source's 8/4",
 'wt1_plusWAVE': "2026-12-17: 8/4 against the source's 8/4",
 'wt1_castint': "2026-12-17: 8/4 against the source's 8/4",
 'wt1_castenum': "2026-12-17: 8/4 against the source's 8/4",
 'wt1_minus0': "2026-12-17: 8/4 against the source's 8/4",
 'fresh_rewrite_wt2': "2026-12-17: 10/4 against the source's 8/4; wt2 2026-12-17: fresh rewrite from the asm reaches "
                      "today's source (only the default's Current store moves); <= 1 and > 1 tests no better",
 'le1_wt2': "2026-12-17: 10/6 against the source's 8/4; wt2 2026-12-17: fresh rewrite from the asm reaches today's "
            "source (only the default's Current store moves); <= 1 and > 1 tests no better",
 'gt1_swapped_wt2': "2026-12-17: 17/5 against the source's 8/4; wt2 2026-12-17: fresh rewrite from the asm reaches "
                    "today's source (only the default's Current store moves); <= 1 and > 1 tests no better",
 'emptyif_after_wt2': "2026-12-17: 9/5 against the source's 8/4; wt2 2026-12-17: a stripped debug check with an empty "
                      'body (if with DEBUG_PRINT) before or after the if, or in the else, no kill (8/4 to 12/8)',
 'emptyif_before_wt2': "2026-12-17: 10/6 against the source's 8/4; wt2 2026-12-17: a stripped debug check with an "
                       'empty body (if with DEBUG_PRINT) before or after the if, or in the else, no kill (8/4 to 12/8)',
 'emptyif_next_after_wt2': "2026-12-17: 8/4 against the source's 8/4; wt2 2026-12-17: a stripped debug check with an "
                           'empty body (if with DEBUG_PRINT) before or after the if, or in the else, no kill (8/4 to '
                           '12/8)',
 'emptyif_semicolon_after_wt2': "2026-12-17: 8/4 against the source's 8/4; wt2 2026-12-17: a stripped debug check with "
                                'an empty body (if with DEBUG_PRINT) before or after the if, or in the else, no kill '
                                '(8/4 to 12/8)',
 'emptyelse_wt2': "2026-12-17: 10/6 against the source's 8/4; wt2 2026-12-17: a stripped debug check with an empty "
                  'body (if with DEBUG_PRINT) before or after the if, or in the else, no kill (8/4 to 12/8)',
 'elseif_empty_wt2': "2026-12-17: 12/8 against the source's 8/4; wt2 2026-12-17: a stripped debug check with an empty "
                     'body (if with DEBUG_PRINT) before or after the if, or in the else, no kill (8/4 to 12/8)',
 'after if print addr wt2b': "2026-12-17: 8/4 against the source's 8/4; wt2 2026-12-17 control-flow shapes for a "
                             'predecessor-less block at the join',
 'after if print func wt2b': "2026-12-17: 8/4 against the source's 8/4; wt2 2026-12-17 control-flow shapes for a "
                             'predecessor-less block at the join',
 'after if print invariant wt2b': "2026-12-17: 8/4 against the source's 8/4; wt2 2026-12-17 control-flow shapes for a "
                                  'predecessor-less block at the join',
 'after if print next wt2b': "2026-12-17: 8/4 against the source's 8/4; wt2 2026-12-17 control-flow shapes for a "
                             'predecessor-less block at the join',
 'after print name wt2b': "2026-12-17: 8/4 against the source's 8/4; wt2 2026-12-17 control-flow shapes for a "
                          'predecessor-less block at the join',
 'before if print next wt2b': "2026-12-17: 8/4 against the source's 8/4; wt2 2026-12-17 control-flow shapes for a "
                              'predecessor-less block at the join',
 'block around wt2b': "2026-12-17: 8/4 against the source's 8/4; wt2 2026-12-17 control-flow shapes for a "
                      'predecessor-less block at the join',
 'comma if wt2b': "2026-12-17: 8/4 against the source's 8/4; wt2 2026-12-17 control-flow shapes for a predecessor-less "
                  'block at the join',
 'dead after goto label wt2b': "2026-12-17: 8/4 against the source's 8/4; wt2 2026-12-17 control-flow shapes for a "
                               'predecessor-less block at the join',
 'dowhile0 after wt2b': "2026-12-17: 8/4 against the source's 8/4; wt2 2026-12-17 control-flow shapes for a "
                        'predecessor-less block at the join',
 'else empty after return wt2b': "2026-12-17: 8/4 against the source's 8/4; wt2 2026-12-17 control-flow shapes for a "
                                 'predecessor-less block at the join',
 'else print str wt2b': "2026-12-17: 8/4 against the source's 8/4; wt2 2026-12-17 control-flow shapes for a "
                        'predecessor-less block at the join',
 'empty block after wt2b': "2026-12-17: 8/4 against the source's 8/4; wt2 2026-12-17 control-flow shapes for a "
                           'predecessor-less block at the join',
 'empty stmt after wt2b': "2026-12-17: 8/4 against the source's 8/4; wt2 2026-12-17 control-flow shapes for a "
                          'predecessor-less block at the join',
 'for ever break wt2b': "2026-12-17: 8/4 against the source's 8/4; wt2 2026-12-17 control-flow shapes for a "
                        'predecessor-less block at the join',
 'goto else wt2b': "2026-12-17: 8/4 against the source's 8/4; wt2 2026-12-17 control-flow shapes for a "
                   'predecessor-less block at the join',
 'goto join wt2b': "2026-12-17: 8/4 against the source's 8/4; wt2 2026-12-17 control-flow shapes for a "
                   'predecessor-less block at the join',
 'if semicolon else wt2b': "2026-12-17: 14/8 against the source's 8/4; wt2 2026-12-17 control-flow shapes for a "
                           'predecessor-less block at the join',
 'if0 after wt2b': "2026-12-17: 8/4 against the source's 8/4; wt2 2026-12-17 control-flow shapes for a "
                   'predecessor-less block at the join',
 'if1 wrap wt2b': "2026-12-17: 8/4 against the source's 8/4; wt2 2026-12-17 control-flow shapes for a predecessor-less "
                  'block at the join',
 'label after wt2b': "2026-12-17: 8/4 against the source's 8/4; wt2 2026-12-17 control-flow shapes for a "
                     'predecessor-less block at the join',
 'label before if wt2b': "2026-12-17: 8/4 against the source's 8/4; wt2 2026-12-17 control-flow shapes for a "
                         'predecessor-less block at the join',
 'switch np wt2b': "2026-12-17: 29/8 against the source's 8/4; wt2 2026-12-17 control-flow shapes for a "
                   'predecessor-less block at the join',
 'ternary stmt void wt2b': "2026-12-17: 381/256 against the source's 8/4; wt2 2026-12-17 control-flow shapes for a "
                           'predecessor-less block at the join',
 'ternary stmt wt2b': "2026-12-17: 258/271 against the source's 8/4; wt2 2026-12-17 control-flow shapes for a "
                      'predecessor-less block at the join',
 'then print str wt2b': "2026-12-17: 8/4 against the source's 8/4; wt2 2026-12-17 control-flow shapes for a "
                        'predecessor-less block at the join',
 'while0 print wt2b': "2026-12-17: 8/4 against the source's 8/4; wt2 2026-12-17 control-flow shapes for a "
                      'predecessor-less block at the join'}
