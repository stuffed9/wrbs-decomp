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
                                               '        }\n')]}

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
 'after inDiff: state->courseSelection < 0': "2026-12-05: 2/0 against the source's 2/0"}
