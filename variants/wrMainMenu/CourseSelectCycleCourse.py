# Spellings tried on wrMainMenu:CourseSelectCycleCourse, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'inMode_first': [('        if ((state->champCourseRaced[course] == 0 || GameKind.kind != 0) && CourseInMode[course] '
                   '== 1 &&\n'
                   '            inDifficulty == 1) {\n',
                   '        if (CourseInMode[course] == 1 && (state->champCourseRaced[course] == 0 || GameKind.kind != '
                   '0) &&\n'
                   '            inDifficulty == 1) {\n')],
 'nested': [('        if ((state->champCourseRaced[course] == 0 || GameKind.kind != 0) && CourseInMode[course] == 1 '
             '&&\n'
             '            inDifficulty == 1) {\n',
             '        if (state->champCourseRaced[course] == 0 || GameKind.kind != 0) if (CourseInMode[course] == 1 '
             '&&\n'
             '            inDifficulty == 1) {\n')],
 'kind_first': [('        if ((state->champCourseRaced[course] == 0 || GameKind.kind != 0) && CourseInMode[course] == '
                 '1 &&\n'
                 '            inDifficulty == 1) {\n',
                 '        if ((GameKind.kind != 0 || state->champCourseRaced[course] == 0) && CourseInMode[course] == '
                 '1 &&\n'
                 '            inDifficulty == 1) {\n')],
 'addr': [('        if ((state->champCourseRaced[course] == 0 || GameKind.kind != 0) && CourseInMode[course] == 1 &&\n'
           '            inDifficulty == 1) {\n',
           '        if ((state->champCourseRaced[course] == 0 || GameKind.kind != 0) && *(CourseInMode + course) == 1 '
           '&&\n'
           '            inDifficulty == 1) {\n')],
 'no local': [('    s8 inDifficulty;\n', ''),
              ('        inDifficulty = CourseInDifficulty[course];\n'
               '        if ((state->champCourseRaced[course] == 0 || GameKind.kind != 0) && CourseInMode[course] == 1 '
               '&&\n'
               '            inDifficulty == 1) {\n',
               '        if ((state->champCourseRaced[course] == 0 || GameKind.kind != 0) && CourseInMode[course] == 1 '
               '&&\n'
               '            CourseInDifficulty[course] == 1) {\n')],
 'nested ifs': [('        inDifficulty = CourseInDifficulty[course];\n'
                 '        if ((state->champCourseRaced[course] == 0 || GameKind.kind != 0) && CourseInMode[course] == '
                 '1 &&\n'
                 '            inDifficulty == 1) {\n'
                 '            return 1;\n'
                 '        }\n',
                 '        inDifficulty = CourseInDifficulty[course];\n'
                 '        if (state->champCourseRaced[course] == 0 || GameKind.kind != 0) {\n'
                 '            if (CourseInMode[course] == 1 && inDifficulty == 1) {\n'
                 '                return 1;\n'
                 '            }\n'
                 '        }\n')],
 'for loop': [('    tries = 0;\n    while (TRUE) {\n', '    for (tries = 0; ; tries++) {\n'),
              ('        tries++;\n    }\n', '    }\n')],
 'inDifficulty first in cond': [('        inDifficulty = CourseInDifficulty[course];\n'
                                 '        if ((state->champCourseRaced[course] == 0 || GameKind.kind != 0) && '
                                 'CourseInMode[course] == 1 &&\n'
                                 '            inDifficulty == 1) {\n',
                                 '        inDifficulty = CourseInDifficulty[course];\n'
                                 '        if (inDifficulty == 1 && (state->champCourseRaced[course] == 0 || '
                                 'GameKind.kind != 0) &&\n'
                                 '            CourseInMode[course] == 1) {\n')],
 'plus12': [('        inDifficulty = CourseInDifficulty[course];\n',
             '        inDifficulty = CourseInMode[course + 12];\n')],
 'ptr12': [('        inDifficulty = CourseInDifficulty[course];\n',
            '        inDifficulty = (CourseInMode + 12)[course];\n')],
 'init0': [('    s8 inDifficulty;\n', '    s8 inDifficulty = 0;\n')],
 'before_loop': [('    tries = 0;\n    while', '    tries = 0;\n    inDifficulty = 0;\n    while')],
 'addr_local': [('    s32 tries;\n', '    s32 tries;\n    s8* avail;\n'),
                ('        inDifficulty = CourseInDifficulty[course];\n',
                 '        avail = &CourseInDifficulty[course];\n        inDifficulty = *avail;\n')],
 'addr_local_mode': [('    s32 tries;\n', '    s32 tries;\n    s8* avail;\n'),
                     ('        inDifficulty = CourseInDifficulty[course];\n',
                      '        avail = &CourseInMode[course];\n        inDifficulty = avail[12];\n'),
                     ('CourseInMode[course] == 1 &&', '*avail == 1 &&')],
 'cond_assign_at_end': [('        inDifficulty = CourseInDifficulty[course];\n', ''),
                        ('CourseInMode[course] == 1 &&\n            inDifficulty == 1',
                         'CourseInMode[course] == 1 &&\n            (inDifficulty = CourseInDifficulty[course]) == 1')],
 't_s16': [('    s8 inDifficulty;\n', '    s16 inDifficulty;\n')],
 't_u16': [('    s8 inDifficulty;\n', '    u16 inDifficulty;\n')],
 't_u8': [('    s8 inDifficulty;\n', '    u8 inDifficulty;\n')],
 't_char': [('    s8 inDifficulty;\n', '    char inDifficulty;\n')],
 't_unsigned char': [('    s8 inDifficulty;\n', '    unsigned char inDifficulty;\n')],
 't_s32': [('    s8 inDifficulty;\n', '    s32 inDifficulty;\n')],
 't_int': [('    s8 inDifficulty;\n', '    int inDifficulty;\n')],
 't_BOOL': [('    s8 inDifficulty;\n', '    BOOL inDifficulty;\n')],
 't_u32': [('    s8 inDifficulty;\n', '    u32 inDifficulty;\n')],
 't_signed char': [('    s8 inDifficulty;\n', '    signed char inDifficulty;\n')],
 'store_back': [('        inDifficulty = CourseInDifficulty[course];\n',
                 '        inDifficulty = CourseInDifficulty[course];\n'
                 '        CourseInDifficulty[course] = inDifficulty;\n')],
 'store_back_in_if': [('            return 1;\n        }\n        tries++;',
                       '            CourseInDifficulty[course] = inDifficulty;\n'
                       '            return 1;\n'
                       '        }\n'
                       '        tries++;')],
 'store_back_after_if': [('            return 1;\n        }\n        tries++;',
                          '            return 1;\n'
                          '        }\n'
                          '        CourseInDifficulty[course] = inDifficulty;\n'
                          '        tries++;')],
 'll_first': [('s32 CourseSelectCycleCourse(s16 dir) {\n',
               's32 CourseSelectCycleCourse(s16 dir) {\n    long long ll;\n'),
              ('        course = CourseMenuOrder[state->courseSelection];\n',
               '        course = (ll = CourseMenuOrder[state->courseSelection]);\n')],
 'dead_s32_course': [('s32 CourseSelectCycleCourse(s16 dir) {\n',
                      's32 CourseSelectCycleCourse(s16 dir) {\n    s32 x;\n'),
                     ('        inDifficulty = CourseInDifficulty[course];\n',
                      '        inDifficulty = CourseInDifficulty[course];\n        x = course;\n')],
 'dead_s32_ext': [('s32 CourseSelectCycleCourse(s16 dir) {\n', 's32 CourseSelectCycleCourse(s16 dir) {\n    s32 x;\n'),
                  ('        inDifficulty = CourseInDifficulty[course];\n',
                   '        inDifficulty = CourseInDifficulty[course];\n        x = inDifficulty;\n')],
 'dead_u8': [('s32 CourseSelectCycleCourse(s16 dir) {\n', 's32 CourseSelectCycleCourse(s16 dir) {\n    u8 x;\n'),
             ('        inDifficulty = CourseInDifficulty[course];\n',
              '        inDifficulty = CourseInDifficulty[course];\n        x = CourseInMode[course];\n')],
 'dead_ptr': [('s32 CourseSelectCycleCourse(s16 dir) {\n', 's32 CourseSelectCycleCourse(s16 dir) {\n    s8* x;\n'),
              ('        inDifficulty = CourseInDifficulty[course];\n',
               '        inDifficulty = CourseInDifficulty[course];\n        x = &CourseInDifficulty[course];\n')],
 'dead_float': [('s32 CourseSelectCycleCourse(s16 dir) {\n', 's32 CourseSelectCycleCourse(s16 dir) {\n    f32 x;\n'),
                ('        inDifficulty = CourseInDifficulty[course];\n',
                 '        inDifficulty = CourseInDifficulty[course];\n        x = course;\n')],
 'dead_ll': [('s32 CourseSelectCycleCourse(s16 dir) {\n', 's32 CourseSelectCycleCourse(s16 dir) {\n    s64 x;\n'),
             ('        inDifficulty = CourseInDifficulty[course];\n',
              '        inDifficulty = CourseInDifficulty[course];\n        x = course;\n')],
 'dead_ll_d': [('s32 CourseSelectCycleCourse(s16 dir) {\n', 's32 CourseSelectCycleCourse(s16 dir) {\n    s64 x;\n'),
               ('        inDifficulty = CourseInDifficulty[course];\n',
                '        inDifficulty = CourseInDifficulty[course];\n        x = inDifficulty;\n')],
 'dead_u64_d': [('s32 CourseSelectCycleCourse(s16 dir) {\n', 's32 CourseSelectCycleCourse(s16 dir) {\n    u64 x;\n'),
                ('        inDifficulty = CourseInDifficulty[course];\n',
                 '        inDifficulty = CourseInDifficulty[course];\n        x = inDifficulty;\n')],
 'mode_s16': [('CourseInMode[course] == 1', '(s16)CourseInMode[course] == 1')],
 'mode_s32': [('CourseInMode[course] == 1', '(s32)CourseInMode[course] == 1')],
 'diff_s16': [('inDifficulty == 1)', '(s16)inDifficulty == 1)')],
 'mode_s16_diff_s16': [('CourseInMode[course] == 1', '(s16)CourseInMode[course] == 1'),
                       ('inDifficulty == 1)', '(s16)inDifficulty == 1)')],
 'inMode_before_s16': [('    s8 inDifficulty;\n', '    s8 inDifficulty;\n    s16 inMode;\n'),
                       ('        inDifficulty = CourseInDifficulty[course];\n',
                        '        inMode = CourseInMode[course];\n        inDifficulty = CourseInDifficulty[course];\n'),
                       ('CourseInMode[course] == 1', 'inMode == 1')],
 'inMode_after_s16': [('    s8 inDifficulty;\n', '    s8 inDifficulty;\n    s16 inMode;\n'),
                      ('        inDifficulty = CourseInDifficulty[course];\n',
                       '        inDifficulty = CourseInDifficulty[course];\n        inMode = CourseInMode[course];\n'),
                      ('CourseInMode[course] == 1', 'inMode == 1')],
 'inMode_decl_first_s16': [('s32 CourseSelectCycleCourse(s16 dir) {\n',
                            's32 CourseSelectCycleCourse(s16 dir) {\n    s16 inMode;\n'),
                           ('        inDifficulty = CourseInDifficulty[course];\n',
                            '        inDifficulty = CourseInDifficulty[course];\n'
                            '        inMode = CourseInMode[course];\n'),
                           ('CourseInMode[course] == 1', 'inMode == 1')],
 'inMode_before_s8': [('    s8 inDifficulty;\n', '    s8 inDifficulty;\n    s8 inMode;\n'),
                      ('        inDifficulty = CourseInDifficulty[course];\n',
                       '        inMode = CourseInMode[course];\n        inDifficulty = CourseInDifficulty[course];\n'),
                      ('CourseInMode[course] == 1', 'inMode == 1')],
 'inMode_after_s8': [('    s8 inDifficulty;\n', '    s8 inDifficulty;\n    s8 inMode;\n'),
                     ('        inDifficulty = CourseInDifficulty[course];\n',
                      '        inDifficulty = CourseInDifficulty[course];\n        inMode = CourseInMode[course];\n'),
                     ('CourseInMode[course] == 1', 'inMode == 1')],
 'inMode_decl_first_s8': [('s32 CourseSelectCycleCourse(s16 dir) {\n',
                           's32 CourseSelectCycleCourse(s16 dir) {\n    s8 inMode;\n'),
                          ('        inDifficulty = CourseInDifficulty[course];\n',
                           '        inDifficulty = CourseInDifficulty[course];\n'
                           '        inMode = CourseInMode[course];\n'),
                          ('CourseInMode[course] == 1', 'inMode == 1')],
 'inMode_before_int': [('    s8 inDifficulty;\n', '    s8 inDifficulty;\n    int inMode;\n'),
                       ('        inDifficulty = CourseInDifficulty[course];\n',
                        '        inMode = CourseInMode[course];\n        inDifficulty = CourseInDifficulty[course];\n'),
                       ('CourseInMode[course] == 1', 'inMode == 1')],
 'inMode_after_int': [('    s8 inDifficulty;\n', '    s8 inDifficulty;\n    int inMode;\n'),
                      ('        inDifficulty = CourseInDifficulty[course];\n',
                       '        inDifficulty = CourseInDifficulty[course];\n        inMode = CourseInMode[course];\n'),
                      ('CourseInMode[course] == 1', 'inMode == 1')],
 'inMode_decl_first_int': [('s32 CourseSelectCycleCourse(s16 dir) {\n',
                            's32 CourseSelectCycleCourse(s16 dir) {\n    int inMode;\n'),
                           ('        inDifficulty = CourseInDifficulty[course];\n',
                            '        inDifficulty = CourseInDifficulty[course];\n'
                            '        inMode = CourseInMode[course];\n'),
                           ('CourseInMode[course] == 1', 'inMode == 1')],
 'inMode_before_u16': [('    s8 inDifficulty;\n', '    s8 inDifficulty;\n    u16 inMode;\n'),
                       ('        inDifficulty = CourseInDifficulty[course];\n',
                        '        inMode = CourseInMode[course];\n        inDifficulty = CourseInDifficulty[course];\n'),
                       ('CourseInMode[course] == 1', 'inMode == 1')],
 'inMode_after_u16': [('    s8 inDifficulty;\n', '    s8 inDifficulty;\n    u16 inMode;\n'),
                      ('        inDifficulty = CourseInDifficulty[course];\n',
                       '        inDifficulty = CourseInDifficulty[course];\n        inMode = CourseInMode[course];\n'),
                      ('CourseInMode[course] == 1', 'inMode == 1')],
 'inMode_decl_first_u16': [('s32 CourseSelectCycleCourse(s16 dir) {\n',
                            's32 CourseSelectCycleCourse(s16 dir) {\n    u16 inMode;\n'),
                           ('        inDifficulty = CourseInDifficulty[course];\n',
                            '        inDifficulty = CourseInDifficulty[course];\n'
                            '        inMode = CourseInMode[course];\n'),
                           ('CourseInMode[course] == 1', 'inMode == 1')],
 'course_s16_start_s32': [('    s16 start;\n    s16 course;\n', '    s32 start;\n    s16 course;\n')],
 'course_s16_start_u16': [('    s16 start;\n    s16 course;\n', '    u16 start;\n    s16 course;\n')],
 'course_s16_start_int': [('    s16 start;\n    s16 course;\n', '    int start;\n    s16 course;\n')],
 'course_s32_start_s16': [('    s16 start;\n    s16 course;\n', '    s16 start;\n    s32 course;\n')],
 'course_s32_start_s32': [('    s16 start;\n    s16 course;\n', '    s32 start;\n    s32 course;\n')],
 'course_s32_start_u16': [('    s16 start;\n    s16 course;\n', '    u16 start;\n    s32 course;\n')],
 'course_s32_start_int': [('    s16 start;\n    s16 course;\n', '    int start;\n    s32 course;\n')],
 'course_u16_start_s16': [('    s16 start;\n    s16 course;\n', '    s16 start;\n    u16 course;\n')],
 'course_u16_start_s32': [('    s16 start;\n    s16 course;\n', '    s32 start;\n    u16 course;\n')],
 'course_u16_start_u16': [('    s16 start;\n    s16 course;\n', '    u16 start;\n    u16 course;\n')],
 'course_u16_start_int': [('    s16 start;\n    s16 course;\n', '    int start;\n    u16 course;\n')],
 'course_s8_start_s16': [('    s16 start;\n    s16 course;\n', '    s16 start;\n    s8 course;\n')],
 'course_s8_start_s32': [('    s16 start;\n    s16 course;\n', '    s32 start;\n    s8 course;\n')],
 'course_s8_start_u16': [('    s16 start;\n    s16 course;\n', '    u16 start;\n    s8 course;\n')],
 'course_s8_start_int': [('    s16 start;\n    s16 course;\n', '    int start;\n    s8 course;\n')],
 'course_u8_start_s16': [('    s16 start;\n    s16 course;\n', '    s16 start;\n    u8 course;\n')],
 'course_u8_start_s32': [('    s16 start;\n    s16 course;\n', '    s32 start;\n    u8 course;\n')],
 'course_u8_start_u16': [('    s16 start;\n    s16 course;\n', '    u16 start;\n    u8 course;\n')],
 'course_u8_start_int': [('    s16 start;\n    s16 course;\n', '    int start;\n    u8 course;\n')],
 'course_u32_start_s16': [('    s16 start;\n    s16 course;\n', '    s16 start;\n    u32 course;\n')],
 'course_u32_start_s32': [('    s16 start;\n    s16 course;\n', '    s32 start;\n    u32 course;\n')],
 'course_u32_start_u16': [('    s16 start;\n    s16 course;\n', '    u16 start;\n    u32 course;\n')],
 'course_u32_start_int': [('    s16 start;\n    s16 course;\n', '    int start;\n    u32 course;\n')],
 'inner block': [('    s8 inDifficulty;\n    s16 start;\n    s16 course;\n    s32 tries;\n',
                  '    s16 start;\n    s16 course;\n    s32 tries;\n'),
                 ('    while (TRUE) {\n', '    while (TRUE) {\n        s8 inDifficulty;\n\n')],
 'inner block both': [('    s8 inDifficulty;\n    s16 start;\n    s16 course;\n    s32 tries;\n',
                       '    s16 start;\n    s32 tries;\n'),
                      ('    while (TRUE) {\n',
                       '    while (TRUE) {\n        s16 course;\n        s8 inDifficulty;\n\n')],
 'inner block course': [('    s8 inDifficulty;\n    s16 start;\n    s16 course;\n    s32 tries;\n',
                         '    s8 inDifficulty;\n    s16 start;\n    s32 tries;\n'),
                        ('    while (TRUE) {\n', '    while (TRUE) {\n        s16 course;\n\n')],
 'both locals': [('    s8 inDifficulty;\n    s16 start;\n    s16 course;\n    s32 tries;\n',
                  '    s8 inMode;\n    s8 inDifficulty;\n    s16 start;\n    s16 course;\n    s32 tries;\n'),
                 ('        course = CourseMenuOrder[state->courseSelection];\n'
                  '        inDifficulty = CourseInDifficulty[course];\n',
                  '        course = CourseMenuOrder[state->courseSelection];\n'
                  '        inDifficulty = CourseInDifficulty[course];\n'
                  '        inMode = CourseInMode[course];\n'),
                 ('        if ((state->champCourseRaced[course] == 0 || GameKind.kind != 0) && CourseInMode[course] == '
                  '1 &&\n'
                  '            inDifficulty == 1) {\n',
                  '        if ((state->champCourseRaced[course] == 0 || GameKind.kind != 0) && inMode == 1 &&\n'
                  '            inDifficulty == 1) {\n')],
 'both locals rev': [('    s8 inDifficulty;\n    s16 start;\n    s16 course;\n    s32 tries;\n',
                      '    s8 inMode;\n    s8 inDifficulty;\n    s16 start;\n    s16 course;\n    s32 tries;\n'),
                     ('        course = CourseMenuOrder[state->courseSelection];\n'
                      '        inDifficulty = CourseInDifficulty[course];\n',
                      '        course = CourseMenuOrder[state->courseSelection];\n'
                      '        inMode = CourseInMode[course];\n'
                      '        inDifficulty = CourseInDifficulty[course];\n'),
                     ('        if ((state->champCourseRaced[course] == 0 || GameKind.kind != 0) && '
                      'CourseInMode[course] == 1 &&\n'
                      '            inDifficulty == 1) {\n',
                      '        if ((state->champCourseRaced[course] == 0 || GameKind.kind != 0) && inMode == 1 &&\n'
                      '            inDifficulty == 1) {\n')],
 'u16 pos0 before': [('    CourseSelectDifficultyState* state;\n'
                      '    s8 inDifficulty;\n'
                      '    s16 start;\n'
                      '    s16 course;\n'
                      '    s32 tries;\n',
                      '    CourseSelectDifficultyState* state;\n'
                      '    u16 raced;\n'
                      '    s8 inDifficulty;\n'
                      '    s16 start;\n'
                      '    s16 course;\n'
                      '    s32 tries;\n'),
                     ('        inDifficulty = CourseInDifficulty[course];\n',
                      '        raced = state->champCourseRaced[course];\n'
                      '        inDifficulty = CourseInDifficulty[course];\n'),
                     ('        if ((state->champCourseRaced[course] == 0 || GameKind.kind != 0)',
                      '        if ((raced == 0 || GameKind.kind != 0)')],
 'u16 pos0 after': [('    CourseSelectDifficultyState* state;\n'
                     '    s8 inDifficulty;\n'
                     '    s16 start;\n'
                     '    s16 course;\n'
                     '    s32 tries;\n',
                     '    CourseSelectDifficultyState* state;\n'
                     '    u16 raced;\n'
                     '    s8 inDifficulty;\n'
                     '    s16 start;\n'
                     '    s16 course;\n'
                     '    s32 tries;\n'),
                    ('        inDifficulty = CourseInDifficulty[course];\n',
                     '        inDifficulty = CourseInDifficulty[course];\n'
                     '        raced = state->champCourseRaced[course];\n'),
                    ('        if ((state->champCourseRaced[course] == 0 || GameKind.kind != 0)',
                     '        if ((raced == 0 || GameKind.kind != 0)')],
 'u16 pos1 before': [('    CourseSelectDifficultyState* state;\n'
                      '    s8 inDifficulty;\n'
                      '    s16 start;\n'
                      '    s16 course;\n'
                      '    s32 tries;\n',
                      '    u16 raced;\n'
                      '    CourseSelectDifficultyState* state;\n'
                      '    s8 inDifficulty;\n'
                      '    s16 start;\n'
                      '    s16 course;\n'
                      '    s32 tries;\n'),
                     ('        inDifficulty = CourseInDifficulty[course];\n',
                      '        raced = state->champCourseRaced[course];\n'
                      '        inDifficulty = CourseInDifficulty[course];\n'),
                     ('        if ((state->champCourseRaced[course] == 0 || GameKind.kind != 0)',
                      '        if ((raced == 0 || GameKind.kind != 0)')],
 'u16 pos1 after': [('    CourseSelectDifficultyState* state;\n'
                     '    s8 inDifficulty;\n'
                     '    s16 start;\n'
                     '    s16 course;\n'
                     '    s32 tries;\n',
                     '    u16 raced;\n'
                     '    CourseSelectDifficultyState* state;\n'
                     '    s8 inDifficulty;\n'
                     '    s16 start;\n'
                     '    s16 course;\n'
                     '    s32 tries;\n'),
                    ('        inDifficulty = CourseInDifficulty[course];\n',
                     '        inDifficulty = CourseInDifficulty[course];\n'
                     '        raced = state->champCourseRaced[course];\n'),
                    ('        if ((state->champCourseRaced[course] == 0 || GameKind.kind != 0)',
                     '        if ((raced == 0 || GameKind.kind != 0)')],
 'u16 pos2 before': [('    CourseSelectDifficultyState* state;\n'
                      '    s8 inDifficulty;\n'
                      '    s16 start;\n'
                      '    s16 course;\n'
                      '    s32 tries;\n',
                      '    CourseSelectDifficultyState* state;\n'
                      '    s8 inDifficulty;\n'
                      '    u16 raced;\n'
                      '    s16 start;\n'
                      '    s16 course;\n'
                      '    s32 tries;\n'),
                     ('        inDifficulty = CourseInDifficulty[course];\n',
                      '        raced = state->champCourseRaced[course];\n'
                      '        inDifficulty = CourseInDifficulty[course];\n'),
                     ('        if ((state->champCourseRaced[course] == 0 || GameKind.kind != 0)',
                      '        if ((raced == 0 || GameKind.kind != 0)')],
 'u16 pos2 after': [('    CourseSelectDifficultyState* state;\n'
                     '    s8 inDifficulty;\n'
                     '    s16 start;\n'
                     '    s16 course;\n'
                     '    s32 tries;\n',
                     '    CourseSelectDifficultyState* state;\n'
                     '    s8 inDifficulty;\n'
                     '    u16 raced;\n'
                     '    s16 start;\n'
                     '    s16 course;\n'
                     '    s32 tries;\n'),
                    ('        inDifficulty = CourseInDifficulty[course];\n',
                     '        inDifficulty = CourseInDifficulty[course];\n'
                     '        raced = state->champCourseRaced[course];\n'),
                    ('        if ((state->champCourseRaced[course] == 0 || GameKind.kind != 0)',
                     '        if ((raced == 0 || GameKind.kind != 0)')],
 's16 pos0 before': [('    CourseSelectDifficultyState* state;\n'
                      '    s8 inDifficulty;\n'
                      '    s16 start;\n'
                      '    s16 course;\n'
                      '    s32 tries;\n',
                      '    CourseSelectDifficultyState* state;\n'
                      '    s16 raced;\n'
                      '    s8 inDifficulty;\n'
                      '    s16 start;\n'
                      '    s16 course;\n'
                      '    s32 tries;\n'),
                     ('        inDifficulty = CourseInDifficulty[course];\n',
                      '        raced = state->champCourseRaced[course];\n'
                      '        inDifficulty = CourseInDifficulty[course];\n'),
                     ('        if ((state->champCourseRaced[course] == 0 || GameKind.kind != 0)',
                      '        if ((raced == 0 || GameKind.kind != 0)')],
 's16 pos0 after': [('    CourseSelectDifficultyState* state;\n'
                     '    s8 inDifficulty;\n'
                     '    s16 start;\n'
                     '    s16 course;\n'
                     '    s32 tries;\n',
                     '    CourseSelectDifficultyState* state;\n'
                     '    s16 raced;\n'
                     '    s8 inDifficulty;\n'
                     '    s16 start;\n'
                     '    s16 course;\n'
                     '    s32 tries;\n'),
                    ('        inDifficulty = CourseInDifficulty[course];\n',
                     '        inDifficulty = CourseInDifficulty[course];\n'
                     '        raced = state->champCourseRaced[course];\n'),
                    ('        if ((state->champCourseRaced[course] == 0 || GameKind.kind != 0)',
                     '        if ((raced == 0 || GameKind.kind != 0)')],
 's16 pos1 before': [('    CourseSelectDifficultyState* state;\n'
                      '    s8 inDifficulty;\n'
                      '    s16 start;\n'
                      '    s16 course;\n'
                      '    s32 tries;\n',
                      '    s16 raced;\n'
                      '    CourseSelectDifficultyState* state;\n'
                      '    s8 inDifficulty;\n'
                      '    s16 start;\n'
                      '    s16 course;\n'
                      '    s32 tries;\n'),
                     ('        inDifficulty = CourseInDifficulty[course];\n',
                      '        raced = state->champCourseRaced[course];\n'
                      '        inDifficulty = CourseInDifficulty[course];\n'),
                     ('        if ((state->champCourseRaced[course] == 0 || GameKind.kind != 0)',
                      '        if ((raced == 0 || GameKind.kind != 0)')],
 's16 pos1 after': [('    CourseSelectDifficultyState* state;\n'
                     '    s8 inDifficulty;\n'
                     '    s16 start;\n'
                     '    s16 course;\n'
                     '    s32 tries;\n',
                     '    s16 raced;\n'
                     '    CourseSelectDifficultyState* state;\n'
                     '    s8 inDifficulty;\n'
                     '    s16 start;\n'
                     '    s16 course;\n'
                     '    s32 tries;\n'),
                    ('        inDifficulty = CourseInDifficulty[course];\n',
                     '        inDifficulty = CourseInDifficulty[course];\n'
                     '        raced = state->champCourseRaced[course];\n'),
                    ('        if ((state->champCourseRaced[course] == 0 || GameKind.kind != 0)',
                     '        if ((raced == 0 || GameKind.kind != 0)')],
 's16 pos2 before': [('    CourseSelectDifficultyState* state;\n'
                      '    s8 inDifficulty;\n'
                      '    s16 start;\n'
                      '    s16 course;\n'
                      '    s32 tries;\n',
                      '    CourseSelectDifficultyState* state;\n'
                      '    s8 inDifficulty;\n'
                      '    s16 raced;\n'
                      '    s16 start;\n'
                      '    s16 course;\n'
                      '    s32 tries;\n'),
                     ('        inDifficulty = CourseInDifficulty[course];\n',
                      '        raced = state->champCourseRaced[course];\n'
                      '        inDifficulty = CourseInDifficulty[course];\n'),
                     ('        if ((state->champCourseRaced[course] == 0 || GameKind.kind != 0)',
                      '        if ((raced == 0 || GameKind.kind != 0)')],
 's16 pos2 after': [('    CourseSelectDifficultyState* state;\n'
                     '    s8 inDifficulty;\n'
                     '    s16 start;\n'
                     '    s16 course;\n'
                     '    s32 tries;\n',
                     '    CourseSelectDifficultyState* state;\n'
                     '    s8 inDifficulty;\n'
                     '    s16 raced;\n'
                     '    s16 start;\n'
                     '    s16 course;\n'
                     '    s32 tries;\n'),
                    ('        inDifficulty = CourseInDifficulty[course];\n',
                     '        inDifficulty = CourseInDifficulty[course];\n'
                     '        raced = state->champCourseRaced[course];\n'),
                    ('        if ((state->champCourseRaced[course] == 0 || GameKind.kind != 0)',
                     '        if ((raced == 0 || GameKind.kind != 0)')],
 's32 pos0 before': [('    CourseSelectDifficultyState* state;\n'
                      '    s8 inDifficulty;\n'
                      '    s16 start;\n'
                      '    s16 course;\n'
                      '    s32 tries;\n',
                      '    CourseSelectDifficultyState* state;\n'
                      '    s32 raced;\n'
                      '    s8 inDifficulty;\n'
                      '    s16 start;\n'
                      '    s16 course;\n'
                      '    s32 tries;\n'),
                     ('        inDifficulty = CourseInDifficulty[course];\n',
                      '        raced = state->champCourseRaced[course];\n'
                      '        inDifficulty = CourseInDifficulty[course];\n'),
                     ('        if ((state->champCourseRaced[course] == 0 || GameKind.kind != 0)',
                      '        if ((raced == 0 || GameKind.kind != 0)')],
 's32 pos0 after': [('    CourseSelectDifficultyState* state;\n'
                     '    s8 inDifficulty;\n'
                     '    s16 start;\n'
                     '    s16 course;\n'
                     '    s32 tries;\n',
                     '    CourseSelectDifficultyState* state;\n'
                     '    s32 raced;\n'
                     '    s8 inDifficulty;\n'
                     '    s16 start;\n'
                     '    s16 course;\n'
                     '    s32 tries;\n'),
                    ('        inDifficulty = CourseInDifficulty[course];\n',
                     '        inDifficulty = CourseInDifficulty[course];\n'
                     '        raced = state->champCourseRaced[course];\n'),
                    ('        if ((state->champCourseRaced[course] == 0 || GameKind.kind != 0)',
                     '        if ((raced == 0 || GameKind.kind != 0)')],
 's32 pos1 before': [('    CourseSelectDifficultyState* state;\n'
                      '    s8 inDifficulty;\n'
                      '    s16 start;\n'
                      '    s16 course;\n'
                      '    s32 tries;\n',
                      '    s32 raced;\n'
                      '    CourseSelectDifficultyState* state;\n'
                      '    s8 inDifficulty;\n'
                      '    s16 start;\n'
                      '    s16 course;\n'
                      '    s32 tries;\n'),
                     ('        inDifficulty = CourseInDifficulty[course];\n',
                      '        raced = state->champCourseRaced[course];\n'
                      '        inDifficulty = CourseInDifficulty[course];\n'),
                     ('        if ((state->champCourseRaced[course] == 0 || GameKind.kind != 0)',
                      '        if ((raced == 0 || GameKind.kind != 0)')],
 's32 pos1 after': [('    CourseSelectDifficultyState* state;\n'
                     '    s8 inDifficulty;\n'
                     '    s16 start;\n'
                     '    s16 course;\n'
                     '    s32 tries;\n',
                     '    s32 raced;\n'
                     '    CourseSelectDifficultyState* state;\n'
                     '    s8 inDifficulty;\n'
                     '    s16 start;\n'
                     '    s16 course;\n'
                     '    s32 tries;\n'),
                    ('        inDifficulty = CourseInDifficulty[course];\n',
                     '        inDifficulty = CourseInDifficulty[course];\n'
                     '        raced = state->champCourseRaced[course];\n'),
                    ('        if ((state->champCourseRaced[course] == 0 || GameKind.kind != 0)',
                     '        if ((raced == 0 || GameKind.kind != 0)')],
 's32 pos2 before': [('    CourseSelectDifficultyState* state;\n'
                      '    s8 inDifficulty;\n'
                      '    s16 start;\n'
                      '    s16 course;\n'
                      '    s32 tries;\n',
                      '    CourseSelectDifficultyState* state;\n'
                      '    s8 inDifficulty;\n'
                      '    s32 raced;\n'
                      '    s16 start;\n'
                      '    s16 course;\n'
                      '    s32 tries;\n'),
                     ('        inDifficulty = CourseInDifficulty[course];\n',
                      '        raced = state->champCourseRaced[course];\n'
                      '        inDifficulty = CourseInDifficulty[course];\n'),
                     ('        if ((state->champCourseRaced[course] == 0 || GameKind.kind != 0)',
                      '        if ((raced == 0 || GameKind.kind != 0)')],
 's32 pos2 after': [('    CourseSelectDifficultyState* state;\n'
                     '    s8 inDifficulty;\n'
                     '    s16 start;\n'
                     '    s16 course;\n'
                     '    s32 tries;\n',
                     '    CourseSelectDifficultyState* state;\n'
                     '    s8 inDifficulty;\n'
                     '    s32 raced;\n'
                     '    s16 start;\n'
                     '    s16 course;\n'
                     '    s32 tries;\n'),
                    ('        inDifficulty = CourseInDifficulty[course];\n',
                     '        inDifficulty = CourseInDifficulty[course];\n'
                     '        raced = state->champCourseRaced[course];\n'),
                    ('        if ((state->champCourseRaced[course] == 0 || GameKind.kind != 0)',
                     '        if ((raced == 0 || GameKind.kind != 0)')],
 'swap course/start decl': [('    CourseSelectDifficultyState* state;\n'
                             '    s8 inDifficulty;\n'
                             '    s16 start;\n'
                             '    s16 course;\n'
                             '    s32 tries;\n',
                             '    CourseSelectDifficultyState* state;\n'
                             '    s8 inDifficulty;\n'
                             '    s16 course;\n'
                             '    s16 start;\n'
                             '    s32 tries;\n')],
 's32 x=course / 2 ': [('s32 CourseSelectCycleCourse(s16 dir) {\n',
                        's32 CourseSelectCycleCourse(s16 dir) {\n    s32 x;\n'),
                       ('        course = CourseMenuOrder[state->courseSelection];\n',
                        '        course = CourseMenuOrder[state->courseSelection];\n        x = course / 2;\n')],
 's32 x=course / 2 chk': [('s32 CourseSelectCycleCourse(s16 dir) {\n',
                           's32 CourseSelectCycleCourse(s16 dir) {\n    s32 x;\n'),
                          ('        course = CourseMenuOrder[state->courseSelection];\n',
                           '        course = CourseMenuOrder[state->courseSelection];\n'
                           '        x = course / 2;\n'
                           '        if (x == 0) {\n'
                           '        }\n')],
 's32 x=course >> 1 ': [('s32 CourseSelectCycleCourse(s16 dir) {\n',
                         's32 CourseSelectCycleCourse(s16 dir) {\n    s32 x;\n'),
                        ('        course = CourseMenuOrder[state->courseSelection];\n',
                         '        course = CourseMenuOrder[state->courseSelection];\n        x = course >> 1;\n')],
 's32 x=course >> 1 chk': [('s32 CourseSelectCycleCourse(s16 dir) {\n',
                            's32 CourseSelectCycleCourse(s16 dir) {\n    s32 x;\n'),
                           ('        course = CourseMenuOrder[state->courseSelection];\n',
                            '        course = CourseMenuOrder[state->courseSelection];\n'
                            '        x = course >> 1;\n'
                            '        if (x == 0) {\n'
                            '        }\n')],
 's32 x=course >> 15 ': [('s32 CourseSelectCycleCourse(s16 dir) {\n',
                          's32 CourseSelectCycleCourse(s16 dir) {\n    s32 x;\n'),
                         ('        course = CourseMenuOrder[state->courseSelection];\n',
                          '        course = CourseMenuOrder[state->courseSelection];\n        x = course >> 15;\n')],
 's32 x=course >> 15 chk': [('s32 CourseSelectCycleCourse(s16 dir) {\n',
                             's32 CourseSelectCycleCourse(s16 dir) {\n    s32 x;\n'),
                            ('        course = CourseMenuOrder[state->courseSelection];\n',
                             '        course = CourseMenuOrder[state->courseSelection];\n'
                             '        x = course >> 15;\n'
                             '        if (x == 0) {\n'
                             '        }\n')],
 's32 x=course % 2 ': [('s32 CourseSelectCycleCourse(s16 dir) {\n',
                        's32 CourseSelectCycleCourse(s16 dir) {\n    s32 x;\n'),
                       ('        course = CourseMenuOrder[state->courseSelection];\n',
                        '        course = CourseMenuOrder[state->courseSelection];\n        x = course % 2;\n')],
 's32 x=course % 2 chk': [('s32 CourseSelectCycleCourse(s16 dir) {\n',
                           's32 CourseSelectCycleCourse(s16 dir) {\n    s32 x;\n'),
                          ('        course = CourseMenuOrder[state->courseSelection];\n',
                           '        course = CourseMenuOrder[state->courseSelection];\n'
                           '        x = course % 2;\n'
                           '        if (x == 0) {\n'
                           '        }\n')],
 'int x=course / 2 ': [('s32 CourseSelectCycleCourse(s16 dir) {\n',
                        's32 CourseSelectCycleCourse(s16 dir) {\n    int x;\n'),
                       ('        course = CourseMenuOrder[state->courseSelection];\n',
                        '        course = CourseMenuOrder[state->courseSelection];\n        x = course / 2;\n')],
 'int x=course / 2 chk': [('s32 CourseSelectCycleCourse(s16 dir) {\n',
                           's32 CourseSelectCycleCourse(s16 dir) {\n    int x;\n'),
                          ('        course = CourseMenuOrder[state->courseSelection];\n',
                           '        course = CourseMenuOrder[state->courseSelection];\n'
                           '        x = course / 2;\n'
                           '        if (x == 0) {\n'
                           '        }\n')],
 'int x=course >> 1 ': [('s32 CourseSelectCycleCourse(s16 dir) {\n',
                         's32 CourseSelectCycleCourse(s16 dir) {\n    int x;\n'),
                        ('        course = CourseMenuOrder[state->courseSelection];\n',
                         '        course = CourseMenuOrder[state->courseSelection];\n        x = course >> 1;\n')],
 'int x=course >> 1 chk': [('s32 CourseSelectCycleCourse(s16 dir) {\n',
                            's32 CourseSelectCycleCourse(s16 dir) {\n    int x;\n'),
                           ('        course = CourseMenuOrder[state->courseSelection];\n',
                            '        course = CourseMenuOrder[state->courseSelection];\n'
                            '        x = course >> 1;\n'
                            '        if (x == 0) {\n'
                            '        }\n')],
 'int x=course >> 15 ': [('s32 CourseSelectCycleCourse(s16 dir) {\n',
                          's32 CourseSelectCycleCourse(s16 dir) {\n    int x;\n'),
                         ('        course = CourseMenuOrder[state->courseSelection];\n',
                          '        course = CourseMenuOrder[state->courseSelection];\n        x = course >> 15;\n')],
 'int x=course >> 15 chk': [('s32 CourseSelectCycleCourse(s16 dir) {\n',
                             's32 CourseSelectCycleCourse(s16 dir) {\n    int x;\n'),
                            ('        course = CourseMenuOrder[state->courseSelection];\n',
                             '        course = CourseMenuOrder[state->courseSelection];\n'
                             '        x = course >> 15;\n'
                             '        if (x == 0) {\n'
                             '        }\n')],
 'int x=course % 2 ': [('s32 CourseSelectCycleCourse(s16 dir) {\n',
                        's32 CourseSelectCycleCourse(s16 dir) {\n    int x;\n'),
                       ('        course = CourseMenuOrder[state->courseSelection];\n',
                        '        course = CourseMenuOrder[state->courseSelection];\n        x = course % 2;\n')],
 'int x=course % 2 chk': [('s32 CourseSelectCycleCourse(s16 dir) {\n',
                           's32 CourseSelectCycleCourse(s16 dir) {\n    int x;\n'),
                          ('        course = CourseMenuOrder[state->courseSelection];\n',
                           '        course = CourseMenuOrder[state->courseSelection];\n'
                           '        x = course % 2;\n'
                           '        if (x == 0) {\n'
                           '        }\n')],
 's16 x=course / 2 ': [('s32 CourseSelectCycleCourse(s16 dir) {\n',
                        's32 CourseSelectCycleCourse(s16 dir) {\n    s16 x;\n'),
                       ('        course = CourseMenuOrder[state->courseSelection];\n',
                        '        course = CourseMenuOrder[state->courseSelection];\n        x = course / 2;\n')],
 's16 x=course / 2 chk': [('s32 CourseSelectCycleCourse(s16 dir) {\n',
                           's32 CourseSelectCycleCourse(s16 dir) {\n    s16 x;\n'),
                          ('        course = CourseMenuOrder[state->courseSelection];\n',
                           '        course = CourseMenuOrder[state->courseSelection];\n'
                           '        x = course / 2;\n'
                           '        if (x == 0) {\n'
                           '        }\n')],
 's16 x=course >> 1 ': [('s32 CourseSelectCycleCourse(s16 dir) {\n',
                         's32 CourseSelectCycleCourse(s16 dir) {\n    s16 x;\n'),
                        ('        course = CourseMenuOrder[state->courseSelection];\n',
                         '        course = CourseMenuOrder[state->courseSelection];\n        x = course >> 1;\n')],
 's16 x=course >> 1 chk': [('s32 CourseSelectCycleCourse(s16 dir) {\n',
                            's32 CourseSelectCycleCourse(s16 dir) {\n    s16 x;\n'),
                           ('        course = CourseMenuOrder[state->courseSelection];\n',
                            '        course = CourseMenuOrder[state->courseSelection];\n'
                            '        x = course >> 1;\n'
                            '        if (x == 0) {\n'
                            '        }\n')],
 's16 x=course >> 15 ': [('s32 CourseSelectCycleCourse(s16 dir) {\n',
                          's32 CourseSelectCycleCourse(s16 dir) {\n    s16 x;\n'),
                         ('        course = CourseMenuOrder[state->courseSelection];\n',
                          '        course = CourseMenuOrder[state->courseSelection];\n        x = course >> 15;\n')],
 's16 x=course >> 15 chk': [('s32 CourseSelectCycleCourse(s16 dir) {\n',
                             's32 CourseSelectCycleCourse(s16 dir) {\n    s16 x;\n'),
                            ('        course = CourseMenuOrder[state->courseSelection];\n',
                             '        course = CourseMenuOrder[state->courseSelection];\n'
                             '        x = course >> 15;\n'
                             '        if (x == 0) {\n'
                             '        }\n')],
 's16 x=course % 2 ': [('s32 CourseSelectCycleCourse(s16 dir) {\n',
                        's32 CourseSelectCycleCourse(s16 dir) {\n    s16 x;\n'),
                       ('        course = CourseMenuOrder[state->courseSelection];\n',
                        '        course = CourseMenuOrder[state->courseSelection];\n        x = course % 2;\n')],
 's16 x=course % 2 chk': [('s32 CourseSelectCycleCourse(s16 dir) {\n',
                           's32 CourseSelectCycleCourse(s16 dir) {\n    s16 x;\n'),
                          ('        course = CourseMenuOrder[state->courseSelection];\n',
                           '        course = CourseMenuOrder[state->courseSelection];\n'
                           '        x = course % 2;\n'
                           '        if (x == 0) {\n'
                           '        }\n')],
 'long long x=course / 2 ': [('s32 CourseSelectCycleCourse(s16 dir) {\n',
                              's32 CourseSelectCycleCourse(s16 dir) {\n    long long x;\n'),
                             ('        course = CourseMenuOrder[state->courseSelection];\n',
                              '        course = CourseMenuOrder[state->courseSelection];\n        x = course / 2;\n')],
 'long long x=course / 2 chk': [('s32 CourseSelectCycleCourse(s16 dir) {\n',
                                 's32 CourseSelectCycleCourse(s16 dir) {\n    long long x;\n'),
                                ('        course = CourseMenuOrder[state->courseSelection];\n',
                                 '        course = CourseMenuOrder[state->courseSelection];\n'
                                 '        x = course / 2;\n'
                                 '        if (x == 0) {\n'
                                 '        }\n')],
 'long long x=course >> 1 ': [('s32 CourseSelectCycleCourse(s16 dir) {\n',
                               's32 CourseSelectCycleCourse(s16 dir) {\n    long long x;\n'),
                              ('        course = CourseMenuOrder[state->courseSelection];\n',
                               '        course = CourseMenuOrder[state->courseSelection];\n'
                               '        x = course >> 1;\n')],
 'long long x=course >> 1 chk': [('s32 CourseSelectCycleCourse(s16 dir) {\n',
                                  's32 CourseSelectCycleCourse(s16 dir) {\n    long long x;\n'),
                                 ('        course = CourseMenuOrder[state->courseSelection];\n',
                                  '        course = CourseMenuOrder[state->courseSelection];\n'
                                  '        x = course >> 1;\n'
                                  '        if (x == 0) {\n'
                                  '        }\n')],
 'long long x=course >> 15 ': [('s32 CourseSelectCycleCourse(s16 dir) {\n',
                                's32 CourseSelectCycleCourse(s16 dir) {\n    long long x;\n'),
                               ('        course = CourseMenuOrder[state->courseSelection];\n',
                                '        course = CourseMenuOrder[state->courseSelection];\n'
                                '        x = course >> 15;\n')],
 'long long x=course >> 15 chk': [('s32 CourseSelectCycleCourse(s16 dir) {\n',
                                   's32 CourseSelectCycleCourse(s16 dir) {\n    long long x;\n'),
                                  ('        course = CourseMenuOrder[state->courseSelection];\n',
                                   '        course = CourseMenuOrder[state->courseSelection];\n'
                                   '        x = course >> 15;\n'
                                   '        if (x == 0) {\n'
                                   '        }\n')],
 'long long x=course % 2 ': [('s32 CourseSelectCycleCourse(s16 dir) {\n',
                              's32 CourseSelectCycleCourse(s16 dir) {\n    long long x;\n'),
                             ('        course = CourseMenuOrder[state->courseSelection];\n',
                              '        course = CourseMenuOrder[state->courseSelection];\n        x = course % 2;\n')],
 'long long x=course % 2 chk': [('s32 CourseSelectCycleCourse(s16 dir) {\n',
                                 's32 CourseSelectCycleCourse(s16 dir) {\n    long long x;\n'),
                                ('        course = CourseMenuOrder[state->courseSelection];\n',
                                 '        course = CourseMenuOrder[state->courseSelection];\n'
                                 '        x = course % 2;\n'
                                 '        if (x == 0) {\n'
                                 '        }\n')],
 's64 x=course / 2 ': [('s32 CourseSelectCycleCourse(s16 dir) {\n',
                        's32 CourseSelectCycleCourse(s16 dir) {\n    s64 x;\n'),
                       ('        course = CourseMenuOrder[state->courseSelection];\n',
                        '        course = CourseMenuOrder[state->courseSelection];\n        x = course / 2;\n')],
 's64 x=course / 2 chk': [('s32 CourseSelectCycleCourse(s16 dir) {\n',
                           's32 CourseSelectCycleCourse(s16 dir) {\n    s64 x;\n'),
                          ('        course = CourseMenuOrder[state->courseSelection];\n',
                           '        course = CourseMenuOrder[state->courseSelection];\n'
                           '        x = course / 2;\n'
                           '        if (x == 0) {\n'
                           '        }\n')],
 's64 x=course >> 1 ': [('s32 CourseSelectCycleCourse(s16 dir) {\n',
                         's32 CourseSelectCycleCourse(s16 dir) {\n    s64 x;\n'),
                        ('        course = CourseMenuOrder[state->courseSelection];\n',
                         '        course = CourseMenuOrder[state->courseSelection];\n        x = course >> 1;\n')],
 's64 x=course >> 1 chk': [('s32 CourseSelectCycleCourse(s16 dir) {\n',
                            's32 CourseSelectCycleCourse(s16 dir) {\n    s64 x;\n'),
                           ('        course = CourseMenuOrder[state->courseSelection];\n',
                            '        course = CourseMenuOrder[state->courseSelection];\n'
                            '        x = course >> 1;\n'
                            '        if (x == 0) {\n'
                            '        }\n')],
 's64 x=course >> 15 ': [('s32 CourseSelectCycleCourse(s16 dir) {\n',
                          's32 CourseSelectCycleCourse(s16 dir) {\n    s64 x;\n'),
                         ('        course = CourseMenuOrder[state->courseSelection];\n',
                          '        course = CourseMenuOrder[state->courseSelection];\n        x = course >> 15;\n')],
 's64 x=course >> 15 chk': [('s32 CourseSelectCycleCourse(s16 dir) {\n',
                             's32 CourseSelectCycleCourse(s16 dir) {\n    s64 x;\n'),
                            ('        course = CourseMenuOrder[state->courseSelection];\n',
                             '        course = CourseMenuOrder[state->courseSelection];\n'
                             '        x = course >> 15;\n'
                             '        if (x == 0) {\n'
                             '        }\n')],
 's64 x=course % 2 ': [('s32 CourseSelectCycleCourse(s16 dir) {\n',
                        's32 CourseSelectCycleCourse(s16 dir) {\n    s64 x;\n'),
                       ('        course = CourseMenuOrder[state->courseSelection];\n',
                        '        course = CourseMenuOrder[state->courseSelection];\n        x = course % 2;\n')],
 's64 x=course % 2 chk': [('s32 CourseSelectCycleCourse(s16 dir) {\n',
                           's32 CourseSelectCycleCourse(s16 dir) {\n    s64 x;\n'),
                          ('        course = CourseMenuOrder[state->courseSelection];\n',
                           '        course = CourseMenuOrder[state->courseSelection];\n'
                           '        x = course % 2;\n'
                           '        if (x == 0) {\n'
                           '        }\n')],
 'll = course': [('s32 CourseSelectCycleCourse(s16 dir) {\n',
                  's32 CourseSelectCycleCourse(s16 dir) {\n    long long x;\n'),
                 ('        course = CourseMenuOrder[state->courseSelection];\n',
                  '        course = CourseMenuOrder[state->courseSelection];\n        x = course;\n')],
 's64 = course': [('s32 CourseSelectCycleCourse(s16 dir) {\n', 's32 CourseSelectCycleCourse(s16 dir) {\n    s64 x;\n'),
                  ('        course = CourseMenuOrder[state->courseSelection];\n',
                   '        course = CourseMenuOrder[state->courseSelection];\n        x = course;\n')],
 'after course: course < 0': [('        course = CourseMenuOrder[state->courseSelection];\n'
                               '        inDifficulty = CourseInDifficulty[course];\n',
                               '        course = CourseMenuOrder[state->courseSelection];\n'
                               '        if (course < 0) {\n'
                               '        }\n'
                               '        inDifficulty = CourseInDifficulty[course];\n')],
 'after inDiff: course < 0': [('        course = CourseMenuOrder[state->courseSelection];\n'
                               '        inDifficulty = CourseInDifficulty[course];\n',
                               '        course = CourseMenuOrder[state->courseSelection];\n'
                               '        inDifficulty = CourseInDifficulty[course];\n'
                               '        if (course < 0) {\n'
                               '        }\n')],
 'after course: course >= 10': [('        course = CourseMenuOrder[state->courseSelection];\n'
                                 '        inDifficulty = CourseInDifficulty[course];\n',
                                 '        course = CourseMenuOrder[state->courseSelection];\n'
                                 '        if (course >= 10) {\n'
                                 '        }\n'
                                 '        inDifficulty = CourseInDifficulty[course];\n')],
 'after inDiff: course >= 10': [('        course = CourseMenuOrder[state->courseSelection];\n'
                                 '        inDifficulty = CourseInDifficulty[course];\n',
                                 '        course = CourseMenuOrder[state->courseSelection];\n'
                                 '        inDifficulty = CourseInDifficulty[course];\n'
                                 '        if (course >= 10) {\n'
                                 '        }\n')],
 'after course: course > 9': [('        course = CourseMenuOrder[state->courseSelection];\n'
                               '        inDifficulty = CourseInDifficulty[course];\n',
                               '        course = CourseMenuOrder[state->courseSelection];\n'
                               '        if (course > 9) {\n'
                               '        }\n'
                               '        inDifficulty = CourseInDifficulty[course];\n')],
 'after inDiff: course > 9': [('        course = CourseMenuOrder[state->courseSelection];\n'
                               '        inDifficulty = CourseInDifficulty[course];\n',
                               '        course = CourseMenuOrder[state->courseSelection];\n'
                               '        inDifficulty = CourseInDifficulty[course];\n'
                               '        if (course > 9) {\n'
                               '        }\n')],
 'after course: course != 0': [('        course = CourseMenuOrder[state->courseSelection];\n'
                                '        inDifficulty = CourseInDifficulty[course];\n',
                                '        course = CourseMenuOrder[state->courseSelection];\n'
                                '        if (course != 0) {\n'
                                '        }\n'
                                '        inDifficulty = CourseInDifficulty[course];\n')],
 'after inDiff: course != 0': [('        course = CourseMenuOrder[state->courseSelection];\n'
                                '        inDifficulty = CourseInDifficulty[course];\n',
                                '        course = CourseMenuOrder[state->courseSelection];\n'
                                '        inDifficulty = CourseInDifficulty[course];\n'
                                '        if (course != 0) {\n'
                                '        }\n')],
 'after course: course == 0': [('        course = CourseMenuOrder[state->courseSelection];\n'
                                '        inDifficulty = CourseInDifficulty[course];\n',
                                '        course = CourseMenuOrder[state->courseSelection];\n'
                                '        if (course == 0) {\n'
                                '        }\n'
                                '        inDifficulty = CourseInDifficulty[course];\n')],
 'after inDiff: course == 0': [('        course = CourseMenuOrder[state->courseSelection];\n'
                                '        inDifficulty = CourseInDifficulty[course];\n',
                                '        course = CourseMenuOrder[state->courseSelection];\n'
                                '        inDifficulty = CourseInDifficulty[course];\n'
                                '        if (course == 0) {\n'
                                '        }\n')],
 'after course: course < 10': [('        course = CourseMenuOrder[state->courseSelection];\n'
                                '        inDifficulty = CourseInDifficulty[course];\n',
                                '        course = CourseMenuOrder[state->courseSelection];\n'
                                '        if (course < 10) {\n'
                                '        }\n'
                                '        inDifficulty = CourseInDifficulty[course];\n')],
 'after inDiff: course < 10': [('        course = CourseMenuOrder[state->courseSelection];\n'
                                '        inDifficulty = CourseInDifficulty[course];\n',
                                '        course = CourseMenuOrder[state->courseSelection];\n'
                                '        inDifficulty = CourseInDifficulty[course];\n'
                                '        if (course < 10) {\n'
                                '        }\n')],
 'after course: course >= 0': [('        course = CourseMenuOrder[state->courseSelection];\n'
                                '        inDifficulty = CourseInDifficulty[course];\n',
                                '        course = CourseMenuOrder[state->courseSelection];\n'
                                '        if (course >= 0) {\n'
                                '        }\n'
                                '        inDifficulty = CourseInDifficulty[course];\n')],
 'after inDiff: course >= 0': [('        course = CourseMenuOrder[state->courseSelection];\n'
                                '        inDifficulty = CourseInDifficulty[course];\n',
                                '        course = CourseMenuOrder[state->courseSelection];\n'
                                '        inDifficulty = CourseInDifficulty[course];\n'
                                '        if (course >= 0) {\n'
                                '        }\n')],
 'after course: course > 0': [('        course = CourseMenuOrder[state->courseSelection];\n'
                               '        inDifficulty = CourseInDifficulty[course];\n',
                               '        course = CourseMenuOrder[state->courseSelection];\n'
                               '        if (course > 0) {\n'
                               '        }\n'
                               '        inDifficulty = CourseInDifficulty[course];\n')],
 'after inDiff: course > 0': [('        course = CourseMenuOrder[state->courseSelection];\n'
                               '        inDifficulty = CourseInDifficulty[course];\n',
                               '        course = CourseMenuOrder[state->courseSelection];\n'
                               '        inDifficulty = CourseInDifficulty[course];\n'
                               '        if (course > 0) {\n'
                               '        }\n')],
 'after course: (u16)course >= 10': [('        course = CourseMenuOrder[state->courseSelection];\n'
                                      '        inDifficulty = CourseInDifficulty[course];\n',
                                      '        course = CourseMenuOrder[state->courseSelection];\n'
                                      '        if ((u16)course >= 10) {\n'
                                      '        }\n'
                                      '        inDifficulty = CourseInDifficulty[course];\n')],
 'after inDiff: (u16)course >= 10': [('        course = CourseMenuOrder[state->courseSelection];\n'
                                      '        inDifficulty = CourseInDifficulty[course];\n',
                                      '        course = CourseMenuOrder[state->courseSelection];\n'
                                      '        inDifficulty = CourseInDifficulty[course];\n'
                                      '        if ((u16)course >= 10) {\n'
                                      '        }\n')],
 'after course: course < 0 || course >= 10': [('        course = CourseMenuOrder[state->courseSelection];\n'
                                               '        inDifficulty = CourseInDifficulty[course];\n',
                                               '        course = CourseMenuOrder[state->courseSelection];\n'
                                               '        if (course < 0 || course >= 10) {\n'
                                               '        }\n'
                                               '        inDifficulty = CourseInDifficulty[course];\n')],
 'after inDiff: course < 0 || course >= 10': [('        course = CourseMenuOrder[state->courseSelection];\n'
                                               '        inDifficulty = CourseInDifficulty[course];\n',
                                               '        course = CourseMenuOrder[state->courseSelection];\n'
                                               '        inDifficulty = CourseInDifficulty[course];\n'
                                               '        if (course < 0 || course >= 10) {\n'
                                               '        }\n')],
 'after course: inDifficulty != 0': [('        course = CourseMenuOrder[state->courseSelection];\n'
                                      '        inDifficulty = CourseInDifficulty[course];\n',
                                      '        course = CourseMenuOrder[state->courseSelection];\n'
                                      '        if (inDifficulty != 0) {\n'
                                      '        }\n'
                                      '        inDifficulty = CourseInDifficulty[course];\n')],
 'after inDiff: inDifficulty != 0': [('        course = CourseMenuOrder[state->courseSelection];\n'
                                      '        inDifficulty = CourseInDifficulty[course];\n',
                                      '        course = CourseMenuOrder[state->courseSelection];\n'
                                      '        inDifficulty = CourseInDifficulty[course];\n'
                                      '        if (inDifficulty != 0) {\n'
                                      '        }\n')],
 'after course: inDifficulty < 0': [('        course = CourseMenuOrder[state->courseSelection];\n'
                                     '        inDifficulty = CourseInDifficulty[course];\n',
                                     '        course = CourseMenuOrder[state->courseSelection];\n'
                                     '        if (inDifficulty < 0) {\n'
                                     '        }\n'
                                     '        inDifficulty = CourseInDifficulty[course];\n')],
 'after inDiff: inDifficulty < 0': [('        course = CourseMenuOrder[state->courseSelection];\n'
                                     '        inDifficulty = CourseInDifficulty[course];\n',
                                     '        course = CourseMenuOrder[state->courseSelection];\n'
                                     '        inDifficulty = CourseInDifficulty[course];\n'
                                     '        if (inDifficulty < 0) {\n'
                                     '        }\n')],
 'after course: inDifficulty > 1': [('        course = CourseMenuOrder[state->courseSelection];\n'
                                     '        inDifficulty = CourseInDifficulty[course];\n',
                                     '        course = CourseMenuOrder[state->courseSelection];\n'
                                     '        if (inDifficulty > 1) {\n'
                                     '        }\n'
                                     '        inDifficulty = CourseInDifficulty[course];\n')],
 'after inDiff: inDifficulty > 1': [('        course = CourseMenuOrder[state->courseSelection];\n'
                                     '        inDifficulty = CourseInDifficulty[course];\n',
                                     '        course = CourseMenuOrder[state->courseSelection];\n'
                                     '        inDifficulty = CourseInDifficulty[course];\n'
                                     '        if (inDifficulty > 1) {\n'
                                     '        }\n')],
 'after course: course > start': [('        course = CourseMenuOrder[state->courseSelection];\n'
                                   '        inDifficulty = CourseInDifficulty[course];\n',
                                   '        course = CourseMenuOrder[state->courseSelection];\n'
                                   '        if (course > start) {\n'
                                   '        }\n'
                                   '        inDifficulty = CourseInDifficulty[course];\n')],
 'after inDiff: course > start': [('        course = CourseMenuOrder[state->courseSelection];\n'
                                   '        inDifficulty = CourseInDifficulty[course];\n',
                                   '        course = CourseMenuOrder[state->courseSelection];\n'
                                   '        inDifficulty = CourseInDifficulty[course];\n'
                                   '        if (course > start) {\n'
                                   '        }\n')],
 'after course: course != start': [('        course = CourseMenuOrder[state->courseSelection];\n'
                                    '        inDifficulty = CourseInDifficulty[course];\n',
                                    '        course = CourseMenuOrder[state->courseSelection];\n'
                                    '        if (course != start) {\n'
                                    '        }\n'
                                    '        inDifficulty = CourseInDifficulty[course];\n')],
 'after inDiff: course != start': [('        course = CourseMenuOrder[state->courseSelection];\n'
                                    '        inDifficulty = CourseInDifficulty[course];\n',
                                    '        course = CourseMenuOrder[state->courseSelection];\n'
                                    '        inDifficulty = CourseInDifficulty[course];\n'
                                    '        if (course != start) {\n'
                                    '        }\n')],
 'after course: course < start': [('        course = CourseMenuOrder[state->courseSelection];\n'
                                   '        inDifficulty = CourseInDifficulty[course];\n',
                                   '        course = CourseMenuOrder[state->courseSelection];\n'
                                   '        if (course < start) {\n'
                                   '        }\n'
                                   '        inDifficulty = CourseInDifficulty[course];\n')],
 'after inDiff: course < start': [('        course = CourseMenuOrder[state->courseSelection];\n'
                                   '        inDifficulty = CourseInDifficulty[course];\n',
                                   '        course = CourseMenuOrder[state->courseSelection];\n'
                                   '        inDifficulty = CourseInDifficulty[course];\n'
                                   '        if (course < start) {\n'
                                   '        }\n')],
 'after course: tries != 0': [('        course = CourseMenuOrder[state->courseSelection];\n'
                               '        inDifficulty = CourseInDifficulty[course];\n',
                               '        course = CourseMenuOrder[state->courseSelection];\n'
                               '        if (tries != 0) {\n'
                               '        }\n'
                               '        inDifficulty = CourseInDifficulty[course];\n')],
 'after inDiff: tries != 0': [('        course = CourseMenuOrder[state->courseSelection];\n'
                               '        inDifficulty = CourseInDifficulty[course];\n',
                               '        course = CourseMenuOrder[state->courseSelection];\n'
                               '        inDifficulty = CourseInDifficulty[course];\n'
                               '        if (tries != 0) {\n'
                               '        }\n')],
 'after course: tries > 0': [('        course = CourseMenuOrder[state->courseSelection];\n'
                              '        inDifficulty = CourseInDifficulty[course];\n',
                              '        course = CourseMenuOrder[state->courseSelection];\n'
                              '        if (tries > 0) {\n'
                              '        }\n'
                              '        inDifficulty = CourseInDifficulty[course];\n')],
 'after inDiff: tries > 0': [('        course = CourseMenuOrder[state->courseSelection];\n'
                              '        inDifficulty = CourseInDifficulty[course];\n',
                              '        course = CourseMenuOrder[state->courseSelection];\n'
                              '        inDifficulty = CourseInDifficulty[course];\n'
                              '        if (tries > 0) {\n'
                              '        }\n')],
 'after course: tries < 0': [('        course = CourseMenuOrder[state->courseSelection];\n'
                              '        inDifficulty = CourseInDifficulty[course];\n',
                              '        course = CourseMenuOrder[state->courseSelection];\n'
                              '        if (tries < 0) {\n'
                              '        }\n'
                              '        inDifficulty = CourseInDifficulty[course];\n')],
 'after inDiff: tries < 0': [('        course = CourseMenuOrder[state->courseSelection];\n'
                              '        inDifficulty = CourseInDifficulty[course];\n',
                              '        course = CourseMenuOrder[state->courseSelection];\n'
                              '        inDifficulty = CourseInDifficulty[course];\n'
                              '        if (tries < 0) {\n'
                              '        }\n')],
 'after course: state->courseSelection < 0': [('        course = CourseMenuOrder[state->courseSelection];\n'
                                               '        inDifficulty = CourseInDifficulty[course];\n',
                                               '        course = CourseMenuOrder[state->courseSelection];\n'
                                               '        if (state->courseSelection < 0) {\n'
                                               '        }\n'
                                               '        inDifficulty = CourseInDifficulty[course];\n')],
 'after inDiff: state->courseSelection < 0': [('        course = CourseMenuOrder[state->courseSelection];\n'
                                               '        inDifficulty = CourseInDifficulty[course];\n',
                                               '        course = CourseMenuOrder[state->courseSelection];\n'
                                               '        inDifficulty = CourseInDifficulty[course];\n'
                                               '        if (state->courseSelection < 0) {\n'
                                               '        }\n')],
 'cscc_v1: after course (int)c+1': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                     '        course = CourseMenuOrder[state->courseSelection];\n'
                                     '        DEBUG_PRINT("course %d\\n", (int)course + 1);\n')],
 'cscc_v1: after course 8-c': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                '        course = CourseMenuOrder[state->courseSelection];\n'
                                '        DEBUG_PRINT("course %d\\n", 8 - course);\n')],
 'cscc_v1: after course c': [('        course = CourseMenuOrder[state->courseSelection];\n',
                              '        course = CourseMenuOrder[state->courseSelection];\n'
                              '        DEBUG_PRINT("course %d\\n", course);\n')],
 'cscc_v1: after course c!=0': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                 '        course = CourseMenuOrder[state->courseSelection];\n'
                                 '        DEBUG_PRINT("course %d\\n", course != 0);\n')],
 'cscc_v1: after course c+1': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                '        course = CourseMenuOrder[state->courseSelection];\n'
                                '        DEBUG_PRINT("course %d\\n", course + 1);\n')],
 'cscc_v1: after course c,d': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                '        course = CourseMenuOrder[state->courseSelection];\n'
                                '        DEBUG_PRINT("course %d\\n", course, inDifficulty);\n')],
 'cscc_v1: after course c/2': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                '        course = CourseMenuOrder[state->courseSelection];\n'
                                '        DEBUG_PRINT("course %d\\n", course / 2);\n')],
 'cscc_v1: after course c>>1': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                 '        course = CourseMenuOrder[state->courseSelection];\n'
                                 '        DEBUG_PRINT("course %d\\n", course >> 1);\n')],
 'cscc_v1: after course d': [('        course = CourseMenuOrder[state->courseSelection];\n',
                              '        course = CourseMenuOrder[state->courseSelection];\n'
                              '        DEBUG_PRINT("course %d\\n", inDifficulty);\n')],
 'cscc_v1: after course d!=0': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                 '        course = CourseMenuOrder[state->courseSelection];\n'
                                 '        DEBUG_PRINT("course %d\\n", inDifficulty != 0);\n')],
 'cscc_v1: after course d/2': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                '        course = CourseMenuOrder[state->courseSelection];\n'
                                '        DEBUG_PRINT("course %d\\n", inDifficulty / 2);\n')],
 'cscc_v1: after course mode': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                 '        course = CourseMenuOrder[state->courseSelection];\n'
                                 '        DEBUG_PRINT("course %d\\n", CourseInMode[course]);\n')],
 'cscc_v1: after course raced': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                  '        course = CourseMenuOrder[state->courseSelection];\n'
                                  '        DEBUG_PRINT("course %d\\n", state->champCourseRaced[course]);\n')],
 'cscc_v1: after course sel': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                '        course = CourseMenuOrder[state->courseSelection];\n'
                                '        DEBUG_PRINT("course %d\\n", state->courseSelection);\n')],
 'cscc_v1: after course sel/2': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                  '        course = CourseMenuOrder[state->courseSelection];\n'
                                  '        DEBUG_PRINT("course %d\\n", state->courseSelection / 2);\n')],
 'cscc_v1: after course start': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                  '        course = CourseMenuOrder[state->courseSelection];\n'
                                  '        DEBUG_PRINT("course %d\\n", start);\n')],
 'cscc_v1: after course tries': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                  '        course = CourseMenuOrder[state->courseSelection];\n'
                                  '        DEBUG_PRINT("course %d\\n", tries);\n')],
 'cscc_v1: after course tries/2': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                    '        course = CourseMenuOrder[state->courseSelection];\n'
                                    '        DEBUG_PRINT("course %d\\n", tries / 2);\n')],
 'cscc_v1: after inDiff (int)c+1': [('        inDifficulty = CourseInDifficulty[course];\n',
                                     '        inDifficulty = CourseInDifficulty[course];\n'
                                     '        DEBUG_PRINT("course %d\\n", (int)course + 1);\n')],
 'cscc_v1: after inDiff 8-c': [('        inDifficulty = CourseInDifficulty[course];\n',
                                '        inDifficulty = CourseInDifficulty[course];\n'
                                '        DEBUG_PRINT("course %d\\n", 8 - course);\n')],
 'cscc_v1: after inDiff c': [('        inDifficulty = CourseInDifficulty[course];\n',
                              '        inDifficulty = CourseInDifficulty[course];\n'
                              '        DEBUG_PRINT("course %d\\n", course);\n')],
 'cscc_v1: after inDiff c!=0': [('        inDifficulty = CourseInDifficulty[course];\n',
                                 '        inDifficulty = CourseInDifficulty[course];\n'
                                 '        DEBUG_PRINT("course %d\\n", course != 0);\n')],
 'cscc_v1: after inDiff c+1': [('        inDifficulty = CourseInDifficulty[course];\n',
                                '        inDifficulty = CourseInDifficulty[course];\n'
                                '        DEBUG_PRINT("course %d\\n", course + 1);\n')],
 'cscc_v1: after inDiff c,d': [('        inDifficulty = CourseInDifficulty[course];\n',
                                '        inDifficulty = CourseInDifficulty[course];\n'
                                '        DEBUG_PRINT("course %d\\n", course, inDifficulty);\n')],
 'cscc_v1: after inDiff c/2': [('        inDifficulty = CourseInDifficulty[course];\n',
                                '        inDifficulty = CourseInDifficulty[course];\n'
                                '        DEBUG_PRINT("course %d\\n", course / 2);\n')],
 'cscc_v1: after inDiff c>>1': [('        inDifficulty = CourseInDifficulty[course];\n',
                                 '        inDifficulty = CourseInDifficulty[course];\n'
                                 '        DEBUG_PRINT("course %d\\n", course >> 1);\n')],
 'cscc_v1: after inDiff d': [('        inDifficulty = CourseInDifficulty[course];\n',
                              '        inDifficulty = CourseInDifficulty[course];\n'
                              '        DEBUG_PRINT("course %d\\n", inDifficulty);\n')],
 'cscc_v1: after inDiff d!=0': [('        inDifficulty = CourseInDifficulty[course];\n',
                                 '        inDifficulty = CourseInDifficulty[course];\n'
                                 '        DEBUG_PRINT("course %d\\n", inDifficulty != 0);\n')],
 'cscc_v1: after inDiff d/2': [('        inDifficulty = CourseInDifficulty[course];\n',
                                '        inDifficulty = CourseInDifficulty[course];\n'
                                '        DEBUG_PRINT("course %d\\n", inDifficulty / 2);\n')],
 'cscc_v1: after inDiff mode': [('        inDifficulty = CourseInDifficulty[course];\n',
                                 '        inDifficulty = CourseInDifficulty[course];\n'
                                 '        DEBUG_PRINT("course %d\\n", CourseInMode[course]);\n')],
 'cscc_v1: after inDiff raced': [('        inDifficulty = CourseInDifficulty[course];\n',
                                  '        inDifficulty = CourseInDifficulty[course];\n'
                                  '        DEBUG_PRINT("course %d\\n", state->champCourseRaced[course]);\n')],
 'cscc_v1: after inDiff sel': [('        inDifficulty = CourseInDifficulty[course];\n',
                                '        inDifficulty = CourseInDifficulty[course];\n'
                                '        DEBUG_PRINT("course %d\\n", state->courseSelection);\n')],
 'cscc_v1: after inDiff sel/2': [('        inDifficulty = CourseInDifficulty[course];\n',
                                  '        inDifficulty = CourseInDifficulty[course];\n'
                                  '        DEBUG_PRINT("course %d\\n", state->courseSelection / 2);\n')],
 'cscc_v1: after inDiff start': [('        inDifficulty = CourseInDifficulty[course];\n',
                                  '        inDifficulty = CourseInDifficulty[course];\n'
                                  '        DEBUG_PRINT("course %d\\n", start);\n')],
 'cscc_v1: after inDiff tries': [('        inDifficulty = CourseInDifficulty[course];\n',
                                  '        inDifficulty = CourseInDifficulty[course];\n'
                                  '        DEBUG_PRINT("course %d\\n", tries);\n')],
 'cscc_v1: after inDiff tries/2': [('        inDifficulty = CourseInDifficulty[course];\n',
                                    '        inDifficulty = CourseInDifficulty[course];\n'
                                    '        DEBUG_PRINT("course %d\\n", tries / 2);\n')],
 'cscc_v1: before tries (int)c+1': [('        tries++;\n',
                                     '        DEBUG_PRINT("course %d\\n", (int)course + 1);\n        tries++;\n')],
 'cscc_v1: before tries 8-c': [('        tries++;\n',
                                '        DEBUG_PRINT("course %d\\n", 8 - course);\n        tries++;\n')],
 'cscc_v1: before tries c': [('        tries++;\n',
                              '        DEBUG_PRINT("course %d\\n", course);\n        tries++;\n')],
 'cscc_v1: before tries c!=0': [('        tries++;\n',
                                 '        DEBUG_PRINT("course %d\\n", course != 0);\n        tries++;\n')],
 'cscc_v1: before tries c+1': [('        tries++;\n',
                                '        DEBUG_PRINT("course %d\\n", course + 1);\n        tries++;\n')],
 'cscc_v1: before tries c,d': [('        tries++;\n',
                                '        DEBUG_PRINT("course %d\\n", course, inDifficulty);\n        tries++;\n')],
 'cscc_v1: before tries c/2': [('        tries++;\n',
                                '        DEBUG_PRINT("course %d\\n", course / 2);\n        tries++;\n')],
 'cscc_v1: before tries c>>1': [('        tries++;\n',
                                 '        DEBUG_PRINT("course %d\\n", course >> 1);\n        tries++;\n')],
 'cscc_v1: before tries d': [('        tries++;\n',
                              '        DEBUG_PRINT("course %d\\n", inDifficulty);\n        tries++;\n')],
 'cscc_v1: before tries d!=0': [('        tries++;\n',
                                 '        DEBUG_PRINT("course %d\\n", inDifficulty != 0);\n        tries++;\n')],
 'cscc_v1: before tries d/2': [('        tries++;\n',
                                '        DEBUG_PRINT("course %d\\n", inDifficulty / 2);\n        tries++;\n')],
 'cscc_v1: before tries mode': [('        tries++;\n',
                                 '        DEBUG_PRINT("course %d\\n", CourseInMode[course]);\n        tries++;\n')],
 'cscc_v1: before tries raced': [('        tries++;\n',
                                  '        DEBUG_PRINT("course %d\\n", state->champCourseRaced[course]);\n'
                                  '        tries++;\n')],
 'cscc_v1: before tries sel': [('        tries++;\n',
                                '        DEBUG_PRINT("course %d\\n", state->courseSelection);\n        tries++;\n')],
 'cscc_v1: before tries sel/2': [('        tries++;\n',
                                  '        DEBUG_PRINT("course %d\\n", state->courseSelection / 2);\n'
                                  '        tries++;\n')],
 'cscc_v1: before tries start': [('        tries++;\n',
                                  '        DEBUG_PRINT("course %d\\n", start);\n        tries++;\n')],
 'cscc_v1: before tries tries': [('        tries++;\n',
                                  '        DEBUG_PRINT("course %d\\n", tries);\n        tries++;\n')],
 'cscc_v1: before tries tries/2': [('        tries++;\n',
                                    '        DEBUG_PRINT("course %d\\n", tries / 2);\n        tries++;\n')],
 'cscc_v2: int x=c%2 if afterC': [('    s32 tries;\n', '    s32 tries;\n    int x;\n'),
                                  ('        course = CourseMenuOrder[state->courseSelection];\n',
                                   '        course = CourseMenuOrder[state->courseSelection];\n'
                                   '        x = course % 2;\n'
                                   '        if (x == 0) {\n'
                                   '        }\n')],
 'cscc_v2: int x=c%2 if afterD': [('    s32 tries;\n', '    s32 tries;\n    int x;\n'),
                                  ('        inDifficulty = CourseInDifficulty[course];\n',
                                   '        inDifficulty = CourseInDifficulty[course];\n'
                                   '        x = course % 2;\n'
                                   '        if (x == 0) {\n'
                                   '        }\n')],
 'cscc_v2: int x=c%2 print afterC': [('    s32 tries;\n', '    s32 tries;\n    int x;\n'),
                                     ('        course = CourseMenuOrder[state->courseSelection];\n',
                                      '        course = CourseMenuOrder[state->courseSelection];\n'
                                      '        x = course % 2;\n'
                                      '        DEBUG_PRINT("%d\\n", x);\n')],
 'cscc_v2: int x=c%2 print afterD': [('    s32 tries;\n', '    s32 tries;\n    int x;\n'),
                                     ('        inDifficulty = CourseInDifficulty[course];\n',
                                      '        inDifficulty = CourseInDifficulty[course];\n'
                                      '        x = course % 2;\n'
                                      '        DEBUG_PRINT("%d\\n", x);\n')],
 'cscc_v2: int x=c/2 if afterC': [('    s32 tries;\n', '    s32 tries;\n    int x;\n'),
                                  ('        course = CourseMenuOrder[state->courseSelection];\n',
                                   '        course = CourseMenuOrder[state->courseSelection];\n'
                                   '        x = course / 2;\n'
                                   '        if (x == 0) {\n'
                                   '        }\n')],
 'cscc_v2: int x=c/2 if afterD': [('    s32 tries;\n', '    s32 tries;\n    int x;\n'),
                                  ('        inDifficulty = CourseInDifficulty[course];\n',
                                   '        inDifficulty = CourseInDifficulty[course];\n'
                                   '        x = course / 2;\n'
                                   '        if (x == 0) {\n'
                                   '        }\n')],
 'cscc_v2: int x=c/2 print afterC': [('    s32 tries;\n', '    s32 tries;\n    int x;\n'),
                                     ('        course = CourseMenuOrder[state->courseSelection];\n',
                                      '        course = CourseMenuOrder[state->courseSelection];\n'
                                      '        x = course / 2;\n'
                                      '        DEBUG_PRINT("%d\\n", x);\n')],
 'cscc_v2: int x=c/2 print afterD': [('    s32 tries;\n', '    s32 tries;\n    int x;\n'),
                                     ('        inDifficulty = CourseInDifficulty[course];\n',
                                      '        inDifficulty = CourseInDifficulty[course];\n'
                                      '        x = course / 2;\n'
                                      '        DEBUG_PRINT("%d\\n", x);\n')],
 'cscc_v2: int x=c>>1 if afterC': [('    s32 tries;\n', '    s32 tries;\n    int x;\n'),
                                   ('        course = CourseMenuOrder[state->courseSelection];\n',
                                    '        course = CourseMenuOrder[state->courseSelection];\n'
                                    '        x = course >> 1;\n'
                                    '        if (x == 0) {\n'
                                    '        }\n')],
 'cscc_v2: int x=c>>1 if afterD': [('    s32 tries;\n', '    s32 tries;\n    int x;\n'),
                                   ('        inDifficulty = CourseInDifficulty[course];\n',
                                    '        inDifficulty = CourseInDifficulty[course];\n'
                                    '        x = course >> 1;\n'
                                    '        if (x == 0) {\n'
                                    '        }\n')],
 'cscc_v2: int x=c>>1 print afterC': [('    s32 tries;\n', '    s32 tries;\n    int x;\n'),
                                      ('        course = CourseMenuOrder[state->courseSelection];\n',
                                       '        course = CourseMenuOrder[state->courseSelection];\n'
                                       '        x = course >> 1;\n'
                                       '        DEBUG_PRINT("%d\\n", x);\n')],
 'cscc_v2: int x=c>>1 print afterD': [('    s32 tries;\n', '    s32 tries;\n    int x;\n'),
                                      ('        inDifficulty = CourseInDifficulty[course];\n',
                                       '        inDifficulty = CourseInDifficulty[course];\n'
                                       '        x = course >> 1;\n'
                                       '        DEBUG_PRINT("%d\\n", x);\n')],
 'cscc_v2: int x=d/2 if afterC': [('    s32 tries;\n', '    s32 tries;\n    int x;\n'),
                                  ('        course = CourseMenuOrder[state->courseSelection];\n',
                                   '        course = CourseMenuOrder[state->courseSelection];\n'
                                   '        x = inDifficulty / 2;\n'
                                   '        if (x == 0) {\n'
                                   '        }\n')],
 'cscc_v2: int x=d/2 if afterD': [('    s32 tries;\n', '    s32 tries;\n    int x;\n'),
                                  ('        inDifficulty = CourseInDifficulty[course];\n',
                                   '        inDifficulty = CourseInDifficulty[course];\n'
                                   '        x = inDifficulty / 2;\n'
                                   '        if (x == 0) {\n'
                                   '        }\n')],
 'cscc_v2: int x=d/2 print afterC': [('    s32 tries;\n', '    s32 tries;\n    int x;\n'),
                                     ('        course = CourseMenuOrder[state->courseSelection];\n',
                                      '        course = CourseMenuOrder[state->courseSelection];\n'
                                      '        x = inDifficulty / 2;\n'
                                      '        DEBUG_PRINT("%d\\n", x);\n')],
 'cscc_v2: int x=d/2 print afterD': [('    s32 tries;\n', '    s32 tries;\n    int x;\n'),
                                     ('        inDifficulty = CourseInDifficulty[course];\n',
                                      '        inDifficulty = CourseInDifficulty[course];\n'
                                      '        x = inDifficulty / 2;\n'
                                      '        DEBUG_PRINT("%d\\n", x);\n')],
 'cscc_v2: int x=sel/2 if afterC': [('    s32 tries;\n', '    s32 tries;\n    int x;\n'),
                                    ('        course = CourseMenuOrder[state->courseSelection];\n',
                                     '        course = CourseMenuOrder[state->courseSelection];\n'
                                     '        x = state->courseSelection / 2;\n'
                                     '        if (x == 0) {\n'
                                     '        }\n')],
 'cscc_v2: int x=sel/2 if afterD': [('    s32 tries;\n', '    s32 tries;\n    int x;\n'),
                                    ('        inDifficulty = CourseInDifficulty[course];\n',
                                     '        inDifficulty = CourseInDifficulty[course];\n'
                                     '        x = state->courseSelection / 2;\n'
                                     '        if (x == 0) {\n'
                                     '        }\n')],
 'cscc_v2: int x=sel/2 print afterC': [('    s32 tries;\n', '    s32 tries;\n    int x;\n'),
                                       ('        course = CourseMenuOrder[state->courseSelection];\n',
                                        '        course = CourseMenuOrder[state->courseSelection];\n'
                                        '        x = state->courseSelection / 2;\n'
                                        '        DEBUG_PRINT("%d\\n", x);\n')],
 'cscc_v2: int x=sel/2 print afterD': [('    s32 tries;\n', '    s32 tries;\n    int x;\n'),
                                       ('        inDifficulty = CourseInDifficulty[course];\n',
                                        '        inDifficulty = CourseInDifficulty[course];\n'
                                        '        x = state->courseSelection / 2;\n'
                                        '        DEBUG_PRINT("%d\\n", x);\n')],
 'cscc_v2: s16 x=c%2 if afterC': [('    s32 tries;\n', '    s32 tries;\n    s16 x;\n'),
                                  ('        course = CourseMenuOrder[state->courseSelection];\n',
                                   '        course = CourseMenuOrder[state->courseSelection];\n'
                                   '        x = course % 2;\n'
                                   '        if (x == 0) {\n'
                                   '        }\n')],
 'cscc_v2: s16 x=c%2 if afterD': [('    s32 tries;\n', '    s32 tries;\n    s16 x;\n'),
                                  ('        inDifficulty = CourseInDifficulty[course];\n',
                                   '        inDifficulty = CourseInDifficulty[course];\n'
                                   '        x = course % 2;\n'
                                   '        if (x == 0) {\n'
                                   '        }\n')],
 'cscc_v2: s16 x=c%2 print afterC': [('    s32 tries;\n', '    s32 tries;\n    s16 x;\n'),
                                     ('        course = CourseMenuOrder[state->courseSelection];\n',
                                      '        course = CourseMenuOrder[state->courseSelection];\n'
                                      '        x = course % 2;\n'
                                      '        DEBUG_PRINT("%d\\n", x);\n')],
 'cscc_v2: s16 x=c%2 print afterD': [('    s32 tries;\n', '    s32 tries;\n    s16 x;\n'),
                                     ('        inDifficulty = CourseInDifficulty[course];\n',
                                      '        inDifficulty = CourseInDifficulty[course];\n'
                                      '        x = course % 2;\n'
                                      '        DEBUG_PRINT("%d\\n", x);\n')],
 'cscc_v2: s16 x=c/2 if afterC': [('    s32 tries;\n', '    s32 tries;\n    s16 x;\n'),
                                  ('        course = CourseMenuOrder[state->courseSelection];\n',
                                   '        course = CourseMenuOrder[state->courseSelection];\n'
                                   '        x = course / 2;\n'
                                   '        if (x == 0) {\n'
                                   '        }\n')],
 'cscc_v2: s16 x=c/2 if afterD': [('    s32 tries;\n', '    s32 tries;\n    s16 x;\n'),
                                  ('        inDifficulty = CourseInDifficulty[course];\n',
                                   '        inDifficulty = CourseInDifficulty[course];\n'
                                   '        x = course / 2;\n'
                                   '        if (x == 0) {\n'
                                   '        }\n')],
 'cscc_v2: s16 x=c/2 print afterC': [('    s32 tries;\n', '    s32 tries;\n    s16 x;\n'),
                                     ('        course = CourseMenuOrder[state->courseSelection];\n',
                                      '        course = CourseMenuOrder[state->courseSelection];\n'
                                      '        x = course / 2;\n'
                                      '        DEBUG_PRINT("%d\\n", x);\n')],
 'cscc_v2: s16 x=c/2 print afterD': [('    s32 tries;\n', '    s32 tries;\n    s16 x;\n'),
                                     ('        inDifficulty = CourseInDifficulty[course];\n',
                                      '        inDifficulty = CourseInDifficulty[course];\n'
                                      '        x = course / 2;\n'
                                      '        DEBUG_PRINT("%d\\n", x);\n')],
 'cscc_v2: s16 x=c>>1 if afterC': [('    s32 tries;\n', '    s32 tries;\n    s16 x;\n'),
                                   ('        course = CourseMenuOrder[state->courseSelection];\n',
                                    '        course = CourseMenuOrder[state->courseSelection];\n'
                                    '        x = course >> 1;\n'
                                    '        if (x == 0) {\n'
                                    '        }\n')],
 'cscc_v2: s16 x=c>>1 if afterD': [('    s32 tries;\n', '    s32 tries;\n    s16 x;\n'),
                                   ('        inDifficulty = CourseInDifficulty[course];\n',
                                    '        inDifficulty = CourseInDifficulty[course];\n'
                                    '        x = course >> 1;\n'
                                    '        if (x == 0) {\n'
                                    '        }\n')],
 'cscc_v2: s16 x=c>>1 print afterC': [('    s32 tries;\n', '    s32 tries;\n    s16 x;\n'),
                                      ('        course = CourseMenuOrder[state->courseSelection];\n',
                                       '        course = CourseMenuOrder[state->courseSelection];\n'
                                       '        x = course >> 1;\n'
                                       '        DEBUG_PRINT("%d\\n", x);\n')],
 'cscc_v2: s16 x=c>>1 print afterD': [('    s32 tries;\n', '    s32 tries;\n    s16 x;\n'),
                                      ('        inDifficulty = CourseInDifficulty[course];\n',
                                       '        inDifficulty = CourseInDifficulty[course];\n'
                                       '        x = course >> 1;\n'
                                       '        DEBUG_PRINT("%d\\n", x);\n')],
 'cscc_v2: s16 x=d/2 if afterC': [('    s32 tries;\n', '    s32 tries;\n    s16 x;\n'),
                                  ('        course = CourseMenuOrder[state->courseSelection];\n',
                                   '        course = CourseMenuOrder[state->courseSelection];\n'
                                   '        x = inDifficulty / 2;\n'
                                   '        if (x == 0) {\n'
                                   '        }\n')],
 'cscc_v2: s16 x=d/2 if afterD': [('    s32 tries;\n', '    s32 tries;\n    s16 x;\n'),
                                  ('        inDifficulty = CourseInDifficulty[course];\n',
                                   '        inDifficulty = CourseInDifficulty[course];\n'
                                   '        x = inDifficulty / 2;\n'
                                   '        if (x == 0) {\n'
                                   '        }\n')],
 'cscc_v2: s16 x=d/2 print afterC': [('    s32 tries;\n', '    s32 tries;\n    s16 x;\n'),
                                     ('        course = CourseMenuOrder[state->courseSelection];\n',
                                      '        course = CourseMenuOrder[state->courseSelection];\n'
                                      '        x = inDifficulty / 2;\n'
                                      '        DEBUG_PRINT("%d\\n", x);\n')],
 'cscc_v2: s16 x=d/2 print afterD': [('    s32 tries;\n', '    s32 tries;\n    s16 x;\n'),
                                     ('        inDifficulty = CourseInDifficulty[course];\n',
                                      '        inDifficulty = CourseInDifficulty[course];\n'
                                      '        x = inDifficulty / 2;\n'
                                      '        DEBUG_PRINT("%d\\n", x);\n')],
 'cscc_v2: s16 x=sel/2 if afterC': [('    s32 tries;\n', '    s32 tries;\n    s16 x;\n'),
                                    ('        course = CourseMenuOrder[state->courseSelection];\n',
                                     '        course = CourseMenuOrder[state->courseSelection];\n'
                                     '        x = state->courseSelection / 2;\n'
                                     '        if (x == 0) {\n'
                                     '        }\n')],
 'cscc_v2: s16 x=sel/2 if afterD': [('    s32 tries;\n', '    s32 tries;\n    s16 x;\n'),
                                    ('        inDifficulty = CourseInDifficulty[course];\n',
                                     '        inDifficulty = CourseInDifficulty[course];\n'
                                     '        x = state->courseSelection / 2;\n'
                                     '        if (x == 0) {\n'
                                     '        }\n')],
 'cscc_v2: s16 x=sel/2 print afterC': [('    s32 tries;\n', '    s32 tries;\n    s16 x;\n'),
                                       ('        course = CourseMenuOrder[state->courseSelection];\n',
                                        '        course = CourseMenuOrder[state->courseSelection];\n'
                                        '        x = state->courseSelection / 2;\n'
                                        '        DEBUG_PRINT("%d\\n", x);\n')],
 'cscc_v2: s16 x=sel/2 print afterD': [('    s32 tries;\n', '    s32 tries;\n    s16 x;\n'),
                                       ('        inDifficulty = CourseInDifficulty[course];\n',
                                        '        inDifficulty = CourseInDifficulty[course];\n'
                                        '        x = state->courseSelection / 2;\n'
                                        '        DEBUG_PRINT("%d\\n", x);\n')],
 'cscc_v2: s32 x=c%2 if afterC': [('    s32 tries;\n', '    s32 tries;\n    s32 x;\n'),
                                  ('        course = CourseMenuOrder[state->courseSelection];\n',
                                   '        course = CourseMenuOrder[state->courseSelection];\n'
                                   '        x = course % 2;\n'
                                   '        if (x == 0) {\n'
                                   '        }\n')],
 'cscc_v2: s32 x=c%2 if afterD': [('    s32 tries;\n', '    s32 tries;\n    s32 x;\n'),
                                  ('        inDifficulty = CourseInDifficulty[course];\n',
                                   '        inDifficulty = CourseInDifficulty[course];\n'
                                   '        x = course % 2;\n'
                                   '        if (x == 0) {\n'
                                   '        }\n')],
 'cscc_v2: s32 x=c%2 print afterC': [('    s32 tries;\n', '    s32 tries;\n    s32 x;\n'),
                                     ('        course = CourseMenuOrder[state->courseSelection];\n',
                                      '        course = CourseMenuOrder[state->courseSelection];\n'
                                      '        x = course % 2;\n'
                                      '        DEBUG_PRINT("%d\\n", x);\n')],
 'cscc_v2: s32 x=c%2 print afterD': [('    s32 tries;\n', '    s32 tries;\n    s32 x;\n'),
                                     ('        inDifficulty = CourseInDifficulty[course];\n',
                                      '        inDifficulty = CourseInDifficulty[course];\n'
                                      '        x = course % 2;\n'
                                      '        DEBUG_PRINT("%d\\n", x);\n')],
 'cscc_v2: s32 x=c/2 if afterC': [('    s32 tries;\n', '    s32 tries;\n    s32 x;\n'),
                                  ('        course = CourseMenuOrder[state->courseSelection];\n',
                                   '        course = CourseMenuOrder[state->courseSelection];\n'
                                   '        x = course / 2;\n'
                                   '        if (x == 0) {\n'
                                   '        }\n')],
 'cscc_v2: s32 x=c/2 if afterD': [('    s32 tries;\n', '    s32 tries;\n    s32 x;\n'),
                                  ('        inDifficulty = CourseInDifficulty[course];\n',
                                   '        inDifficulty = CourseInDifficulty[course];\n'
                                   '        x = course / 2;\n'
                                   '        if (x == 0) {\n'
                                   '        }\n')],
 'cscc_v2: s32 x=c/2 print afterC': [('    s32 tries;\n', '    s32 tries;\n    s32 x;\n'),
                                     ('        course = CourseMenuOrder[state->courseSelection];\n',
                                      '        course = CourseMenuOrder[state->courseSelection];\n'
                                      '        x = course / 2;\n'
                                      '        DEBUG_PRINT("%d\\n", x);\n')],
 'cscc_v2: s32 x=c/2 print afterD': [('    s32 tries;\n', '    s32 tries;\n    s32 x;\n'),
                                     ('        inDifficulty = CourseInDifficulty[course];\n',
                                      '        inDifficulty = CourseInDifficulty[course];\n'
                                      '        x = course / 2;\n'
                                      '        DEBUG_PRINT("%d\\n", x);\n')],
 'cscc_v2: s32 x=c>>1 if afterC': [('    s32 tries;\n', '    s32 tries;\n    s32 x;\n'),
                                   ('        course = CourseMenuOrder[state->courseSelection];\n',
                                    '        course = CourseMenuOrder[state->courseSelection];\n'
                                    '        x = course >> 1;\n'
                                    '        if (x == 0) {\n'
                                    '        }\n')],
 'cscc_v2: s32 x=c>>1 if afterD': [('    s32 tries;\n', '    s32 tries;\n    s32 x;\n'),
                                   ('        inDifficulty = CourseInDifficulty[course];\n',
                                    '        inDifficulty = CourseInDifficulty[course];\n'
                                    '        x = course >> 1;\n'
                                    '        if (x == 0) {\n'
                                    '        }\n')],
 'cscc_v2: s32 x=c>>1 print afterC': [('    s32 tries;\n', '    s32 tries;\n    s32 x;\n'),
                                      ('        course = CourseMenuOrder[state->courseSelection];\n',
                                       '        course = CourseMenuOrder[state->courseSelection];\n'
                                       '        x = course >> 1;\n'
                                       '        DEBUG_PRINT("%d\\n", x);\n')],
 'cscc_v2: s32 x=c>>1 print afterD': [('    s32 tries;\n', '    s32 tries;\n    s32 x;\n'),
                                      ('        inDifficulty = CourseInDifficulty[course];\n',
                                       '        inDifficulty = CourseInDifficulty[course];\n'
                                       '        x = course >> 1;\n'
                                       '        DEBUG_PRINT("%d\\n", x);\n')],
 'cscc_v2: s32 x=d/2 if afterC': [('    s32 tries;\n', '    s32 tries;\n    s32 x;\n'),
                                  ('        course = CourseMenuOrder[state->courseSelection];\n',
                                   '        course = CourseMenuOrder[state->courseSelection];\n'
                                   '        x = inDifficulty / 2;\n'
                                   '        if (x == 0) {\n'
                                   '        }\n')],
 'cscc_v2: s32 x=d/2 if afterD': [('    s32 tries;\n', '    s32 tries;\n    s32 x;\n'),
                                  ('        inDifficulty = CourseInDifficulty[course];\n',
                                   '        inDifficulty = CourseInDifficulty[course];\n'
                                   '        x = inDifficulty / 2;\n'
                                   '        if (x == 0) {\n'
                                   '        }\n')],
 'cscc_v2: s32 x=d/2 print afterC': [('    s32 tries;\n', '    s32 tries;\n    s32 x;\n'),
                                     ('        course = CourseMenuOrder[state->courseSelection];\n',
                                      '        course = CourseMenuOrder[state->courseSelection];\n'
                                      '        x = inDifficulty / 2;\n'
                                      '        DEBUG_PRINT("%d\\n", x);\n')],
 'cscc_v2: s32 x=d/2 print afterD': [('    s32 tries;\n', '    s32 tries;\n    s32 x;\n'),
                                     ('        inDifficulty = CourseInDifficulty[course];\n',
                                      '        inDifficulty = CourseInDifficulty[course];\n'
                                      '        x = inDifficulty / 2;\n'
                                      '        DEBUG_PRINT("%d\\n", x);\n')],
 'cscc_v2: s32 x=sel/2 if afterC': [('    s32 tries;\n', '    s32 tries;\n    s32 x;\n'),
                                    ('        course = CourseMenuOrder[state->courseSelection];\n',
                                     '        course = CourseMenuOrder[state->courseSelection];\n'
                                     '        x = state->courseSelection / 2;\n'
                                     '        if (x == 0) {\n'
                                     '        }\n')],
 'cscc_v2: s32 x=sel/2 if afterD': [('    s32 tries;\n', '    s32 tries;\n    s32 x;\n'),
                                    ('        inDifficulty = CourseInDifficulty[course];\n',
                                     '        inDifficulty = CourseInDifficulty[course];\n'
                                     '        x = state->courseSelection / 2;\n'
                                     '        if (x == 0) {\n'
                                     '        }\n')],
 'cscc_v2: s32 x=sel/2 print afterC': [('    s32 tries;\n', '    s32 tries;\n    s32 x;\n'),
                                       ('        course = CourseMenuOrder[state->courseSelection];\n',
                                        '        course = CourseMenuOrder[state->courseSelection];\n'
                                        '        x = state->courseSelection / 2;\n'
                                        '        DEBUG_PRINT("%d\\n", x);\n')],
 'cscc_v2: s32 x=sel/2 print afterD': [('    s32 tries;\n', '    s32 tries;\n    s32 x;\n'),
                                       ('        inDifficulty = CourseInDifficulty[course];\n',
                                        '        inDifficulty = CourseInDifficulty[course];\n'
                                        '        x = state->courseSelection / 2;\n'
                                        '        DEBUG_PRINT("%d\\n", x);\n')],
 'cscc_v3: c<0 | (s32)c/4': [('        course = CourseMenuOrder[state->courseSelection];\n',
                              '        course = CourseMenuOrder[state->courseSelection];\n'
                              '        if (course < 0) {\n'
                              '        }\n'
                              '        DEBUG_PRINT("course %d", course / 4);\n')],
 'cscc_v3: c<0 | (s32)c/4 printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                         '        course = CourseMenuOrder[state->courseSelection];\n'
                                         '        DEBUG_PRINT("course %d", course / 4);\n'
                                         '        if (course < 0) {\n'
                                         '        }\n')],
 'cscc_v3: c<0 | 8-c': [('        course = CourseMenuOrder[state->courseSelection];\n',
                         '        course = CourseMenuOrder[state->courseSelection];\n'
                         '        if (course < 0) {\n'
                         '        }\n'
                         '        DEBUG_PRINT("course %d", 8 - course);\n')],
 'cscc_v3: c<0 | 8-c printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                    '        course = CourseMenuOrder[state->courseSelection];\n'
                                    '        DEBUG_PRINT("course %d", 8 - course);\n'
                                    '        if (course < 0) {\n'
                                    '        }\n')],
 'cscc_v3: c<0 | 9-c': [('        course = CourseMenuOrder[state->courseSelection];\n',
                         '        course = CourseMenuOrder[state->courseSelection];\n'
                         '        if (course < 0) {\n'
                         '        }\n'
                         '        DEBUG_PRINT("course %d", 9 - course);\n')],
 'cscc_v3: c<0 | 9-c printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                    '        course = CourseMenuOrder[state->courseSelection];\n'
                                    '        DEBUG_PRINT("course %d", 9 - course);\n'
                                    '        if (course < 0) {\n'
                                    '        }\n')],
 'cscc_v3: c<0 | c': [('        course = CourseMenuOrder[state->courseSelection];\n',
                       '        course = CourseMenuOrder[state->courseSelection];\n'
                       '        if (course < 0) {\n'
                       '        }\n'
                       '        DEBUG_PRINT("course %d", course);\n')],
 'cscc_v3: c<0 | c printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                  '        course = CourseMenuOrder[state->courseSelection];\n'
                                  '        DEBUG_PRINT("course %d", course);\n'
                                  '        if (course < 0) {\n'
                                  '        }\n')],
 'cscc_v3: c<0 | c%2': [('        course = CourseMenuOrder[state->courseSelection];\n',
                         '        course = CourseMenuOrder[state->courseSelection];\n'
                         '        if (course < 0) {\n'
                         '        }\n'
                         '        DEBUG_PRINT("course %d", course % 2);\n')],
 'cscc_v3: c<0 | c%2 printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                    '        course = CourseMenuOrder[state->courseSelection];\n'
                                    '        DEBUG_PRINT("course %d", course % 2);\n'
                                    '        if (course < 0) {\n'
                                    '        }\n')],
 'cscc_v3: c<0 | c-1': [('        course = CourseMenuOrder[state->courseSelection];\n',
                         '        course = CourseMenuOrder[state->courseSelection];\n'
                         '        if (course < 0) {\n'
                         '        }\n'
                         '        DEBUG_PRINT("course %d", course - 1);\n')],
 'cscc_v3: c<0 | c-1 printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                    '        course = CourseMenuOrder[state->courseSelection];\n'
                                    '        DEBUG_PRINT("course %d", course - 1);\n'
                                    '        if (course < 0) {\n'
                                    '        }\n')],
 'cscc_v3: c<0 | c/2': [('        course = CourseMenuOrder[state->courseSelection];\n',
                         '        course = CourseMenuOrder[state->courseSelection];\n'
                         '        if (course < 0) {\n'
                         '        }\n'
                         '        DEBUG_PRINT("course %d", course / 2);\n')],
 'cscc_v3: c<0 | c/2 int': [('        course = CourseMenuOrder[state->courseSelection];\n',
                             '        course = CourseMenuOrder[state->courseSelection];\n'
                             '        if (course < 0) {\n'
                             '        }\n'
                             '        DEBUG_PRINT("course %d", (int)course / 2);\n')],
 'cscc_v3: c<0 | c/2 int printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                        '        course = CourseMenuOrder[state->courseSelection];\n'
                                        '        DEBUG_PRINT("course %d", (int)course / 2);\n'
                                        '        if (course < 0) {\n'
                                        '        }\n')],
 'cscc_v3: c<0 | c/2 printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                    '        course = CourseMenuOrder[state->courseSelection];\n'
                                    '        DEBUG_PRINT("course %d", course / 2);\n'
                                    '        if (course < 0) {\n'
                                    '        }\n')],
 'cscc_v3: c<0 | c>>1': [('        course = CourseMenuOrder[state->courseSelection];\n',
                          '        course = CourseMenuOrder[state->courseSelection];\n'
                          '        if (course < 0) {\n'
                          '        }\n'
                          '        DEBUG_PRINT("course %d", course >> 1);\n')],
 'cscc_v3: c<0 | c>>1 printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                     '        course = CourseMenuOrder[state->courseSelection];\n'
                                     '        DEBUG_PRINT("course %d", course >> 1);\n'
                                     '        if (course < 0) {\n'
                                     '        }\n')],
 'cscc_v3: c<0||c>9 | (s32)c/4': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                   '        course = CourseMenuOrder[state->courseSelection];\n'
                                   '        if (course < 0 || course > 9) {\n'
                                   '        }\n'
                                   '        DEBUG_PRINT("course %d", course / 4);\n')],
 'cscc_v3: c<0||c>9 | (s32)c/4 printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                              '        course = CourseMenuOrder[state->courseSelection];\n'
                                              '        DEBUG_PRINT("course %d", course / 4);\n'
                                              '        if (course < 0 || course > 9) {\n'
                                              '        }\n')],
 'cscc_v3: c<0||c>9 | c': [('        course = CourseMenuOrder[state->courseSelection];\n',
                            '        course = CourseMenuOrder[state->courseSelection];\n'
                            '        if (course < 0 || course > 9) {\n'
                            '        }\n'
                            '        DEBUG_PRINT("course %d", course);\n')],
 'cscc_v3: c<0||c>9 | c printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                       '        course = CourseMenuOrder[state->courseSelection];\n'
                                       '        DEBUG_PRINT("course %d", course);\n'
                                       '        if (course < 0 || course > 9) {\n'
                                       '        }\n')],
 'cscc_v3: c<0||c>9 | c%2': [('        course = CourseMenuOrder[state->courseSelection];\n',
                              '        course = CourseMenuOrder[state->courseSelection];\n'
                              '        if (course < 0 || course > 9) {\n'
                              '        }\n'
                              '        DEBUG_PRINT("course %d", course % 2);\n')],
 'cscc_v3: c<0||c>9 | c%2 printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                         '        course = CourseMenuOrder[state->courseSelection];\n'
                                         '        DEBUG_PRINT("course %d", course % 2);\n'
                                         '        if (course < 0 || course > 9) {\n'
                                         '        }\n')],
 'cscc_v3: c<0||c>9 | c-1': [('        course = CourseMenuOrder[state->courseSelection];\n',
                              '        course = CourseMenuOrder[state->courseSelection];\n'
                              '        if (course < 0 || course > 9) {\n'
                              '        }\n'
                              '        DEBUG_PRINT("course %d", course - 1);\n')],
 'cscc_v3: c<0||c>9 | c-1 printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                         '        course = CourseMenuOrder[state->courseSelection];\n'
                                         '        DEBUG_PRINT("course %d", course - 1);\n'
                                         '        if (course < 0 || course > 9) {\n'
                                         '        }\n')],
 'cscc_v3: c<0||c>9 | c/2': [('        course = CourseMenuOrder[state->courseSelection];\n',
                              '        course = CourseMenuOrder[state->courseSelection];\n'
                              '        if (course < 0 || course > 9) {\n'
                              '        }\n'
                              '        DEBUG_PRINT("course %d", course / 2);\n')],
 'cscc_v3: c<0||c>9 | c/2 int': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                  '        course = CourseMenuOrder[state->courseSelection];\n'
                                  '        if (course < 0 || course > 9) {\n'
                                  '        }\n'
                                  '        DEBUG_PRINT("course %d", (int)course / 2);\n')],
 'cscc_v3: c<0||c>9 | c/2 int printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                             '        course = CourseMenuOrder[state->courseSelection];\n'
                                             '        DEBUG_PRINT("course %d", (int)course / 2);\n'
                                             '        if (course < 0 || course > 9) {\n'
                                             '        }\n')],
 'cscc_v3: c<0||c>9 | c/2 printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                         '        course = CourseMenuOrder[state->courseSelection];\n'
                                         '        DEBUG_PRINT("course %d", course / 2);\n'
                                         '        if (course < 0 || course > 9) {\n'
                                         '        }\n')],
 'cscc_v3: c<0||c>=10 print inside | (s32)c/4': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                                  '        course = CourseMenuOrder[state->courseSelection];\n'
                                                  '        if (course < 0 || course >= 10) {\n'
                                                  '            DEBUG_PRINT("course %d", course / 4);\n'
                                                  '        }\n')],
 'cscc_v3: c<0||c>=10 print inside | 8-c': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                             '        course = CourseMenuOrder[state->courseSelection];\n'
                                             '        if (course < 0 || course >= 10) {\n'
                                             '            DEBUG_PRINT("course %d", 8 - course);\n'
                                             '        }\n')],
 'cscc_v3: c<0||c>=10 print inside | 9-c': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                             '        course = CourseMenuOrder[state->courseSelection];\n'
                                             '        if (course < 0 || course >= 10) {\n'
                                             '            DEBUG_PRINT("course %d", 9 - course);\n'
                                             '        }\n')],
 'cscc_v3: c<0||c>=10 print inside | c': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                           '        course = CourseMenuOrder[state->courseSelection];\n'
                                           '        if (course < 0 || course >= 10) {\n'
                                           '            DEBUG_PRINT("course %d", course);\n'
                                           '        }\n')],
 'cscc_v3: c<0||c>=10 print inside | c%2': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                             '        course = CourseMenuOrder[state->courseSelection];\n'
                                             '        if (course < 0 || course >= 10) {\n'
                                             '            DEBUG_PRINT("course %d", course % 2);\n'
                                             '        }\n')],
 'cscc_v3: c<0||c>=10 print inside | c-1': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                             '        course = CourseMenuOrder[state->courseSelection];\n'
                                             '        if (course < 0 || course >= 10) {\n'
                                             '            DEBUG_PRINT("course %d", course - 1);\n'
                                             '        }\n')],
 'cscc_v3: c<0||c>=10 print inside | c/2': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                             '        course = CourseMenuOrder[state->courseSelection];\n'
                                             '        if (course < 0 || course >= 10) {\n'
                                             '            DEBUG_PRINT("course %d", course / 2);\n'
                                             '        }\n')],
 'cscc_v3: c<0||c>=10 print inside | c/2 int': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                                 '        course = CourseMenuOrder[state->courseSelection];\n'
                                                 '        if (course < 0 || course >= 10) {\n'
                                                 '            DEBUG_PRINT("course %d", (int)course / 2);\n'
                                                 '        }\n')],
 'cscc_v3: c<0||c>=10 print inside | c>>1': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                              '        course = CourseMenuOrder[state->courseSelection];\n'
                                              '        if (course < 0 || course >= 10) {\n'
                                              '            DEBUG_PRINT("course %d", course >> 1);\n'
                                              '        }\n')],
 'cscc_v3: c<0||c>=10 | (s32)c/4': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                     '        course = CourseMenuOrder[state->courseSelection];\n'
                                     '        if (course < 0 || course >= 10) {\n'
                                     '        }\n'
                                     '        DEBUG_PRINT("course %d", course / 4);\n')],
 'cscc_v3: c<0||c>=10 | (s32)c/4 printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                                '        course = CourseMenuOrder[state->courseSelection];\n'
                                                '        DEBUG_PRINT("course %d", course / 4);\n'
                                                '        if (course < 0 || course >= 10) {\n'
                                                '        }\n')],
 'cscc_v3: c<0||c>=10 | c': [('        course = CourseMenuOrder[state->courseSelection];\n',
                              '        course = CourseMenuOrder[state->courseSelection];\n'
                              '        if (course < 0 || course >= 10) {\n'
                              '        }\n'
                              '        DEBUG_PRINT("course %d", course);\n')],
 'cscc_v3: c<0||c>=10 | c printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                         '        course = CourseMenuOrder[state->courseSelection];\n'
                                         '        DEBUG_PRINT("course %d", course);\n'
                                         '        if (course < 0 || course >= 10) {\n'
                                         '        }\n')],
 'cscc_v3: c<0||c>=10 | c%2': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                '        course = CourseMenuOrder[state->courseSelection];\n'
                                '        if (course < 0 || course >= 10) {\n'
                                '        }\n'
                                '        DEBUG_PRINT("course %d", course % 2);\n')],
 'cscc_v3: c<0||c>=10 | c%2 printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                           '        course = CourseMenuOrder[state->courseSelection];\n'
                                           '        DEBUG_PRINT("course %d", course % 2);\n'
                                           '        if (course < 0 || course >= 10) {\n'
                                           '        }\n')],
 'cscc_v3: c<0||c>=10 | c-1': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                '        course = CourseMenuOrder[state->courseSelection];\n'
                                '        if (course < 0 || course >= 10) {\n'
                                '        }\n'
                                '        DEBUG_PRINT("course %d", course - 1);\n')],
 'cscc_v3: c<0||c>=10 | c-1 printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                           '        course = CourseMenuOrder[state->courseSelection];\n'
                                           '        DEBUG_PRINT("course %d", course - 1);\n'
                                           '        if (course < 0 || course >= 10) {\n'
                                           '        }\n')],
 'cscc_v3: c<0||c>=10 | c/2': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                '        course = CourseMenuOrder[state->courseSelection];\n'
                                '        if (course < 0 || course >= 10) {\n'
                                '        }\n'
                                '        DEBUG_PRINT("course %d", course / 2);\n')],
 'cscc_v3: c<0||c>=10 | c/2 int': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                    '        course = CourseMenuOrder[state->courseSelection];\n'
                                    '        if (course < 0 || course >= 10) {\n'
                                    '        }\n'
                                    '        DEBUG_PRINT("course %d", (int)course / 2);\n')],
 'cscc_v3: c<0||c>=10 | c/2 int printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                               '        course = CourseMenuOrder[state->courseSelection];\n'
                                               '        DEBUG_PRINT("course %d", (int)course / 2);\n'
                                               '        if (course < 0 || course >= 10) {\n'
                                               '        }\n')],
 'cscc_v3: c<0||c>=10 | c/2 printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                           '        course = CourseMenuOrder[state->courseSelection];\n'
                                           '        DEBUG_PRINT("course %d", course / 2);\n'
                                           '        if (course < 0 || course >= 10) {\n'
                                           '        }\n')],
 'cscc_v3: c<0||c>=8 | (s32)c/4': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                    '        course = CourseMenuOrder[state->courseSelection];\n'
                                    '        if (course < 0 || course >= 8) {\n'
                                    '        }\n'
                                    '        DEBUG_PRINT("course %d", course / 4);\n')],
 'cscc_v3: c<0||c>=8 | (s32)c/4 printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                               '        course = CourseMenuOrder[state->courseSelection];\n'
                                               '        DEBUG_PRINT("course %d", course / 4);\n'
                                               '        if (course < 0 || course >= 8) {\n'
                                               '        }\n')],
 'cscc_v3: c<0||c>=8 | c': [('        course = CourseMenuOrder[state->courseSelection];\n',
                             '        course = CourseMenuOrder[state->courseSelection];\n'
                             '        if (course < 0 || course >= 8) {\n'
                             '        }\n'
                             '        DEBUG_PRINT("course %d", course);\n')],
 'cscc_v3: c<0||c>=8 | c printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                        '        course = CourseMenuOrder[state->courseSelection];\n'
                                        '        DEBUG_PRINT("course %d", course);\n'
                                        '        if (course < 0 || course >= 8) {\n'
                                        '        }\n')],
 'cscc_v3: c<0||c>=8 | c%2': [('        course = CourseMenuOrder[state->courseSelection];\n',
                               '        course = CourseMenuOrder[state->courseSelection];\n'
                               '        if (course < 0 || course >= 8) {\n'
                               '        }\n'
                               '        DEBUG_PRINT("course %d", course % 2);\n')],
 'cscc_v3: c<0||c>=8 | c%2 printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                          '        course = CourseMenuOrder[state->courseSelection];\n'
                                          '        DEBUG_PRINT("course %d", course % 2);\n'
                                          '        if (course < 0 || course >= 8) {\n'
                                          '        }\n')],
 'cscc_v3: c<0||c>=8 | c-1': [('        course = CourseMenuOrder[state->courseSelection];\n',
                               '        course = CourseMenuOrder[state->courseSelection];\n'
                               '        if (course < 0 || course >= 8) {\n'
                               '        }\n'
                               '        DEBUG_PRINT("course %d", course - 1);\n')],
 'cscc_v3: c<0||c>=8 | c-1 printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                          '        course = CourseMenuOrder[state->courseSelection];\n'
                                          '        DEBUG_PRINT("course %d", course - 1);\n'
                                          '        if (course < 0 || course >= 8) {\n'
                                          '        }\n')],
 'cscc_v3: c<0||c>=8 | c/2': [('        course = CourseMenuOrder[state->courseSelection];\n',
                               '        course = CourseMenuOrder[state->courseSelection];\n'
                               '        if (course < 0 || course >= 8) {\n'
                               '        }\n'
                               '        DEBUG_PRINT("course %d", course / 2);\n')],
 'cscc_v3: c<0||c>=8 | c/2 int': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                   '        course = CourseMenuOrder[state->courseSelection];\n'
                                   '        if (course < 0 || course >= 8) {\n'
                                   '        }\n'
                                   '        DEBUG_PRINT("course %d", (int)course / 2);\n')],
 'cscc_v3: c<0||c>=8 | c/2 int printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                              '        course = CourseMenuOrder[state->courseSelection];\n'
                                              '        DEBUG_PRINT("course %d", (int)course / 2);\n'
                                              '        if (course < 0 || course >= 8) {\n'
                                              '        }\n')],
 'cscc_v3: c<0||c>=8 | c/2 printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                          '        course = CourseMenuOrder[state->courseSelection];\n'
                                          '        DEBUG_PRINT("course %d", course / 2);\n'
                                          '        if (course < 0 || course >= 8) {\n'
                                          '        }\n')],
 'cscc_v3: c<1||c>8 | (s32)c/4': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                   '        course = CourseMenuOrder[state->courseSelection];\n'
                                   '        if (course < 1 || course > 8) {\n'
                                   '        }\n'
                                   '        DEBUG_PRINT("course %d", course / 4);\n')],
 'cscc_v3: c<1||c>8 | (s32)c/4 printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                              '        course = CourseMenuOrder[state->courseSelection];\n'
                                              '        DEBUG_PRINT("course %d", course / 4);\n'
                                              '        if (course < 1 || course > 8) {\n'
                                              '        }\n')],
 'cscc_v3: c<1||c>8 | c': [('        course = CourseMenuOrder[state->courseSelection];\n',
                            '        course = CourseMenuOrder[state->courseSelection];\n'
                            '        if (course < 1 || course > 8) {\n'
                            '        }\n'
                            '        DEBUG_PRINT("course %d", course);\n')],
 'cscc_v3: c<1||c>8 | c printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                       '        course = CourseMenuOrder[state->courseSelection];\n'
                                       '        DEBUG_PRINT("course %d", course);\n'
                                       '        if (course < 1 || course > 8) {\n'
                                       '        }\n')],
 'cscc_v3: c<1||c>8 | c%2': [('        course = CourseMenuOrder[state->courseSelection];\n',
                              '        course = CourseMenuOrder[state->courseSelection];\n'
                              '        if (course < 1 || course > 8) {\n'
                              '        }\n'
                              '        DEBUG_PRINT("course %d", course % 2);\n')],
 'cscc_v3: c<1||c>8 | c%2 printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                         '        course = CourseMenuOrder[state->courseSelection];\n'
                                         '        DEBUG_PRINT("course %d", course % 2);\n'
                                         '        if (course < 1 || course > 8) {\n'
                                         '        }\n')],
 'cscc_v3: c<1||c>8 | c-1': [('        course = CourseMenuOrder[state->courseSelection];\n',
                              '        course = CourseMenuOrder[state->courseSelection];\n'
                              '        if (course < 1 || course > 8) {\n'
                              '        }\n'
                              '        DEBUG_PRINT("course %d", course - 1);\n')],
 'cscc_v3: c<1||c>8 | c-1 printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                         '        course = CourseMenuOrder[state->courseSelection];\n'
                                         '        DEBUG_PRINT("course %d", course - 1);\n'
                                         '        if (course < 1 || course > 8) {\n'
                                         '        }\n')],
 'cscc_v3: c<1||c>8 | c/2': [('        course = CourseMenuOrder[state->courseSelection];\n',
                              '        course = CourseMenuOrder[state->courseSelection];\n'
                              '        if (course < 1 || course > 8) {\n'
                              '        }\n'
                              '        DEBUG_PRINT("course %d", course / 2);\n')],
 'cscc_v3: c<1||c>8 | c/2 int': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                  '        course = CourseMenuOrder[state->courseSelection];\n'
                                  '        if (course < 1 || course > 8) {\n'
                                  '        }\n'
                                  '        DEBUG_PRINT("course %d", (int)course / 2);\n')],
 'cscc_v3: c<1||c>8 | c/2 int printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                             '        course = CourseMenuOrder[state->courseSelection];\n'
                                             '        DEBUG_PRINT("course %d", (int)course / 2);\n'
                                             '        if (course < 1 || course > 8) {\n'
                                             '        }\n')],
 'cscc_v3: c<1||c>8 | c/2 printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                         '        course = CourseMenuOrder[state->courseSelection];\n'
                                         '        DEBUG_PRINT("course %d", course / 2);\n'
                                         '        if (course < 1 || course > 8) {\n'
                                         '        }\n')],
 'cscc_v3: c>=0&&c<10 | (s32)c/4': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                     '        course = CourseMenuOrder[state->courseSelection];\n'
                                     '        if (course >= 0 && course < 10) {\n'
                                     '        }\n'
                                     '        DEBUG_PRINT("course %d", course / 4);\n')],
 'cscc_v3: c>=0&&c<10 | (s32)c/4 printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                                '        course = CourseMenuOrder[state->courseSelection];\n'
                                                '        DEBUG_PRINT("course %d", course / 4);\n'
                                                '        if (course >= 0 && course < 10) {\n'
                                                '        }\n')],
 'cscc_v3: c>=0&&c<10 | c': [('        course = CourseMenuOrder[state->courseSelection];\n',
                              '        course = CourseMenuOrder[state->courseSelection];\n'
                              '        if (course >= 0 && course < 10) {\n'
                              '        }\n'
                              '        DEBUG_PRINT("course %d", course);\n')],
 'cscc_v3: c>=0&&c<10 | c printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                         '        course = CourseMenuOrder[state->courseSelection];\n'
                                         '        DEBUG_PRINT("course %d", course);\n'
                                         '        if (course >= 0 && course < 10) {\n'
                                         '        }\n')],
 'cscc_v3: c>=0&&c<10 | c%2': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                '        course = CourseMenuOrder[state->courseSelection];\n'
                                '        if (course >= 0 && course < 10) {\n'
                                '        }\n'
                                '        DEBUG_PRINT("course %d", course % 2);\n')],
 'cscc_v3: c>=0&&c<10 | c%2 printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                           '        course = CourseMenuOrder[state->courseSelection];\n'
                                           '        DEBUG_PRINT("course %d", course % 2);\n'
                                           '        if (course >= 0 && course < 10) {\n'
                                           '        }\n')],
 'cscc_v3: c>=0&&c<10 | c-1': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                '        course = CourseMenuOrder[state->courseSelection];\n'
                                '        if (course >= 0 && course < 10) {\n'
                                '        }\n'
                                '        DEBUG_PRINT("course %d", course - 1);\n')],
 'cscc_v3: c>=0&&c<10 | c-1 printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                           '        course = CourseMenuOrder[state->courseSelection];\n'
                                           '        DEBUG_PRINT("course %d", course - 1);\n'
                                           '        if (course >= 0 && course < 10) {\n'
                                           '        }\n')],
 'cscc_v3: c>=0&&c<10 | c/2': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                '        course = CourseMenuOrder[state->courseSelection];\n'
                                '        if (course >= 0 && course < 10) {\n'
                                '        }\n'
                                '        DEBUG_PRINT("course %d", course / 2);\n')],
 'cscc_v3: c>=0&&c<10 | c/2 int': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                    '        course = CourseMenuOrder[state->courseSelection];\n'
                                    '        if (course >= 0 && course < 10) {\n'
                                    '        }\n'
                                    '        DEBUG_PRINT("course %d", (int)course / 2);\n')],
 'cscc_v3: c>=0&&c<10 | c/2 int printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                               '        course = CourseMenuOrder[state->courseSelection];\n'
                                               '        DEBUG_PRINT("course %d", (int)course / 2);\n'
                                               '        if (course >= 0 && course < 10) {\n'
                                               '        }\n')],
 'cscc_v3: c>=0&&c<10 | c/2 printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                           '        course = CourseMenuOrder[state->courseSelection];\n'
                                           '        DEBUG_PRINT("course %d", course / 2);\n'
                                           '        if (course >= 0 && course < 10) {\n'
                                           '        }\n')],
 'cscc_v3: c>=10 | (s32)c/4': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                '        course = CourseMenuOrder[state->courseSelection];\n'
                                '        if (course >= 10) {\n'
                                '        }\n'
                                '        DEBUG_PRINT("course %d", course / 4);\n')],
 'cscc_v3: c>=10 | (s32)c/4 printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                           '        course = CourseMenuOrder[state->courseSelection];\n'
                                           '        DEBUG_PRINT("course %d", course / 4);\n'
                                           '        if (course >= 10) {\n'
                                           '        }\n')],
 'cscc_v3: c>=10 | 8-c': [('        course = CourseMenuOrder[state->courseSelection];\n',
                           '        course = CourseMenuOrder[state->courseSelection];\n'
                           '        if (course >= 10) {\n'
                           '        }\n'
                           '        DEBUG_PRINT("course %d", 8 - course);\n')],
 'cscc_v3: c>=10 | 8-c printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                      '        course = CourseMenuOrder[state->courseSelection];\n'
                                      '        DEBUG_PRINT("course %d", 8 - course);\n'
                                      '        if (course >= 10) {\n'
                                      '        }\n')],
 'cscc_v3: c>=10 | 9-c': [('        course = CourseMenuOrder[state->courseSelection];\n',
                           '        course = CourseMenuOrder[state->courseSelection];\n'
                           '        if (course >= 10) {\n'
                           '        }\n'
                           '        DEBUG_PRINT("course %d", 9 - course);\n')],
 'cscc_v3: c>=10 | 9-c printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                      '        course = CourseMenuOrder[state->courseSelection];\n'
                                      '        DEBUG_PRINT("course %d", 9 - course);\n'
                                      '        if (course >= 10) {\n'
                                      '        }\n')],
 'cscc_v3: c>=10 | c': [('        course = CourseMenuOrder[state->courseSelection];\n',
                         '        course = CourseMenuOrder[state->courseSelection];\n'
                         '        if (course >= 10) {\n'
                         '        }\n'
                         '        DEBUG_PRINT("course %d", course);\n')],
 'cscc_v3: c>=10 | c printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                    '        course = CourseMenuOrder[state->courseSelection];\n'
                                    '        DEBUG_PRINT("course %d", course);\n'
                                    '        if (course >= 10) {\n'
                                    '        }\n')],
 'cscc_v3: c>=10 | c%2': [('        course = CourseMenuOrder[state->courseSelection];\n',
                           '        course = CourseMenuOrder[state->courseSelection];\n'
                           '        if (course >= 10) {\n'
                           '        }\n'
                           '        DEBUG_PRINT("course %d", course % 2);\n')],
 'cscc_v3: c>=10 | c%2 printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                      '        course = CourseMenuOrder[state->courseSelection];\n'
                                      '        DEBUG_PRINT("course %d", course % 2);\n'
                                      '        if (course >= 10) {\n'
                                      '        }\n')],
 'cscc_v3: c>=10 | c-1': [('        course = CourseMenuOrder[state->courseSelection];\n',
                           '        course = CourseMenuOrder[state->courseSelection];\n'
                           '        if (course >= 10) {\n'
                           '        }\n'
                           '        DEBUG_PRINT("course %d", course - 1);\n')],
 'cscc_v3: c>=10 | c-1 printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                      '        course = CourseMenuOrder[state->courseSelection];\n'
                                      '        DEBUG_PRINT("course %d", course - 1);\n'
                                      '        if (course >= 10) {\n'
                                      '        }\n')],
 'cscc_v3: c>=10 | c/2': [('        course = CourseMenuOrder[state->courseSelection];\n',
                           '        course = CourseMenuOrder[state->courseSelection];\n'
                           '        if (course >= 10) {\n'
                           '        }\n'
                           '        DEBUG_PRINT("course %d", course / 2);\n')],
 'cscc_v3: c>=10 | c/2 int': [('        course = CourseMenuOrder[state->courseSelection];\n',
                               '        course = CourseMenuOrder[state->courseSelection];\n'
                               '        if (course >= 10) {\n'
                               '        }\n'
                               '        DEBUG_PRINT("course %d", (int)course / 2);\n')],
 'cscc_v3: c>=10 | c/2 int printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                          '        course = CourseMenuOrder[state->courseSelection];\n'
                                          '        DEBUG_PRINT("course %d", (int)course / 2);\n'
                                          '        if (course >= 10) {\n'
                                          '        }\n')],
 'cscc_v3: c>=10 | c/2 printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                      '        course = CourseMenuOrder[state->courseSelection];\n'
                                      '        DEBUG_PRINT("course %d", course / 2);\n'
                                      '        if (course >= 10) {\n'
                                      '        }\n')],
 'cscc_v3: c>=10 | c>>1': [('        course = CourseMenuOrder[state->courseSelection];\n',
                            '        course = CourseMenuOrder[state->courseSelection];\n'
                            '        if (course >= 10) {\n'
                            '        }\n'
                            '        DEBUG_PRINT("course %d", course >> 1);\n')],
 'cscc_v3: c>=10 | c>>1 printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                       '        course = CourseMenuOrder[state->courseSelection];\n'
                                       '        DEBUG_PRINT("course %d", course >> 1);\n'
                                       '        if (course >= 10) {\n'
                                       '        }\n')],
 'cscc_v3: none | (s32)c/4': [('        course = CourseMenuOrder[state->courseSelection];\n',
                               '        course = CourseMenuOrder[state->courseSelection];\n'
                               '        DEBUG_PRINT("course %d", course / 4);\n')],
 'cscc_v3: none | 8-c': [('        course = CourseMenuOrder[state->courseSelection];\n',
                          '        course = CourseMenuOrder[state->courseSelection];\n'
                          '        DEBUG_PRINT("course %d", 8 - course);\n')],
 'cscc_v3: none | 9-c': [('        course = CourseMenuOrder[state->courseSelection];\n',
                          '        course = CourseMenuOrder[state->courseSelection];\n'
                          '        DEBUG_PRINT("course %d", 9 - course);\n')],
 'cscc_v3: none | c': [('        course = CourseMenuOrder[state->courseSelection];\n',
                        '        course = CourseMenuOrder[state->courseSelection];\n'
                        '        DEBUG_PRINT("course %d", course);\n')],
 'cscc_v3: none | c%2': [('        course = CourseMenuOrder[state->courseSelection];\n',
                          '        course = CourseMenuOrder[state->courseSelection];\n'
                          '        DEBUG_PRINT("course %d", course % 2);\n')],
 'cscc_v3: none | c-1': [('        course = CourseMenuOrder[state->courseSelection];\n',
                          '        course = CourseMenuOrder[state->courseSelection];\n'
                          '        DEBUG_PRINT("course %d", course - 1);\n')],
 'cscc_v3: none | c/2': [('        course = CourseMenuOrder[state->courseSelection];\n',
                          '        course = CourseMenuOrder[state->courseSelection];\n'
                          '        DEBUG_PRINT("course %d", course / 2);\n')],
 'cscc_v3: none | c/2 int': [('        course = CourseMenuOrder[state->courseSelection];\n',
                              '        course = CourseMenuOrder[state->courseSelection];\n'
                              '        DEBUG_PRINT("course %d", (int)course / 2);\n')],
 'cscc_v3: none | c>>1': [('        course = CourseMenuOrder[state->courseSelection];\n',
                           '        course = CourseMenuOrder[state->courseSelection];\n'
                           '        DEBUG_PRINT("course %d", course >> 1);\n')],
 'cscc_v4: chk+print !course': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                 '        course = CourseMenuOrder[state->courseSelection];\n'
                                 '        if (course < 0 || course >= 10) {\n'
                                 '        }\n'
                                 '        DEBUG_PRINT("course %d", !course);\n')],
 'cscc_v4: chk+print (course + 1) >> 1': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                           '        course = CourseMenuOrder[state->courseSelection];\n'
                                           '        if (course < 0 || course >= 10) {\n'
                                           '        }\n'
                                           '        DEBUG_PRINT("course %d", (course + 1) >> 1);\n')],
 'cscc_v4: chk+print (u32)course < 10': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                          '        course = CourseMenuOrder[state->courseSelection];\n'
                                          '        if (course < 0 || course >= 10) {\n'
                                          '        }\n'
                                          '        DEBUG_PRINT("course %d", (u32)course < 10);\n')],
 'cscc_v4: chk+print -course': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                 '        course = CourseMenuOrder[state->courseSelection];\n'
                                 '        if (course < 0 || course >= 10) {\n'
                                 '        }\n'
                                 '        DEBUG_PRINT("course %d", -course);\n')],
 'cscc_v4: chk+print CourseInMode[course] != 0': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                                   '        course = CourseMenuOrder[state->courseSelection];\n'
                                                   '        if (course < 0 || course >= 10) {\n'
                                                   '        }\n'
                                                   '        DEBUG_PRINT("course %d", CourseInMode[course] != 0);\n')],
 'cscc_v4: chk+print course != 0': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                     '        course = CourseMenuOrder[state->courseSelection];\n'
                                     '        if (course < 0 || course >= 10) {\n'
                                     '        }\n'
                                     '        DEBUG_PRINT("course %d", course != 0);\n')],
 'cscc_v4: chk+print course != start': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                         '        course = CourseMenuOrder[state->courseSelection];\n'
                                         '        if (course < 0 || course >= 10) {\n'
                                         '        }\n'
                                         '        DEBUG_PRINT("course %d", course != start);\n')],
 'cscc_v4: chk+print course != state->courseSelection': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                                          '        course = CourseMenuOrder[state->courseSelection];\n'
                                                          '        if (course < 0 || course >= 10) {\n'
                                                          '        }\n'
                                                          '        DEBUG_PRINT("course %d", course != '
                                                          'state->courseSelection);\n')],
 'cscc_v4: chk+print course & 1': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                    '        course = CourseMenuOrder[state->courseSelection];\n'
                                    '        if (course < 0 || course >= 10) {\n'
                                    '        }\n'
                                    '        DEBUG_PRINT("course %d", course & 1);\n')],
 'cscc_v4: chk+print course * 2': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                    '        course = CourseMenuOrder[state->courseSelection];\n'
                                    '        if (course < 0 || course >= 10) {\n'
                                    '        }\n'
                                    '        DEBUG_PRINT("course %d", course * 2);\n')],
 'cscc_v4: chk+print course - start': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                        '        course = CourseMenuOrder[state->courseSelection];\n'
                                        '        if (course < 0 || course >= 10) {\n'
                                        '        }\n'
                                        '        DEBUG_PRINT("course %d", course - start);\n')],
 'cscc_v4: chk+print course - state->courseSelection': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                                         '        course = CourseMenuOrder[state->courseSelection];\n'
                                                         '        if (course < 0 || course >= 10) {\n'
                                                         '        }\n'
                                                         '        DEBUG_PRINT("course %d", course - '
                                                         'state->courseSelection);\n')],
 'cscc_v4: chk+print course < 5': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                    '        course = CourseMenuOrder[state->courseSelection];\n'
                                    '        if (course < 0 || course >= 10) {\n'
                                    '        }\n'
                                    '        DEBUG_PRINT("course %d", course < 5);\n')],
 'cscc_v4: chk+print course == 0': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                     '        course = CourseMenuOrder[state->courseSelection];\n'
                                     '        if (course < 0 || course >= 10) {\n'
                                     '        }\n'
                                     '        DEBUG_PRINT("course %d", course == 0);\n')],
 'cscc_v4: chk+print course > 0': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                    '        course = CourseMenuOrder[state->courseSelection];\n'
                                    '        if (course < 0 || course >= 10) {\n'
                                    '        }\n'
                                    '        DEBUG_PRINT("course %d", course > 0);\n')],
 'cscc_v4: chk+print course >= 0': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                     '        course = CourseMenuOrder[state->courseSelection];\n'
                                     '        if (course < 0 || course >= 10) {\n'
                                     '        }\n'
                                     '        DEBUG_PRINT("course %d", course >= 0);\n')],
 'cscc_v4: chk+print course ? 1 : 0': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                        '        course = CourseMenuOrder[state->courseSelection];\n'
                                        '        if (course < 0 || course >= 10) {\n'
                                        '        }\n'
                                        '        DEBUG_PRINT("course %d", course ? 1 : 0);\n')],
 'cscc_v4: chk+print course, course != 0': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                             '        course = CourseMenuOrder[state->courseSelection];\n'
                                             '        if (course < 0 || course >= 10) {\n'
                                             '        }\n'
                                             '        DEBUG_PRINT("course %d", course, course != 0);\n')],
 'cscc_v4: chk+print inDifficulty': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                      '        course = CourseMenuOrder[state->courseSelection];\n'
                                      '        if (course < 0 || course >= 10) {\n'
                                      '        }\n'
                                      '        DEBUG_PRINT("course %d", inDifficulty);\n')],
 'cscc_v4: chk+print inDifficulty != 0': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                           '        course = CourseMenuOrder[state->courseSelection];\n'
                                           '        if (course < 0 || course >= 10) {\n'
                                           '        }\n'
                                           '        DEBUG_PRINT("course %d", inDifficulty != 0);\n')],
 'cscc_v4: chk+print start - course': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                        '        course = CourseMenuOrder[state->courseSelection];\n'
                                        '        if (course < 0 || course >= 10) {\n'
                                        '        }\n'
                                        '        DEBUG_PRINT("course %d", start - course);\n')],
 'cscc_v4: chk+print state->courseSelection != 0': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                                     '        course = CourseMenuOrder[state->courseSelection];\n'
                                                     '        if (course < 0 || course >= 10) {\n'
                                                     '        }\n'
                                                     '        DEBUG_PRINT("course %d", state->courseSelection != '
                                                     '0);\n')],
 'cscc_v4: chk+print state->courseSelection - course': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                                         '        course = CourseMenuOrder[state->courseSelection];\n'
                                                         '        if (course < 0 || course >= 10) {\n'
                                                         '        }\n'
                                                         '        DEBUG_PRINT("course %d", state->courseSelection - '
                                                         'course);\n')],
 'cscc_v4: chk+print tries != 0': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                    '        course = CourseMenuOrder[state->courseSelection];\n'
                                    '        if (course < 0 || course >= 10) {\n'
                                    '        }\n'
                                    '        DEBUG_PRINT("course %d", tries != 0);\n')],
 'cscc_v4: chk, print after inDiff !course': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                               '        course = CourseMenuOrder[state->courseSelection];\n'
                                               '        if (course < 0 || course >= 10) {\n'
                                               '        }\n'),
                                              ('        inDifficulty = CourseInDifficulty[course];\n',
                                               '        inDifficulty = CourseInDifficulty[course];\n'
                                               '        DEBUG_PRINT("course %d", !course);\n')],
 'cscc_v4: chk, print after inDiff (course + 1) >> 1': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                                         '        course = CourseMenuOrder[state->courseSelection];\n'
                                                         '        if (course < 0 || course >= 10) {\n'
                                                         '        }\n'),
                                                        ('        inDifficulty = CourseInDifficulty[course];\n',
                                                         '        inDifficulty = CourseInDifficulty[course];\n'
                                                         '        DEBUG_PRINT("course %d", (course + 1) >> 1);\n')],
 'cscc_v4: chk, print after inDiff (u32)course < 10': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                                        '        course = CourseMenuOrder[state->courseSelection];\n'
                                                        '        if (course < 0 || course >= 10) {\n'
                                                        '        }\n'),
                                                       ('        inDifficulty = CourseInDifficulty[course];\n',
                                                        '        inDifficulty = CourseInDifficulty[course];\n'
                                                        '        DEBUG_PRINT("course %d", (u32)course < 10);\n')],
 'cscc_v4: chk, print after inDiff -course': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                               '        course = CourseMenuOrder[state->courseSelection];\n'
                                               '        if (course < 0 || course >= 10) {\n'
                                               '        }\n'),
                                              ('        inDifficulty = CourseInDifficulty[course];\n',
                                               '        inDifficulty = CourseInDifficulty[course];\n'
                                               '        DEBUG_PRINT("course %d", -course);\n')],
 'cscc_v4: chk, print after inDiff CourseInMode[course] != 0': [('        course = '
                                                                 'CourseMenuOrder[state->courseSelection];\n',
                                                                 '        course = '
                                                                 'CourseMenuOrder[state->courseSelection];\n'
                                                                 '        if (course < 0 || course >= 10) {\n'
                                                                 '        }\n'),
                                                                ('        inDifficulty = CourseInDifficulty[course];\n',
                                                                 '        inDifficulty = CourseInDifficulty[course];\n'
                                                                 '        DEBUG_PRINT("course %d", '
                                                                 'CourseInMode[course] != 0);\n')],
 'cscc_v4: chk, print after inDiff course != 0': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                                   '        course = CourseMenuOrder[state->courseSelection];\n'
                                                   '        if (course < 0 || course >= 10) {\n'
                                                   '        }\n'),
                                                  ('        inDifficulty = CourseInDifficulty[course];\n',
                                                   '        inDifficulty = CourseInDifficulty[course];\n'
                                                   '        DEBUG_PRINT("course %d", course != 0);\n')],
 'cscc_v4: chk, print after inDiff course != start': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                                       '        course = CourseMenuOrder[state->courseSelection];\n'
                                                       '        if (course < 0 || course >= 10) {\n'
                                                       '        }\n'),
                                                      ('        inDifficulty = CourseInDifficulty[course];\n',
                                                       '        inDifficulty = CourseInDifficulty[course];\n'
                                                       '        DEBUG_PRINT("course %d", course != start);\n')],
 'cscc_v4: chk, print after inDiff course != state->courseSelection': [('        course = '
                                                                        'CourseMenuOrder[state->courseSelection];\n',
                                                                        '        course = '
                                                                        'CourseMenuOrder[state->courseSelection];\n'
                                                                        '        if (course < 0 || course >= 10) {\n'
                                                                        '        }\n'),
                                                                       ('        inDifficulty = '
                                                                        'CourseInDifficulty[course];\n',
                                                                        '        inDifficulty = '
                                                                        'CourseInDifficulty[course];\n'
                                                                        '        DEBUG_PRINT("course %d", course != '
                                                                        'state->courseSelection);\n')],
 'cscc_v4: chk, print after inDiff course & 1': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                                  '        course = CourseMenuOrder[state->courseSelection];\n'
                                                  '        if (course < 0 || course >= 10) {\n'
                                                  '        }\n'),
                                                 ('        inDifficulty = CourseInDifficulty[course];\n',
                                                  '        inDifficulty = CourseInDifficulty[course];\n'
                                                  '        DEBUG_PRINT("course %d", course & 1);\n')],
 'cscc_v4: chk, print after inDiff course * 2': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                                  '        course = CourseMenuOrder[state->courseSelection];\n'
                                                  '        if (course < 0 || course >= 10) {\n'
                                                  '        }\n'),
                                                 ('        inDifficulty = CourseInDifficulty[course];\n',
                                                  '        inDifficulty = CourseInDifficulty[course];\n'
                                                  '        DEBUG_PRINT("course %d", course * 2);\n')],
 'cscc_v4: chk, print after inDiff course - start': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                                      '        course = CourseMenuOrder[state->courseSelection];\n'
                                                      '        if (course < 0 || course >= 10) {\n'
                                                      '        }\n'),
                                                     ('        inDifficulty = CourseInDifficulty[course];\n',
                                                      '        inDifficulty = CourseInDifficulty[course];\n'
                                                      '        DEBUG_PRINT("course %d", course - start);\n')],
 'cscc_v4: chk, print after inDiff course - state->courseSelection': [('        course = '
                                                                       'CourseMenuOrder[state->courseSelection];\n',
                                                                       '        course = '
                                                                       'CourseMenuOrder[state->courseSelection];\n'
                                                                       '        if (course < 0 || course >= 10) {\n'
                                                                       '        }\n'),
                                                                      ('        inDifficulty = '
                                                                       'CourseInDifficulty[course];\n',
                                                                       '        inDifficulty = '
                                                                       'CourseInDifficulty[course];\n'
                                                                       '        DEBUG_PRINT("course %d", course - '
                                                                       'state->courseSelection);\n')],
 'cscc_v4: chk, print after inDiff course < 5': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                                  '        course = CourseMenuOrder[state->courseSelection];\n'
                                                  '        if (course < 0 || course >= 10) {\n'
                                                  '        }\n'),
                                                 ('        inDifficulty = CourseInDifficulty[course];\n',
                                                  '        inDifficulty = CourseInDifficulty[course];\n'
                                                  '        DEBUG_PRINT("course %d", course < 5);\n')],
 'cscc_v4: chk, print after inDiff course == 0': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                                   '        course = CourseMenuOrder[state->courseSelection];\n'
                                                   '        if (course < 0 || course >= 10) {\n'
                                                   '        }\n'),
                                                  ('        inDifficulty = CourseInDifficulty[course];\n',
                                                   '        inDifficulty = CourseInDifficulty[course];\n'
                                                   '        DEBUG_PRINT("course %d", course == 0);\n')],
 'cscc_v4: chk, print after inDiff course > 0': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                                  '        course = CourseMenuOrder[state->courseSelection];\n'
                                                  '        if (course < 0 || course >= 10) {\n'
                                                  '        }\n'),
                                                 ('        inDifficulty = CourseInDifficulty[course];\n',
                                                  '        inDifficulty = CourseInDifficulty[course];\n'
                                                  '        DEBUG_PRINT("course %d", course > 0);\n')],
 'cscc_v4: chk, print after inDiff course >= 0': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                                   '        course = CourseMenuOrder[state->courseSelection];\n'
                                                   '        if (course < 0 || course >= 10) {\n'
                                                   '        }\n'),
                                                  ('        inDifficulty = CourseInDifficulty[course];\n',
                                                   '        inDifficulty = CourseInDifficulty[course];\n'
                                                   '        DEBUG_PRINT("course %d", course >= 0);\n')],
 'cscc_v4: chk, print after inDiff course ? 1 : 0': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                                      '        course = CourseMenuOrder[state->courseSelection];\n'
                                                      '        if (course < 0 || course >= 10) {\n'
                                                      '        }\n'),
                                                     ('        inDifficulty = CourseInDifficulty[course];\n',
                                                      '        inDifficulty = CourseInDifficulty[course];\n'
                                                      '        DEBUG_PRINT("course %d", course ? 1 : 0);\n')],
 'cscc_v4: chk, print after inDiff course, course != 0': [('        course = '
                                                           'CourseMenuOrder[state->courseSelection];\n',
                                                           '        course = CourseMenuOrder[state->courseSelection];\n'
                                                           '        if (course < 0 || course >= 10) {\n'
                                                           '        }\n'),
                                                          ('        inDifficulty = CourseInDifficulty[course];\n',
                                                           '        inDifficulty = CourseInDifficulty[course];\n'
                                                           '        DEBUG_PRINT("course %d", course, course != 0);\n')],
 'cscc_v4: chk, print after inDiff inDifficulty': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                                    '        course = CourseMenuOrder[state->courseSelection];\n'
                                                    '        if (course < 0 || course >= 10) {\n'
                                                    '        }\n'),
                                                   ('        inDifficulty = CourseInDifficulty[course];\n',
                                                    '        inDifficulty = CourseInDifficulty[course];\n'
                                                    '        DEBUG_PRINT("course %d", inDifficulty);\n')],
 'cscc_v4: chk, print after inDiff inDifficulty != 0': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                                         '        course = CourseMenuOrder[state->courseSelection];\n'
                                                         '        if (course < 0 || course >= 10) {\n'
                                                         '        }\n'),
                                                        ('        inDifficulty = CourseInDifficulty[course];\n',
                                                         '        inDifficulty = CourseInDifficulty[course];\n'
                                                         '        DEBUG_PRINT("course %d", inDifficulty != 0);\n')],
 'cscc_v4: chk, print after inDiff start - course': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                                      '        course = CourseMenuOrder[state->courseSelection];\n'
                                                      '        if (course < 0 || course >= 10) {\n'
                                                      '        }\n'),
                                                     ('        inDifficulty = CourseInDifficulty[course];\n',
                                                      '        inDifficulty = CourseInDifficulty[course];\n'
                                                      '        DEBUG_PRINT("course %d", start - course);\n')],
 'cscc_v4: chk, print after inDiff state->courseSelection != 0': [('        course = '
                                                                   'CourseMenuOrder[state->courseSelection];\n',
                                                                   '        course = '
                                                                   'CourseMenuOrder[state->courseSelection];\n'
                                                                   '        if (course < 0 || course >= 10) {\n'
                                                                   '        }\n'),
                                                                  ('        inDifficulty = '
                                                                   'CourseInDifficulty[course];\n',
                                                                   '        inDifficulty = '
                                                                   'CourseInDifficulty[course];\n'
                                                                   '        DEBUG_PRINT("course %d", '
                                                                   'state->courseSelection != 0);\n')],
 'cscc_v4: chk, print after inDiff state->courseSelection - course': [('        course = '
                                                                       'CourseMenuOrder[state->courseSelection];\n',
                                                                       '        course = '
                                                                       'CourseMenuOrder[state->courseSelection];\n'
                                                                       '        if (course < 0 || course >= 10) {\n'
                                                                       '        }\n'),
                                                                      ('        inDifficulty = '
                                                                       'CourseInDifficulty[course];\n',
                                                                       '        inDifficulty = '
                                                                       'CourseInDifficulty[course];\n'
                                                                       '        DEBUG_PRINT("course %d", '
                                                                       'state->courseSelection - course);\n')],
 'cscc_v4: chk, print after inDiff tries != 0': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                                  '        course = CourseMenuOrder[state->courseSelection];\n'
                                                  '        if (course < 0 || course >= 10) {\n'
                                                  '        }\n'),
                                                 ('        inDifficulty = CourseInDifficulty[course];\n',
                                                  '        inDifficulty = CourseInDifficulty[course];\n'
                                                  '        DEBUG_PRINT("course %d", tries != 0);\n')],
 'cscc_v3: c<0||c>9 | 8-c': [('        course = CourseMenuOrder[state->courseSelection];\n',
                              '        course = CourseMenuOrder[state->courseSelection];\n'
                              '        if (course < 0 || course > 9) {\n'
                              '        }\n'
                              '        DEBUG_PRINT("course %d", 8 - course);\n')],
 'cscc_v3: c<0||c>9 | 8-c printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                         '        course = CourseMenuOrder[state->courseSelection];\n'
                                         '        DEBUG_PRINT("course %d", 8 - course);\n'
                                         '        if (course < 0 || course > 9) {\n'
                                         '        }\n')],
 'cscc_v3: c<0||c>9 | 9-c': [('        course = CourseMenuOrder[state->courseSelection];\n',
                              '        course = CourseMenuOrder[state->courseSelection];\n'
                              '        if (course < 0 || course > 9) {\n'
                              '        }\n'
                              '        DEBUG_PRINT("course %d", 9 - course);\n')],
 'cscc_v3: c<0||c>9 | 9-c printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                         '        course = CourseMenuOrder[state->courseSelection];\n'
                                         '        DEBUG_PRINT("course %d", 9 - course);\n'
                                         '        if (course < 0 || course > 9) {\n'
                                         '        }\n')],
 'cscc_v3: c<0||c>9 | c>>1': [('        course = CourseMenuOrder[state->courseSelection];\n',
                               '        course = CourseMenuOrder[state->courseSelection];\n'
                               '        if (course < 0 || course > 9) {\n'
                               '        }\n'
                               '        DEBUG_PRINT("course %d", course >> 1);\n')],
 'cscc_v3: c<0||c>9 | c>>1 printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                          '        course = CourseMenuOrder[state->courseSelection];\n'
                                          '        DEBUG_PRINT("course %d", course >> 1);\n'
                                          '        if (course < 0 || course > 9) {\n'
                                          '        }\n')],
 'cscc_v3: c<0||c>=10 | 8-c': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                '        course = CourseMenuOrder[state->courseSelection];\n'
                                '        if (course < 0 || course >= 10) {\n'
                                '        }\n'
                                '        DEBUG_PRINT("course %d", 8 - course);\n')],
 'cscc_v3: c<0||c>=10 | 8-c printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                           '        course = CourseMenuOrder[state->courseSelection];\n'
                                           '        DEBUG_PRINT("course %d", 8 - course);\n'
                                           '        if (course < 0 || course >= 10) {\n'
                                           '        }\n')],
 'cscc_v3: c<0||c>=10 | 9-c': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                '        course = CourseMenuOrder[state->courseSelection];\n'
                                '        if (course < 0 || course >= 10) {\n'
                                '        }\n'
                                '        DEBUG_PRINT("course %d", 9 - course);\n')],
 'cscc_v3: c<0||c>=10 | 9-c printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                           '        course = CourseMenuOrder[state->courseSelection];\n'
                                           '        DEBUG_PRINT("course %d", 9 - course);\n'
                                           '        if (course < 0 || course >= 10) {\n'
                                           '        }\n')],
 'cscc_v3: c<0||c>=10 | c>>1': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                 '        course = CourseMenuOrder[state->courseSelection];\n'
                                 '        if (course < 0 || course >= 10) {\n'
                                 '        }\n'
                                 '        DEBUG_PRINT("course %d", course >> 1);\n')],
 'cscc_v3: c<0||c>=10 | c>>1 printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                            '        course = CourseMenuOrder[state->courseSelection];\n'
                                            '        DEBUG_PRINT("course %d", course >> 1);\n'
                                            '        if (course < 0 || course >= 10) {\n'
                                            '        }\n')],
 'cscc_v3: c<0||c>=8 | 8-c': [('        course = CourseMenuOrder[state->courseSelection];\n',
                               '        course = CourseMenuOrder[state->courseSelection];\n'
                               '        if (course < 0 || course >= 8) {\n'
                               '        }\n'
                               '        DEBUG_PRINT("course %d", 8 - course);\n')],
 'cscc_v3: c<0||c>=8 | 8-c printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                          '        course = CourseMenuOrder[state->courseSelection];\n'
                                          '        DEBUG_PRINT("course %d", 8 - course);\n'
                                          '        if (course < 0 || course >= 8) {\n'
                                          '        }\n')],
 'cscc_v3: c<0||c>=8 | 9-c': [('        course = CourseMenuOrder[state->courseSelection];\n',
                               '        course = CourseMenuOrder[state->courseSelection];\n'
                               '        if (course < 0 || course >= 8) {\n'
                               '        }\n'
                               '        DEBUG_PRINT("course %d", 9 - course);\n')],
 'cscc_v3: c<0||c>=8 | 9-c printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                          '        course = CourseMenuOrder[state->courseSelection];\n'
                                          '        DEBUG_PRINT("course %d", 9 - course);\n'
                                          '        if (course < 0 || course >= 8) {\n'
                                          '        }\n')],
 'cscc_v3: c<0||c>=8 | c>>1': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                '        course = CourseMenuOrder[state->courseSelection];\n'
                                '        if (course < 0 || course >= 8) {\n'
                                '        }\n'
                                '        DEBUG_PRINT("course %d", course >> 1);\n')],
 'cscc_v3: c<0||c>=8 | c>>1 printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                           '        course = CourseMenuOrder[state->courseSelection];\n'
                                           '        DEBUG_PRINT("course %d", course >> 1);\n'
                                           '        if (course < 0 || course >= 8) {\n'
                                           '        }\n')],
 'cscc_v3: c<1||c>8 | 8-c': [('        course = CourseMenuOrder[state->courseSelection];\n',
                              '        course = CourseMenuOrder[state->courseSelection];\n'
                              '        if (course < 1 || course > 8) {\n'
                              '        }\n'
                              '        DEBUG_PRINT("course %d", 8 - course);\n')],
 'cscc_v3: c<1||c>8 | 8-c printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                         '        course = CourseMenuOrder[state->courseSelection];\n'
                                         '        DEBUG_PRINT("course %d", 8 - course);\n'
                                         '        if (course < 1 || course > 8) {\n'
                                         '        }\n')],
 'cscc_v3: c<1||c>8 | 9-c': [('        course = CourseMenuOrder[state->courseSelection];\n',
                              '        course = CourseMenuOrder[state->courseSelection];\n'
                              '        if (course < 1 || course > 8) {\n'
                              '        }\n'
                              '        DEBUG_PRINT("course %d", 9 - course);\n')],
 'cscc_v3: c<1||c>8 | 9-c printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                         '        course = CourseMenuOrder[state->courseSelection];\n'
                                         '        DEBUG_PRINT("course %d", 9 - course);\n'
                                         '        if (course < 1 || course > 8) {\n'
                                         '        }\n')],
 'cscc_v3: c<1||c>8 | c>>1': [('        course = CourseMenuOrder[state->courseSelection];\n',
                               '        course = CourseMenuOrder[state->courseSelection];\n'
                               '        if (course < 1 || course > 8) {\n'
                               '        }\n'
                               '        DEBUG_PRINT("course %d", course >> 1);\n')],
 'cscc_v3: c<1||c>8 | c>>1 printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                          '        course = CourseMenuOrder[state->courseSelection];\n'
                                          '        DEBUG_PRINT("course %d", course >> 1);\n'
                                          '        if (course < 1 || course > 8) {\n'
                                          '        }\n')],
 'cscc_v3: c>=0&&c<10 | 8-c': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                '        course = CourseMenuOrder[state->courseSelection];\n'
                                '        if (course >= 0 && course < 10) {\n'
                                '        }\n'
                                '        DEBUG_PRINT("course %d", 8 - course);\n')],
 'cscc_v3: c>=0&&c<10 | 8-c printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                           '        course = CourseMenuOrder[state->courseSelection];\n'
                                           '        DEBUG_PRINT("course %d", 8 - course);\n'
                                           '        if (course >= 0 && course < 10) {\n'
                                           '        }\n')],
 'cscc_v3: c>=0&&c<10 | 9-c': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                '        course = CourseMenuOrder[state->courseSelection];\n'
                                '        if (course >= 0 && course < 10) {\n'
                                '        }\n'
                                '        DEBUG_PRINT("course %d", 9 - course);\n')],
 'cscc_v3: c>=0&&c<10 | 9-c printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                           '        course = CourseMenuOrder[state->courseSelection];\n'
                                           '        DEBUG_PRINT("course %d", 9 - course);\n'
                                           '        if (course >= 0 && course < 10) {\n'
                                           '        }\n')],
 'cscc_v3: c>=0&&c<10 | c>>1': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                 '        course = CourseMenuOrder[state->courseSelection];\n'
                                 '        if (course >= 0 && course < 10) {\n'
                                 '        }\n'
                                 '        DEBUG_PRINT("course %d", course >> 1);\n')],
 'cscc_v3: c>=0&&c<10 | c>>1 printfirst': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                            '        course = CourseMenuOrder[state->courseSelection];\n'
                                            '        DEBUG_PRINT("course %d", course >> 1);\n'
                                            '        if (course >= 0 && course < 10) {\n'
                                            '        }\n')],
 'cscc_v4: chk+print 1 - course': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                    '        course = CourseMenuOrder[state->courseSelection];\n'
                                    '        if (course < 0 || course >= 10) {\n'
                                    '        }\n'
                                    '        DEBUG_PRINT("course %d", 1 - course);\n')],
 'cscc_v4: chk+print 10 - course': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                     '        course = CourseMenuOrder[state->courseSelection];\n'
                                     '        if (course < 0 || course >= 10) {\n'
                                     '        }\n'
                                     '        DEBUG_PRINT("course %d", 10 - course);\n')],
 'cscc_v4: chk+print 7 - course': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                    '        course = CourseMenuOrder[state->courseSelection];\n'
                                    '        if (course < 0 || course >= 10) {\n'
                                    '        }\n'
                                    '        DEBUG_PRINT("course %d", 7 - course);\n')],
 'cscc_v4: chk+print course >> 2': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                     '        course = CourseMenuOrder[state->courseSelection];\n'
                                     '        if (course < 0 || course >= 10) {\n'
                                     '        }\n'
                                     '        DEBUG_PRINT("course %d", course >> 2);\n')],
 'cscc_v4: chk, print after inDiff 1 - course': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                                  '        course = CourseMenuOrder[state->courseSelection];\n'
                                                  '        if (course < 0 || course >= 10) {\n'
                                                  '        }\n'),
                                                 ('        inDifficulty = CourseInDifficulty[course];\n',
                                                  '        inDifficulty = CourseInDifficulty[course];\n'
                                                  '        DEBUG_PRINT("course %d", 1 - course);\n')],
 'cscc_v4: chk, print after inDiff 10 - course': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                                   '        course = CourseMenuOrder[state->courseSelection];\n'
                                                   '        if (course < 0 || course >= 10) {\n'
                                                   '        }\n'),
                                                  ('        inDifficulty = CourseInDifficulty[course];\n',
                                                   '        inDifficulty = CourseInDifficulty[course];\n'
                                                   '        DEBUG_PRINT("course %d", 10 - course);\n')],
 'cscc_v4: chk, print after inDiff 7 - course': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                                  '        course = CourseMenuOrder[state->courseSelection];\n'
                                                  '        if (course < 0 || course >= 10) {\n'
                                                  '        }\n'),
                                                 ('        inDifficulty = CourseInDifficulty[course];\n',
                                                  '        inDifficulty = CourseInDifficulty[course];\n'
                                                  '        DEBUG_PRINT("course %d", 7 - course);\n')],
 'cscc_v4: chk, print after inDiff course >> 1': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                                   '        course = CourseMenuOrder[state->courseSelection];\n'
                                                   '        if (course < 0 || course >= 10) {\n'
                                                   '        }\n'),
                                                  ('        inDifficulty = CourseInDifficulty[course];\n',
                                                   '        inDifficulty = CourseInDifficulty[course];\n'
                                                   '        DEBUG_PRINT("course %d", course >> 1);\n')],
 'cscc_v4: chk, print after inDiff course >> 2': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                                   '        course = CourseMenuOrder[state->courseSelection];\n'
                                                   '        if (course < 0 || course >= 10) {\n'
                                                   '        }\n'),
                                                  ('        inDifficulty = CourseInDifficulty[course];\n',
                                                   '        inDifficulty = CourseInDifficulty[course];\n'
                                                   '        DEBUG_PRINT("course %d", course >> 2);\n')],
 'Aif 8 - course': [('        course = CourseMenuOrder[state->courseSelection];\n',
                     '        course = CourseMenuOrder[state->courseSelection];\n'
                     '        if (course < 0 || course >= 10) {\n'
                     '        }\n'
                     '        DEBUG_PRINT("%d", 8 - course);\n')],
 'Aif course >> 1': [('        course = CourseMenuOrder[state->courseSelection];\n',
                      '        course = CourseMenuOrder[state->courseSelection];\n'
                      '        if (course < 0 || course >= 10) {\n'
                      '        }\n'
                      '        DEBUG_PRINT("%d", course >> 1);\n')],
 'A 8 - course': [('        course = CourseMenuOrder[state->courseSelection];\n',
                   '        course = CourseMenuOrder[state->courseSelection];\n'
                   '        DEBUG_PRINT("%d", 8 - course);\n')],
 'A course % 10': [('        course = CourseMenuOrder[state->courseSelection];\n',
                    '        course = CourseMenuOrder[state->courseSelection];\n'
                    '        DEBUG_PRINT("%d", course % 10);\n')],
 'A course % 2': [('        course = CourseMenuOrder[state->courseSelection];\n',
                   '        course = CourseMenuOrder[state->courseSelection];\n'
                   '        DEBUG_PRINT("%d", course % 2);\n')],
 'A course % 3': [('        course = CourseMenuOrder[state->courseSelection];\n',
                   '        course = CourseMenuOrder[state->courseSelection];\n'
                   '        DEBUG_PRINT("%d", course % 3);\n')],
 'A course % 5': [('        course = CourseMenuOrder[state->courseSelection];\n',
                   '        course = CourseMenuOrder[state->courseSelection];\n'
                   '        DEBUG_PRINT("%d", course % 5);\n')],
 'A course - 1': [('        course = CourseMenuOrder[state->courseSelection];\n',
                   '        course = CourseMenuOrder[state->courseSelection];\n'
                   '        DEBUG_PRINT("%d", course - 1);\n')],
 'A course / 10': [('        course = CourseMenuOrder[state->courseSelection];\n',
                    '        course = CourseMenuOrder[state->courseSelection];\n'
                    '        DEBUG_PRINT("%d", course / 10);\n')],
 'A course / 2': [('        course = CourseMenuOrder[state->courseSelection];\n',
                   '        course = CourseMenuOrder[state->courseSelection];\n'
                   '        DEBUG_PRINT("%d", course / 2);\n')],
 'A course / 3': [('        course = CourseMenuOrder[state->courseSelection];\n',
                   '        course = CourseMenuOrder[state->courseSelection];\n'
                   '        DEBUG_PRINT("%d", course / 3);\n')],
 'A course / 5': [('        course = CourseMenuOrder[state->courseSelection];\n',
                   '        course = CourseMenuOrder[state->courseSelection];\n'
                   '        DEBUG_PRINT("%d", course / 5);\n')],
 'A course >> 1': [('        course = CourseMenuOrder[state->courseSelection];\n',
                    '        course = CourseMenuOrder[state->courseSelection];\n'
                    '        DEBUG_PRINT("%d", course >> 1);\n')],
 'A course, course / 10': [('        course = CourseMenuOrder[state->courseSelection];\n',
                            '        course = CourseMenuOrder[state->courseSelection];\n'
                            '        DEBUG_PRINT("%d", course, course / 10);\n')],
 'A state->courseSelection % 10': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                    '        course = CourseMenuOrder[state->courseSelection];\n'
                                    '        DEBUG_PRINT("%d", state->courseSelection % 10);\n')],
 'A state->courseSelection - 1': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                   '        course = CourseMenuOrder[state->courseSelection];\n'
                                   '        DEBUG_PRINT("%d", state->courseSelection - 1);\n')],
 'A state->courseSelection / 10': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                    '        course = CourseMenuOrder[state->courseSelection];\n'
                                    '        DEBUG_PRINT("%d", state->courseSelection / 10);\n')],
 'A state->courseSelection >> 1': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                    '        course = CourseMenuOrder[state->courseSelection];\n'
                                    '        DEBUG_PRINT("%d", state->courseSelection >> 1);\n')],
 'A tries % 10': [('        course = CourseMenuOrder[state->courseSelection];\n',
                   '        course = CourseMenuOrder[state->courseSelection];\n'
                   '        DEBUG_PRINT("%d", tries % 10);\n')],
 'A tries / 10': [('        course = CourseMenuOrder[state->courseSelection];\n',
                   '        course = CourseMenuOrder[state->courseSelection];\n'
                   '        DEBUG_PRINT("%d", tries / 10);\n')],
 'A tries >> 1': [('        course = CourseMenuOrder[state->courseSelection];\n',
                   '        course = CourseMenuOrder[state->courseSelection];\n'
                   '        DEBUG_PRINT("%d", tries >> 1);\n')],
 'Aif course % 10': [('        course = CourseMenuOrder[state->courseSelection];\n',
                      '        course = CourseMenuOrder[state->courseSelection];\n'
                      '        if (course < 0 || course >= 10) {\n'
                      '        }\n'
                      '        DEBUG_PRINT("%d", course % 10);\n')],
 'Aif course % 2': [('        course = CourseMenuOrder[state->courseSelection];\n',
                     '        course = CourseMenuOrder[state->courseSelection];\n'
                     '        if (course < 0 || course >= 10) {\n'
                     '        }\n'
                     '        DEBUG_PRINT("%d", course % 2);\n')],
 'Aif course % 3': [('        course = CourseMenuOrder[state->courseSelection];\n',
                     '        course = CourseMenuOrder[state->courseSelection];\n'
                     '        if (course < 0 || course >= 10) {\n'
                     '        }\n'
                     '        DEBUG_PRINT("%d", course % 3);\n')],
 'Aif course % 5': [('        course = CourseMenuOrder[state->courseSelection];\n',
                     '        course = CourseMenuOrder[state->courseSelection];\n'
                     '        if (course < 0 || course >= 10) {\n'
                     '        }\n'
                     '        DEBUG_PRINT("%d", course % 5);\n')],
 'Aif course - 1': [('        course = CourseMenuOrder[state->courseSelection];\n',
                     '        course = CourseMenuOrder[state->courseSelection];\n'
                     '        if (course < 0 || course >= 10) {\n'
                     '        }\n'
                     '        DEBUG_PRINT("%d", course - 1);\n')],
 'Aif course / 10': [('        course = CourseMenuOrder[state->courseSelection];\n',
                      '        course = CourseMenuOrder[state->courseSelection];\n'
                      '        if (course < 0 || course >= 10) {\n'
                      '        }\n'
                      '        DEBUG_PRINT("%d", course / 10);\n')],
 'Aif course / 2': [('        course = CourseMenuOrder[state->courseSelection];\n',
                     '        course = CourseMenuOrder[state->courseSelection];\n'
                     '        if (course < 0 || course >= 10) {\n'
                     '        }\n'
                     '        DEBUG_PRINT("%d", course / 2);\n')],
 'Aif course / 3': [('        course = CourseMenuOrder[state->courseSelection];\n',
                     '        course = CourseMenuOrder[state->courseSelection];\n'
                     '        if (course < 0 || course >= 10) {\n'
                     '        }\n'
                     '        DEBUG_PRINT("%d", course / 3);\n')],
 'Aif course / 5': [('        course = CourseMenuOrder[state->courseSelection];\n',
                     '        course = CourseMenuOrder[state->courseSelection];\n'
                     '        if (course < 0 || course >= 10) {\n'
                     '        }\n'
                     '        DEBUG_PRINT("%d", course / 5);\n')],
 'Aif course, course / 10': [('        course = CourseMenuOrder[state->courseSelection];\n',
                              '        course = CourseMenuOrder[state->courseSelection];\n'
                              '        if (course < 0 || course >= 10) {\n'
                              '        }\n'
                              '        DEBUG_PRINT("%d", course, course / 10);\n')],
 'Aif state->courseSelection % 10': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                      '        course = CourseMenuOrder[state->courseSelection];\n'
                                      '        if (course < 0 || course >= 10) {\n'
                                      '        }\n'
                                      '        DEBUG_PRINT("%d", state->courseSelection % 10);\n')],
 'Aif state->courseSelection - 1': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                     '        course = CourseMenuOrder[state->courseSelection];\n'
                                     '        if (course < 0 || course >= 10) {\n'
                                     '        }\n'
                                     '        DEBUG_PRINT("%d", state->courseSelection - 1);\n')],
 'Aif state->courseSelection / 10': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                      '        course = CourseMenuOrder[state->courseSelection];\n'
                                      '        if (course < 0 || course >= 10) {\n'
                                      '        }\n'
                                      '        DEBUG_PRINT("%d", state->courseSelection / 10);\n')],
 'Aif state->courseSelection >> 1': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                      '        course = CourseMenuOrder[state->courseSelection];\n'
                                      '        if (course < 0 || course >= 10) {\n'
                                      '        }\n'
                                      '        DEBUG_PRINT("%d", state->courseSelection >> 1);\n')],
 'Aif tries % 10': [('        course = CourseMenuOrder[state->courseSelection];\n',
                     '        course = CourseMenuOrder[state->courseSelection];\n'
                     '        if (course < 0 || course >= 10) {\n'
                     '        }\n'
                     '        DEBUG_PRINT("%d", tries % 10);\n')],
 'Aif tries / 10': [('        course = CourseMenuOrder[state->courseSelection];\n',
                     '        course = CourseMenuOrder[state->courseSelection];\n'
                     '        if (course < 0 || course >= 10) {\n'
                     '        }\n'
                     '        DEBUG_PRINT("%d", tries / 10);\n')],
 'Aif tries >> 1': [('        course = CourseMenuOrder[state->courseSelection];\n',
                     '        course = CourseMenuOrder[state->courseSelection];\n'
                     '        if (course < 0 || course >= 10) {\n'
                     '        }\n'
                     '        DEBUG_PRINT("%d", tries >> 1);\n')],
 'B 8 - course': [('        inDifficulty = CourseInDifficulty[course];\n',
                   '        inDifficulty = CourseInDifficulty[course];\n        DEBUG_PRINT("%d", 8 - course);\n')],
 'B course % 10': [('        inDifficulty = CourseInDifficulty[course];\n',
                    '        inDifficulty = CourseInDifficulty[course];\n        DEBUG_PRINT("%d", course % 10);\n')],
 'B course % 2': [('        inDifficulty = CourseInDifficulty[course];\n',
                   '        inDifficulty = CourseInDifficulty[course];\n        DEBUG_PRINT("%d", course % 2);\n')],
 'B course % 3': [('        inDifficulty = CourseInDifficulty[course];\n',
                   '        inDifficulty = CourseInDifficulty[course];\n        DEBUG_PRINT("%d", course % 3);\n')],
 'B course % 5': [('        inDifficulty = CourseInDifficulty[course];\n',
                   '        inDifficulty = CourseInDifficulty[course];\n        DEBUG_PRINT("%d", course % 5);\n')],
 'B course - 1': [('        inDifficulty = CourseInDifficulty[course];\n',
                   '        inDifficulty = CourseInDifficulty[course];\n        DEBUG_PRINT("%d", course - 1);\n')],
 'B course / 10': [('        inDifficulty = CourseInDifficulty[course];\n',
                    '        inDifficulty = CourseInDifficulty[course];\n        DEBUG_PRINT("%d", course / 10);\n')],
 'B course / 2': [('        inDifficulty = CourseInDifficulty[course];\n',
                   '        inDifficulty = CourseInDifficulty[course];\n        DEBUG_PRINT("%d", course / 2);\n')],
 'B course / 3': [('        inDifficulty = CourseInDifficulty[course];\n',
                   '        inDifficulty = CourseInDifficulty[course];\n        DEBUG_PRINT("%d", course / 3);\n')],
 'B course / 5': [('        inDifficulty = CourseInDifficulty[course];\n',
                   '        inDifficulty = CourseInDifficulty[course];\n        DEBUG_PRINT("%d", course / 5);\n')],
 'B course >> 1': [('        inDifficulty = CourseInDifficulty[course];\n',
                    '        inDifficulty = CourseInDifficulty[course];\n        DEBUG_PRINT("%d", course >> 1);\n')],
 'B course, course / 10': [('        inDifficulty = CourseInDifficulty[course];\n',
                            '        inDifficulty = CourseInDifficulty[course];\n'
                            '        DEBUG_PRINT("%d", course, course / 10);\n')],
 'B state->courseSelection % 10': [('        inDifficulty = CourseInDifficulty[course];\n',
                                    '        inDifficulty = CourseInDifficulty[course];\n'
                                    '        DEBUG_PRINT("%d", state->courseSelection % 10);\n')],
 'B state->courseSelection - 1': [('        inDifficulty = CourseInDifficulty[course];\n',
                                   '        inDifficulty = CourseInDifficulty[course];\n'
                                   '        DEBUG_PRINT("%d", state->courseSelection - 1);\n')],
 'B state->courseSelection / 10': [('        inDifficulty = CourseInDifficulty[course];\n',
                                    '        inDifficulty = CourseInDifficulty[course];\n'
                                    '        DEBUG_PRINT("%d", state->courseSelection / 10);\n')],
 'B state->courseSelection >> 1': [('        inDifficulty = CourseInDifficulty[course];\n',
                                    '        inDifficulty = CourseInDifficulty[course];\n'
                                    '        DEBUG_PRINT("%d", state->courseSelection >> 1);\n')],
 'B tries % 10': [('        inDifficulty = CourseInDifficulty[course];\n',
                   '        inDifficulty = CourseInDifficulty[course];\n        DEBUG_PRINT("%d", tries % 10);\n')],
 'B tries / 10': [('        inDifficulty = CourseInDifficulty[course];\n',
                   '        inDifficulty = CourseInDifficulty[course];\n        DEBUG_PRINT("%d", tries / 10);\n')],
 'B tries >> 1': [('        inDifficulty = CourseInDifficulty[course];\n',
                   '        inDifficulty = CourseInDifficulty[course];\n        DEBUG_PRINT("%d", tries >> 1);\n')],
 'C 8 - course': [('        tries++;\n', '        DEBUG_PRINT("%d", 8 - course);\n        tries++;\n')],
 'C course % 10': [('        tries++;\n', '        DEBUG_PRINT("%d", course % 10);\n        tries++;\n')],
 'C course % 2': [('        tries++;\n', '        DEBUG_PRINT("%d", course % 2);\n        tries++;\n')],
 'C course % 3': [('        tries++;\n', '        DEBUG_PRINT("%d", course % 3);\n        tries++;\n')],
 'C course % 5': [('        tries++;\n', '        DEBUG_PRINT("%d", course % 5);\n        tries++;\n')],
 'C course - 1': [('        tries++;\n', '        DEBUG_PRINT("%d", course - 1);\n        tries++;\n')],
 'C course / 10': [('        tries++;\n', '        DEBUG_PRINT("%d", course / 10);\n        tries++;\n')],
 'C course / 2': [('        tries++;\n', '        DEBUG_PRINT("%d", course / 2);\n        tries++;\n')],
 'C course / 3': [('        tries++;\n', '        DEBUG_PRINT("%d", course / 3);\n        tries++;\n')],
 'C course / 5': [('        tries++;\n', '        DEBUG_PRINT("%d", course / 5);\n        tries++;\n')],
 'C course >> 1': [('        tries++;\n', '        DEBUG_PRINT("%d", course >> 1);\n        tries++;\n')],
 'C course, course / 10': [('        tries++;\n',
                            '        DEBUG_PRINT("%d", course, course / 10);\n        tries++;\n')],
 'C state->courseSelection % 10': [('        tries++;\n',
                                    '        DEBUG_PRINT("%d", state->courseSelection % 10);\n        tries++;\n')],
 'C state->courseSelection - 1': [('        tries++;\n',
                                   '        DEBUG_PRINT("%d", state->courseSelection - 1);\n        tries++;\n')],
 'C state->courseSelection / 10': [('        tries++;\n',
                                    '        DEBUG_PRINT("%d", state->courseSelection / 10);\n        tries++;\n')],
 'C state->courseSelection >> 1': [('        tries++;\n',
                                    '        DEBUG_PRINT("%d", state->courseSelection >> 1);\n        tries++;\n')],
 'C tries % 10': [('        tries++;\n', '        DEBUG_PRINT("%d", tries % 10);\n        tries++;\n')],
 'C tries / 10': [('        tries++;\n', '        DEBUG_PRINT("%d", tries / 10);\n        tries++;\n')],
 'C tries >> 1': [('        tries++;\n', '        DEBUG_PRINT("%d", tries >> 1);\n        tries++;\n')],
 'top_trace3': [('    while (TRUE) {\n        state->courseSelection += dir;\n',
                 '    while (TRUE) {\n'
                 '        DEBUG_PRINT("try %d: course %d difficulty %d", tries, (int)course, (int)inDifficulty);\n'
                 '        state->courseSelection += dir;\n')],
 'top_trace2': [('    while (TRUE) {\n        state->courseSelection += dir;\n',
                 '    while (TRUE) {\n'
                 '        DEBUG_PRINT("course %d difficulty %d", (int)course, (int)inDifficulty);\n'
                 '        state->courseSelection += dir;\n')],
 'top_trace_diff': [('    while (TRUE) {\n        state->courseSelection += dir;\n',
                     '    while (TRUE) {\n'
                     '        DEBUG_PRINT("difficulty %d", (int)inDifficulty);\n'
                     '        state->courseSelection += dir;\n')],
 'look_trace_sel_diff': [('        course = CourseMenuOrder[state->courseSelection];\n',
                          '        DEBUG_PRINT("selection %d, last difficulty %d", state->courseSelection, '
                          '(int)inDifficulty);\n'
                          '        course = CourseMenuOrder[state->courseSelection];\n')],
 'look_trace_course_diff': [('        course = CourseMenuOrder[state->courseSelection];\n',
                             '        DEBUG_PRINT("last course %d difficulty %d", (int)course, (int)inDifficulty);\n'
                             '        course = CourseMenuOrder[state->courseSelection];\n')],
 'look_trace3': [('        course = CourseMenuOrder[state->courseSelection];\n',
                  '        DEBUG_PRINT("%d %d %d", state->courseSelection, (int)course, (int)inDifficulty);\n'
                  '        course = CourseMenuOrder[state->courseSelection];\n')],
 'top_after_add_trace': [('    while (TRUE) {\n        state->courseSelection += dir;\n',
                          '    while (TRUE) {\n'
                          '        state->courseSelection += dir;\n'
                          '        DEBUG_PRINT("try %d: course %d difficulty %d", tries, (int)course, '
                          '(int)inDifficulty);\n')],
 'init_and_top': [('    tries = 0;\n', '    tries = 0;\n    course = 0;\n    inDifficulty = 0;\n'),
                  ('    while (TRUE) {\n        state->courseSelection += dir;\n',
                   '    while (TRUE) {\n'
                   '        DEBUG_PRINT("try %d: course %d difficulty %d", tries, (int)course, (int)inDifficulty);\n'
                   '        state->courseSelection += dir;\n')],
 'end_trace': [('        tries++;\n',
                '        DEBUG_PRINT("course %d difficulty %d", (int)course, (int)inDifficulty);\n        tries++;\n')],
 'giveup_before_cd': [('            OSReport("There is no more course to play, why am I here?");\n',
                       '            DEBUG_PRINT("last course %d difficulty %d", course, inDifficulty);\n'
                       '            OSReport("There is no more course to play, why am I here?");\n')],
 'giveup_after_cd': [('            OSReport("There is no more course to play, why am I here?");\n',
                      '            OSReport("There is no more course to play, why am I here?");\n'
                      '            DEBUG_PRINT("last course %d difficulty %d", course, inDifficulty);\n')],
 'afterchk_cd': [('        if (GameKind.kind != 0) {\n            if (state->courseSelection < 0) {\n',
                  '        DEBUG_PRINT("last course %d difficulty %d", course, inDifficulty);\n'
                  '        if (GameKind.kind != 0) {\n'
                  '            if (state->courseSelection < 0) {\n')],
 'giveup_before_d': [('            OSReport("There is no more course to play, why am I here?");\n',
                      '            DEBUG_PRINT("last difficulty %d", inDifficulty);\n'
                      '            OSReport("There is no more course to play, why am I here?");\n')],
 'giveup_after_d': [('            OSReport("There is no more course to play, why am I here?");\n',
                     '            OSReport("There is no more course to play, why am I here?");\n'
                     '            DEBUG_PRINT("last difficulty %d", inDifficulty);\n')],
 'afterchk_d': [('        if (GameKind.kind != 0) {\n            if (state->courseSelection < 0) {\n',
                 '        DEBUG_PRINT("last difficulty %d", inDifficulty);\n'
                 '        if (GameKind.kind != 0) {\n'
                 '            if (state->courseSelection < 0) {\n')],
 'giveup_before_tcd': [('            OSReport("There is no more course to play, why am I here?");\n',
                        '            DEBUG_PRINT("tries %d course %d difficulty %d", tries, course, inDifficulty);\n'
                        '            OSReport("There is no more course to play, why am I here?");\n')],
 'giveup_after_tcd': [('            OSReport("There is no more course to play, why am I here?");\n',
                       '            OSReport("There is no more course to play, why am I here?");\n'
                       '            DEBUG_PRINT("tries %d course %d difficulty %d", tries, course, inDifficulty);\n')],
 'afterchk_tcd': [('        if (GameKind.kind != 0) {\n            if (state->courseSelection < 0) {\n',
                   '        DEBUG_PRINT("tries %d course %d difficulty %d", tries, course, inDifficulty);\n'
                   '        if (GameKind.kind != 0) {\n'
                   '            if (state->courseSelection < 0) {\n')],
 'giveup_before_cd(int)': [('            OSReport("There is no more course to play, why am I here?");\n',
                            '            DEBUG_PRINT("last course %d difficulty %d", (int)course, (int)inDifficulty);\n'
                            '            OSReport("There is no more course to play, why am I here?");\n')],
 'giveup_after_cd(int)': [('            OSReport("There is no more course to play, why am I here?");\n',
                           '            OSReport("There is no more course to play, why am I here?");\n'
                           '            DEBUG_PRINT("last course %d difficulty %d", (int)course, '
                           '(int)inDifficulty);\n')],
 'afterchk_cd(int)': [('        if (GameKind.kind != 0) {\n            if (state->courseSelection < 0) {\n',
                       '        DEBUG_PRINT("last course %d difficulty %d", (int)course, (int)inDifficulty);\n'
                       '        if (GameKind.kind != 0) {\n'
                       '            if (state->courseSelection < 0) {\n')],
 'giveup_before_d(int)': [('            OSReport("There is no more course to play, why am I here?");\n',
                           '            DEBUG_PRINT("last difficulty %d", (int)inDifficulty);\n'
                           '            OSReport("There is no more course to play, why am I here?");\n')],
 'giveup_after_d(int)': [('            OSReport("There is no more course to play, why am I here?");\n',
                          '            OSReport("There is no more course to play, why am I here?");\n'
                          '            DEBUG_PRINT("last difficulty %d", (int)inDifficulty);\n')],
 'afterchk_d(int)': [('        if (GameKind.kind != 0) {\n            if (state->courseSelection < 0) {\n',
                      '        DEBUG_PRINT("last difficulty %d", (int)inDifficulty);\n'
                      '        if (GameKind.kind != 0) {\n'
                      '            if (state->courseSelection < 0) {\n')],
 'giveup_before_tcd(int)': [('            OSReport("There is no more course to play, why am I here?");\n',
                             '            DEBUG_PRINT("tries %d course %d difficulty %d", tries, (int)course, '
                             '(int)inDifficulty);\n'
                             '            OSReport("There is no more course to play, why am I here?");\n')],
 'giveup_after_tcd(int)': [('            OSReport("There is no more course to play, why am I here?");\n',
                            '            OSReport("There is no more course to play, why am I here?");\n'
                            '            DEBUG_PRINT("tries %d course %d difficulty %d", tries, (int)course, '
                            '(int)inDifficulty);\n')],
 'afterchk_tcd(int)': [('        if (GameKind.kind != 0) {\n            if (state->courseSelection < 0) {\n',
                        '        DEBUG_PRINT("tries %d course %d difficulty %d", tries, (int)course, '
                        '(int)inDifficulty);\n'
                        '        if (GameKind.kind != 0) {\n'
                        '            if (state->courseSelection < 0) {\n')],
 'beforelook c,(int)d': [('        course = CourseMenuOrder[state->courseSelection];\n',
                          '        DEBUG_PRINT("%d", course, (int)inDifficulty);\n'
                          '        course = CourseMenuOrder[state->courseSelection];\n')],
 'betweenlook c,(int)d': [('        inDifficulty = CourseInDifficulty[course];\n',
                           '        DEBUG_PRINT("%d", course, (int)inDifficulty);\n'
                           '        inDifficulty = CourseInDifficulty[course];\n')],
 'beforelook (int)c,d': [('        course = CourseMenuOrder[state->courseSelection];\n',
                          '        DEBUG_PRINT("%d", (int)course, inDifficulty);\n'
                          '        course = CourseMenuOrder[state->courseSelection];\n')],
 'betweenlook (int)c,d': [('        inDifficulty = CourseInDifficulty[course];\n',
                           '        DEBUG_PRINT("%d", (int)course, inDifficulty);\n'
                           '        inDifficulty = CourseInDifficulty[course];\n')],
 'beforelook (int)d': [('        course = CourseMenuOrder[state->courseSelection];\n',
                        '        DEBUG_PRINT("%d", (int)inDifficulty);\n'
                        '        course = CourseMenuOrder[state->courseSelection];\n')],
 'betweenlook (int)d': [('        inDifficulty = CourseInDifficulty[course];\n',
                         '        DEBUG_PRINT("%d", (int)inDifficulty);\n'
                         '        inDifficulty = CourseInDifficulty[course];\n')],
 'beforelook sel,c,d': [('        course = CourseMenuOrder[state->courseSelection];\n',
                         '        DEBUG_PRINT("%d", state->courseSelection, course, inDifficulty);\n'
                         '        course = CourseMenuOrder[state->courseSelection];\n')],
 'betweenlook sel,c,d': [('        inDifficulty = CourseInDifficulty[course];\n',
                          '        DEBUG_PRINT("%d", state->courseSelection, course, inDifficulty);\n'
                          '        inDifficulty = CourseInDifficulty[course];\n')],
 'beforelook sel,(int)c,(int)d': [('        course = CourseMenuOrder[state->courseSelection];\n',
                                   '        DEBUG_PRINT("%d", state->courseSelection, (int)course, '
                                   '(int)inDifficulty);\n'
                                   '        course = CourseMenuOrder[state->courseSelection];\n')],
 'betweenlook sel,(int)c,(int)d': [('        inDifficulty = CourseInDifficulty[course];\n',
                                    '        DEBUG_PRINT("%d", state->courseSelection, (int)course, '
                                    '(int)inDifficulty);\n'
                                    '        inDifficulty = CourseInDifficulty[course];\n')],
 'beforelook (s32)d': [('        course = CourseMenuOrder[state->courseSelection];\n',
                        '        DEBUG_PRINT("%d", (s32)inDifficulty);\n'
                        '        course = CourseMenuOrder[state->courseSelection];\n')],
 'betweenlook (s32)d': [('        inDifficulty = CourseInDifficulty[course];\n',
                         '        DEBUG_PRINT("%d", (s32)inDifficulty);\n'
                         '        inDifficulty = CourseInDifficulty[course];\n')],
 'beforelook d==1': [('        course = CourseMenuOrder[state->courseSelection];\n',
                      '        DEBUG_PRINT("%d", inDifficulty == 1);\n'
                      '        course = CourseMenuOrder[state->courseSelection];\n')],
 'betweenlook d==1': [('        inDifficulty = CourseInDifficulty[course];\n',
                       '        DEBUG_PRINT("%d", inDifficulty == 1);\n'
                       '        inDifficulty = CourseInDifficulty[course];\n')],
 'beforelook d+0': [('        course = CourseMenuOrder[state->courseSelection];\n',
                     '        DEBUG_PRINT("%d", inDifficulty + 0);\n'
                     '        course = CourseMenuOrder[state->courseSelection];\n')],
 'betweenlook d+0': [('        inDifficulty = CourseInDifficulty[course];\n',
                      '        DEBUG_PRINT("%d", inDifficulty + 0);\n'
                      '        inDifficulty = CourseInDifficulty[course];\n')],
 'beforelook (int)c': [('        course = CourseMenuOrder[state->courseSelection];\n',
                        '        DEBUG_PRINT("%d", (int)course);\n'
                        '        course = CourseMenuOrder[state->courseSelection];\n')],
 'betweenlook (int)c': [('        inDifficulty = CourseInDifficulty[course];\n',
                         '        DEBUG_PRINT("%d", (int)course);\n'
                         '        inDifficulty = CourseInDifficulty[course];\n')],
 'beforelook (s16)d': [('        course = CourseMenuOrder[state->courseSelection];\n',
                        '        DEBUG_PRINT("%d", (s16)inDifficulty);\n'
                        '        course = CourseMenuOrder[state->courseSelection];\n')],
 'betweenlook (s16)d': [('        inDifficulty = CourseInDifficulty[course];\n',
                         '        DEBUG_PRINT("%d", (s16)inDifficulty);\n'
                         '        inDifficulty = CourseInDifficulty[course];\n')],
 'beforelook d!=0': [('        course = CourseMenuOrder[state->courseSelection];\n',
                      '        DEBUG_PRINT("%d", inDifficulty != 0);\n'
                      '        course = CourseMenuOrder[state->courseSelection];\n')],
 'betweenlook d!=0': [('        inDifficulty = CourseInDifficulty[course];\n',
                       '        DEBUG_PRINT("%d", inDifficulty != 0);\n'
                       '        inDifficulty = CourseInDifficulty[course];\n')]}

