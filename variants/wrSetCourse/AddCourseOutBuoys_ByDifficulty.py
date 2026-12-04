# Spellings tried on wrSetCourse:AddCourseOutBuoys_ByDifficulty, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'locals for def, globals in loop': [('            if (difficulty < 1) {\n',
                                      '            if (CourseDifficulty < 1) {\n'),
                                     ('            if (difficulty < 2 || (course == 6 && reversed != 0)) {\n',
                                      '            if (CourseDifficulty < 2 || (CourseId == 6 && reversed != 0)) {\n')],
 'locals for def, globals in loop, reversed global': [('    s16 difficulty = CourseDifficulty;\n'
                                                       '    s16 course = CourseId;\n'
                                                       '    CourseOutBuoyDef* def = '
                                                       'CourseOutBuoysByDifficulty[course][difficulty];\n'
                                                       '    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                                                       '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n',
                                                       '    s16 difficulty = CourseDifficulty;\n'
                                                       '    s16 course = CourseId;\n'
                                                       '    CourseOutBuoyDef* def = '
                                                       'CourseOutBuoysByDifficulty[course][difficulty];\n'
                                                       '    CourseOutBuoy* buoy = '
                                                       '&CourseOutBuoys[NumCourseOutBuoys];\n'),
                                                      ('            if (difficulty < 1) {\n',
                                                       '            if (CourseDifficulty < 1) {\n'),
                                                      ('            if (difficulty < 2 || (course == 6 && reversed != '
                                                       '0)) {\n',
                                                       '            if (CourseDifficulty < 2 || (CourseId == 6 && '
                                                       'UnusedReverseDirectionFlagMaybe != 0)) {\n')],
 'def globals, locals loop': [('    s16 difficulty = CourseDifficulty;\n'
                               '    s16 course = CourseId;\n'
                               '    CourseOutBuoyDef* def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                               '    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                               '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n',
                               '    CourseOutBuoyDef* def = CourseOutBuoysByDifficulty[CourseId][CourseDifficulty];\n'
                               '    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                               '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n'
                               '    s16 difficulty = CourseDifficulty;\n'
                               '    s16 course = CourseId;\n')],
 'def buoy first, globals': [('    s16 difficulty = CourseDifficulty;\n'
                              '    s16 course = CourseId;\n'
                              '    CourseOutBuoyDef* def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                              '    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                              '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n',
                              '    CourseOutBuoyDef* def = CourseOutBuoysByDifficulty[CourseId][CourseDifficulty];\n'
                              '    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                              '    s16 difficulty = CourseDifficulty;\n'
                              '    s16 course = CourseId;\n'
                              '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n')],
 'decl def buoy first': [('    s16 difficulty = CourseDifficulty;\n'
                          '    s16 course = CourseId;\n'
                          '    CourseOutBuoyDef* def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                          '    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                          '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n',
                          '    CourseOutBuoyDef* def;\n'
                          '    CourseOutBuoy* buoy;\n'
                          '    s16 difficulty = CourseDifficulty;\n'
                          '    s16 course = CourseId;\n'
                          '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n'
                          '\n'
                          '    def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                          '    buoy = &CourseOutBuoys[NumCourseOutBuoys];\n')],
 'decl def buoy first, int': [('    s16 difficulty = CourseDifficulty;\n'
                               '    s16 course = CourseId;\n'
                               '    CourseOutBuoyDef* def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                               '    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                               '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n',
                               '    CourseOutBuoyDef* def;\n'
                               '    CourseOutBuoy* buoy;\n'
                               '    int difficulty = CourseDifficulty;\n'
                               '    int course = CourseId;\n'
                               '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n'
                               '\n'
                               '    def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                               '    buoy = &CourseOutBuoys[NumCourseOutBuoys];\n')],
 'decl def buoy first, s32': [('    s16 difficulty = CourseDifficulty;\n'
                               '    s16 course = CourseId;\n'
                               '    CourseOutBuoyDef* def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                               '    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                               '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n',
                               '    CourseOutBuoyDef* def;\n'
                               '    CourseOutBuoy* buoy;\n'
                               '    s32 difficulty = CourseDifficulty;\n'
                               '    s32 course = CourseId;\n'
                               '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n'
                               '\n'
                               '    def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                               '    buoy = &CourseOutBuoys[NumCourseOutBuoys];\n')],
 'buoy def first': [('    s16 difficulty = CourseDifficulty;\n'
                     '    s16 course = CourseId;\n'
                     '    CourseOutBuoyDef* def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                     '    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                     '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n',
                     '    CourseOutBuoy* buoy;\n'
                     '    CourseOutBuoyDef* def;\n'
                     '    s16 difficulty = CourseDifficulty;\n'
                     '    s16 course = CourseId;\n'
                     '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n'
                     '\n'
                     '    def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                     '    buoy = &CourseOutBuoys[NumCourseOutBuoys];\n')],
 'decl def buoy first, buoy first': [('    s16 difficulty = CourseDifficulty;\n'
                                      '    s16 course = CourseId;\n'
                                      '    CourseOutBuoyDef* def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                                      '    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                                      '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n',
                                      '    CourseOutBuoyDef* def;\n'
                                      '    CourseOutBuoy* buoy;\n'
                                      '    s16 difficulty = CourseDifficulty;\n'
                                      '    s16 course = CourseId;\n'
                                      '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n'
                                      '\n'
                                      '    buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                                      '    def = CourseOutBuoysByDifficulty[course][difficulty];\n')],
 'params s16': [('void AddCourseOutBuoys_ByDifficulty(void) {\n'
                 '    s16 difficulty = CourseDifficulty;\n'
                 '    s16 course = CourseId;\n',
                 'void AddCourseOutBuoys_ByDifficulty(s16 difficulty, s16 course) {\n'
                 '    difficulty = CourseDifficulty;\n'
                 '    course = CourseId;\n')],
 'params int': [('void AddCourseOutBuoys_ByDifficulty(void) {\n'
                 '    s16 difficulty = CourseDifficulty;\n'
                 '    s16 course = CourseId;\n',
                 'void AddCourseOutBuoys_ByDifficulty(int difficulty, int course) {\n'
                 '    difficulty = CourseDifficulty;\n'
                 '    course = CourseId;\n')]}

TRIED = {'locals for def, globals in loop': "2026-12-04: 56/16 against the source's 51/5; seeded from an earlier agent's "
                                    'scratch file',
 'locals for def, globals in loop, reversed global': "2026-12-04: 83/23 against the source's 51/5; seeded from an "
                                                     "earlier agent's scratch file",
 'def globals, locals loop': "2026-12-04: 51/5 against the source's 51/5; seeded from an earlier agent's scratch file",
 'def buoy first, globals': "2026-12-04: 51/5 against the source's 51/5; seeded from an earlier agent's scratch file",
 'decl def buoy first': "2026-12-04: 51/5 against the source's 51/5; seeded from an earlier agent's scratch file",
 'decl def buoy first, int': "2026-12-04: 51/5 against the source's 51/5; seeded from an earlier agent's scratch file",
 'decl def buoy first, s32': "2026-12-04: 51/5 against the source's 51/5; seeded from an earlier agent's scratch file",
 'buoy def first': "2026-12-04: 51/5 against the source's 51/5; seeded from an earlier agent's scratch file",
 'decl def buoy first, buoy first': "2026-12-04: 48/5 against the source's 51/5; seeded from an earlier agent's "
                                    'scratch file',
 'params s16': "2026-12-04: did not compile against the source's 51/5; seeded from an earlier agent's scratch file",
 'params int': "2026-12-04: did not compile against the source's 51/5; seeded from an earlier agent's scratch file"}
