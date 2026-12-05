# Spellings tried on wrMainMenu:DrawChampionshipDayWeatherTableFadeOut, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'total after SetFont': [('    total = 0;\n    if (CharToCourseTransitionVal > 60.0f) {',
                          '    if (CharToCourseTransitionVal > 60.0f) {'),
                         ('    SetFont(8);\n    iconX = 136;', '    SetFont(8);\n    total = 0;\n    iconX = 136;')],
 'if (int)': [('        t = CharToCourseTransitionVal - 60.0f;\n'
               '        step = (s32)t;\n'
               '        if (10 - (s32)t < 0) {\n'
               '            x = WeatherIconSlideX[0];\n'
               '        } else {\n'
               '            x = WeatherIconSlideX[10 - step];\n'
               '        }\n',
               '        t = CharToCourseTransitionVal - 60.0f;\n'
               '        step = (s32)t;\n'
               '        if (10 - (int)t < 0) {\n'
               '            x = WeatherIconSlideX[0];\n'
               '        } else {\n'
               '            x = WeatherIconSlideX[10 - step];\n'
               '        }\n')],
 'step = 10 - (s32)t': [('        t = CharToCourseTransitionVal - 60.0f;\n'
                         '        step = (s32)t;\n'
                         '        if (10 - (s32)t < 0) {\n'
                         '            x = WeatherIconSlideX[0];\n'
                         '        } else {\n'
                         '            x = WeatherIconSlideX[10 - step];\n'
                         '        }\n',
                         '        t = CharToCourseTransitionVal - 60.0f;\n'
                         '        step = 10 - (s32)t;\n'
                         '        if (step < 0) {\n'
                         '            x = WeatherIconSlideX[0];\n'
                         '        } else {\n'
                         '            x = WeatherIconSlideX[step];\n'
                         '        }\n')],
 'if step-first': [('        t = CharToCourseTransitionVal - 60.0f;\n'
                    '        step = (s32)t;\n'
                    '        if (10 - (s32)t < 0) {\n'
                    '            x = WeatherIconSlideX[0];\n'
                    '        } else {\n'
                    '            x = WeatherIconSlideX[10 - step];\n'
                    '        }\n',
                    '        t = CharToCourseTransitionVal - 60.0f;\n'
                    '        if (10 - (s32)t < 0) {\n'
                    '            x = WeatherIconSlideX[0];\n'
                    '        } else {\n'
                    '            step = (s32)t;\n'
                    '            x = WeatherIconSlideX[10 - step];\n'
                    '        }\n')],
 'iconX = 118 before loop 2': [('    weatherY = DayTableFirstSelectedWeatherY[GameKind.difficulty];\n'
                                '    frameY = DayTableFirstFrameY[GameKind.difficulty];\n'
                                '    rowY = DayTableFirstRowY[GameKind.difficulty];\n',
                                '    weatherY = DayTableFirstSelectedWeatherY[GameKind.difficulty];\n'
                                '    frameY = DayTableFirstFrameY[GameKind.difficulty];\n'
                                '    rowY = DayTableFirstRowY[GameKind.difficulty];\n'
                                '    iconX = 118;\n'),
                               ('            DrawSpriteUntinted(CurrentMenuSpritePtr, x + 118, weatherY);\n',
                                '            DrawSpriteUntinted(CurrentMenuSpritePtr, x + iconX, weatherY);\n')]}

TRIED = {'total after SetFont': "2026-12-04: 16/18 against the source's 28/21; seeded from an earlier agent's scratch file",
 'if (int)': "2026-12-04: 28/21 against the source's 28/21; seeded from an earlier agent's scratch file",
 'step = 10 - (s32)t': "2026-12-04: 61/53 against the source's 28/21; seeded from an earlier agent's scratch file",
 'if step-first': "2026-12-04: 80/72 against the source's 28/21; seeded from an earlier agent's scratch file",
 'iconX = 118 before loop 2': "2026-12-05: 28/21 against the source's 28/21"}
