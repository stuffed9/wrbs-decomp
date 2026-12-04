# Spellings tried on wrRaceLogic:UpdateRaceLogic, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'block': [('    s32 notificationsDone;\n', ''),
           ('    if (IsStuntMode != 0) {\n        for (i = 0; i < NumCharactersInRace; i++) {',
            '    if (IsStuntMode != 0) {\n'
            '        s32 notificationsDone;\n'
            '\n'
            '        for (i = 0; i < NumCharactersInRace; i++) {')],
 's16': [('    s32 notificationsDone;\n', '    s16 notificationsDone;\n')],
 'allDone': [('    s32 notificationsDone;\n', ''),
             ('        notificationsDone = 1;', '        allDone = 1;'),
             ('                    notificationsDone = 0;', '                    allDone = 0;'),
             ('StuntModeFinishTrickPoints[0] == 0 && notificationsDone)',
              'StuntModeFinishTrickPoints[0] == 0 && allDone)')],
 'time': [('    s32 notificationsDone;\n', ''),
          ('        notificationsDone = 1;', '        time = 1;'),
          ('                    notificationsDone = 0;', '                    time = 0;'),
          ('StuntModeFinishTrickPoints[0] == 0 && notificationsDone)', 'StuntModeFinishTrickPoints[0] == 0 && time)')],
 'first': [('    s32 notificationsDone;\n', ''),
           ('    OSTime startTime;', '    s32 notificationsDone;\n    OSTime startTime;')]}

TRIED = {'block': "2026-12-04: 232/7 against the source's 232/7; seeded from an earlier agent's scratch file",
 's16': "2026-12-04: 232/8 against the source's 232/7; seeded from an earlier agent's scratch file",
 'allDone': "2026-12-04: 232/8 against the source's 232/7; seeded from an earlier agent's scratch file",
 'time': "2026-12-04: 232/7 against the source's 232/7; seeded from an earlier agent's scratch file",
 'first': "2026-12-04: 229/7 against the source's 232/7; seeded from an earlier agent's scratch file"}
