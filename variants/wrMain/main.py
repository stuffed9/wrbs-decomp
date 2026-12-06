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
                '            CurrentGameStateName = "RACE STATE";')]}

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
 'deadafter': "2026-12-06: 8/4 against the source's 8/4"}