TRIED = {'inMode_first': "2026-12-04: 18/17 against the source's 2/0; seeded from an earlier agent's scratch file",
 'nested': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'kind_first': "2026-12-04: 18/11 against the source's 2/0; seeded from an earlier agent's scratch file",
 'addr': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'no local': "2026-12-04: 30/4 against the source's 2/0; seeded from an earlier agent's scratch file",
 'nested ifs': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'for loop': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'inDifficulty first in cond': "2026-12-04: 41/14 against the source's 2/0; seeded from an earlier agent's scratch "
                               'file',
 'plus12': "2026-12-04: 3/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'ptr12': "2026-12-04: 51/13 against the source's 2/0; seeded from an earlier agent's scratch file",
 'init0': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'before_loop': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'addr_local': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'addr_local_mode': "2026-12-04: 51/13 against the source's 2/0; seeded from an earlier agent's scratch file",
 'cond_assign_at_end': "2026-12-04: 30/4 against the source's 2/0; seeded from an earlier agent's scratch file",
 't_s16': "2026-12-04: 48/4 against the source's 2/0; seeded from an earlier agent's scratch file",
 't_u16': "2026-12-04: 4/3 against the source's 2/0; seeded from an earlier agent's scratch file",
 't_u8': "2026-12-04: 47/4 against the source's 2/0; seeded from an earlier agent's scratch file",
 't_char': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 't_unsigned char': "2026-12-04: 47/4 against the source's 2/0; seeded from an earlier agent's scratch file",
 't_s32': "2026-12-04: 48/4 against the source's 2/0; seeded from an earlier agent's scratch file",
 't_int': "2026-12-04: 48/4 against the source's 2/0; seeded from an earlier agent's scratch file",
 't_BOOL': "2026-12-04: 48/4 against the source's 2/0; seeded from an earlier agent's scratch file",
 't_u32': "2026-12-04: 48/5 against the source's 2/0; seeded from an earlier agent's scratch file",
 't_signed char': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'store_back': "2026-12-04: 29/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'store_back_in_if': "2026-12-04: 29/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'store_back_after_if': "2026-12-04: 29/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'll_first': "2026-12-04: 0/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'dead_s32_course': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'dead_s32_ext': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'dead_u8': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'dead_ptr': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'dead_float': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'dead_ll': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'dead_ll_d': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'dead_u64_d': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'mode_s16': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'mode_s32': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'diff_s16': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'mode_s16_diff_s16': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'inMode_before_s16': "2026-12-04: 49/6 against the source's 2/0; seeded from an earlier agent's scratch file",
 'inMode_after_s16': "2026-12-04: 49/6 against the source's 2/0; seeded from an earlier agent's scratch file",
 'inMode_decl_first_s16': "2026-12-04: 49/6 against the source's 2/0; seeded from an earlier agent's scratch file",
 'inMode_before_s8': "2026-12-04: 8/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'inMode_after_s8': "2026-12-04: 8/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'inMode_decl_first_s8': "2026-12-04: 8/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'inMode_before_int': "2026-12-04: 49/6 against the source's 2/0; seeded from an earlier agent's scratch file",
 'inMode_after_int': "2026-12-04: 49/6 against the source's 2/0; seeded from an earlier agent's scratch file",
 'inMode_decl_first_int': "2026-12-04: 49/6 against the source's 2/0; seeded from an earlier agent's scratch file",
 'inMode_before_u16': "2026-12-04: 10/5 against the source's 2/0; seeded from an earlier agent's scratch file",
 'inMode_after_u16': "2026-12-04: 10/5 against the source's 2/0; seeded from an earlier agent's scratch file",
 'inMode_decl_first_u16': "2026-12-04: 10/5 against the source's 2/0; seeded from an earlier agent's scratch file",
 'course_s16_start_s32': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'course_s16_start_u16': "2026-12-04: 3/1 against the source's 2/0; seeded from an earlier agent's scratch file",
 'course_s16_start_int': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'course_s32_start_s16': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'course_s32_start_s32': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'course_s32_start_u16': "2026-12-04: 3/1 against the source's 2/0; seeded from an earlier agent's scratch file",
 'course_s32_start_int': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'course_u16_start_s16': "2026-12-04: 3/1 against the source's 2/0; seeded from an earlier agent's scratch file",
 'course_u16_start_s32': "2026-12-04: 3/1 against the source's 2/0; seeded from an earlier agent's scratch file",
 'course_u16_start_u16': "2026-12-04: 4/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'course_u16_start_int': "2026-12-04: 3/1 against the source's 2/0; seeded from an earlier agent's scratch file",
 'course_s8_start_s16': "2026-12-04: 49/3 against the source's 2/0; seeded from an earlier agent's scratch file",
 'course_s8_start_s32': "2026-12-04: 49/3 against the source's 2/0; seeded from an earlier agent's scratch file",
 'course_s8_start_u16': "2026-12-04: 49/4 against the source's 2/0; seeded from an earlier agent's scratch file",
 'course_s8_start_int': "2026-12-04: 49/3 against the source's 2/0; seeded from an earlier agent's scratch file",
 'course_u8_start_s16': "2026-12-04: 49/4 against the source's 2/0; seeded from an earlier agent's scratch file",
 'course_u8_start_s32': "2026-12-04: 49/4 against the source's 2/0; seeded from an earlier agent's scratch file",
 'course_u8_start_u16': "2026-12-04: 49/5 against the source's 2/0; seeded from an earlier agent's scratch file",
 'course_u8_start_int': "2026-12-04: 49/4 against the source's 2/0; seeded from an earlier agent's scratch file",
 'course_u32_start_s16': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'course_u32_start_s32': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'course_u32_start_u16': "2026-12-04: 3/1 against the source's 2/0; seeded from an earlier agent's scratch file",
 'course_u32_start_int': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'inner block': "2026-12-04: 47/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'inner block both': "2026-12-04: 47/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'inner block course': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'both locals': "2026-12-04: 8/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'both locals rev': "2026-12-04: 8/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 'u16 pos0 before': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'u16 pos0 after': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'u16 pos1 before': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'u16 pos1 after': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'u16 pos2 before': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 'u16 pos2 after': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 's16 pos0 before': "2026-12-04: 4/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 's16 pos0 after': "2026-12-04: 4/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 's16 pos1 before': "2026-12-04: 4/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 's16 pos1 after': "2026-12-04: 4/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 's16 pos2 before': "2026-12-04: 4/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 's16 pos2 after': "2026-12-04: 4/2 against the source's 2/0; seeded from an earlier agent's scratch file",
 's32 pos0 before': "2026-12-04: 29/1 against the source's 2/0; seeded from an earlier agent's scratch file",
 's32 pos0 after': "2026-12-04: 29/1 against the source's 2/0; seeded from an earlier agent's scratch file",
 's32 pos1 before': "2026-12-04: 29/1 against the source's 2/0; seeded from an earlier agent's scratch file",
 's32 pos1 after': "2026-12-04: 29/1 against the source's 2/0; seeded from an earlier agent's scratch file",
 's32 pos2 before': "2026-12-04: 30/1 against the source's 2/0; seeded from an earlier agent's scratch file",
 's32 pos2 after': "2026-12-04: 30/1 against the source's 2/0; seeded from an earlier agent's scratch file",
 'swap course/start decl': "2026-12-04: 2/0 against the source's 2/0; seeded from an earlier agent's scratch file",
 's32 x=course / 2 ': "2026-12-05: 2/0 against the source's 2/0",
 's32 x=course / 2 chk': "2026-12-05: 2/0 against the source's 2/0",
 's32 x=course >> 1 ': "2026-12-05: 2/0 against the source's 2/0",
 's32 x=course >> 1 chk': "2026-12-05: 2/0 against the source's 2/0",
 's32 x=course >> 15 ': "2026-12-05: 2/0 against the source's 2/0",
 's32 x=course >> 15 chk': "2026-12-05: 2/0 against the source's 2/0",
 's32 x=course % 2 ': "2026-12-05: 2/0 against the source's 2/0",
 's32 x=course % 2 chk': "2026-12-05: 2/0 against the source's 2/0",
 'int x=course / 2 ': "2026-12-05: 2/0 against the source's 2/0",
 'int x=course / 2 chk': "2026-12-05: 2/0 against the source's 2/0",
 'int x=course >> 1 ': "2026-12-05: 2/0 against the source's 2/0",
 'int x=course >> 1 chk': "2026-12-05: 2/0 against the source's 2/0",
 'int x=course >> 15 ': "2026-12-05: 2/0 against the source's 2/0",
 'int x=course >> 15 chk': "2026-12-05: 2/0 against the source's 2/0",
 'int x=course % 2 ': "2026-12-05: 2/0 against the source's 2/0",
 'int x=course % 2 chk': "2026-12-05: 2/0 against the source's 2/0",
 's16 x=course / 2 ': "2026-12-05: 2/0 against the source's 2/0",
 's16 x=course / 2 chk': "2026-12-05: 2/0 against the source's 2/0",
 's16 x=course >> 1 ': "2026-12-05: 2/0 against the source's 2/0",
 's16 x=course >> 1 chk': "2026-12-05: 2/0 against the source's 2/0",
 's16 x=course >> 15 ': "2026-12-05: 2/0 against the source's 2/0",
 's16 x=course >> 15 chk': "2026-12-05: 2/0 against the source's 2/0",
 's16 x=course % 2 ': "2026-12-05: 2/0 against the source's 2/0",
 's16 x=course % 2 chk': "2026-12-05: 2/0 against the source's 2/0",
 'long long x=course / 2 ': "2026-12-05: 2/0 against the source's 2/0",
 'long long x=course / 2 chk': "2026-12-05: 2/0 against the source's 2/0",
 'long long x=course >> 1 ': "2026-12-05: 2/0 against the source's 2/0",
 'long long x=course >> 1 chk': "2026-12-05: 2/0 against the source's 2/0",
 'long long x=course >> 15 ': "2026-12-05: 2/0 against the source's 2/0",
 'long long x=course >> 15 chk': "2026-12-05: 2/0 against the source's 2/0",
 'long long x=course % 2 ': "2026-12-05: 2/0 against the source's 2/0",
 'long long x=course % 2 chk': "2026-12-05: 2/0 against the source's 2/0",
 's64 x=course / 2 ': "2026-12-05: 2/0 against the source's 2/0",
 's64 x=course / 2 chk': "2026-12-05: 2/0 against the source's 2/0",
 's64 x=course >> 1 ': "2026-12-05: 2/0 against the source's 2/0",
 's64 x=course >> 1 chk': "2026-12-05: 2/0 against the source's 2/0",
 's64 x=course >> 15 ': "2026-12-05: 2/0 against the source's 2/0",
 's64 x=course >> 15 chk': "2026-12-05: 2/0 against the source's 2/0",
 's64 x=course % 2 ': "2026-12-05: 2/0 against the source's 2/0",
 's64 x=course % 2 chk': "2026-12-05: 2/0 against the source's 2/0",
 'll = course': "2026-12-05: 2/0 against the source's 2/0",
 's64 = course': "2026-12-05: 2/0 against the source's 2/0",
 'after course: course < 0': "2026-12-05: 2/0 against the source's 2/0",
 'after inDiff: course < 0': "2026-12-05: 2/0 against the source's 2/0",
 'after course: course >= 10': "2026-12-05: 2/0 against the source's 2/0",
 'after inDiff: course >= 10': "2026-12-05: 2/0 against the source's 2/0",
 'after course: course > 9': "2026-12-05: 2/0 against the source's 2/0",
 'after inDiff: course > 9': "2026-12-05: 2/0 against the source's 2/0",
 'after course: course != 0': "2026-12-05: 2/0 against the source's 2/0",
 'after inDiff: course != 0': "2026-12-05: 2/0 against the source's 2/0",
 'after course: course == 0': "2026-12-05: 2/0 against the source's 2/0",
 'after inDiff: course == 0': "2026-12-05: 2/0 against the source's 2/0",
 'after course: course < 10': "2026-12-05: 2/0 against the source's 2/0",
 'after inDiff: course < 10': "2026-12-05: 2/0 against the source's 2/0",
 'after course: course >= 0': "2026-12-05: 2/0 against the source's 2/0",
 'after inDiff: course >= 0': "2026-12-05: 2/0 against the source's 2/0",
 'after course: course > 0': "2026-12-05: 2/0 against the source's 2/0",
 'after inDiff: course > 0': "2026-12-05: 2/0 against the source's 2/0",
 'after course: (u16)course >= 10': "2026-12-05: 2/0 against the source's 2/0",
 'after inDiff: (u16)course >= 10': "2026-12-05: 2/0 against the source's 2/0",
 'after course: course < 0 || course >= 10': "2026-12-05: 2/0 against the source's 2/0",
 'after inDiff: course < 0 || course >= 10': "2026-12-05: 2/0 against the source's 2/0",
 'after course: inDifficulty != 0': "2026-12-05: 2/0 against the source's 2/0",
 'after inDiff: inDifficulty != 0': "2026-12-05: 2/0 against the source's 2/0",
 'after course: inDifficulty < 0': "2026-12-05: 2/0 against the source's 2/0",
 'after inDiff: inDifficulty < 0': "2026-12-05: 2/0 against the source's 2/0",
 'after course: inDifficulty > 1': "2026-12-05: 2/0 against the source's 2/0",
 'after inDiff: inDifficulty > 1': "2026-12-05: 2/0 against the source's 2/0",
 'after course: course > start': "2026-12-05: 2/0 against the source's 2/0",
 'after inDiff: course > start': "2026-12-05: 2/0 against the source's 2/0",
 'after course: course != start': "2026-12-05: 2/0 against the source's 2/0",
 'after inDiff: course != start': "2026-12-05: 2/0 against the source's 2/0",
 'after course: course < start': "2026-12-05: 2/0 against the source's 2/0",
 'after inDiff: course < start': "2026-12-05: 2/0 against the source's 2/0",
 'after course: tries != 0': "2026-12-05: 2/0 against the source's 2/0",
 'after inDiff: tries != 0': "2026-12-05: 2/0 against the source's 2/0",
 'after course: tries > 0': "2026-12-05: 2/0 against the source's 2/0",
 'after inDiff: tries > 0': "2026-12-05: 2/0 against the source's 2/0",
 'after course: tries < 0': "2026-12-05: 2/0 against the source's 2/0",
 'after inDiff: tries < 0': "2026-12-05: 2/0 against the source's 2/0",
 'after course: state->courseSelection < 0': "2026-12-05: 2/0 against the source's 2/0",
 'after inDiff: state->courseSelection < 0': "2026-12-05: 2/0 against the source's 2/0",
 'cscc_v1: after course (int)c+1': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v1: after course 8-c': "2026-12-06: 6/0 against the source's 2/0",
 'cscc_v1: after course c': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v1: after course c!=0': "2026-12-06: 48/2 against the source's 2/0",
 'cscc_v1: after course c+1': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v1: after course c,d': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v1: after course c/2': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v1: after course c>>1': "2026-12-06: 6/0 against the source's 2/0",
 'cscc_v1: after course d': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v1: after course d!=0': "2026-12-06: 49/8 against the source's 2/0",
 'cscc_v1: after course d/2': "2026-12-06: 49/8 against the source's 2/0",
 'cscc_v1: after course mode': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v1: after course raced': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v1: after course sel': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v1: after course sel/2': "2026-12-06: 4/0 against the source's 2/0",
 'cscc_v1: after course start': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v1: after course tries': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v1: after course tries/2': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v1: after inDiff (int)c+1': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v1: after inDiff 8-c': "2026-12-06: 6/0 against the source's 2/0",
 'cscc_v1: after inDiff c': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v1: after inDiff c!=0': "2026-12-06: 48/2 against the source's 2/0",
 'cscc_v1: after inDiff c+1': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v1: after inDiff c,d': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v1: after inDiff c/2': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v1: after inDiff c>>1': "2026-12-06: 6/0 against the source's 2/0",
 'cscc_v1: after inDiff d': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v1: after inDiff d!=0': "2026-12-06: 53/11 against the source's 2/0",
 'cscc_v1: after inDiff d/2': "2026-12-06: 48/2 against the source's 2/0",
 'cscc_v1: after inDiff mode': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v1: after inDiff raced': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v1: after inDiff sel': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v1: after inDiff sel/2': "2026-12-06: 4/0 against the source's 2/0",
 'cscc_v1: after inDiff start': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v1: after inDiff tries': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v1: after inDiff tries/2': "2026-12-06: 4/0 against the source's 2/0",
 'cscc_v1: before tries (int)c+1': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v1: before tries 8-c': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v1: before tries c': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v1: before tries c!=0': "2026-12-06: 48/2 against the source's 2/0",
 'cscc_v1: before tries c+1': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v1: before tries c,d': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v1: before tries c/2': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v1: before tries c>>1': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v1: before tries d': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v1: before tries d!=0': "2026-12-06: 48/2 against the source's 2/0",
 'cscc_v1: before tries d/2': "2026-12-06: 48/2 against the source's 2/0",
 'cscc_v1: before tries mode': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v1: before tries raced': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v1: before tries sel': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v1: before tries sel/2': "2026-12-06: 8/0 against the source's 2/0",
 'cscc_v1: before tries start': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v1: before tries tries': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v1: before tries tries/2': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: int x=c%2 if afterC': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: int x=c%2 if afterD': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: int x=c%2 print afterC': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: int x=c%2 print afterD': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: int x=c/2 if afterC': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: int x=c/2 if afterD': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: int x=c/2 print afterC': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: int x=c/2 print afterD': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: int x=c>>1 if afterC': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: int x=c>>1 if afterD': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: int x=c>>1 print afterC': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: int x=c>>1 print afterD': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: int x=d/2 if afterC': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: int x=d/2 if afterD': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: int x=d/2 print afterC': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: int x=d/2 print afterD': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: int x=sel/2 if afterC': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: int x=sel/2 if afterD': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: int x=sel/2 print afterC': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: int x=sel/2 print afterD': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: s16 x=c%2 if afterC': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: s16 x=c%2 if afterD': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: s16 x=c%2 print afterC': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: s16 x=c%2 print afterD': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: s16 x=c/2 if afterC': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: s16 x=c/2 if afterD': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: s16 x=c/2 print afterC': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: s16 x=c/2 print afterD': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: s16 x=c>>1 if afterC': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: s16 x=c>>1 if afterD': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: s16 x=c>>1 print afterC': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: s16 x=c>>1 print afterD': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: s16 x=d/2 if afterC': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: s16 x=d/2 if afterD': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: s16 x=d/2 print afterC': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: s16 x=d/2 print afterD': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: s16 x=sel/2 if afterC': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: s16 x=sel/2 if afterD': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: s16 x=sel/2 print afterC': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: s16 x=sel/2 print afterD': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: s32 x=c%2 if afterC': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: s32 x=c%2 if afterD': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: s32 x=c%2 print afterC': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: s32 x=c%2 print afterD': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: s32 x=c/2 if afterC': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: s32 x=c/2 if afterD': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: s32 x=c/2 print afterC': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: s32 x=c/2 print afterD': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: s32 x=c>>1 if afterC': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: s32 x=c>>1 if afterD': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: s32 x=c>>1 print afterC': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: s32 x=c>>1 print afterD': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: s32 x=d/2 if afterC': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: s32 x=d/2 if afterD': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: s32 x=d/2 print afterC': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: s32 x=d/2 print afterD': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: s32 x=sel/2 if afterC': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: s32 x=sel/2 if afterD': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: s32 x=sel/2 print afterC': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v2: s32 x=sel/2 print afterD': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v3: c<0 | (s32)c/4': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c<0 | (s32)c/4 printfirst': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c<0 | 8-c': "2026-12-06: 6/0 against the source's 2/0",
 'cscc_v3: c<0 | 8-c printfirst': "2026-12-06: 6/0 against the source's 2/0",
 'cscc_v3: c<0 | 9-c': "2026-12-06: 6/0 against the source's 2/0",
 'cscc_v3: c<0 | 9-c printfirst': "2026-12-06: 6/0 against the source's 2/0",
 'cscc_v3: c<0 | c': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v3: c<0 | c printfirst': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v3: c<0 | c%2': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c<0 | c%2 printfirst': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c<0 | c-1': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v3: c<0 | c-1 printfirst': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v3: c<0 | c/2': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c<0 | c/2 int': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c<0 | c/2 int printfirst': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c<0 | c/2 printfirst': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c<0 | c>>1': "2026-12-06: 6/0 against the source's 2/0",
 'cscc_v3: c<0 | c>>1 printfirst': "2026-12-06: 6/0 against the source's 2/0",
 'cscc_v3: c<0||c>9 | (s32)c/4': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c<0||c>9 | (s32)c/4 printfirst': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c<0||c>9 | c': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v3: c<0||c>9 | c printfirst': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v3: c<0||c>9 | c%2': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c<0||c>9 | c%2 printfirst': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c<0||c>9 | c-1': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v3: c<0||c>9 | c-1 printfirst': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v3: c<0||c>9 | c/2': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c<0||c>9 | c/2 int': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c<0||c>9 | c/2 int printfirst': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c<0||c>9 | c/2 printfirst': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c<0||c>=10 print inside | (s32)c/4': "2026-12-06: 57/12 against the source's 2/0",
 'cscc_v3: c<0||c>=10 print inside | 8-c': "2026-12-06: 57/12 against the source's 2/0",
 'cscc_v3: c<0||c>=10 print inside | 9-c': "2026-12-06: 57/12 against the source's 2/0",
 'cscc_v3: c<0||c>=10 print inside | c': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v3: c<0||c>=10 print inside | c%2': "2026-12-06: 57/12 against the source's 2/0",
 'cscc_v3: c<0||c>=10 print inside | c-1': "2026-12-06: 12/10 against the source's 2/0",
 'cscc_v3: c<0||c>=10 print inside | c/2': "2026-12-06: 57/12 against the source's 2/0",
 'cscc_v3: c<0||c>=10 print inside | c/2 int': "2026-12-06: 57/12 against the source's 2/0",
 'cscc_v3: c<0||c>=10 print inside | c>>1': "2026-12-06: 57/12 against the source's 2/0",
 'cscc_v3: c<0||c>=10 | (s32)c/4': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c<0||c>=10 | (s32)c/4 printfirst': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c<0||c>=10 | c': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v3: c<0||c>=10 | c printfirst': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v3: c<0||c>=10 | c%2': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c<0||c>=10 | c%2 printfirst': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c<0||c>=10 | c-1': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v3: c<0||c>=10 | c-1 printfirst': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v3: c<0||c>=10 | c/2': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c<0||c>=10 | c/2 int': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c<0||c>=10 | c/2 int printfirst': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c<0||c>=10 | c/2 printfirst': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c<0||c>=8 | (s32)c/4': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c<0||c>=8 | (s32)c/4 printfirst': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c<0||c>=8 | c': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v3: c<0||c>=8 | c printfirst': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v3: c<0||c>=8 | c%2': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c<0||c>=8 | c%2 printfirst': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c<0||c>=8 | c-1': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v3: c<0||c>=8 | c-1 printfirst': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v3: c<0||c>=8 | c/2': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c<0||c>=8 | c/2 int': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c<0||c>=8 | c/2 int printfirst': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c<0||c>=8 | c/2 printfirst': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c<1||c>8 | (s32)c/4': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c<1||c>8 | (s32)c/4 printfirst': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c<1||c>8 | c': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v3: c<1||c>8 | c printfirst': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v3: c<1||c>8 | c%2': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c<1||c>8 | c%2 printfirst': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c<1||c>8 | c-1': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v3: c<1||c>8 | c-1 printfirst': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v3: c<1||c>8 | c/2': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c<1||c>8 | c/2 int': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c<1||c>8 | c/2 int printfirst': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c<1||c>8 | c/2 printfirst': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c>=0&&c<10 | (s32)c/4': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c>=0&&c<10 | (s32)c/4 printfirst': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c>=0&&c<10 | c': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v3: c>=0&&c<10 | c printfirst': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v3: c>=0&&c<10 | c%2': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c>=0&&c<10 | c%2 printfirst': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c>=0&&c<10 | c-1': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v3: c>=0&&c<10 | c-1 printfirst': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v3: c>=0&&c<10 | c/2': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c>=0&&c<10 | c/2 int': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c>=0&&c<10 | c/2 int printfirst': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c>=0&&c<10 | c/2 printfirst': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c>=10 | (s32)c/4': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c>=10 | (s32)c/4 printfirst': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c>=10 | 8-c': "2026-12-06: 6/0 against the source's 2/0",
 'cscc_v3: c>=10 | 8-c printfirst': "2026-12-06: 6/0 against the source's 2/0",
 'cscc_v3: c>=10 | 9-c': "2026-12-06: 6/0 against the source's 2/0",
 'cscc_v3: c>=10 | 9-c printfirst': "2026-12-06: 6/0 against the source's 2/0",
 'cscc_v3: c>=10 | c': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v3: c>=10 | c printfirst': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v3: c>=10 | c%2': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c>=10 | c%2 printfirst': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c>=10 | c-1': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v3: c>=10 | c-1 printfirst': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v3: c>=10 | c/2': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c>=10 | c/2 int': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c>=10 | c/2 int printfirst': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c>=10 | c/2 printfirst': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: c>=10 | c>>1': "2026-12-06: 6/0 against the source's 2/0",
 'cscc_v3: c>=10 | c>>1 printfirst': "2026-12-06: 6/0 against the source's 2/0",
 'cscc_v3: none | (s32)c/4': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: none | 8-c': "2026-12-06: 6/0 against the source's 2/0",
 'cscc_v3: none | 9-c': "2026-12-06: 6/0 against the source's 2/0",
 'cscc_v3: none | c': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v3: none | c%2': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: none | c-1': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v3: none | c/2': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: none | c/2 int': "2026-12-06: 27/0 against the source's 2/0",
 'cscc_v3: none | c>>1': "2026-12-06: 6/0 against the source's 2/0",
 'cscc_v4: chk+print !course': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v4: chk+print (course + 1) >> 1': "2026-12-06: 48/2 against the source's 2/0",
 'cscc_v4: chk+print (u32)course < 10': "2026-12-06: 51/6 against the source's 2/0",
 'cscc_v4: chk+print -course': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v4: chk+print CourseInMode[course] != 0': "2026-12-06: 54/13 against the source's 2/0",
 'cscc_v4: chk+print course != 0': "2026-12-06: 48/2 against the source's 2/0",
 'cscc_v4: chk+print course != start': "2026-12-06: 48/2 against the source's 2/0",
 'cscc_v4: chk+print course != state->courseSelection': "2026-12-06: 48/2 against the source's 2/0",
 'cscc_v4: chk+print course & 1': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v4: chk+print course * 2': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v4: chk+print course - start': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v4: chk+print course - state->courseSelection': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v4: chk+print course < 5': "2026-12-06: 53/11 against the source's 2/0",
 'cscc_v4: chk+print course == 0': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v4: chk+print course > 0': "2026-12-06: 53/11 against the source's 2/0",
 'cscc_v4: chk+print course >= 0': "2026-12-06: 55/13 against the source's 2/0",
 'cscc_v4: chk+print course ? 1 : 0': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v4: chk+print course, course != 0': "2026-12-06: 48/2 against the source's 2/0",
 'cscc_v4: chk+print inDifficulty': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v4: chk+print inDifficulty != 0': "2026-12-06: 49/8 against the source's 2/0",
 'cscc_v4: chk+print start - course': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v4: chk+print state->courseSelection != 0': "2026-12-06: 55/13 against the source's 2/0",
 'cscc_v4: chk+print state->courseSelection - course': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v4: chk+print tries != 0': "2026-12-06: 48/2 against the source's 2/0",
 'cscc_v4: chk, print after inDiff !course': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v4: chk, print after inDiff (course + 1) >> 1': "2026-12-06: 48/2 against the source's 2/0",
 'cscc_v4: chk, print after inDiff (u32)course < 10': "2026-12-06: 56/15 against the source's 2/0",
 'cscc_v4: chk, print after inDiff -course': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v4: chk, print after inDiff CourseInMode[course] != 0': "2026-12-06: 54/13 against the source's 2/0",
 'cscc_v4: chk, print after inDiff course != 0': "2026-12-06: 48/2 against the source's 2/0",
 'cscc_v4: chk, print after inDiff course != start': "2026-12-06: 48/2 against the source's 2/0",
 'cscc_v4: chk, print after inDiff course != state->courseSelection': "2026-12-06: 48/2 against the source's 2/0",
 'cscc_v4: chk, print after inDiff course & 1': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v4: chk, print after inDiff course * 2': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v4: chk, print after inDiff course - start': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v4: chk, print after inDiff course - state->courseSelection': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v4: chk, print after inDiff course < 5': "2026-12-06: 53/11 against the source's 2/0",
 'cscc_v4: chk, print after inDiff course == 0': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v4: chk, print after inDiff course > 0': "2026-12-06: 53/11 against the source's 2/0",
 'cscc_v4: chk, print after inDiff course >= 0': "2026-12-06: 55/13 against the source's 2/0",
 'cscc_v4: chk, print after inDiff course ? 1 : 0': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v4: chk, print after inDiff course, course != 0': "2026-12-06: 48/2 against the source's 2/0",
 'cscc_v4: chk, print after inDiff inDifficulty': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v4: chk, print after inDiff inDifficulty != 0': "2026-12-06: 53/11 against the source's 2/0",
 'cscc_v4: chk, print after inDiff start - course': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v4: chk, print after inDiff state->courseSelection != 0': "2026-12-06: 53/11 against the source's 2/0",
 'cscc_v4: chk, print after inDiff state->courseSelection - course': "2026-12-06: 2/0 against the source's 2/0",
 'cscc_v4: chk, print after inDiff tries != 0': "2026-12-06: 48/2 against the source's 2/0",
 'cscc_v3: c<0||c>9 | 8-c': "2026-12-06: 0/0 against the source's 2/0; matches; invented arithmetic for a dead carry "
                            'op; fakematch',
 'cscc_v3: c<0||c>9 | 8-c printfirst': "2026-12-06: 0/0 against the source's 2/0; matches; invented arithmetic for a "
                                       'dead carry op; fakematch',
 'cscc_v3: c<0||c>9 | 9-c': "2026-12-06: 0/0 against the source's 2/0; matches; invented arithmetic for a dead carry "
                            'op; fakematch',
 'cscc_v3: c<0||c>9 | 9-c printfirst': "2026-12-06: 0/0 against the source's 2/0; matches; invented arithmetic for a "
                                       'dead carry op; fakematch',
 'cscc_v3: c<0||c>9 | c>>1': "2026-12-06: 0/0 against the source's 2/0; matches; invented arithmetic for a dead carry "
                             'op; fakematch',
 'cscc_v3: c<0||c>9 | c>>1 printfirst': "2026-12-06: 0/0 against the source's 2/0; matches; invented arithmetic for a "
                                        'dead carry op; fakematch',
 'cscc_v3: c<0||c>=10 | 8-c': "2026-12-06: 0/0 against the source's 2/0; matches; invented arithmetic for a dead carry "
                              'op; fakematch',
 'cscc_v3: c<0||c>=10 | 8-c printfirst': "2026-12-06: 0/0 against the source's 2/0; matches; invented arithmetic for a "
                                         'dead carry op; fakematch',
 'cscc_v3: c<0||c>=10 | 9-c': "2026-12-06: 0/0 against the source's 2/0; matches; invented arithmetic for a dead carry "
                              'op; fakematch',
 'cscc_v3: c<0||c>=10 | 9-c printfirst': "2026-12-06: 0/0 against the source's 2/0; matches; invented arithmetic for a "
                                         'dead carry op; fakematch',
 'cscc_v3: c<0||c>=10 | c>>1': "2026-12-06: 0/0 against the source's 2/0; matches; invented arithmetic for a dead "
                               'carry op; fakematch',
 'cscc_v3: c<0||c>=10 | c>>1 printfirst': "2026-12-06: 0/0 against the source's 2/0; matches; invented arithmetic for "
                                          'a dead carry op; fakematch',
 'cscc_v3: c<0||c>=8 | 8-c': "2026-12-06: 0/0 against the source's 2/0; matches; invented arithmetic for a dead carry "
                             'op; fakematch',
 'cscc_v3: c<0||c>=8 | 8-c printfirst': "2026-12-06: 0/0 against the source's 2/0; matches; invented arithmetic for a "
                                        'dead carry op; fakematch',
 'cscc_v3: c<0||c>=8 | 9-c': "2026-12-06: 0/0 against the source's 2/0; matches; invented arithmetic for a dead carry "
                             'op; fakematch',
 'cscc_v3: c<0||c>=8 | 9-c printfirst': "2026-12-06: 0/0 against the source's 2/0; matches; invented arithmetic for a "
                                        'dead carry op; fakematch',
 'cscc_v3: c<0||c>=8 | c>>1': "2026-12-06: 0/0 against the source's 2/0; matches; invented arithmetic for a dead carry "
                              'op; fakematch',
 'cscc_v3: c<0||c>=8 | c>>1 printfirst': "2026-12-06: 0/0 against the source's 2/0; matches; invented arithmetic for a "
                                         'dead carry op; fakematch',
 'cscc_v3: c<1||c>8 | 8-c': "2026-12-06: 0/0 against the source's 2/0; matches; invented arithmetic for a dead carry "
                            'op; fakematch',
 'cscc_v3: c<1||c>8 | 8-c printfirst': "2026-12-06: 0/0 against the source's 2/0; matches; invented arithmetic for a "
                                       'dead carry op; fakematch',
 'cscc_v3: c<1||c>8 | 9-c': "2026-12-06: 0/0 against the source's 2/0; matches; invented arithmetic for a dead carry "
                            'op; fakematch',
 'cscc_v3: c<1||c>8 | 9-c printfirst': "2026-12-06: 0/0 against the source's 2/0; matches; invented arithmetic for a "
                                       'dead carry op; fakematch',
 'cscc_v3: c<1||c>8 | c>>1': "2026-12-06: 0/0 against the source's 2/0; matches; invented arithmetic for a dead carry "
                             'op; fakematch',
 'cscc_v3: c<1||c>8 | c>>1 printfirst': "2026-12-06: 0/0 against the source's 2/0; matches; invented arithmetic for a "
                                        'dead carry op; fakematch',
 'cscc_v3: c>=0&&c<10 | 8-c': "2026-12-06: 0/0 against the source's 2/0; matches; invented arithmetic for a dead carry "
                              'op; fakematch',
 'cscc_v3: c>=0&&c<10 | 8-c printfirst': "2026-12-06: 0/0 against the source's 2/0; matches; invented arithmetic for a "
                                         'dead carry op; fakematch',
 'cscc_v3: c>=0&&c<10 | 9-c': "2026-12-06: 0/0 against the source's 2/0; matches; invented arithmetic for a dead carry "
                              'op; fakematch',
 'cscc_v3: c>=0&&c<10 | 9-c printfirst': "2026-12-06: 0/0 against the source's 2/0; matches; invented arithmetic for a "
                                         'dead carry op; fakematch',
 'cscc_v3: c>=0&&c<10 | c>>1': "2026-12-06: 0/0 against the source's 2/0; matches; invented arithmetic for a dead "
                               'carry op; fakematch',
 'cscc_v3: c>=0&&c<10 | c>>1 printfirst': "2026-12-06: 0/0 against the source's 2/0; matches; invented arithmetic for "
                                          'a dead carry op; fakematch',
 'cscc_v4: chk+print 1 - course': "2026-12-06: 0/0 against the source's 2/0; matches; invented arithmetic for a dead "
                                  'carry op; fakematch',
 'cscc_v4: chk+print 10 - course': "2026-12-06: 0/0 against the source's 2/0; matches; invented arithmetic for a dead "
                                   'carry op; fakematch',
 'cscc_v4: chk+print 7 - course': "2026-12-06: 0/0 against the source's 2/0; matches; invented arithmetic for a dead "
                                  'carry op; fakematch',
 'cscc_v4: chk+print course >> 2': "2026-12-06: 0/0 against the source's 2/0; matches; invented arithmetic for a dead "
                                   'carry op; fakematch',
 'cscc_v4: chk, print after inDiff 1 - course': "2026-12-06: 0/0 against the source's 2/0; matches; invented "
                                                'arithmetic for a dead carry op; fakematch',
 'cscc_v4: chk, print after inDiff 10 - course': "2026-12-06: 0/0 against the source's 2/0; matches; invented "
                                                 'arithmetic for a dead carry op; fakematch',
 'cscc_v4: chk, print after inDiff 7 - course': "2026-12-06: 0/0 against the source's 2/0; matches; invented "
                                                'arithmetic for a dead carry op; fakematch',
 'cscc_v4: chk, print after inDiff course >> 1': "2026-12-06: 0/0 against the source's 2/0; matches; invented "
                                                 'arithmetic for a dead carry op; fakematch',
 'cscc_v4: chk, print after inDiff course >> 2': "2026-12-06: 0/0 against the source's 2/0; matches; invented "
                                                 'arithmetic for a dead carry op; fakematch',
 'Aif 8 - course': "2026-12-06: 0/0 against the source's 2/0; fakematch",
 'Aif course >> 1': "2026-12-06: 0/0 against the source's 2/0; fakematch",
 'A 8 - course': "2026-12-06: 6/0 against the source's 2/0",
 'A course % 10': "2026-12-06: 50/7 against the source's 2/0",
 'A course % 2': "2026-12-06: 27/0 against the source's 2/0",
 'A course % 3': "2026-12-06: 50/7 against the source's 2/0",
 'A course % 5': "2026-12-06: 50/7 against the source's 2/0",
 'A course - 1': "2026-12-06: 2/0 against the source's 2/0",
 'A course / 10': "2026-12-06: 50/7 against the source's 2/0",
 'A course / 2': "2026-12-06: 27/0 against the source's 2/0",
 'A course / 3': "2026-12-06: 50/7 against the source's 2/0",
 'A course / 5': "2026-12-06: 50/7 against the source's 2/0",
 'A course >> 1': "2026-12-06: 6/0 against the source's 2/0",
 'A course, course / 10': "2026-12-06: 50/7 against the source's 2/0",
 'A state->courseSelection % 10': "2026-12-06: 50/7 against the source's 2/0",
 'A state->courseSelection - 1': "2026-12-06: 2/0 against the source's 2/0",
 'A state->courseSelection / 10': "2026-12-06: 50/7 against the source's 2/0",
 'A state->courseSelection >> 1': "2026-12-06: 4/0 against the source's 2/0",
 'A tries % 10': "2026-12-06: 50/9 against the source's 2/0",
 'A tries / 10': "2026-12-06: 50/9 against the source's 2/0",
 'A tries >> 1': "2026-12-06: 2/0 against the source's 2/0",
 'Aif course % 10': "2026-12-06: 50/7 against the source's 2/0",
 'Aif course % 2': "2026-12-06: 27/0 against the source's 2/0",
 'Aif course % 3': "2026-12-06: 50/7 against the source's 2/0",
 'Aif course % 5': "2026-12-06: 50/7 against the source's 2/0",
 'Aif course - 1': "2026-12-06: 2/0 against the source's 2/0",
 'Aif course / 10': "2026-12-06: 50/7 against the source's 2/0",
 'Aif course / 2': "2026-12-06: 27/0 against the source's 2/0",
 'Aif course / 3': "2026-12-06: 50/7 against the source's 2/0",
 'Aif course / 5': "2026-12-06: 50/7 against the source's 2/0",
 'Aif course, course / 10': "2026-12-06: 50/7 against the source's 2/0",
 'Aif state->courseSelection % 10': "2026-12-06: 50/7 against the source's 2/0",
 'Aif state->courseSelection - 1': "2026-12-06: 2/0 against the source's 2/0",
 'Aif state->courseSelection / 10': "2026-12-06: 50/7 against the source's 2/0",
 'Aif state->courseSelection >> 1': "2026-12-06: 4/0 against the source's 2/0",
 'Aif tries % 10': "2026-12-06: 50/7 against the source's 2/0",
 'Aif tries / 10': "2026-12-06: 50/7 against the source's 2/0",
 'Aif tries >> 1': "2026-12-06: 4/0 against the source's 2/0",
 'B 8 - course': "2026-12-06: 6/0 against the source's 2/0",
 'B course % 10': "2026-12-06: 50/7 against the source's 2/0",
 'B course % 2': "2026-12-06: 27/0 against the source's 2/0",
 'B course % 3': "2026-12-06: 50/7 against the source's 2/0",
 'B course % 5': "2026-12-06: 50/7 against the source's 2/0",
 'B course - 1': "2026-12-06: 2/0 against the source's 2/0",
 'B course / 10': "2026-12-06: 55/12 against the source's 2/0",
 'B course / 2': "2026-12-06: 27/0 against the source's 2/0",
 'B course / 3': "2026-12-06: 50/7 against the source's 2/0",
 'B course / 5': "2026-12-06: 55/12 against the source's 2/0",
 'B course >> 1': "2026-12-06: 6/0 against the source's 2/0",
 'B course, course / 10': "2026-12-06: 55/12 against the source's 2/0",
 'B state->courseSelection % 10': "2026-12-06: 50/7 against the source's 2/0",
 'B state->courseSelection - 1': "2026-12-06: 2/0 against the source's 2/0",
 'B state->courseSelection / 10': "2026-12-06: 55/12 against the source's 2/0",
 'B state->courseSelection >> 1': "2026-12-06: 4/0 against the source's 2/0",
 'B tries % 10': "2026-12-06: 50/7 against the source's 2/0",
 'B tries / 10': "2026-12-06: 50/7 against the source's 2/0",
 'B tries >> 1': "2026-12-06: 4/0 against the source's 2/0",
 'C 8 - course': "2026-12-06: 2/0 against the source's 2/0",
 'C course % 10': "2026-12-06: 50/7 against the source's 2/0",
 'C course % 2': "2026-12-06: 2/0 against the source's 2/0",
 'C course % 3': "2026-12-06: 50/6 against the source's 2/0",
 'C course % 5': "2026-12-06: 50/7 against the source's 2/0",
 'C course - 1': "2026-12-06: 2/0 against the source's 2/0",
 'C course / 10': "2026-12-06: 50/7 against the source's 2/0",
 'C course / 2': "2026-12-06: 2/0 against the source's 2/0",
 'C course / 3': "2026-12-06: 50/6 against the source's 2/0",
 'C course / 5': "2026-12-06: 50/7 against the source's 2/0",
 'C course >> 1': "2026-12-06: 2/0 against the source's 2/0",
 'C course, course / 10': "2026-12-06: 50/7 against the source's 2/0",
 'C state->courseSelection % 10': "2026-12-06: 55/12 against the source's 2/0",
 'C state->courseSelection - 1': "2026-12-06: 2/0 against the source's 2/0",
 'C state->courseSelection / 10': "2026-12-06: 55/12 against the source's 2/0",
 'C state->courseSelection >> 1': "2026-12-06: 8/0 against the source's 2/0",
 'C tries % 10': "2026-12-06: 50/7 against the source's 2/0",
 'C tries / 10': "2026-12-06: 50/7 against the source's 2/0",
 'C tries >> 1': "2026-12-06: 2/0 against the source's 2/0",
 'top_trace3': "2026-12-07: 2/0 against the source's 2/0",
 'top_trace2': "2026-12-07: 2/0 against the source's 2/0",
 'top_trace_diff': "2026-12-07: 2/0 against the source's 2/0",
 'look_trace_sel_diff': "2026-12-07: 0/0 against the source's 2/0",
 'look_trace_course_diff': "2026-12-07: 0/0 against the source's 2/0",
 'look_trace3': "2026-12-07: 0/0 against the source's 2/0",
 'top_after_add_trace': "2026-12-07: 2/0 against the source's 2/0",
 'init_and_top': "2026-12-07: 4/2 against the source's 2/0",
 'end_trace': "2026-12-07: 2/0 against the source's 2/0",
 'giveup_before_cd': "2026-12-07: 2/0 against the source's 2/0",
 'giveup_after_cd': "2026-12-07: 2/0 against the source's 2/0",
 'afterchk_cd': "2026-12-07: 2/0 against the source's 2/0",
 'giveup_before_d': "2026-12-07: 2/0 against the source's 2/0",
 'giveup_after_d': "2026-12-07: 2/0 against the source's 2/0",
 'afterchk_d': "2026-12-07: 2/0 against the source's 2/0",
 'giveup_before_tcd': "2026-12-07: 2/0 against the source's 2/0",
 'giveup_after_tcd': "2026-12-07: 2/0 against the source's 2/0",
 'afterchk_tcd': "2026-12-07: 2/0 against the source's 2/0",
 'giveup_before_cd(int)': "2026-12-07: 2/0 against the source's 2/0",
 'giveup_after_cd(int)': "2026-12-07: 55/13 against the source's 2/0",
 'afterchk_cd(int)': "2026-12-07: 2/0 against the source's 2/0",
 'giveup_before_d(int)': "2026-12-07: 2/0 against the source's 2/0",
 'giveup_after_d(int)': "2026-12-07: 8/6 against the source's 2/0",
 'afterchk_d(int)': "2026-12-07: 2/0 against the source's 2/0",
 'giveup_before_tcd(int)': "2026-12-07: 2/0 against the source's 2/0",
 'giveup_after_tcd(int)': "2026-12-07: 55/13 against the source's 2/0",
 'afterchk_tcd(int)': "2026-12-07: 2/0 against the source's 2/0",
 'beforelook c,(int)d': "2026-12-07: 0/0 against the source's 2/0; fakematch",
 'betweenlook c,(int)d': "2026-12-07: 0/0 against the source's 2/0; fakematch",
 'beforelook (int)c,d': "2026-12-07: 2/0 against the source's 2/0; fakematch",
 'betweenlook (int)c,d': "2026-12-07: 2/0 against the source's 2/0; fakematch",
 'beforelook (int)d': "2026-12-07: 0/0 against the source's 2/0; fakematch",
 'betweenlook (int)d': "2026-12-07: 0/0 against the source's 2/0; fakematch",
 'beforelook sel,c,d': "2026-12-07: 2/0 against the source's 2/0; fakematch",
 'betweenlook sel,c,d': "2026-12-07: 2/0 against the source's 2/0; fakematch",
 'beforelook sel,(int)c,(int)d': "2026-12-07: 0/0 against the source's 2/0; fakematch",
 'betweenlook sel,(int)c,(int)d': "2026-12-07: 6/0 against the source's 2/0; fakematch",
 'beforelook (s32)d': "2026-12-07: 0/0 against the source's 2/0; fakematch",
 'betweenlook (s32)d': "2026-12-07: 0/0 against the source's 2/0; fakematch",
 'beforelook d==1': "2026-12-07: 49/8 against the source's 2/0; fakematch",
 'betweenlook d==1': "2026-12-07: 49/8 against the source's 2/0; fakematch",
 'beforelook d+0': "2026-12-07: 0/0 against the source's 2/0; fakematch",
 'betweenlook d+0': "2026-12-07: 0/0 against the source's 2/0; fakematch",
 'beforelook (int)c': "2026-12-07: 2/0 against the source's 2/0; fakematch",
 'betweenlook (int)c': "2026-12-07: 2/0 against the source's 2/0; fakematch",
 'beforelook (s16)d': "2026-12-07: 0/0 against the source's 2/0; fakematch",
 'betweenlook (s16)d': "2026-12-07: 0/0 against the source's 2/0; fakematch",
 'beforelook d!=0': "2026-12-07: 49/8 against the source's 2/0; fakematch",
 'betweenlook d!=0': "2026-12-07: 49/8 against the source's 2/0; fakematch"}
