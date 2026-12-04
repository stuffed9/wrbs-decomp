# Spellings tried on wrjetski:GetJetSkiStartMatrix, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'buoy += idx': [('    buoy = GetStartFinishBuoy();\n',
                  '    buoy = RacingLineLap1BuoyArray;\n    buoy += StartFinishBuoyIndex;\n')],
 'buoy = &buoy[idx]': [('    buoy = GetStartFinishBuoy();\n',
                        '    buoy = RacingLineLap1BuoyArray;\n    buoy = &buoy[StartFinishBuoyIndex];\n')],
 'idx + base': [('    buoy = GetStartFinishBuoy();\n', '    buoy = StartFinishBuoyIndex + RacingLineLap1BuoyArray;\n')],
 'grid = idx': [('    buoy = GetStartFinishBuoy();\n',
                 '    grid = StartFinishBuoyIndex;\n    buoy = &RacingLineLap1BuoyArray[grid];\n')],
 'buoys at 0': [('    Buoy* buoy;\n    f32 side;\n    f32 back;\n    f32 x;\n    f32 y;\n    f32 z;\n    s32 grid;\n',
                 '    Buoy* buoys;\n'
                 '    Buoy* buoy;\n'
                 '    f32 side;\n'
                 '    f32 back;\n'
                 '    f32 x;\n'
                 '    f32 y;\n'
                 '    f32 z;\n'
                 '    s32 grid;\n'),
                ('    buoy = GetStartFinishBuoy();\n',
                 '    buoys = RacingLineLap1BuoyArray;\n    buoy = &buoys[StartFinishBuoyIndex];\n')],
 'buoys at 0, idx grid': [('    Buoy* buoy;\n'
                           '    f32 side;\n'
                           '    f32 back;\n'
                           '    f32 x;\n'
                           '    f32 y;\n'
                           '    f32 z;\n'
                           '    s32 grid;\n',
                           '    Buoy* buoys;\n'
                           '    Buoy* buoy;\n'
                           '    f32 side;\n'
                           '    f32 back;\n'
                           '    f32 x;\n'
                           '    f32 y;\n'
                           '    f32 z;\n'
                           '    s32 grid;\n'),
                          ('    buoy = GetStartFinishBuoy();\n',
                           '    buoys = RacingLineLap1BuoyArray;\n'
                           '    grid = StartFinishBuoyIndex;\n'
                           '    buoy = &buoys[grid];\n')],
 'buoys at 1': [('    Buoy* buoy;\n    f32 side;\n    f32 back;\n    f32 x;\n    f32 y;\n    f32 z;\n    s32 grid;\n',
                 '    Buoy* buoy;\n'
                 '    Buoy* buoys;\n'
                 '    f32 side;\n'
                 '    f32 back;\n'
                 '    f32 x;\n'
                 '    f32 y;\n'
                 '    f32 z;\n'
                 '    s32 grid;\n'),
                ('    buoy = GetStartFinishBuoy();\n',
                 '    buoys = RacingLineLap1BuoyArray;\n    buoy = &buoys[StartFinishBuoyIndex];\n')],
 'buoys at 1, idx grid': [('    Buoy* buoy;\n'
                           '    f32 side;\n'
                           '    f32 back;\n'
                           '    f32 x;\n'
                           '    f32 y;\n'
                           '    f32 z;\n'
                           '    s32 grid;\n',
                           '    Buoy* buoy;\n'
                           '    Buoy* buoys;\n'
                           '    f32 side;\n'
                           '    f32 back;\n'
                           '    f32 x;\n'
                           '    f32 y;\n'
                           '    f32 z;\n'
                           '    s32 grid;\n'),
                          ('    buoy = GetStartFinishBuoy();\n',
                           '    buoys = RacingLineLap1BuoyArray;\n'
                           '    grid = StartFinishBuoyIndex;\n'
                           '    buoy = &buoys[grid];\n')],
 'buoys at 2': [('    Buoy* buoy;\n    f32 side;\n    f32 back;\n    f32 x;\n    f32 y;\n    f32 z;\n    s32 grid;\n',
                 '    Buoy* buoy;\n'
                 '    f32 side;\n'
                 '    Buoy* buoys;\n'
                 '    f32 back;\n'
                 '    f32 x;\n'
                 '    f32 y;\n'
                 '    f32 z;\n'
                 '    s32 grid;\n'),
                ('    buoy = GetStartFinishBuoy();\n',
                 '    buoys = RacingLineLap1BuoyArray;\n    buoy = &buoys[StartFinishBuoyIndex];\n')],
 'buoys at 2, idx grid': [('    Buoy* buoy;\n'
                           '    f32 side;\n'
                           '    f32 back;\n'
                           '    f32 x;\n'
                           '    f32 y;\n'
                           '    f32 z;\n'
                           '    s32 grid;\n',
                           '    Buoy* buoy;\n'
                           '    f32 side;\n'
                           '    Buoy* buoys;\n'
                           '    f32 back;\n'
                           '    f32 x;\n'
                           '    f32 y;\n'
                           '    f32 z;\n'
                           '    s32 grid;\n'),
                          ('    buoy = GetStartFinishBuoy();\n',
                           '    buoys = RacingLineLap1BuoyArray;\n'
                           '    grid = StartFinishBuoyIndex;\n'
                           '    buoy = &buoys[grid];\n')],
 'buoys at 3': [('    Buoy* buoy;\n    f32 side;\n    f32 back;\n    f32 x;\n    f32 y;\n    f32 z;\n    s32 grid;\n',
                 '    Buoy* buoy;\n'
                 '    f32 side;\n'
                 '    f32 back;\n'
                 '    Buoy* buoys;\n'
                 '    f32 x;\n'
                 '    f32 y;\n'
                 '    f32 z;\n'
                 '    s32 grid;\n'),
                ('    buoy = GetStartFinishBuoy();\n',
                 '    buoys = RacingLineLap1BuoyArray;\n    buoy = &buoys[StartFinishBuoyIndex];\n')],
 'buoys at 3, idx grid': [('    Buoy* buoy;\n'
                           '    f32 side;\n'
                           '    f32 back;\n'
                           '    f32 x;\n'
                           '    f32 y;\n'
                           '    f32 z;\n'
                           '    s32 grid;\n',
                           '    Buoy* buoy;\n'
                           '    f32 side;\n'
                           '    f32 back;\n'
                           '    Buoy* buoys;\n'
                           '    f32 x;\n'
                           '    f32 y;\n'
                           '    f32 z;\n'
                           '    s32 grid;\n'),
                          ('    buoy = GetStartFinishBuoy();\n',
                           '    buoys = RacingLineLap1BuoyArray;\n'
                           '    grid = StartFinishBuoyIndex;\n'
                           '    buoy = &buoys[grid];\n')],
 'buoys at 4': [('    Buoy* buoy;\n    f32 side;\n    f32 back;\n    f32 x;\n    f32 y;\n    f32 z;\n    s32 grid;\n',
                 '    Buoy* buoy;\n'
                 '    f32 side;\n'
                 '    f32 back;\n'
                 '    f32 x;\n'
                 '    Buoy* buoys;\n'
                 '    f32 y;\n'
                 '    f32 z;\n'
                 '    s32 grid;\n'),
                ('    buoy = GetStartFinishBuoy();\n',
                 '    buoys = RacingLineLap1BuoyArray;\n    buoy = &buoys[StartFinishBuoyIndex];\n')],
 'buoys at 4, idx grid': [('    Buoy* buoy;\n'
                           '    f32 side;\n'
                           '    f32 back;\n'
                           '    f32 x;\n'
                           '    f32 y;\n'
                           '    f32 z;\n'
                           '    s32 grid;\n',
                           '    Buoy* buoy;\n'
                           '    f32 side;\n'
                           '    f32 back;\n'
                           '    f32 x;\n'
                           '    Buoy* buoys;\n'
                           '    f32 y;\n'
                           '    f32 z;\n'
                           '    s32 grid;\n'),
                          ('    buoy = GetStartFinishBuoy();\n',
                           '    buoys = RacingLineLap1BuoyArray;\n'
                           '    grid = StartFinishBuoyIndex;\n'
                           '    buoy = &buoys[grid];\n')],
 'buoys at 5': [('    Buoy* buoy;\n    f32 side;\n    f32 back;\n    f32 x;\n    f32 y;\n    f32 z;\n    s32 grid;\n',
                 '    Buoy* buoy;\n'
                 '    f32 side;\n'
                 '    f32 back;\n'
                 '    f32 x;\n'
                 '    f32 y;\n'
                 '    Buoy* buoys;\n'
                 '    f32 z;\n'
                 '    s32 grid;\n'),
                ('    buoy = GetStartFinishBuoy();\n',
                 '    buoys = RacingLineLap1BuoyArray;\n    buoy = &buoys[StartFinishBuoyIndex];\n')],
 'buoys at 5, idx grid': [('    Buoy* buoy;\n'
                           '    f32 side;\n'
                           '    f32 back;\n'
                           '    f32 x;\n'
                           '    f32 y;\n'
                           '    f32 z;\n'
                           '    s32 grid;\n',
                           '    Buoy* buoy;\n'
                           '    f32 side;\n'
                           '    f32 back;\n'
                           '    f32 x;\n'
                           '    f32 y;\n'
                           '    Buoy* buoys;\n'
                           '    f32 z;\n'
                           '    s32 grid;\n'),
                          ('    buoy = GetStartFinishBuoy();\n',
                           '    buoys = RacingLineLap1BuoyArray;\n'
                           '    grid = StartFinishBuoyIndex;\n'
                           '    buoy = &buoys[grid];\n')],
 'buoys at 6': [('    Buoy* buoy;\n    f32 side;\n    f32 back;\n    f32 x;\n    f32 y;\n    f32 z;\n    s32 grid;\n',
                 '    Buoy* buoy;\n'
                 '    f32 side;\n'
                 '    f32 back;\n'
                 '    f32 x;\n'
                 '    f32 y;\n'
                 '    f32 z;\n'
                 '    Buoy* buoys;\n'
                 '    s32 grid;\n'),
                ('    buoy = GetStartFinishBuoy();\n',
                 '    buoys = RacingLineLap1BuoyArray;\n    buoy = &buoys[StartFinishBuoyIndex];\n')],
 'buoys at 6, idx grid': [('    Buoy* buoy;\n'
                           '    f32 side;\n'
                           '    f32 back;\n'
                           '    f32 x;\n'
                           '    f32 y;\n'
                           '    f32 z;\n'
                           '    s32 grid;\n',
                           '    Buoy* buoy;\n'
                           '    f32 side;\n'
                           '    f32 back;\n'
                           '    f32 x;\n'
                           '    f32 y;\n'
                           '    f32 z;\n'
                           '    Buoy* buoys;\n'
                           '    s32 grid;\n'),
                          ('    buoy = GetStartFinishBuoy();\n',
                           '    buoys = RacingLineLap1BuoyArray;\n'
                           '    grid = StartFinishBuoyIndex;\n'
                           '    buoy = &buoys[grid];\n')],
 'buoys at 7': [('    Buoy* buoy;\n    f32 side;\n    f32 back;\n    f32 x;\n    f32 y;\n    f32 z;\n    s32 grid;\n',
                 '    Buoy* buoy;\n'
                 '    f32 side;\n'
                 '    f32 back;\n'
                 '    f32 x;\n'
                 '    f32 y;\n'
                 '    f32 z;\n'
                 '    s32 grid;\n'
                 '    Buoy* buoys;\n'),
                ('    buoy = GetStartFinishBuoy();\n',
                 '    buoys = RacingLineLap1BuoyArray;\n    buoy = &buoys[StartFinishBuoyIndex];\n')],
 'buoys at 7, idx grid': [('    Buoy* buoy;\n'
                           '    f32 side;\n'
                           '    f32 back;\n'
                           '    f32 x;\n'
                           '    f32 y;\n'
                           '    f32 z;\n'
                           '    s32 grid;\n',
                           '    Buoy* buoy;\n'
                           '    f32 side;\n'
                           '    f32 back;\n'
                           '    f32 x;\n'
                           '    f32 y;\n'
                           '    f32 z;\n'
                           '    s32 grid;\n'
                           '    Buoy* buoys;\n'),
                          ('    buoy = GetStartFinishBuoy();\n',
                           '    buoys = RacingLineLap1BuoyArray;\n'
                           '    grid = StartFinishBuoyIndex;\n'
                           '    buoy = &buoys[grid];\n')],
 'inline array param': [('static inline Buoy* GetStartFinishBuoy(void) {\n'
                         '    return &RacingLineLap1BuoyArray[StartFinishBuoyIndex];\n'
                         '}\n',
                         'static inline Buoy* GetBuoy(Buoy* buoys, s32 i) {\n    return &buoys[i];\n}\n'),
                        ('    buoy = GetStartFinishBuoy();\n',
                         '    buoy = GetBuoy(RacingLineLap1BuoyArray, StartFinishBuoyIndex);\n')],
 'inline array param only': [('static inline Buoy* GetStartFinishBuoy(void) {\n'
                              '    return &RacingLineLap1BuoyArray[StartFinishBuoyIndex];\n'
                              '}\n',
                              'static inline Buoy* GetStartFinishBuoy(Buoy* buoys) {\n'
                              '    return &buoys[StartFinishBuoyIndex];\n'
                              '}\n'),
                             ('    buoy = GetStartFinishBuoy();\n',
                              '    buoy = GetStartFinishBuoy(RacingLineLap1BuoyArray);\n')],
 'inline array param plus': [('static inline Buoy* GetStartFinishBuoy(void) {\n'
                              '    return &RacingLineLap1BuoyArray[StartFinishBuoyIndex];\n'
                              '}\n',
                              'static inline Buoy* GetStartFinishBuoy(Buoy* buoys) {\n'
                              '    return buoys + StartFinishBuoyIndex;\n'
                              '}\n'),
                             ('    buoy = GetStartFinishBuoy();\n',
                              '    buoy = GetStartFinishBuoy(RacingLineLap1BuoyArray);\n')],
 'inline base local plus': [('static inline Buoy* GetStartFinishBuoy(void) {\n'
                             '    return &RacingLineLap1BuoyArray[StartFinishBuoyIndex];\n'
                             '}\n',
                             'static inline Buoy* GetStartFinishBuoy(void) {\n'
                             '    Buoy* buoys = RacingLineLap1BuoyArray;\n'
                             '    return buoys + StartFinishBuoyIndex;\n'
                             '}\n')],
 'inline base local, idx local': [('static inline Buoy* GetStartFinishBuoy(void) {\n'
                                   '    return &RacingLineLap1BuoyArray[StartFinishBuoyIndex];\n'
                                   '}\n',
                                   'static inline Buoy* GetStartFinishBuoy(void) {\n'
                                   '    Buoy* buoys = RacingLineLap1BuoyArray;\n'
                                   '    s32 i = StartFinishBuoyIndex;\n'
                                   '    return &buoys[i];\n'
                                   '}\n')]}

