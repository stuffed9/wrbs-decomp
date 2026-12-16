# Spellings tried on wrMainMenu:RecordsCycleCourse, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'start s32': [('    s16 start;\n    s16 course;\n    s32 tries;\n    int inMode;\n',
                '    s32 start;\n    s16 course;\n    s32 tries;\n    int inMode;\n')],
 'course s32': [('    s16 start;\n    s16 course;\n    s32 tries;\n    int inMode;\n',
                 '    s16 start;\n    s32 course;\n    s32 tries;\n    int inMode;\n')],
 'tries s16': [('    s16 start;\n    s16 course;\n    s32 tries;\n    int inMode;\n',
                '    s16 start;\n    s16 course;\n    s16 tries;\n    int inMode;\n')],
 'start int tries s16': [('    s16 start;\n    s16 course;\n    s32 tries;\n    int inMode;\n',
                          '    int start;\n    s16 course;\n    s16 tries;\n    int inMode;\n')],
 'diff first': [('        inMode = CourseInMode[course];\n        inDifficulty = CourseInDifficulty[course];\n',
                 '        inDifficulty = CourseInDifficulty[course];\n        inMode = CourseInMode[course];\n')],
 'explicit add': [('        state->courseSelection += dir;\n        if (state->courseSelection == start) {\n',
                   '        state->courseSelection = state->courseSelection + dir;\n'
                   '        if (state->courseSelection == start) {\n')],
 'start == sel': [('        state->courseSelection += dir;\n        if (state->courseSelection == start) {\n',
                   '        state->courseSelection += dir;\n        if (start == state->courseSelection) {\n')],
 'inline course': [('        course = CourseMenuOrder[state->courseSelection];\n'
                    '        inMode = CourseInMode[course];\n'
                    '        inDifficulty = CourseInDifficulty[course];\n',
                    '        inMode = CourseInMode[CourseMenuOrder[state->courseSelection]];\n'
                    '        inDifficulty = CourseInDifficulty[CourseMenuOrder[state->courseSelection]];\n')],
 'start=RecordsDifficulty sel': [('    state = &CourseSelectStates[RecordsDifficulty];\n'
                                  '    start = state->courseSelection;\n',
                                  '    start = CourseSelectStates[RecordsDifficulty].courseSelection;\n'
                                  '    state = &CourseSelectStates[RecordsDifficulty];\n')],
 's8_s8': [('    int inMode;\n    int inDifficulty;\n', '    s8 inMode;\n    s8 inDifficulty;\n')],
 's8_s16': [('    int inMode;\n    int inDifficulty;\n', '    s8 inMode;\n    s16 inDifficulty;\n')],
 's8_int': [('    int inMode;\n    int inDifficulty;\n', '    s8 inMode;\n    int inDifficulty;\n')],
 's8_u8': [('    int inMode;\n    int inDifficulty;\n', '    s8 inMode;\n    u8 inDifficulty;\n')],
 's8_u16': [('    int inMode;\n    int inDifficulty;\n', '    s8 inMode;\n    u16 inDifficulty;\n')],
 's8_char': [('    int inMode;\n    int inDifficulty;\n', '    s8 inMode;\n    char inDifficulty;\n')],
 's8_u32': [('    int inMode;\n    int inDifficulty;\n', '    s8 inMode;\n    u32 inDifficulty;\n')],
 's16_s8': [('    int inMode;\n    int inDifficulty;\n', '    s16 inMode;\n    s8 inDifficulty;\n')],
 's16_s16': [('    int inMode;\n    int inDifficulty;\n', '    s16 inMode;\n    s16 inDifficulty;\n')],
 's16_int': [('    int inMode;\n    int inDifficulty;\n', '    s16 inMode;\n    int inDifficulty;\n')],
 's16_u8': [('    int inMode;\n    int inDifficulty;\n', '    s16 inMode;\n    u8 inDifficulty;\n')],
 's16_u16': [('    int inMode;\n    int inDifficulty;\n', '    s16 inMode;\n    u16 inDifficulty;\n')],
 's16_char': [('    int inMode;\n    int inDifficulty;\n', '    s16 inMode;\n    char inDifficulty;\n')],
 's16_u32': [('    int inMode;\n    int inDifficulty;\n', '    s16 inMode;\n    u32 inDifficulty;\n')],
 'int_s8': [('    int inMode;\n    int inDifficulty;\n', '    int inMode;\n    s8 inDifficulty;\n')],
 'int_s16': [('    int inMode;\n    int inDifficulty;\n', '    int inMode;\n    s16 inDifficulty;\n')],
 'int_u8': [('    int inMode;\n    int inDifficulty;\n', '    int inMode;\n    u8 inDifficulty;\n')],
 'int_u16': [('    int inMode;\n    int inDifficulty;\n', '    int inMode;\n    u16 inDifficulty;\n')],
 'int_char': [('    int inMode;\n    int inDifficulty;\n', '    int inMode;\n    char inDifficulty;\n')],
 'int_u32': [('    int inMode;\n    int inDifficulty;\n', '    int inMode;\n    u32 inDifficulty;\n')],
 'u8_s8': [('    int inMode;\n    int inDifficulty;\n', '    u8 inMode;\n    s8 inDifficulty;\n')],
 'u8_s16': [('    int inMode;\n    int inDifficulty;\n', '    u8 inMode;\n    s16 inDifficulty;\n')],
 'u8_int': [('    int inMode;\n    int inDifficulty;\n', '    u8 inMode;\n    int inDifficulty;\n')],
 'u8_u8': [('    int inMode;\n    int inDifficulty;\n', '    u8 inMode;\n    u8 inDifficulty;\n')],
 'u8_u16': [('    int inMode;\n    int inDifficulty;\n', '    u8 inMode;\n    u16 inDifficulty;\n')],
 'u8_char': [('    int inMode;\n    int inDifficulty;\n', '    u8 inMode;\n    char inDifficulty;\n')],
 'u8_u32': [('    int inMode;\n    int inDifficulty;\n', '    u8 inMode;\n    u32 inDifficulty;\n')],
 'u16_s8': [('    int inMode;\n    int inDifficulty;\n', '    u16 inMode;\n    s8 inDifficulty;\n')],
 'u16_s16': [('    int inMode;\n    int inDifficulty;\n', '    u16 inMode;\n    s16 inDifficulty;\n')],
 'u16_int': [('    int inMode;\n    int inDifficulty;\n', '    u16 inMode;\n    int inDifficulty;\n')],
 'u16_u8': [('    int inMode;\n    int inDifficulty;\n', '    u16 inMode;\n    u8 inDifficulty;\n')],
 'u16_u16': [('    int inMode;\n    int inDifficulty;\n', '    u16 inMode;\n    u16 inDifficulty;\n')],
 'u16_char': [('    int inMode;\n    int inDifficulty;\n', '    u16 inMode;\n    char inDifficulty;\n')],
 'u16_u32': [('    int inMode;\n    int inDifficulty;\n', '    u16 inMode;\n    u32 inDifficulty;\n')],
 'char_s8': [('    int inMode;\n    int inDifficulty;\n', '    char inMode;\n    s8 inDifficulty;\n')],
 'char_s16': [('    int inMode;\n    int inDifficulty;\n', '    char inMode;\n    s16 inDifficulty;\n')],
 'char_int': [('    int inMode;\n    int inDifficulty;\n', '    char inMode;\n    int inDifficulty;\n')],
 'char_u8': [('    int inMode;\n    int inDifficulty;\n', '    char inMode;\n    u8 inDifficulty;\n')],
 'char_u16': [('    int inMode;\n    int inDifficulty;\n', '    char inMode;\n    u16 inDifficulty;\n')],
 'char_char': [('    int inMode;\n    int inDifficulty;\n', '    char inMode;\n    char inDifficulty;\n')],
 'char_u32': [('    int inMode;\n    int inDifficulty;\n', '    char inMode;\n    u32 inDifficulty;\n')],
 'u32_s8': [('    int inMode;\n    int inDifficulty;\n', '    u32 inMode;\n    s8 inDifficulty;\n')],
 'u32_s16': [('    int inMode;\n    int inDifficulty;\n', '    u32 inMode;\n    s16 inDifficulty;\n')],
 'u32_int': [('    int inMode;\n    int inDifficulty;\n', '    u32 inMode;\n    int inDifficulty;\n')],
 'u32_u8': [('    int inMode;\n    int inDifficulty;\n', '    u32 inMode;\n    u8 inDifficulty;\n')],
 'u32_u16': [('    int inMode;\n    int inDifficulty;\n', '    u32 inMode;\n    u16 inDifficulty;\n')],
 'u32_char': [('    int inMode;\n    int inDifficulty;\n', '    u32 inMode;\n    char inDifficulty;\n')],
 'u32_u32': [('    int inMode;\n    int inDifficulty;\n', '    u32 inMode;\n    u32 inDifficulty;\n')],
 'store_back': [('        inDifficulty = CourseInDifficulty[course];\n',
                 '        inDifficulty = CourseInDifficulty[course];\n'
                 '        CourseInDifficulty[course] = inDifficulty;\n')],
 'course_first': [('s32 RecordsCycleCourse(s16 dir) {\n', 's32 RecordsCycleCourse(s16 dir) {\n    long long ll;\n'),
                  ('        course = CourseMenuOrder[state->courseSelection];\n',
                   '        course = (ll = CourseMenuOrder[state->courseSelection]);\n')],
 'course_last': [('    int inDifficulty;\n\n    state = &CourseSelectStates[RecordsDifficulty];',
                  '    int inDifficulty;\n    long long ll;\n\n    state = &CourseSelectStates[RecordsDifficulty];'),
                 ('        course = CourseMenuOrder[state->courseSelection];\n',
                  '        course = (ll = CourseMenuOrder[state->courseSelection]);\n')],
 'inMode_first': [('s32 RecordsCycleCourse(s16 dir) {\n', 's32 RecordsCycleCourse(s16 dir) {\n    long long ll;\n'),
                  ('        inMode = CourseInMode[course];\n', '        inMode = (ll = CourseInMode[course]);\n')],
 'inMode_last': [('    int inDifficulty;\n\n    state = &CourseSelectStates[RecordsDifficulty];',
                  '    int inDifficulty;\n    long long ll;\n\n    state = &CourseSelectStates[RecordsDifficulty];'),
                 ('        inMode = CourseInMode[course];\n', '        inMode = (ll = CourseInMode[course]);\n')],
 'inDiff_first': [('s32 RecordsCycleCourse(s16 dir) {\n', 's32 RecordsCycleCourse(s16 dir) {\n    long long ll;\n'),
                  ('        inDifficulty = CourseInDifficulty[course];\n',
                   '        inDifficulty = (ll = CourseInDifficulty[course]);\n')],
 'inDiff_last': [('    int inDifficulty;\n\n    state = &CourseSelectStates[RecordsDifficulty];',
                  '    int inDifficulty;\n    long long ll;\n\n    state = &CourseSelectStates[RecordsDifficulty];'),
                 ('        inDifficulty = CourseInDifficulty[course];\n',
                  '        inDifficulty = (ll = CourseInDifficulty[course]);\n')],
 'start_first': [('s32 RecordsCycleCourse(s16 dir) {\n', 's32 RecordsCycleCourse(s16 dir) {\n    long long ll;\n'),
                 ('    start = state->courseSelection;\n'
                  '    tries = 0;\n'
                  '    while (TRUE) {\n'
                  '        state->courseSelection += dir;\n'
                  '        if (state->courseSelection == start)',
                  '    start = (ll = state->courseSelection);\n'
                  '    tries = 0;\n'
                  '    while (TRUE) {\n'
                  '        state->courseSelection += dir;\n'
                  '        if (state->courseSelection == start)')],
 'start_last': [('    int inDifficulty;\n\n    state = &CourseSelectStates[RecordsDifficulty];',
                 '    int inDifficulty;\n    long long ll;\n\n    state = &CourseSelectStates[RecordsDifficulty];'),
                ('    start = state->courseSelection;\n'
                 '    tries = 0;\n'
                 '    while (TRUE) {\n'
                 '        state->courseSelection += dir;\n'
                 '        if (state->courseSelection == start)',
                 '    start = (ll = state->courseSelection);\n'
                 '    tries = 0;\n'
                 '    while (TRUE) {\n'
                 '        state->courseSelection += dir;\n'
                 '        if (state->courseSelection == start)')],
 'no flag locals': [('    int inMode;\n    int inDifficulty;\n', ''),
                    ('        inMode = CourseInMode[course];\n'
                     '        inDifficulty = CourseInDifficulty[course];\n'
                     '        if (inMode == 1 && inDifficulty == 1) {\n',
                     '        if (CourseInMode[course] == 1 && CourseInDifficulty[course] == 1) {\n')],
 'start int cast cmp': [('        if (state->courseSelection == start) {\n',
                         '        if ((s16)state->courseSelection == (s16)start) {\n')],
 'start = after tries': [('    start = state->courseSelection;\n    tries = 0;\n',
                          '    tries = 0;\n    start = state->courseSelection;\n')],
 'start from array': [('    start = state->courseSelection;\n',
                       '    start = CourseSelectStates[RecordsDifficulty].courseSelection;\n')],
 'no flag locals (2)': [('        course = CourseMenuOrder[state->courseSelection];\n'
                         '        inMode = CourseInMode[course];\n'
                         '        inDifficulty = CourseInDifficulty[course];\n',
                         '        course = CourseMenuOrder[state->courseSelection];\n'),
                        ('        if (inMode == 1 && inDifficulty == 1) {\n',
                         '        if (CourseInMode[course] == 1 && CourseInDifficulty[course] == 1) {\n')],
 'course int': [('    s16 course;\n', '    int course;\n')],
 'print at top of loop': [('        state->courseSelection += dir;\n',
                           '        DEBUG_PRINT("try %d\\n", state->courseSelection);\n'
                           '        state->courseSelection += dir;\n')],
 'print sel': [('        DEBUG_PRINT("skipped course, in difficulty: %d\\n", CourseInDifficulty[course]);\n',
                '        DEBUG_PRINT("course %d not unlocked\\n", '
                'CourseInDifficulty[CourseMenuOrder[state->courseSelection]]);\n')],
 'print mode+diff': [('        DEBUG_PRINT("skipped course, in difficulty: %d\\n", CourseInDifficulty[course]);\n',
                      '        DEBUG_PRINT("course %d: mode %d difficulty %d\\n", CourseInMode[course], '
                      'CourseInDifficulty[course]);\n')],
 'no_state': [('    CourseSelectDifficultyState* state;\n', ''),
              ('    state = &CourseSelectStates[RecordsDifficulty];\n', ''),
              ('    while (TRUE) {\n'
               '        state->courseSelection += dir;\n'
               '        if (state->courseSelection == start) {\n'
               '            return 0;\n'
               '        }\n'
               '        if (state->courseSelection < 0) {\n'
               '            state->courseSelection = 7;\n'
               '        } else if (state->courseSelection > 7) {\n'
               '            state->courseSelection = 0;\n'
               '        }\n'
               '        course = CourseMenuOrder[state->courseSelection];',
               '    while (TRUE) {\n'
               '        CourseSelectStates[RecordsDifficulty].courseSelection += dir;\n'
               '        if (CourseSelectStates[RecordsDifficulty].courseSelection == start) {\n'
               '            return 0;\n'
               '        }\n'
               '        if (CourseSelectStates[RecordsDifficulty].courseSelection < 0) {\n'
               '            CourseSelectStates[RecordsDifficulty].courseSelection = 7;\n'
               '        } else if (CourseSelectStates[RecordsDifficulty].courseSelection > 7) {\n'
               '            CourseSelectStates[RecordsDifficulty].courseSelection = 0;\n'
               '        }\n'
               '        course = CourseMenuOrder[CourseSelectStates[RecordsDifficulty].courseSelection];')],
 'state_after_tries': [('    state = &CourseSelectStates[RecordsDifficulty];\n', ''),
                       ('    tries = 0;\n', '    tries = 0;\n    state = &CourseSelectStates[RecordsDifficulty];\n')],
 'state_in_loop': [('    state = &CourseSelectStates[RecordsDifficulty];\n', ''),
                   ('    while (TRUE) {\n',
                    '    while (TRUE) {\n        state = &CourseSelectStates[RecordsDifficulty];\n')],
 'no_state_tries_first': [('    CourseSelectDifficultyState* state;\n', ''),
                          ('    state = &CourseSelectStates[RecordsDifficulty];\n', ''),
                          ('    tries = 0;\n', ''),
                          ('    start = CourseSelectStates[RecordsDifficulty].courseSelection;\n',
                           '    tries = 0;\n    start = CourseSelectStates[RecordsDifficulty].courseSelection;\n'),
                          ('    while (TRUE) {\n'
                           '        state->courseSelection += dir;\n'
                           '        if (state->courseSelection == start) {\n'
                           '            return 0;\n'
                           '        }\n'
                           '        if (state->courseSelection < 0) {\n'
                           '            state->courseSelection = 7;\n'
                           '        } else if (state->courseSelection > 7) {\n'
                           '            state->courseSelection = 0;\n'
                           '        }\n'
                           '        course = CourseMenuOrder[state->courseSelection];',
                           '    while (TRUE) {\n'
                           '        CourseSelectStates[RecordsDifficulty].courseSelection += dir;\n'
                           '        if (CourseSelectStates[RecordsDifficulty].courseSelection == start) {\n'
                           '            return 0;\n'
                           '        }\n'
                           '        if (CourseSelectStates[RecordsDifficulty].courseSelection < 0) {\n'
                           '            CourseSelectStates[RecordsDifficulty].courseSelection = 7;\n'
                           '        } else if (CourseSelectStates[RecordsDifficulty].courseSelection > 7) {\n'
                           '            CourseSelectStates[RecordsDifficulty].courseSelection = 0;\n'
                           '        }\n'
                           '        course = CourseMenuOrder[CourseSelectStates[RecordsDifficulty].courseSelection];')],
 'start_from_state_after': [('    start = CourseSelectStates[RecordsDifficulty].courseSelection;\n', ''),
                            ('    state = &CourseSelectStates[RecordsDifficulty];\n',
                             '    state = &CourseSelectStates[RecordsDifficulty];\n'
                             '    start = state->courseSelection;\n')],
 'early_print_int': [('        DEBUG_PRINT("skipped course, in difficulty: %d\\n", CourseInDifficulty[course]);\n', ''),
                     ('        course = CourseMenuOrder[state->courseSelection];\n',
                      '        course = CourseMenuOrder[state->courseSelection];\n'
                      '        DEBUG_PRINT("course %d difficulty %d\\n", course, (int)inDifficulty);\n')],
 'early_print_int_keep': [('        course = CourseMenuOrder[state->courseSelection];\n',
                           '        course = CourseMenuOrder[state->courseSelection];\n'
                           '        DEBUG_PRINT("course %d difficulty %d\\n", course, (int)inDifficulty);\n')],
 'early_print_s8': [('        DEBUG_PRINT("skipped course, in difficulty: %d\\n", CourseInDifficulty[course]);\n', ''),
                    ('        course = CourseMenuOrder[state->courseSelection];\n',
                     '        course = CourseMenuOrder[state->courseSelection];\n'
                     '        DEBUG_PRINT("course %d difficulty %d\\n", course, (int)inDifficulty);\n'),
                    ('    int inMode;\n    int inDifficulty;\n', '    int inMode;\n    s8 inDifficulty;\n')],
 'early_print_s8_both': [('        DEBUG_PRINT("skipped course, in difficulty: %d\\n", CourseInDifficulty[course]);\n',
                          ''),
                         ('        course = CourseMenuOrder[state->courseSelection];\n',
                          '        course = CourseMenuOrder[state->courseSelection];\n'
                          '        DEBUG_PRINT("course %d difficulty %d\\n", course, (int)inDifficulty);\n'),
                         ('    int inMode;\n    int inDifficulty;\n', '    s8 inMode;\n    s8 inDifficulty;\n')],
 'early_print_s8_keep': [('        course = CourseMenuOrder[state->courseSelection];\n',
                          '        course = CourseMenuOrder[state->courseSelection];\n'
                          '        DEBUG_PRINT("course %d difficulty %d\\n", course, (int)inDifficulty);\n'),
                         ('    int inMode;\n    int inDifficulty;\n', '    int inMode;\n    s8 inDifficulty;\n')],
 'top_print_s8': [('        DEBUG_PRINT("skipped course, in difficulty: %d\\n", CourseInDifficulty[course]);\n', ''),
                  ('        state->courseSelection += dir;\n',
                   '        DEBUG_PRINT("course %d difficulty %d\\n", state->courseSelection, (int)inDifficulty);\n'
                   '        state->courseSelection += dir;\n'),
                  ('    int inMode;\n    int inDifficulty;\n', '    int inMode;\n    s8 inDifficulty;\n')],
 'end_print_s8': [('        DEBUG_PRINT("skipped course, in difficulty: %d\\n", CourseInDifficulty[course]);\n',
                   '        DEBUG_PRINT("course %d difficulty %d\\n", course, (int)inDifficulty);\n'),
                  ('    int inMode;\n    int inDifficulty;\n', '    int inMode;\n    s8 inDifficulty;\n')],
 'twod': [('        inMode = CourseInMode[course];\n', '        inMode = ((s8(*)[12])CourseInMode)[0][course];\n'),
          ('        inDifficulty = CourseInDifficulty[course];\n',
           '        inDifficulty = ((s8(*)[12])CourseInMode)[1][course];\n')],
 'ptr': [('        inMode = CourseInMode[course];\n', '        inMode = *(CourseInMode + course);\n'),
         ('        inDifficulty = CourseInDifficulty[course];\n',
          '        inDifficulty = *(CourseInDifficulty + course);\n')],
 'ptr_local': [('        inMode = CourseInMode[course];\n', '        inMode = (&CourseInMode[course])[0];\n'),
               ('        inDifficulty = CourseInDifficulty[course];\n',
                '        inDifficulty = (&CourseInMode[course])[12];\n')],
 'for_tries': [('    tries = 0;\n    while (TRUE) {\n', '    for (tries = 0; ; tries++) {\n'),
               ('        if (tries > 8) {\n            return 0;\n        }\n        tries++;\n    }\n',
                '        if (tries > 8) {\n            return 0;\n        }\n    }\n')],
 'sib_s8': [('    int inMode;\n    int inDifficulty;\n', '    s8 inDifficulty;\n'),
            ('        inMode = CourseInMode[course];\n'
             '        inDifficulty = CourseInDifficulty[course];\n'
             '        if (inMode == 1 && inDifficulty == 1) {\n',
             '        inDifficulty = CourseInDifficulty[course];\n'
             '        if (CourseInMode[course] == 1 && inDifficulty == 1) {\n')],
 'sib_int': [('    int inMode;\n    int inDifficulty;\n', '    int inDifficulty;\n'),
             ('        inMode = CourseInMode[course];\n'
              '        inDifficulty = CourseInDifficulty[course];\n'
              '        if (inMode == 1 && inDifficulty == 1) {\n',
              '        inDifficulty = CourseInDifficulty[course];\n'
              '        if (CourseInMode[course] == 1 && inDifficulty == 1) {\n')],
 'nested_if': [('        if (inMode == 1 && inDifficulty == 1) {\n            return 1;\n        }\n',
                '        if (inMode == 1) {\n'
                '            if (inDifficulty == 1) {\n'
                '                return 1;\n'
                '            }\n'
                '        }\n')],
 'print_local': [('CourseInDifficulty[course]);\n        if (tries', 'inDifficulty);\n        if (tries')],
 'for+sib_s8': [('    tries = 0;\n    while (TRUE) {\n', '    for (tries = 0; ; tries++) {\n'),
                ('        if (tries > 8) {\n            return 0;\n        }\n        tries++;\n    }\n',
                 '        if (tries > 8) {\n            return 0;\n        }\n    }\n'),
                ('    int inMode;\n    int inDifficulty;\n', '    s8 inDifficulty;\n'),
                ('        inMode = CourseInMode[course];\n'
                 '        inDifficulty = CourseInDifficulty[course];\n'
                 '        if (inMode == 1 && inDifficulty == 1) {\n',
                 '        inDifficulty = CourseInDifficulty[course];\n'
                 '        if (CourseInMode[course] == 1 && inDifficulty == 1) {\n')],
 'for+nested': [('    tries = 0;\n    while (TRUE) {\n', '    for (tries = 0; ; tries++) {\n'),
                ('        if (tries > 8) {\n            return 0;\n        }\n        tries++;\n    }\n',
                 '        if (tries > 8) {\n            return 0;\n        }\n    }\n'),
                ('        if (inMode == 1 && inDifficulty == 1) {\n            return 1;\n        }\n',
                 '        if (inMode == 1) {\n'
                 '            if (inDifficulty == 1) {\n'
                 '                return 1;\n'
                 '            }\n'
                 '        }\n')],
 'for+print_local': [('    tries = 0;\n    while (TRUE) {\n', '    for (tries = 0; ; tries++) {\n'),
                     ('        if (tries > 8) {\n            return 0;\n        }\n        tries++;\n    }\n',
                      '        if (tries > 8) {\n            return 0;\n        }\n    }\n'),
                     ('CourseInDifficulty[course]);\n        if (tries', 'inDifficulty);\n        if (tries')],
 'sib_s8+print_local': [('    int inMode;\n    int inDifficulty;\n', '    s8 inDifficulty;\n'),
                        ('        inMode = CourseInMode[course];\n'
                         '        inDifficulty = CourseInDifficulty[course];\n'
                         '        if (inMode == 1 && inDifficulty == 1) {\n',
                         '        inDifficulty = CourseInDifficulty[course];\n'
                         '        if (CourseInMode[course] == 1 && inDifficulty == 1) {\n'),
                        ('CourseInDifficulty[course]);\n        if (tries', 'inDifficulty);\n        if (tries')],
 'nested+print_local': [('        if (inMode == 1 && inDifficulty == 1) {\n            return 1;\n        }\n',
                         '        if (inMode == 1) {\n'
                         '            if (inDifficulty == 1) {\n'
                         '                return 1;\n'
                         '            }\n'
                         '        }\n'),
                        ('CourseInDifficulty[course]);\n        if (tries', 'inDifficulty);\n        if (tries')],
 'diag preheader chain': [('    state = &CourseSelectStates[RecordsDifficulty];\n    tries = 0;\n',
                           '    state = &CourseSelectStates[RecordsDifficulty];\n'
                           '    tries = 0;\n'
                           '    MenuFadeAlpha = (s32)(CharToCourseTransitionVal * 3.0f / 7.0f);\n')],
 'diag preheader chain first': [('    start = CourseSelectStates[RecordsDifficulty].courseSelection;\n',
                                 '    MenuFadeAlpha = (s32)(CharToCourseTransitionVal * 3.0f / 7.0f);\n'
                                 '    start = CourseSelectStates[RecordsDifficulty].courseSelection;\n')],
 'diag body chain': [('        inDifficulty = CourseInDifficulty[course];\n        if (inMode == 1',
                      '        inDifficulty = CourseInDifficulty[course];\n'
                      '        MenuFadeAlpha = (s32)(CharToCourseTransitionVal * 3.0f / 7.0f);\n'
                      '        if (inMode == 1')],
 'loop-local course and flags': [('    s16 course;\n    s32 tries;\n    int inMode;\n    int inDifficulty;\n',
                                  '    s32 tries;\n'),
                                 ('    while (TRUE) {\n',
                                  '    while (TRUE) {\n'
                                  '        s16 course;\n'
                                  '        int inMode;\n'
                                  '        int inDifficulty;\n'
                                  '\n')],
 'loop-local flags': [('    s16 course;\n    s32 tries;\n    int inMode;\n    int inDifficulty;\n',
                       '    s16 course;\n    s32 tries;\n'),
                      ('    while (TRUE) {\n',
                       '    while (TRUE) {\n        int inMode;\n        int inDifficulty;\n\n')],
 'difficulty flag pointer': [('    s16 course;\n    s32 tries;\n    int inMode;\n    int inDifficulty;\n',
                              '    s16 course;\n'
                              '    s32 tries;\n'
                              '    int inMode;\n'
                              '    int inDifficulty;\n'
                              '    s8* flag;\n'),
                             ('        course = CourseMenuOrder[state->courseSelection];\n'
                              '        inMode = CourseInMode[course];\n'
                              '        inDifficulty = CourseInDifficulty[course];\n',
                              '        course = CourseMenuOrder[state->courseSelection];\n'
                              '        flag = &CourseInDifficulty[course];\n'
                              '        inMode = CourseInMode[course];\n'
                              '        inDifficulty = *flag;\n')],
 'difficulty flag pointer before mode': [('    s16 course;\n    s32 tries;\n    int inMode;\n    int inDifficulty;\n',
                                          '    s16 course;\n'
                                          '    s32 tries;\n'
                                          '    int inMode;\n'
                                          '    int inDifficulty;\n'
                                          '    s8* flag;\n'),
                                         ('        course = CourseMenuOrder[state->courseSelection];\n'
                                          '        inMode = CourseInMode[course];\n'
                                          '        inDifficulty = CourseInDifficulty[course];\n',
                                          '        course = CourseMenuOrder[state->courseSelection];\n'
                                          '        inMode = CourseInMode[course];\n'
                                          '        flag = &CourseInDifficulty[course];\n'
                                          '        inDifficulty = *flag;\n')],
 'wrap as ternary': [('        if (state->courseSelection < 0) {\n'
                      '            state->courseSelection = 7;\n'
                      '        } else if (state->courseSelection > 7) {\n'
                      '            state->courseSelection = 0;\n'
                      '        }\n',
                      '        state->courseSelection = state->courseSelection < 0 ? 7 : state->courseSelection > 7 ? '
                      '0 : state->courseSelection;\n')],
 'inMode ternary flags': [('        course = CourseMenuOrder[state->courseSelection];\n'
                           '        inMode = CourseInMode[course];\n'
                           '        inDifficulty = CourseInDifficulty[course];\n',
                           '        course = CourseMenuOrder[state->courseSelection];\n'
                           '        inMode = CourseInMode[course] == 1 ? CourseInDifficulty[course] : 0;\n'
                           '        inDifficulty = inMode;\n')],
 'course mapped in place from the selection': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                                '        course = state->courseSelection;\n'
                                                '        course = CourseMenuOrder[course];\n')],
 'CourseMenuOrder pointer local before tries': [('    int inMode;\n    int inDifficulty;\n',
                                                 '    int inMode;\n    int inDifficulty;\n    s16* order;\n'),
                                                ('    start = CourseSelectStates[RecordsDifficulty].courseSelection;\n'
                                                 '    state = &CourseSelectStates[RecordsDifficulty];\n'
                                                 '    tries = 0;\n',
                                                 '    start = CourseSelectStates[RecordsDifficulty].courseSelection;\n'
                                                 '    order = CourseMenuOrder;\n'
                                                 '    tries = 0;\n'
                                                 '    state = &CourseSelectStates[RecordsDifficulty];\n'),
                                                ('        course = CourseMenuOrder[state->courseSelection];\n',
                                                 '        course = order[state->courseSelection];\n')],
 'difficulty local': [('    int inMode;\n    int inDifficulty;\n',
                       '    int inMode;\n    int inDifficulty;\n    s16 difficulty;\n'),
                      ('    start = CourseSelectStates[RecordsDifficulty].courseSelection;\n'
                       '    state = &CourseSelectStates[RecordsDifficulty];\n'
                       '    tries = 0;\n',
                       '    difficulty = RecordsDifficulty;\n'
                       '    start = CourseSelectStates[difficulty].courseSelection;\n'
                       '    state = &CourseSelectStates[difficulty];\n'
                       '    tries = 0;\n')],
 'flag test as static helper': [('s32 RecordsCycleCourse(s16 dir) {\n',
                                 'static BOOL RecordsCourseOffered(s16 course) {\n'
                                 '    int inMode;\n'
                                 '    int inDifficulty;\n'
                                 '\n'
                                 '    inMode = CourseInMode[course];\n'
                                 '    inDifficulty = CourseInDifficulty[course];\n'
                                 '    if (inMode == 1 && inDifficulty == 1) {\n'
                                 '        return TRUE;\n'
                                 '    }\n'
                                 '    return FALSE;\n'
                                 '}\n'
                                 '\n'
                                 's32 RecordsCycleCourse(s16 dir) {\n'),
                                ('        inMode = CourseInMode[course];\n'
                                 '        inDifficulty = CourseInDifficulty[course];\n'
                                 '        if (inMode == 1 && inDifficulty == 1) {\n',
                                 '        if (RecordsCourseOffered(course)) {\n')],
 'body as inline helper on a state pointer': [('s32 RecordsCycleCourse(s16 dir) {\n'
                                               '    CourseSelectDifficultyState* state;\n'
                                               '    s16 start;\n'
                                               '    s16 course;\n'
                                               '    s32 tries;\n'
                                               '    int inMode;\n'
                                               '    int inDifficulty;\n'
                                               '\n'
                                               '    start = CourseSelectStates[RecordsDifficulty].courseSelection;\n'
                                               '    state = &CourseSelectStates[RecordsDifficulty];\n'
                                               '    tries = 0;\n'
                                               '    while (TRUE) {\n'
                                               '        state->courseSelection += dir;\n'
                                               '        if (state->courseSelection == start) {\n'
                                               '            return 0;\n'
                                               '        }\n'
                                               '        if (state->courseSelection < 0) {\n'
                                               '            state->courseSelection = 7;\n'
                                               '        } else if (state->courseSelection > 7) {\n'
                                               '            state->courseSelection = 0;\n'
                                               '        }\n'
                                               '        course = CourseMenuOrder[state->courseSelection];\n'
                                               '        inMode = CourseInMode[course];\n'
                                               '        inDifficulty = CourseInDifficulty[course];\n'
                                               '        if (inMode == 1 && inDifficulty == 1) {\n'
                                               '            return 1;\n'
                                               '        }\n'
                                               '        DEBUG_PRINT("skipped course, in difficulty: %d\\n", '
                                               'CourseInDifficulty[course]);\n'
                                               '        if (tries > 8) {\n'
                                               '            return 0;\n'
                                               '        }\n'
                                               '        tries++;\n'
                                               '    }\n'
                                               '}',
                                               'inline s32 CycleRecordsCourse(CourseSelectDifficultyState* state, s16 '
                                               'dir) {\n'
                                               '    s16 start;\n'
                                               '    s16 course;\n'
                                               '    s32 tries;\n'
                                               '    int inMode;\n'
                                               '    int inDifficulty;\n'
                                               '\n'
                                               '    start = state->courseSelection;\n'
                                               '    tries = 0;\n'
                                               '    while (TRUE) {\n'
                                               '        state->courseSelection += dir;\n'
                                               '        if (state->courseSelection == start) {\n'
                                               '            return 0;\n'
                                               '        }\n'
                                               '        if (state->courseSelection < 0) {\n'
                                               '            state->courseSelection = 7;\n'
                                               '        } else if (state->courseSelection > 7) {\n'
                                               '            state->courseSelection = 0;\n'
                                               '        }\n'
                                               '        course = CourseMenuOrder[state->courseSelection];\n'
                                               '        inMode = CourseInMode[course];\n'
                                               '        inDifficulty = CourseInDifficulty[course];\n'
                                               '        if (inMode == 1 && inDifficulty == 1) {\n'
                                               '            return 1;\n'
                                               '        }\n'
                                               '        if (tries > 8) {\n'
                                               '            return 0;\n'
                                               '        }\n'
                                               '        tries++;\n'
                                               '    }\n'
                                               '}\n'
                                               '\n'
                                               's32 RecordsCycleCourse(s16 dir) {\n'
                                               '    return CycleRecordsCourse(&CourseSelectStates[RecordsDifficulty], '
                                               'dir);\n'
                                               '}\n')],
 'body as inline helper on the difficulty': [('s32 RecordsCycleCourse(s16 dir) {\n'
                                              '    CourseSelectDifficultyState* state;\n'
                                              '    s16 start;\n'
                                              '    s16 course;\n'
                                              '    s32 tries;\n'
                                              '    int inMode;\n'
                                              '    int inDifficulty;\n'
                                              '\n'
                                              '    start = CourseSelectStates[RecordsDifficulty].courseSelection;\n'
                                              '    state = &CourseSelectStates[RecordsDifficulty];\n'
                                              '    tries = 0;\n'
                                              '    while (TRUE) {\n'
                                              '        state->courseSelection += dir;\n'
                                              '        if (state->courseSelection == start) {\n'
                                              '            return 0;\n'
                                              '        }\n'
                                              '        if (state->courseSelection < 0) {\n'
                                              '            state->courseSelection = 7;\n'
                                              '        } else if (state->courseSelection > 7) {\n'
                                              '            state->courseSelection = 0;\n'
                                              '        }\n'
                                              '        course = CourseMenuOrder[state->courseSelection];\n'
                                              '        inMode = CourseInMode[course];\n'
                                              '        inDifficulty = CourseInDifficulty[course];\n'
                                              '        if (inMode == 1 && inDifficulty == 1) {\n'
                                              '            return 1;\n'
                                              '        }\n'
                                              '        DEBUG_PRINT("skipped course, in difficulty: %d\\n", '
                                              'CourseInDifficulty[course]);\n'
                                              '        if (tries > 8) {\n'
                                              '            return 0;\n'
                                              '        }\n'
                                              '        tries++;\n'
                                              '    }\n'
                                              '}',
                                              'inline s32 CycleRecordsCourse(s16 difficulty, s16 dir) {\n'
                                              '    CourseSelectDifficultyState* state;\n'
                                              '    s16 start;\n'
                                              '    s16 course;\n'
                                              '    s32 tries;\n'
                                              '    int inMode;\n'
                                              '    int inDifficulty;\n'
                                              '\n'
                                              '    start = CourseSelectStates[difficulty].courseSelection;\n'
                                              '    state = &CourseSelectStates[difficulty];\n'
                                              '    tries = 0;\n'
                                              '    while (TRUE) {\n'
                                              '        state->courseSelection += dir;\n'
                                              '        if (state->courseSelection == start) {\n'
                                              '            return 0;\n'
                                              '        }\n'
                                              '        if (state->courseSelection < 0) {\n'
                                              '            state->courseSelection = 7;\n'
                                              '        } else if (state->courseSelection > 7) {\n'
                                              '            state->courseSelection = 0;\n'
                                              '        }\n'
                                              '        course = CourseMenuOrder[state->courseSelection];\n'
                                              '        inMode = CourseInMode[course];\n'
                                              '        inDifficulty = CourseInDifficulty[course];\n'
                                              '        if (inMode == 1 && inDifficulty == 1) {\n'
                                              '            return 1;\n'
                                              '        }\n'
                                              '        if (tries > 8) {\n'
                                              '            return 0;\n'
                                              '        }\n'
                                              '        tries++;\n'
                                              '    }\n'
                                              '}\n'
                                              '\n'
                                              's32 RecordsCycleCourse(s16 dir) {\n'
                                              '    return CycleRecordsCourse(RecordsDifficulty, dir);\n'
                                              '}\n')],
 'blind rewrite (s8 flags and no print)': [('s32 RecordsCycleCourse(s16 dir) {\n'
                                            '    CourseSelectDifficultyState* state;\n'
                                            '    s16 start;\n'
                                            '    s16 course;\n'
                                            '    s32 tries;\n'
                                            '    int inMode;\n'
                                            '    int inDifficulty;\n'
                                            '\n'
                                            '    start = CourseSelectStates[RecordsDifficulty].courseSelection;\n'
                                            '    state = &CourseSelectStates[RecordsDifficulty];\n'
                                            '    tries = 0;\n'
                                            '    while (TRUE) {\n'
                                            '        state->courseSelection += dir;\n'
                                            '        if (state->courseSelection == start) {\n'
                                            '            return 0;\n'
                                            '        }\n'
                                            '        if (state->courseSelection < 0) {\n'
                                            '            state->courseSelection = 7;\n'
                                            '        } else if (state->courseSelection > 7) {\n'
                                            '            state->courseSelection = 0;\n'
                                            '        }\n'
                                            '        course = CourseMenuOrder[state->courseSelection];\n'
                                            '        inMode = CourseInMode[course];\n'
                                            '        inDifficulty = CourseInDifficulty[course];\n'
                                            '        if (inMode == 1 && inDifficulty == 1) {\n'
                                            '            return 1;\n'
                                            '        }\n'
                                            '        DEBUG_PRINT("skipped course, in difficulty: %d\\n", '
                                            'CourseInDifficulty[course]);\n'
                                            '        if (tries > 8) {\n'
                                            '            return 0;\n'
                                            '        }\n'
                                            '        tries++;\n'
                                            '    }\n'
                                            '}',
                                            's32 RecordsCycleCourse(s16 dir) {\n'
                                            '    CourseSelectDifficultyState* state;\n'
                                            '    s8 inMode;\n'
                                            '    s8 inDifficulty;\n'
                                            '    s16 start;\n'
                                            '    s16 course;\n'
                                            '    s32 tries;\n'
                                            '\n'
                                            '    state = &CourseSelectStates[RecordsDifficulty];\n'
                                            '    start = state->courseSelection;\n'
                                            '    tries = 0;\n'
                                            '    while (TRUE) {\n'
                                            '        state->courseSelection += dir;\n'
                                            '        if (state->courseSelection == start) {\n'
                                            '            return 0;\n'
                                            '        }\n'
                                            '        if (state->courseSelection < 0) {\n'
                                            '            state->courseSelection = 7;\n'
                                            '        } else if (state->courseSelection > 7) {\n'
                                            '            state->courseSelection = 0;\n'
                                            '        }\n'
                                            '        course = CourseMenuOrder[state->courseSelection];\n'
                                            '        inMode = CourseInMode[course];\n'
                                            '        inDifficulty = CourseInDifficulty[course];\n'
                                            '        if (inMode == 1 && inDifficulty == 1) {\n'
                                            '            return 1;\n'
                                            '        }\n'
                                            '        if (tries > 8) {\n'
                                            '            return 0;\n'
                                            '        }\n'
                                            '        tries++;\n'
                                            '    }\n'
                                            '}\n')],
 'start through state with print': [('s32 RecordsCycleCourse(s16 dir) {\n'
                                     '    CourseSelectDifficultyState* state;\n'
                                     '    s16 start;\n'
                                     '    s16 course;\n'
                                     '    s32 tries;\n'
                                     '    int inMode;\n'
                                     '    int inDifficulty;\n'
                                     '\n'
                                     '    start = CourseSelectStates[RecordsDifficulty].courseSelection;\n'
                                     '    state = &CourseSelectStates[RecordsDifficulty];\n'
                                     '    tries = 0;\n'
                                     '    while (TRUE) {\n'
                                     '        state->courseSelection += dir;\n'
                                     '        if (state->courseSelection == start) {\n'
                                     '            return 0;\n'
                                     '        }\n'
                                     '        if (state->courseSelection < 0) {\n'
                                     '            state->courseSelection = 7;\n'
                                     '        } else if (state->courseSelection > 7) {\n'
                                     '            state->courseSelection = 0;\n'
                                     '        }\n'
                                     '        course = CourseMenuOrder[state->courseSelection];\n'
                                     '        inMode = CourseInMode[course];\n'
                                     '        inDifficulty = CourseInDifficulty[course];\n'
                                     '        if (inMode == 1 && inDifficulty == 1) {\n'
                                     '            return 1;\n'
                                     '        }\n'
                                     '        DEBUG_PRINT("skipped course, in difficulty: %d\\n", '
                                     'CourseInDifficulty[course]);\n'
                                     '        if (tries > 8) {\n'
                                     '            return 0;\n'
                                     '        }\n'
                                     '        tries++;\n'
                                     '    }\n'
                                     '}',
                                     's32 RecordsCycleCourse(s16 dir) {\n'
                                     '    CourseSelectDifficultyState* state;\n'
                                     '    s16 start;\n'
                                     '    s16 course;\n'
                                     '    s32 tries;\n'
                                     '    int inMode;\n'
                                     '    int inDifficulty;\n'
                                     '\n'
                                     '    state = &CourseSelectStates[RecordsDifficulty];\n'
                                     '    start = state->courseSelection;\n'
                                     '    tries = 0;\n'
                                     '    while (TRUE) {\n'
                                     '        state->courseSelection += dir;\n'
                                     '        if (state->courseSelection == start) {\n'
                                     '            return 0;\n'
                                     '        }\n'
                                     '        if (state->courseSelection < 0) {\n'
                                     '            state->courseSelection = 7;\n'
                                     '        } else if (state->courseSelection > 7) {\n'
                                     '            state->courseSelection = 0;\n'
                                     '        }\n'
                                     '        course = CourseMenuOrder[state->courseSelection];\n'
                                     '        inMode = CourseInMode[course];\n'
                                     '        inDifficulty = CourseInDifficulty[course];\n'
                                     '        if (inMode == 1 && inDifficulty == 1) {\n'
                                     '            return 1;\n'
                                     '        }\n'
                                     '        DEBUG_PRINT("skipped course, in difficulty: %d\\n", '
                                     'CourseInDifficulty[course]);\n'
                                     '        if (tries > 8) {\n'
                                     '            return 0;\n'
                                     '        }\n'
                                     '        tries++;\n'
                                     '    }\n'
                                     '}\n')],
 'start through state without print': [('s32 RecordsCycleCourse(s16 dir) {\n'
                                        '    CourseSelectDifficultyState* state;\n'
                                        '    s16 start;\n'
                                        '    s16 course;\n'
                                        '    s32 tries;\n'
                                        '    int inMode;\n'
                                        '    int inDifficulty;\n'
                                        '\n'
                                        '    start = CourseSelectStates[RecordsDifficulty].courseSelection;\n'
                                        '    state = &CourseSelectStates[RecordsDifficulty];\n'
                                        '    tries = 0;\n'
                                        '    while (TRUE) {\n'
                                        '        state->courseSelection += dir;\n'
                                        '        if (state->courseSelection == start) {\n'
                                        '            return 0;\n'
                                        '        }\n'
                                        '        if (state->courseSelection < 0) {\n'
                                        '            state->courseSelection = 7;\n'
                                        '        } else if (state->courseSelection > 7) {\n'
                                        '            state->courseSelection = 0;\n'
                                        '        }\n'
                                        '        course = CourseMenuOrder[state->courseSelection];\n'
                                        '        inMode = CourseInMode[course];\n'
                                        '        inDifficulty = CourseInDifficulty[course];\n'
                                        '        if (inMode == 1 && inDifficulty == 1) {\n'
                                        '            return 1;\n'
                                        '        }\n'
                                        '        DEBUG_PRINT("skipped course, in difficulty: %d\\n", '
                                        'CourseInDifficulty[course]);\n'
                                        '        if (tries > 8) {\n'
                                        '            return 0;\n'
                                        '        }\n'
                                        '        tries++;\n'
                                        '    }\n'
                                        '}',
                                        's32 RecordsCycleCourse(s16 dir) {\n'
                                        '    CourseSelectDifficultyState* state;\n'
                                        '    s16 start;\n'
                                        '    s16 course;\n'
                                        '    s32 tries;\n'
                                        '    int inMode;\n'
                                        '    int inDifficulty;\n'
                                        '\n'
                                        '    state = &CourseSelectStates[RecordsDifficulty];\n'
                                        '    start = state->courseSelection;\n'
                                        '    tries = 0;\n'
                                        '    while (TRUE) {\n'
                                        '        state->courseSelection += dir;\n'
                                        '        if (state->courseSelection == start) {\n'
                                        '            return 0;\n'
                                        '        }\n'
                                        '        if (state->courseSelection < 0) {\n'
                                        '            state->courseSelection = 7;\n'
                                        '        } else if (state->courseSelection > 7) {\n'
                                        '            state->courseSelection = 0;\n'
                                        '        }\n'
                                        '        course = CourseMenuOrder[state->courseSelection];\n'
                                        '        inMode = CourseInMode[course];\n'
                                        '        inDifficulty = CourseInDifficulty[course];\n'
                                        '        if (inMode == 1 && inDifficulty == 1) {\n'
                                        '            return 1;\n'
                                        '        }\n'
                                        '        if (tries > 8) {\n'
                                        '            return 0;\n'
                                        '        }\n'
                                        '        tries++;\n'
                                        '    }\n'
                                        '}\n')],
 'no state with order local': [('s32 RecordsCycleCourse(s16 dir) {\n'
                                '    CourseSelectDifficultyState* state;\n'
                                '    s16 start;\n'
                                '    s16 course;\n'
                                '    s32 tries;\n'
                                '    int inMode;\n'
                                '    int inDifficulty;\n'
                                '\n'
                                '    start = CourseSelectStates[RecordsDifficulty].courseSelection;\n'
                                '    state = &CourseSelectStates[RecordsDifficulty];\n'
                                '    tries = 0;\n'
                                '    while (TRUE) {\n'
                                '        state->courseSelection += dir;\n'
                                '        if (state->courseSelection == start) {\n'
                                '            return 0;\n'
                                '        }\n'
                                '        if (state->courseSelection < 0) {\n'
                                '            state->courseSelection = 7;\n'
                                '        } else if (state->courseSelection > 7) {\n'
                                '            state->courseSelection = 0;\n'
                                '        }\n'
                                '        course = CourseMenuOrder[state->courseSelection];\n'
                                '        inMode = CourseInMode[course];\n'
                                '        inDifficulty = CourseInDifficulty[course];\n'
                                '        if (inMode == 1 && inDifficulty == 1) {\n'
                                '            return 1;\n'
                                '        }\n'
                                '        DEBUG_PRINT("skipped course, in difficulty: %d\\n", '
                                'CourseInDifficulty[course]);\n'
                                '        if (tries > 8) {\n'
                                '            return 0;\n'
                                '        }\n'
                                '        tries++;\n'
                                '    }\n'
                                '}',
                                's32 RecordsCycleCourse(s16 dir) {\n'
                                '    s16 start;\n'
                                '    s16 course;\n'
                                '    s32 tries;\n'
                                '    int inMode;\n'
                                '    int inDifficulty;\n'
                                '    s16* order;\n'
                                '\n'
                                '    start = CourseSelectStates[RecordsDifficulty].courseSelection;\n'
                                '    order = CourseMenuOrder;\n'
                                '    tries = 0;\n'
                                '    while (TRUE) {\n'
                                '        CourseSelectStates[RecordsDifficulty].courseSelection += dir;\n'
                                '        if (CourseSelectStates[RecordsDifficulty].courseSelection == start) {\n'
                                '            return 0;\n'
                                '        }\n'
                                '        if (CourseSelectStates[RecordsDifficulty].courseSelection < 0) {\n'
                                '            CourseSelectStates[RecordsDifficulty].courseSelection = 7;\n'
                                '        } else if (CourseSelectStates[RecordsDifficulty].courseSelection > 7) {\n'
                                '            CourseSelectStates[RecordsDifficulty].courseSelection = 0;\n'
                                '        }\n'
                                '        course = order[CourseSelectStates[RecordsDifficulty].courseSelection];\n'
                                '        inMode = CourseInMode[course];\n'
                                '        inDifficulty = CourseInDifficulty[course];\n'
                                '        if (inMode == 1 && inDifficulty == 1) {\n'
                                '            return 1;\n'
                                '        }\n'
                                '        DEBUG_PRINT("skipped course, in difficulty: %d\\n", '
                                'CourseInDifficulty[course]);\n'
                                '        if (tries > 8) {\n'
                                '            return 0;\n'
                                '        }\n'
                                '        tries++;\n'
                                '    }\n'
                                '}\n')],
 'diag: start through state + inDifficulty kept live by a trace of inDifficulty != 0': [('s32 RecordsCycleCourse(s16 '
                                                                                         'dir) {\n'
                                                                                         '    '
                                                                                         'CourseSelectDifficultyState* '
                                                                                         'state;\n'
                                                                                         '    s16 start;\n'
                                                                                         '    s16 course;\n'
                                                                                         '    s32 tries;\n'
                                                                                         '    int inMode;\n'
                                                                                         '    int inDifficulty;\n'
                                                                                         '\n'
                                                                                         '    start = '
                                                                                         'CourseSelectStates[RecordsDifficulty].courseSelection;\n'
                                                                                         '    state = '
                                                                                         '&CourseSelectStates[RecordsDifficulty];\n'
                                                                                         '    tries = 0;\n'
                                                                                         '    while (TRUE) {\n'
                                                                                         '        '
                                                                                         'state->courseSelection += '
                                                                                         'dir;\n'
                                                                                         '        if '
                                                                                         '(state->courseSelection == '
                                                                                         'start) {\n'
                                                                                         '            return 0;\n'
                                                                                         '        }\n'
                                                                                         '        if '
                                                                                         '(state->courseSelection < 0) '
                                                                                         '{\n'
                                                                                         '            '
                                                                                         'state->courseSelection = 7;\n'
                                                                                         '        } else if '
                                                                                         '(state->courseSelection > 7) '
                                                                                         '{\n'
                                                                                         '            '
                                                                                         'state->courseSelection = 0;\n'
                                                                                         '        }\n'
                                                                                         '        course = '
                                                                                         'CourseMenuOrder[state->courseSelection];\n'
                                                                                         '        inMode = '
                                                                                         'CourseInMode[course];\n'
                                                                                         '        inDifficulty = '
                                                                                         'CourseInDifficulty[course];\n'
                                                                                         '        if (inMode == 1 && '
                                                                                         'inDifficulty == 1) {\n'
                                                                                         '            return 1;\n'
                                                                                         '        }\n'
                                                                                         '        DEBUG_PRINT("skipped '
                                                                                         'course, in difficulty: '
                                                                                         '%d\\n", '
                                                                                         'CourseInDifficulty[course]);\n'
                                                                                         '        if (tries > 8) {\n'
                                                                                         '            return 0;\n'
                                                                                         '        }\n'
                                                                                         '        tries++;\n'
                                                                                         '    }\n'
                                                                                         '}',
                                                                                         's32 RecordsCycleCourse(s16 '
                                                                                         'dir) {\n'
                                                                                         '    '
                                                                                         'CourseSelectDifficultyState* '
                                                                                         'state;\n'
                                                                                         '    s16 start;\n'
                                                                                         '    s16 course;\n'
                                                                                         '    s32 tries;\n'
                                                                                         '    int inMode;\n'
                                                                                         '    int inDifficulty;\n'
                                                                                         '\n'
                                                                                         '    state = '
                                                                                         '&CourseSelectStates[RecordsDifficulty];\n'
                                                                                         '    start = '
                                                                                         'state->courseSelection;\n'
                                                                                         '    tries = 0;\n'
                                                                                         '    while (TRUE) {\n'
                                                                                         '        DEBUG_PRINT("%d\\n", '
                                                                                         'inDifficulty != 0);\n'
                                                                                         '        '
                                                                                         'state->courseSelection += '
                                                                                         'dir;\n'
                                                                                         '        if '
                                                                                         '(state->courseSelection == '
                                                                                         'start) {\n'
                                                                                         '            return 0;\n'
                                                                                         '        }\n'
                                                                                         '        if '
                                                                                         '(state->courseSelection < 0) '
                                                                                         '{\n'
                                                                                         '            '
                                                                                         'state->courseSelection = 7;\n'
                                                                                         '        } else if '
                                                                                         '(state->courseSelection > 7) '
                                                                                         '{\n'
                                                                                         '            '
                                                                                         'state->courseSelection = 0;\n'
                                                                                         '        }\n'
                                                                                         '        course = '
                                                                                         'CourseMenuOrder[state->courseSelection];\n'
                                                                                         '        inMode = '
                                                                                         'CourseInMode[course];\n'
                                                                                         '        inDifficulty = '
                                                                                         'CourseInDifficulty[course];\n'
                                                                                         '        if (inMode == 1 && '
                                                                                         'inDifficulty == 1) {\n'
                                                                                         '            return 1;\n'
                                                                                         '        }\n'
                                                                                         '        if (tries > 8) {\n'
                                                                                         '            return 0;\n'
                                                                                         '        }\n'
                                                                                         '        tries++;\n'
                                                                                         '    }\n'
                                                                                         '}\n')],
 'start via state + print of state->courseSelection': [('    start = '
                                                        'CourseSelectStates[RecordsDifficulty].courseSelection;\n'
                                                        '    state = &CourseSelectStates[RecordsDifficulty];\n',
                                                        '    state = &CourseSelectStates[RecordsDifficulty];\n'
                                                        '    start = state->courseSelection;\n'
                                                        '    DEBUG_PRINT("start at %d\\n", '
                                                        'state->courseSelection);\n')],
 'start via state + sibling trace after course': [('    start = '
                                                   'CourseSelectStates[RecordsDifficulty].courseSelection;\n'
                                                   '    state = &CourseSelectStates[RecordsDifficulty];\n',
                                                   '    state = &CourseSelectStates[RecordsDifficulty];\n'
                                                   '    start = state->courseSelection;\n'),
                                                  ('        course = CourseMenuOrder[state->courseSelection];\n',
                                                   '        course = CourseMenuOrder[state->courseSelection];\n'
                                                   '        DEBUG_PRINT("course %d difficulty %d\\n", course, '
                                                   '(int)inDifficulty);\n')],
 'start via state + skipped print of s8 local': [('    start = CourseSelectStates[RecordsDifficulty].courseSelection;\n'
                                                  '    state = &CourseSelectStates[RecordsDifficulty];\n',
                                                  '    state = &CourseSelectStates[RecordsDifficulty];\n'
                                                  '    start = state->courseSelection;\n'),
                                                 ('    int inDifficulty;\n', '    s8 inDifficulty;\n'),
                                                 ('        DEBUG_PRINT("skipped course, in difficulty: %d\\n", '
                                                  'CourseInDifficulty[course]);\n',
                                                  '        DEBUG_PRINT("skipped course, in difficulty: %d\\n", '
                                                  '(int)inDifficulty);\n')],
 'start via state + SelectedCourse inline': [('    start = CourseSelectStates[RecordsDifficulty].courseSelection;\n'
                                              '    state = &CourseSelectStates[RecordsDifficulty];\n',
                                              '    state = &CourseSelectStates[RecordsDifficulty];\n'
                                              '    start = state->courseSelection;\n'),
                                             ('s32 RecordsCycleCourse(s16 dir) {\n',
                                              'static inline s16 SelectedCourse(CourseSelectDifficultyState* state) {\n'
                                              '    return CourseMenuOrder[state->courseSelection];\n'
                                              '}\n'
                                              '\n'
                                              's32 RecordsCycleCourse(s16 dir) {\n'),
                                             ('        course = CourseMenuOrder[state->courseSelection];\n',
                                              '        course = SelectedCourse(state);\n')],
 'start via state + course u8 (wrong code)': [('    start = CourseSelectStates[RecordsDifficulty].courseSelection;\n'
                                               '    state = &CourseSelectStates[RecordsDifficulty];\n',
                                               '    state = &CourseSelectStates[RecordsDifficulty];\n'
                                               '    start = state->courseSelection;\n'),
                                              ('    s16 course;\n', '    u8 course;\n')],
 'start via state + print + course s8 (wrong code)': [('    start = '
                                                       'CourseSelectStates[RecordsDifficulty].courseSelection;\n'
                                                       '    state = &CourseSelectStates[RecordsDifficulty];\n',
                                                       '    state = &CourseSelectStates[RecordsDifficulty];\n'
                                                       '    start = state->courseSelection;\n'
                                                       '    DEBUG_PRINT("start at %d\\n", state->courseSelection);\n'),
                                                      ('    s16 course;\n', '    s8 course;\n')]}

