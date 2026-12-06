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
                 '    course = CourseId;\n')],
 'decl last s16': [('    s16 difficulty = CourseDifficulty;\n'
                    '    s16 course = CourseId;\n'
                    '    CourseOutBuoyDef* def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                    '    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                    '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n',
                    '    CourseOutBuoyDef* def;\n'
                    '    CourseOutBuoy* buoy;\n'
                    '    s16 reversed;\n'
                    '    s16 difficulty;\n'
                    '    s16 course;\n'
                    '\n'
                    '    difficulty = CourseDifficulty;\n'
                    '    course = CourseId;\n'
                    '    def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                    '    buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                    '    reversed = UnusedReverseDirectionFlagMaybe;\n')],
 'decl last int': [('    s16 difficulty = CourseDifficulty;\n'
                    '    s16 course = CourseId;\n'
                    '    CourseOutBuoyDef* def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                    '    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                    '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n',
                    '    CourseOutBuoyDef* def;\n'
                    '    CourseOutBuoy* buoy;\n'
                    '    s16 reversed;\n'
                    '    int difficulty;\n'
                    '    int course;\n'
                    '\n'
                    '    difficulty = CourseDifficulty;\n'
                    '    course = CourseId;\n'
                    '    def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                    '    buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                    '    reversed = UnusedReverseDirectionFlagMaybe;\n')],
 'decl last s32': [('    s16 difficulty = CourseDifficulty;\n'
                    '    s16 course = CourseId;\n'
                    '    CourseOutBuoyDef* def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                    '    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                    '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n',
                    '    CourseOutBuoyDef* def;\n'
                    '    CourseOutBuoy* buoy;\n'
                    '    s16 reversed;\n'
                    '    s32 difficulty;\n'
                    '    s32 course;\n'
                    '\n'
                    '    difficulty = CourseDifficulty;\n'
                    '    course = CourseId;\n'
                    '    def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                    '    buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                    '    reversed = UnusedReverseDirectionFlagMaybe;\n')],
 'decl last s16 def globals': [('    s16 difficulty = CourseDifficulty;\n'
                                '    s16 course = CourseId;\n'
                                '    CourseOutBuoyDef* def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                                '    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                                '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n',
                                '    CourseOutBuoyDef* def;\n'
                                '    CourseOutBuoy* buoy;\n'
                                '    s16 reversed;\n'
                                '    s16 difficulty;\n'
                                '    s16 course;\n'
                                '\n'
                                '    difficulty = CourseDifficulty;\n'
                                '    course = CourseId;\n'
                                '    def = CourseOutBuoysByDifficulty[CourseId][CourseDifficulty];\n'
                                '    buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                                '    reversed = UnusedReverseDirectionFlagMaybe;\n')],
 'decl last int def globals': [('    s16 difficulty = CourseDifficulty;\n'
                                '    s16 course = CourseId;\n'
                                '    CourseOutBuoyDef* def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                                '    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                                '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n',
                                '    CourseOutBuoyDef* def;\n'
                                '    CourseOutBuoy* buoy;\n'
                                '    s16 reversed;\n'
                                '    int difficulty;\n'
                                '    int course;\n'
                                '\n'
                                '    difficulty = CourseDifficulty;\n'
                                '    course = CourseId;\n'
                                '    def = CourseOutBuoysByDifficulty[CourseId][CourseDifficulty];\n'
                                '    buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                                '    reversed = UnusedReverseDirectionFlagMaybe;\n')],
 'globals first s16': [('    s16 difficulty = CourseDifficulty;\n'
                        '    s16 course = CourseId;\n'
                        '    CourseOutBuoyDef* def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                        '    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                        '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n',
                        '    CourseOutBuoyDef* def;\n'
                        '    CourseOutBuoy* buoy;\n'
                        '    s16 reversed;\n'
                        '    s16 difficulty;\n'
                        '    s16 course;\n'
                        '\n'
                        '    def = CourseOutBuoysByDifficulty[CourseId][CourseDifficulty];\n'
                        '    buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                        '    reversed = UnusedReverseDirectionFlagMaybe;\n'
                        '    difficulty = CourseDifficulty;\n'
                        '    course = CourseId;\n')],
 'globals first int': [('    s16 difficulty = CourseDifficulty;\n'
                        '    s16 course = CourseId;\n'
                        '    CourseOutBuoyDef* def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                        '    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                        '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n',
                        '    CourseOutBuoyDef* def;\n'
                        '    CourseOutBuoy* buoy;\n'
                        '    s16 reversed;\n'
                        '    int difficulty;\n'
                        '    int course;\n'
                        '\n'
                        '    def = CourseOutBuoysByDifficulty[CourseId][CourseDifficulty];\n'
                        '    buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                        '    reversed = UnusedReverseDirectionFlagMaybe;\n'
                        '    difficulty = CourseDifficulty;\n'
                        '    course = CourseId;\n')],
 'pad between': [('    s16 difficulty = CourseDifficulty;\n'
                  '    s16 course = CourseId;\n'
                  '    CourseOutBuoyDef* def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                  '    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                  '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n'
                  '\n'
                  '    PAD_STACK(8);\n',
                  '    CourseOutBuoyDef* def;\n'
                  '    CourseOutBuoy* buoy;\n'
                  '    s16 reversed;\n'
                  '    s16 difficulty;\n'
                  '    s16 course;\n'
                  '\n'
                  '    difficulty = CourseDifficulty;\n'
                  '    course = CourseId;\n'
                  '    PAD_STACK(8);\n'
                  '    def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                  '    buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                  '    reversed = UnusedReverseDirectionFlagMaybe;\n')],
 'pad between, buoy first': [('    s16 difficulty = CourseDifficulty;\n'
                              '    s16 course = CourseId;\n'
                              '    CourseOutBuoyDef* def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                              '    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                              '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n'
                              '\n'
                              '    PAD_STACK(8);\n',
                              '    CourseOutBuoyDef* def;\n'
                              '    CourseOutBuoy* buoy;\n'
                              '    s16 reversed;\n'
                              '    s16 difficulty;\n'
                              '    s16 course;\n'
                              '\n'
                              '    difficulty = CourseDifficulty;\n'
                              '    course = CourseId;\n'
                              '    PAD_STACK(8);\n'
                              '    buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                              '    def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                              '    reversed = UnusedReverseDirectionFlagMaybe;\n')],
 'empty if': [('    s16 difficulty = CourseDifficulty;\n'
               '    s16 course = CourseId;\n'
               '    CourseOutBuoyDef* def = CourseOutBuoysByDifficulty[course][difficulty];\n'
               '    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
               '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n',
               '    CourseOutBuoyDef* def;\n'
               '    CourseOutBuoy* buoy;\n'
               '    s16 reversed;\n'
               '    s16 difficulty;\n'
               '    s16 course;\n'
               '\n'
               '    difficulty = CourseDifficulty;\n'
               '    course = CourseId;\n'
               '    if (difficulty > 2) {}\n'
               '    def = CourseOutBuoysByDifficulty[course][difficulty];\n'
               '    buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
               '    reversed = UnusedReverseDirectionFlagMaybe;\n')],
 'empty if else': [('    s16 difficulty = CourseDifficulty;\n'
                    '    s16 course = CourseId;\n'
                    '    CourseOutBuoyDef* def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                    '    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                    '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n',
                    '    CourseOutBuoyDef* def;\n'
                    '    CourseOutBuoy* buoy;\n'
                    '    s16 reversed;\n'
                    '    s16 difficulty;\n'
                    '    s16 course;\n'
                    '\n'
                    '    difficulty = CourseDifficulty;\n'
                    '    course = CourseId;\n'
                    '    if (difficulty > 2) {} else {}\n'
                    '    def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                    '    buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                    '    reversed = UnusedReverseDirectionFlagMaybe;\n')],
 'while 0': [('    s16 difficulty = CourseDifficulty;\n'
              '    s16 course = CourseId;\n'
              '    CourseOutBuoyDef* def = CourseOutBuoysByDifficulty[course][difficulty];\n'
              '    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
              '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n',
              '    CourseOutBuoyDef* def;\n'
              '    CourseOutBuoy* buoy;\n'
              '    s16 reversed;\n'
              '    s16 difficulty;\n'
              '    s16 course;\n'
              '\n'
              '    difficulty = CourseDifficulty;\n'
              '    course = CourseId;\n'
              '    while (0) {}\n'
              '    def = CourseOutBuoysByDifficulty[course][difficulty];\n'
              '    buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
              '    reversed = UnusedReverseDirectionFlagMaybe;\n')],
 'label': [('    s16 difficulty = CourseDifficulty;\n'
            '    s16 course = CourseId;\n'
            '    CourseOutBuoyDef* def = CourseOutBuoysByDifficulty[course][difficulty];\n'
            '    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
            '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n',
            '    CourseOutBuoyDef* def;\n'
            '    CourseOutBuoy* buoy;\n'
            '    s16 reversed;\n'
            '    s16 difficulty;\n'
            '    s16 course;\n'
            '\n'
            '    difficulty = CourseDifficulty;\n'
            '    course = CourseId;\n'
            '    start:\n'
            '    def = CourseOutBuoysByDifficulty[course][difficulty];\n'
            '    buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
            '    reversed = UnusedReverseDirectionFlagMaybe;\n')],
 'goto label': [('    s16 difficulty = CourseDifficulty;\n'
                 '    s16 course = CourseId;\n'
                 '    CourseOutBuoyDef* def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                 '    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                 '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n',
                 '    CourseOutBuoyDef* def;\n'
                 '    CourseOutBuoy* buoy;\n'
                 '    s16 reversed;\n'
                 '    s16 difficulty;\n'
                 '    s16 course;\n'
                 '\n'
                 '    difficulty = CourseDifficulty;\n'
                 '    course = CourseId;\n'
                 '    goto start; start:\n'
                 '    def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                 '    buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                 '    reversed = UnusedReverseDirectionFlagMaybe;\n')],
 'void cast': [('    s16 difficulty = CourseDifficulty;\n'
                '    s16 course = CourseId;\n'
                '    CourseOutBuoyDef* def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                '    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n',
                '    CourseOutBuoyDef* def;\n'
                '    CourseOutBuoy* buoy;\n'
                '    s16 reversed;\n'
                '    s16 difficulty;\n'
                '    s16 course;\n'
                '\n'
                '    difficulty = CourseDifficulty;\n'
                '    course = CourseId;\n'
                '    (void)difficulty;\n'
                '    def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                '    buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                '    reversed = UnusedReverseDirectionFlagMaybe;\n')],
 'self assign': [('    s16 difficulty = CourseDifficulty;\n'
                  '    s16 course = CourseId;\n'
                  '    CourseOutBuoyDef* def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                  '    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                  '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n',
                  '    CourseOutBuoyDef* def;\n'
                  '    CourseOutBuoy* buoy;\n'
                  '    s16 reversed;\n'
                  '    s16 difficulty;\n'
                  '    s16 course;\n'
                  '\n'
                  '    difficulty = CourseDifficulty;\n'
                  '    course = CourseId;\n'
                  '    difficulty = difficulty;\n'
                  '    def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                  '    buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                  '    reversed = UnusedReverseDirectionFlagMaybe;\n')],
 'if goto': [('    s16 difficulty = CourseDifficulty;\n'
              '    s16 course = CourseId;\n'
              '    CourseOutBuoyDef* def = CourseOutBuoysByDifficulty[course][difficulty];\n'
              '    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
              '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n',
              '    CourseOutBuoyDef* def;\n'
              '    CourseOutBuoy* buoy;\n'
              '    s16 reversed;\n'
              '    s16 difficulty;\n'
              '    s16 course;\n'
              '\n'
              '    difficulty = CourseDifficulty;\n'
              '    course = CourseId;\n'
              '    if (difficulty < 0) goto start; start:\n'
              '    def = CourseOutBuoysByDifficulty[course][difficulty];\n'
              '    buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
              '    reversed = UnusedReverseDirectionFlagMaybe;\n')],
 'inline helper decl last': [('void AddCourseOutBuoys_ByDifficulty(void) {\n',
                              'static inline CourseOutBuoyDef* GetCourseOutBuoyDefs(s16 course, s16 difficulty) {\n'
                              '    return CourseOutBuoysByDifficulty[course][difficulty];\n'
                              '}\n'
                              '\n'
                              'void AddCourseOutBuoys_ByDifficulty(void) {\n'),
                             ('    s16 difficulty = CourseDifficulty;\n'
                              '    s16 course = CourseId;\n'
                              '    CourseOutBuoyDef* def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                              '    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                              '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n',
                              '    CourseOutBuoyDef* def;\n'
                              '    CourseOutBuoy* buoy;\n'
                              '    s16 reversed;\n'
                              '    s16 difficulty;\n'
                              '    s16 course;\n'
                              '\n'
                              '    difficulty = CourseDifficulty;\n'
                              '    course = CourseId;\n'
                              '    def = GetCourseOutBuoyDefs(course, difficulty);\n'
                              '    buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                              '    reversed = UnusedReverseDirectionFlagMaybe;\n')],
 'inline helper decl last int': [('void AddCourseOutBuoys_ByDifficulty(void) {\n',
                                  'static inline CourseOutBuoyDef* GetCourseOutBuoyDefs(s16 course, s16 difficulty) {\n'
                                  '    return CourseOutBuoysByDifficulty[course][difficulty];\n'
                                  '}\n'
                                  '\n'
                                  'void AddCourseOutBuoys_ByDifficulty(void) {\n'),
                                 ('    s16 difficulty = CourseDifficulty;\n'
                                  '    s16 course = CourseId;\n'
                                  '    CourseOutBuoyDef* def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                                  '    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                                  '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n',
                                  '    CourseOutBuoyDef* def;\n'
                                  '    CourseOutBuoy* buoy;\n'
                                  '    s16 reversed;\n'
                                  '    int difficulty;\n'
                                  '    int course;\n'
                                  '\n'
                                  '    difficulty = CourseDifficulty;\n'
                                  '    course = CourseId;\n'
                                  '    def = GetCourseOutBuoyDefs(course, difficulty);\n'
                                  '    buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                                  '    reversed = UnusedReverseDirectionFlagMaybe;\n')],
 'array store between': [('    s16 difficulty = CourseDifficulty;\n'
                          '    s16 course = CourseId;\n'
                          '    CourseOutBuoyDef* def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                          '    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                          '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n'
                          '\n'
                          '    PAD_STACK(8);\n',
                          '    CourseOutBuoyDef* def;\n'
                          '    CourseOutBuoy* buoy;\n'
                          '    s16 reversed;\n'
                          '    s16 difficulty;\n'
                          '    s16 course;\n'
                          '    u8 _[8];\n'
                          '\n'
                          '    difficulty = CourseDifficulty;\n'
                          '    course = CourseId;\n'
                          '    _[0] = 0;\n'
                          '    def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                          '    buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                          '    reversed = UnusedReverseDirectionFlagMaybe;\n')],
 'array store between int': [('    s16 difficulty = CourseDifficulty;\n'
                              '    s16 course = CourseId;\n'
                              '    CourseOutBuoyDef* def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                              '    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                              '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n'
                              '\n'
                              '    PAD_STACK(8);\n',
                              '    CourseOutBuoyDef* def;\n'
                              '    CourseOutBuoy* buoy;\n'
                              '    s16 reversed;\n'
                              '    int difficulty;\n'
                              '    int course;\n'
                              '    u8 _[8];\n'
                              '\n'
                              '    difficulty = CourseDifficulty;\n'
                              '    course = CourseId;\n'
                              '    _[0] = 0;\n'
                              '    def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                              '    buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                              '    reversed = UnusedReverseDirectionFlagMaybe;\n')],
 'nested assignments in the index, decl def buoy reversed difficulty course': [('    s16 difficulty = '
                                                                                'CourseDifficulty;\n'
                                                                                '    s16 course = CourseId;\n'
                                                                                '    CourseOutBuoyDef* def = '
                                                                                'CourseOutBuoysByDifficulty[course][difficulty];\n'
                                                                                '    CourseOutBuoy* buoy = '
                                                                                '&CourseOutBuoys[NumCourseOutBuoys];\n'
                                                                                '    s16 reversed = '
                                                                                'UnusedReverseDirectionFlagMaybe;\n',
                                                                                '    CourseOutBuoyDef* def;\n'
                                                                                '    CourseOutBuoy* buoy;\n'
                                                                                '    s16 reversed;\n'
                                                                                '    s16 difficulty;\n'
                                                                                '    s16 course;\n'
                                                                                '\n'
                                                                                '    def = '
                                                                                'CourseOutBuoysByDifficulty[course = '
                                                                                'CourseId][difficulty = '
                                                                                'CourseDifficulty];\n'
                                                                                '    buoy = '
                                                                                '&CourseOutBuoys[NumCourseOutBuoys];\n'
                                                                                '    reversed = '
                                                                                'UnusedReverseDirectionFlagMaybe;\n')],
 'dead both s16 pad1': [('    s16 reversed = UnusedReverseDirectionFlagMaybe;\n\n    PAD_STACK(8);\n',
                         '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n'
                         '    s16 dead;\n'
                         '\n'
                         '    PAD_STACK(8);\n'
                         '    dead = difficulty + course;\n')],
 'dead both s32 pad1': [('    s16 reversed = UnusedReverseDirectionFlagMaybe;\n\n    PAD_STACK(8);\n',
                         '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n'
                         '    s32 dead;\n'
                         '\n'
                         '    PAD_STACK(8);\n'
                         '    dead = difficulty + course;\n')],
 'dead difficulty s16 pad1': [('    s16 reversed = UnusedReverseDirectionFlagMaybe;\n\n    PAD_STACK(8);\n',
                               '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n'
                               '    s16 dead;\n'
                               '\n'
                               '    PAD_STACK(8);\n'
                               '    dead = difficulty;\n')],
 'dead difficulty s32 pad1': [('    s16 reversed = UnusedReverseDirectionFlagMaybe;\n\n    PAD_STACK(8);\n',
                               '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n'
                               '    s32 dead;\n'
                               '\n'
                               '    PAD_STACK(8);\n'
                               '    dead = difficulty;\n')],
 'dead course s16 pad1': [('    s16 reversed = UnusedReverseDirectionFlagMaybe;\n\n    PAD_STACK(8);\n',
                           '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n'
                           '    s16 dead;\n'
                           '\n'
                           '    PAD_STACK(8);\n'
                           '    dead = course;\n')],
 'dead course s32 pad1': [('    s16 reversed = UnusedReverseDirectionFlagMaybe;\n\n    PAD_STACK(8);\n',
                           '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n'
                           '    s32 dead;\n'
                           '\n'
                           '    PAD_STACK(8);\n'
                           '    dead = course;\n')],
 'dead each s16 pad1': [('    s16 reversed = UnusedReverseDirectionFlagMaybe;\n\n    PAD_STACK(8);\n',
                         '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n'
                         '    s16 dead;\n'
                         '\n'
                         '    PAD_STACK(8);\n'
                         '    dead = difficulty;\n'
                         '    dead = course;\n')],
 'dead both s16 pad0': [('    s16 reversed = UnusedReverseDirectionFlagMaybe;\n\n    PAD_STACK(8);\n',
                         '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n'
                         '    s16 dead;\n'
                         '\n'
                         '    dead = difficulty + course;\n')],
 'dead both s32 pad0': [('    s16 reversed = UnusedReverseDirectionFlagMaybe;\n\n    PAD_STACK(8);\n',
                         '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n'
                         '    s32 dead;\n'
                         '\n'
                         '    dead = difficulty + course;\n')],
 'dead difficulty s16 pad0': [('    s16 reversed = UnusedReverseDirectionFlagMaybe;\n\n    PAD_STACK(8);\n',
                               '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n'
                               '    s16 dead;\n'
                               '\n'
                               '    dead = difficulty;\n')],
 'dead difficulty s32 pad0': [('    s16 reversed = UnusedReverseDirectionFlagMaybe;\n\n    PAD_STACK(8);\n',
                               '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n'
                               '    s32 dead;\n'
                               '\n'
                               '    dead = difficulty;\n')],
 'dead course s16 pad0': [('    s16 reversed = UnusedReverseDirectionFlagMaybe;\n\n    PAD_STACK(8);\n',
                           '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n'
                           '    s16 dead;\n'
                           '\n'
                           '    dead = course;\n')],
 'dead course s32 pad0': [('    s16 reversed = UnusedReverseDirectionFlagMaybe;\n\n    PAD_STACK(8);\n',
                           '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n'
                           '    s32 dead;\n'
                           '\n'
                           '    dead = course;\n')],
 'dead each s16 pad0': [('    s16 reversed = UnusedReverseDirectionFlagMaybe;\n\n    PAD_STACK(8);\n',
                         '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n'
                         '    s16 dead;\n'
                         '\n'
                         '    dead = difficulty;\n'
                         '    dead = course;\n')],
 'split, print globals first': [('#include <wr/wrSetCourse.h>\n',
                                 '#include <wr/wrSetCourse.h>\n#include <wr/debugprint.h>\n'),
                                ('    s16 difficulty = CourseDifficulty;\n'
                                 '    s16 course = CourseId;\n'
                                 '    CourseOutBuoyDef* def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                                 '    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                                 '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n'
                                 '\n'
                                 '    PAD_STACK(8);\n',
                                 '    s16 difficulty;\n'
                                 '    s16 course;\n'
                                 '    CourseOutBuoyDef* def;\n'
                                 '    CourseOutBuoy* buoy;\n'
                                 '    s16 reversed;\n'
                                 '\n'
                                 '    PAD_STACK(8);\n'
                                 '\n'
                                 '    DEBUG_PRINT("course %d difficulty %d\\n", CourseId, CourseDifficulty);\n'
                                 '    difficulty = CourseDifficulty;\n'
                                 '    course = CourseId;\n'
                                 '    def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                                 '    buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                                 '    reversed = UnusedReverseDirectionFlagMaybe;\n')],
 'print row after pad': [('#include <wr/wrSetCourse.h>\n', '#include <wr/wrSetCourse.h>\n#include <wr/debugprint.h>\n'),
                         ('    s16 difficulty = CourseDifficulty;\n'
                          '    s16 course = CourseId;\n'
                          '    CourseOutBuoyDef* def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                          '    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                          '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n'
                          '\n'
                          '    PAD_STACK(8);\n',
                          '    s16 difficulty = CourseDifficulty;\n'
                          '    s16 course = CourseId;\n'
                          '    CourseOutBuoyDef* def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                          '    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                          '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n'
                          '\n'
                          '    PAD_STACK(8);\n'
                          '    DEBUG_PRINT("%p\\n", CourseOutBuoysByDifficulty[course][difficulty]);\n')],
 'print row course after pad': [('#include <wr/wrSetCourse.h>\n',
                                 '#include <wr/wrSetCourse.h>\n#include <wr/debugprint.h>\n'),
                                ('    s16 difficulty = CourseDifficulty;\n'
                                 '    s16 course = CourseId;\n'
                                 '    CourseOutBuoyDef* def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                                 '    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                                 '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n'
                                 '\n'
                                 '    PAD_STACK(8);\n',
                                 '    s16 difficulty = CourseDifficulty;\n'
                                 '    s16 course = CourseId;\n'
                                 '    CourseOutBuoyDef* def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                                 '    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                                 '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n'
                                 '\n'
                                 '    PAD_STACK(8);\n'
                                 '    DEBUG_PRINT("%p\\n", CourseOutBuoysByDifficulty[course]);\n')],
 'print def->type after pad': [('#include <wr/wrSetCourse.h>\n',
                                '#include <wr/wrSetCourse.h>\n#include <wr/debugprint.h>\n'),
                               ('    s16 difficulty = CourseDifficulty;\n'
                                '    s16 course = CourseId;\n'
                                '    CourseOutBuoyDef* def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                                '    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                                '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n'
                                '\n'
                                '    PAD_STACK(8);\n',
                                '    s16 difficulty = CourseDifficulty;\n'
                                '    s16 course = CourseId;\n'
                                '    CourseOutBuoyDef* def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                                '    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                                '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n'
                                '\n'
                                '    PAD_STACK(8);\n'
                                '    DEBUG_PRINT("%d\\n", def->type);\n')],
 'print num after pad': [('#include <wr/wrSetCourse.h>\n', '#include <wr/wrSetCourse.h>\n#include <wr/debugprint.h>\n'),
                         ('    s16 difficulty = CourseDifficulty;\n'
                          '    s16 course = CourseId;\n'
                          '    CourseOutBuoyDef* def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                          '    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                          '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n'
                          '\n'
                          '    PAD_STACK(8);\n',
                          '    s16 difficulty = CourseDifficulty;\n'
                          '    s16 course = CourseId;\n'
                          '    CourseOutBuoyDef* def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                          '    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                          '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n'
                          '\n'
                          '    PAD_STACK(8);\n'
                          '    DEBUG_PRINT("%d\\n", NumCourseOutBuoys);\n')],
 'print globals after pad': [('#include <wr/wrSetCourse.h>\n',
                              '#include <wr/wrSetCourse.h>\n#include <wr/debugprint.h>\n'),
                             ('    s16 difficulty = CourseDifficulty;\n'
                              '    s16 course = CourseId;\n'
                              '    CourseOutBuoyDef* def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                              '    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                              '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n'
                              '\n'
                              '    PAD_STACK(8);\n',
                              '    s16 difficulty = CourseDifficulty;\n'
                              '    s16 course = CourseId;\n'
                              '    CourseOutBuoyDef* def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                              '    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                              '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n'
                              '\n'
                              '    PAD_STACK(8);\n'
                              '    DEBUG_PRINT("course %d difficulty %d\\n", CourseId, CourseDifficulty);\n')],
 'print globals+row': [('#include <wr/wrSetCourse.h>\n', '#include <wr/wrSetCourse.h>\n#include <wr/debugprint.h>\n'),
                       ('    s16 difficulty = CourseDifficulty;\n'
                        '    s16 course = CourseId;\n'
                        '    CourseOutBuoyDef* def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                        '    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                        '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n'
                        '\n'
                        '    PAD_STACK(8);\n',
                        '    s16 difficulty = CourseDifficulty;\n'
                        '    s16 course = CourseId;\n'
                        '    CourseOutBuoyDef* def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                        '    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                        '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n'
                        '\n'
                        '    PAD_STACK(8);\n'
                        '    DEBUG_PRINT("course %d difficulty %d\\n", CourseId, CourseDifficulty);\n'
                        '    DEBUG_PRINT("%p\\n", CourseOutBuoysByDifficulty[course]);\n')],
 'print row course both': [('#include <wr/wrSetCourse.h>\n',
                            '#include <wr/wrSetCourse.h>\n#include <wr/debugprint.h>\n'),
                           ('    s16 difficulty = CourseDifficulty;\n'
                            '    s16 course = CourseId;\n'
                            '    CourseOutBuoyDef* def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                            '    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                            '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n'
                            '\n'
                            '    PAD_STACK(8);\n',
                            '    s16 difficulty = CourseDifficulty;\n'
                            '    s16 course = CourseId;\n'
                            '    CourseOutBuoyDef* def = CourseOutBuoysByDifficulty[course][difficulty];\n'
                            '    CourseOutBuoy* buoy = &CourseOutBuoys[NumCourseOutBuoys];\n'
                            '    s16 reversed = UnusedReverseDirectionFlagMaybe;\n'
                            '\n'
                            '    PAD_STACK(8);\n'
                            '    DEBUG_PRINT("%p %p\\n", CourseOutBuoysByDifficulty[course], '
                            'CourseOutBuoysByDifficulty[course][difficulty]);\n')]}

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
 'params int': "2026-12-04: did not compile against the source's 51/5; seeded from an earlier agent's scratch file",
 'decl last s16': "2026-12-04: 51/5 against the source's 51/5",
 'decl last int': "2026-12-04: 51/5 against the source's 51/5",
 'decl last s32': "2026-12-04: 51/5 against the source's 51/5",
 'decl last s16 def globals': "2026-12-04: 51/5 against the source's 51/5",
 'decl last int def globals': "2026-12-04: 51/5 against the source's 51/5",
 'globals first s16': "2026-12-04: 51/5 against the source's 51/5",
 'globals first int': "2026-12-04: 51/5 against the source's 51/5",
 'pad between': "2026-12-04: 51/5 against the source's 51/5",
 'pad between, buoy first': "2026-12-04: 48/5 against the source's 51/5",
 'empty if': "2026-12-04: 51/5 against the source's 51/5",
 'empty if else': "2026-12-04: 54/5 against the source's 51/5",
 'while 0': "2026-12-04: 51/5 against the source's 51/5",
 'label': "2026-12-04: 51/5 against the source's 51/5",
 'goto label': "2026-12-04: 51/5 against the source's 51/5",
 'void cast': "2026-12-04: 51/5 against the source's 51/5",
 'self assign': "2026-12-04: 51/5 against the source's 51/5",
 'if goto': "2026-12-04: 54/5 against the source's 51/5",
 'inline helper decl last': "2026-12-04: 56/16 against the source's 51/5",
 'inline helper decl last int': "2026-12-04: 40/21 against the source's 51/5",
 'array store between': "2026-12-04: 56/16 against the source's 51/5",
 'array store between int': "2026-12-04: 56/16 against the source's 51/5",
 'nested assignments in the index, decl def buoy reversed difficulty course': "2026-12-04: 9/5 against the source's "
                                                                              '51/5; fakematch',
 'dead both s16 pad1': "2026-12-05: 56/16 against the source's 51/5; fakematch",
 'dead both s32 pad1': "2026-12-05: 56/16 against the source's 51/5; fakematch",
 'dead difficulty s16 pad1': "2026-12-05: 56/16 against the source's 51/5; fakematch",
 'dead difficulty s32 pad1': "2026-12-05: 56/16 against the source's 51/5; fakematch",
 'dead course s16 pad1': "2026-12-05: 56/16 against the source's 51/5; fakematch",
 'dead course s32 pad1': "2026-12-05: 56/16 against the source's 51/5; fakematch",
 'dead each s16 pad1': "2026-12-05: 56/16 against the source's 51/5; fakematch",
 'dead both s16 pad0': "2026-12-05: 51/5 against the source's 51/5; fakematch",
 'dead both s32 pad0': "2026-12-05: 51/5 against the source's 51/5; fakematch",
 'dead difficulty s16 pad0': "2026-12-05: 51/5 against the source's 51/5; fakematch",
 'dead difficulty s32 pad0': "2026-12-05: 51/5 against the source's 51/5; fakematch",
 'dead course s16 pad0': "2026-12-05: 51/5 against the source's 51/5; fakematch",
 'dead course s32 pad0': "2026-12-05: 51/5 against the source's 51/5; fakematch",
 'dead each s16 pad0': "2026-12-05: 51/5 against the source's 51/5; fakematch",
 'split, print globals first': "2026-12-06: 51/5 against the source's 51/5; DEBUG_PRINT probes (2026-12-06)",
 'print row after pad': "2026-12-06: 53/13 against the source's 51/5; DEBUG_PRINT probes (2026-12-06)",
 'print row course after pad': "2026-12-06: 50/5 against the source's 51/5; DEBUG_PRINT probes (2026-12-06)",
 'print def->type after pad': "2026-12-06: 51/0 against the source's 51/5; DEBUG_PRINT probes (2026-12-06)",
 'print num after pad': "2026-12-06: 51/5 against the source's 51/5; DEBUG_PRINT probes (2026-12-06)",
 'print globals after pad': "2026-12-06: 51/5 against the source's 51/5; DEBUG_PRINT probes (2026-12-06)",
 'print globals+row': "2026-12-06: 50/5 against the source's 51/5; DEBUG_PRINT probes (2026-12-06)",
 'print row course both': "2026-12-06: 53/13 against the source's 51/5; DEBUG_PRINT probes (2026-12-06)"}