TRIED = {'buoy += idx': "2026-12-04: 22/7 against the source's 5/0; seeded from an earlier agent's scratch file",
 'buoy = &buoy[idx]': "2026-12-04: 22/7 against the source's 5/0; seeded from an earlier agent's scratch file",
 'idx + base': "2026-12-04: 26/7 against the source's 5/0; seeded from an earlier agent's scratch file",
 'grid = idx': "2026-12-04: 26/7 against the source's 5/0; seeded from an earlier agent's scratch file",
 'buoys at 0': "2026-12-04: 73/52 against the source's 5/0; seeded from an earlier agent's scratch file",
 'buoys at 0, idx grid': "2026-12-04: 73/52 against the source's 5/0; seeded from an earlier agent's scratch file",
 'buoys at 1': "2026-12-04: 73/52 against the source's 5/0; seeded from an earlier agent's scratch file",
 'buoys at 1, idx grid': "2026-12-04: 73/52 against the source's 5/0; seeded from an earlier agent's scratch file",
 'buoys at 2': "2026-12-04: 73/52 against the source's 5/0; seeded from an earlier agent's scratch file",
 'buoys at 2, idx grid': "2026-12-04: 73/52 against the source's 5/0; seeded from an earlier agent's scratch file",
 'buoys at 3': "2026-12-04: 73/52 against the source's 5/0; seeded from an earlier agent's scratch file",
 'buoys at 3, idx grid': "2026-12-04: 73/52 against the source's 5/0; seeded from an earlier agent's scratch file",
 'buoys at 4': "2026-12-04: 73/52 against the source's 5/0; seeded from an earlier agent's scratch file",
 'buoys at 4, idx grid': "2026-12-04: 73/52 against the source's 5/0; seeded from an earlier agent's scratch file",
 'buoys at 5': "2026-12-04: 73/52 against the source's 5/0; seeded from an earlier agent's scratch file",
 'buoys at 5, idx grid': "2026-12-04: 73/52 against the source's 5/0; seeded from an earlier agent's scratch file",
 'buoys at 6': "2026-12-04: 73/52 against the source's 5/0; seeded from an earlier agent's scratch file",
 'buoys at 6, idx grid': "2026-12-04: 73/52 against the source's 5/0; seeded from an earlier agent's scratch file",
 'buoys at 7': "2026-12-04: 73/52 against the source's 5/0; seeded from an earlier agent's scratch file",
 'buoys at 7, idx grid': "2026-12-04: 73/52 against the source's 5/0; seeded from an earlier agent's scratch file",
 'inline array param': "2026-12-04: 53/46 against the source's 5/0",
 'inline array param only': "2026-12-04: 5/0 against the source's 5/0",
 'inline array param plus': "2026-12-04: 5/0 against the source's 5/0",
 'inline base local plus': "2026-12-04: 53/46 against the source's 5/0",
 'inline base local, idx local': "2026-12-04: 53/48 against the source's 5/0"}