TRIED = {'start s32': "2026-12-04: 25/8 against the source's 25/8; seeded from an earlier agent's scratch file",
 'course s32': "2026-12-04: 25/8 against the source's 25/8; seeded from an earlier agent's scratch file",
 'tries s16': "2026-12-04: 26/9 against the source's 25/8; seeded from an earlier agent's scratch file",
 'start int tries s16': "2026-12-04: 26/9 against the source's 25/8; seeded from an earlier agent's scratch file",
 'diff first': "2026-12-04: 25/8 against the source's 25/8; seeded from an earlier agent's scratch file",
 'explicit add': "2026-12-04: 26/3 against the source's 25/8; seeded from an earlier agent's scratch file",
 'start == sel': "2026-12-04: 25/8 against the source's 25/8; seeded from an earlier agent's scratch file",
 'inline course': "2026-12-06: 25/10 against the source's 12/4",
 'start=RecordsDifficulty sel': "2026-12-04: 21/4 against the source's 25/8; seeded from an earlier agent's scratch "
                                'file',
 's8_s8': "2026-12-04: 26/10 against the source's 25/8; seeded from an earlier agent's scratch file",
 's8_s16': "2026-12-04: 25/8 against the source's 25/8; seeded from an earlier agent's scratch file",
 's8_int': "2026-12-04: 25/8 against the source's 25/8; seeded from an earlier agent's scratch file",
 's8_u8': "2026-12-04: 25/10 against the source's 25/8; seeded from an earlier agent's scratch file",
 's8_u16': "2026-12-04: 26/10 against the source's 25/8; seeded from an earlier agent's scratch file",
 's8_char': "2026-12-04: 26/10 against the source's 25/8; seeded from an earlier agent's scratch file",
 's8_u32': "2026-12-04: 25/9 against the source's 25/8; seeded from an earlier agent's scratch file",
 's16_s8': "2026-12-04: 26/10 against the source's 25/8; seeded from an earlier agent's scratch file",
 's16_s16': "2026-12-04: 25/8 against the source's 25/8; seeded from an earlier agent's scratch file",
 's16_int': "2026-12-04: 25/8 against the source's 25/8; seeded from an earlier agent's scratch file",
 's16_u8': "2026-12-04: 25/10 against the source's 25/8; seeded from an earlier agent's scratch file",
 's16_u16': "2026-12-04: 26/10 against the source's 25/8; seeded from an earlier agent's scratch file",
 's16_char': "2026-12-04: 26/10 against the source's 25/8; seeded from an earlier agent's scratch file",
 's16_u32': "2026-12-04: 25/9 against the source's 25/8; seeded from an earlier agent's scratch file",
 'int_s8': "2026-12-04: 26/10 against the source's 25/8; seeded from an earlier agent's scratch file",
 'int_s16': "2026-12-04: 25/8 against the source's 25/8; seeded from an earlier agent's scratch file",
 'int_u8': "2026-12-04: 25/10 against the source's 25/8; seeded from an earlier agent's scratch file",
 'int_u16': "2026-12-04: 26/10 against the source's 25/8; seeded from an earlier agent's scratch file",
 'int_char': "2026-12-04: 26/10 against the source's 25/8; seeded from an earlier agent's scratch file",
 'int_u32': "2026-12-04: 25/9 against the source's 25/8; seeded from an earlier agent's scratch file",
 'u8_s8': "2026-12-04: 29/13 against the source's 25/8; seeded from an earlier agent's scratch file",
 'u8_s16': "2026-12-04: 27/10 against the source's 25/8; seeded from an earlier agent's scratch file",
 'u8_int': "2026-12-04: 27/10 against the source's 25/8; seeded from an earlier agent's scratch file",
 'u8_u8': "2026-12-04: 27/12 against the source's 25/8; seeded from an earlier agent's scratch file",
 'u8_u16': "2026-12-04: 28/12 against the source's 25/8; seeded from an earlier agent's scratch file",
 'u8_char': "2026-12-04: 29/13 against the source's 25/8; seeded from an earlier agent's scratch file",
 'u8_u32': "2026-12-04: 27/11 against the source's 25/8; seeded from an earlier agent's scratch file",
 'u16_s8': "2026-12-04: 30/12 against the source's 25/8; seeded from an earlier agent's scratch file",
 'u16_s16': "2026-12-04: 27/10 against the source's 25/8; seeded from an earlier agent's scratch file",
 'u16_int': "2026-12-04: 27/10 against the source's 25/8; seeded from an earlier agent's scratch file",
 'u16_u8': "2026-12-04: 26/11 against the source's 25/8; seeded from an earlier agent's scratch file",
 'u16_u16': "2026-12-04: 28/12 against the source's 25/8; seeded from an earlier agent's scratch file",
 'u16_char': "2026-12-04: 30/12 against the source's 25/8; seeded from an earlier agent's scratch file",
 'u16_u32': "2026-12-04: 27/11 against the source's 25/8; seeded from an earlier agent's scratch file",
 'char_s8': "2026-12-04: 26/10 against the source's 25/8; seeded from an earlier agent's scratch file",
 'char_s16': "2026-12-04: 25/8 against the source's 25/8; seeded from an earlier agent's scratch file",
 'char_int': "2026-12-04: 25/8 against the source's 25/8; seeded from an earlier agent's scratch file",
 'char_u8': "2026-12-04: 25/10 against the source's 25/8; seeded from an earlier agent's scratch file",
 'char_u16': "2026-12-04: 26/10 against the source's 25/8; seeded from an earlier agent's scratch file",
 'char_char': "2026-12-04: 26/10 against the source's 25/8; seeded from an earlier agent's scratch file",
 'char_u32': "2026-12-04: 25/9 against the source's 25/8; seeded from an earlier agent's scratch file",
 'u32_s8': "2026-12-04: 29/11 against the source's 25/8; seeded from an earlier agent's scratch file",
 'u32_s16': "2026-12-04: 26/9 against the source's 25/8; seeded from an earlier agent's scratch file",
 'u32_int': "2026-12-04: 26/9 against the source's 25/8; seeded from an earlier agent's scratch file",
 'u32_u8': "2026-12-04: 26/11 against the source's 25/8; seeded from an earlier agent's scratch file",
 'u32_u16': "2026-12-04: 27/11 against the source's 25/8; seeded from an earlier agent's scratch file",
 'u32_char': "2026-12-04: 29/11 against the source's 25/8; seeded from an earlier agent's scratch file",
 'u32_u32': "2026-12-04: 26/10 against the source's 25/8; seeded from an earlier agent's scratch file",
 'store_back': "2026-12-04: 23/11 against the source's 25/8; seeded from an earlier agent's scratch file",
 'course_first': "2026-12-04: 22/8 against the source's 25/8; seeded from an earlier agent's scratch file",
 'course_last': "2026-12-04: 25/8 against the source's 25/8; seeded from an earlier agent's scratch file",
 'inMode_first': "2026-12-04: 34/8 against the source's 25/8; seeded from an earlier agent's scratch file",
 'inMode_last': "2026-12-04: 33/8 against the source's 25/8; seeded from an earlier agent's scratch file",
 'inDiff_first': "2026-12-04: 25/8 against the source's 25/8; seeded from an earlier agent's scratch file",
 'inDiff_last': "2026-12-04: 25/8 against the source's 25/8; seeded from an earlier agent's scratch file",
 'start_first': "2026-12-04: 25/8 against the source's 25/8; seeded from an earlier agent's scratch file",
 'start_last': "2026-12-04: 24/8 against the source's 25/8; seeded from an earlier agent's scratch file",
 'no flag locals': "2026-12-04: 28/11 against the source's 25/8; seeded from an earlier agent's scratch file",
 'start int cast cmp': "2026-12-04: 25/8 against the source's 25/8; seeded from an earlier agent's scratch file",
 'start = after tries': "2026-12-04: 25/8 against the source's 25/8; seeded from an earlier agent's scratch file",
 'start from array': "2026-12-04: 27/5 against the source's 25/8; seeded from an earlier agent's scratch file",
 'no flag locals (2)': "2026-12-06: 15/7 against the source's 12/4",
 'course int': "2026-12-06: 19/4 against the source's 12/4",
 'print at top of loop': "2026-12-06: 12/4 against the source's 12/4",
 'print sel': "2026-12-06: 12/4 against the source's 12/4",
 'print mode+diff': "2026-12-06: 12/4 against the source's 12/4",
 'no_state': "2026-12-06: 19/4 against the source's 12/4",
 'state_after_tries': "2026-12-06: 12/4 against the source's 12/4",
 'state_in_loop': "2026-12-06: 25/15 against the source's 12/4",
 'no_state_tries_first': "2026-12-06: 19/4 against the source's 12/4",
 'start_from_state_after': "2026-12-06: 21/8 against the source's 12/4",
 'early_print_int': "2026-12-08: 21/4 against the source's 12/4",
 'early_print_int_keep': "2026-12-08: 12/4 against the source's 12/4",
 'early_print_s8': "2026-12-08: 23/6 against the source's 12/4",
 'early_print_s8_both': "2026-12-08: 23/6 against the source's 12/4",
 'early_print_s8_keep': "2026-12-08: 14/6 against the source's 12/4",
 'top_print_s8': "2026-12-08: 23/6 against the source's 12/4",
 'end_print_s8': "2026-12-08: 22/6 against the source's 12/4",
 'twod': "2026-12-08: 13/4 against the source's 12/4",
 'ptr': "2026-12-08: 12/4 against the source's 12/4",
 'ptr_local': "2026-12-08: 13/4 against the source's 12/4",
 'for_tries': "2026-12-17: 12/4 against the source's 12/4",
 'sib_s8': "2026-12-17: 13/6 against the source's 12/4",
 'sib_int': "2026-12-17: 12/4 against the source's 12/4",
 'nested_if': "2026-12-17: 12/4 against the source's 12/4",
 'print_local': "2026-12-17: 21/4 against the source's 12/4",
 'for+sib_s8': "2026-12-17: 13/6 against the source's 12/4",
 'for+nested': "2026-12-17: 12/4 against the source's 12/4",
 'for+print_local': "2026-12-17: 21/4 against the source's 12/4",
 'sib_s8+print_local': "2026-12-17: 22/6 against the source's 12/4",
 'nested+print_local': "2026-12-17: 21/4 against the source's 12/4",
 'diag preheader chain': "2026-12-17: 39/32 against the source's 12/4; fakematch",
 'diag preheader chain first': "2026-12-17: 39/36 against the source's 12/4; fakematch",
 'diag body chain': "2026-12-17: 61/33 against the source's 12/4; fakematch",
 'loop-local course and flags': "2026-12-17: 12/4 against the source's 12/4",
 'loop-local flags': "2026-12-17: 12/4 against the source's 12/4",
 'difficulty flag pointer': "2026-12-17: 12/4 against the source's 12/4",
 'difficulty flag pointer before mode': "2026-12-17: 12/4 against the source's 12/4",
 'wrap as ternary': "2026-12-17: 18/8 against the source's 12/4",
 'inMode ternary flags': "2026-12-17: 25/18 against the source's 12/4",
 'course mapped in place from the selection': "2026-12-17: 12/4 against the source's 12/4",
 'CourseMenuOrder pointer local before tries': "2026-12-17: 11/7 against the source's 12/4",
 'difficulty local': "2026-12-17: 12/4 against the source's 12/4",
 'flag test as static helper': "2026-12-17: 22/14 against the source's 12/4",
 'body as inline helper on a state pointer': "2026-12-17: 25/8 against the source's 12/4",
 'body as inline helper on the difficulty': "2026-12-17: 21/4 against the source's 12/4",
 'blind rewrite (s8 flags and no print)': "2026-12-17: 26/10 against the source's 12/4",
 'start through state with print': "2026-12-17: 21/8 against the source's 12/4",
 'start through state without print': "2026-12-17: 25/8 against the source's 12/4",
 'no state with order local': "2026-12-17: 18/7 against the source's 12/4",
 'diag: start through state + inDifficulty kept live by a trace of inDifficulty != 0': '2026-12-17: 14/8 against the '
                                                                                       "source's 12/4; fakematch",
 'start via state + print of state->courseSelection': "2026-12-17: 13/8 against the source's 12/4",
 'start via state + sibling trace after course': "2026-12-17: 21/8 against the source's 12/4",
 'start via state + skipped print of s8 local': "2026-12-17: 26/10 against the source's 12/4",
 'start via state + SelectedCourse inline': "2026-12-17: 21/8 against the source's 12/4",
 'start via state + course u8 (wrong code)': "2026-12-17: 5/3 against the source's 12/4; wrong code: adds a "
                                             'clrlwi/extsb of course; fakematch',
 'start via state + print + course s8 (wrong code)': "2026-12-17: 5/3 against the source's 12/4; wrong code: adds a "
                                                     'clrlwi/extsb of course; fakematch'}
