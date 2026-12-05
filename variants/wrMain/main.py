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
                   '            }\n')]}

TRIED = {'diag_ptrstore': "2026-12-04: 57/55 against the source's 60/56; seeded from an earlier agent's scratch file",
 'boolhelper': "2026-12-04: 60/56 against the source's 60/56; seeded from an earlier agent's scratch file",
 'numhelper': "2026-12-04: 285/304 against the source's 60/56; seeded from an earlier agent's scratch file",
 'init_after_if': "2026-12-05: 11/6 against the source's 8/4",
 'local_fnptrs': "2026-12-05: 344/282 against the source's 8/4"}
