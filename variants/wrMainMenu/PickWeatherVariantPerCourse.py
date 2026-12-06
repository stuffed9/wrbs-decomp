# Spellings tried on wrMainMenu:PickWeatherVariantPerCourse, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'fc_value': [('    u8* forecast;\n', '    u8 forecast;\n'),
              ('            forecast = &WeatherForecast[race];\n', '            forecast = WeatherForecast[race];\n'),
              ('if (*forecast == ', 'if (forecast == ')],
 'n_after_memset': [('            n = 0;\n'
                     '            memset(candidates, 0, sizeof(candidates));\n'
                     '            forecast = &WeatherForecast[race];\n',
                     '            memset(candidates, 0, sizeof(candidates));\n'
                     '            n = 0;\n'
                     '            forecast = &WeatherForecast[race];\n')],
 'p_before_memset': [('            n = 0;\n'
                      '            memset(candidates, 0, sizeof(candidates));\n'
                      '            forecast = &WeatherForecast[race];\n',
                      '            n = 0;\n'
                      '            p = candidates;\n'
                      '            memset(candidates, 0, sizeof(candidates));\n'
                      '            forecast = &WeatherForecast[race];\n'),
                     ('            p = candidates;\n            for', '            for')],
 'fc_offset': [('    u8* forecast;\n', '    u8* forecast;\n    s32 r;\n'),
               ('            n = 0;\n'
                '            memset(candidates, 0, sizeof(candidates));\n'
                '            forecast = &WeatherForecast[race];\n',
                '            n = 0;\n'
                '            r = race;\n'
                '            memset(candidates, 0, sizeof(candidates));\n'
                '            forecast = WeatherForecast + r;\n')],
 'memset_n': [('            n = 0;\n'
               '            memset(candidates, 0, sizeof(candidates));\n'
               '            forecast = &WeatherForecast[race];\n',
               '            memset(candidates, n = 0, sizeof(candidates));\n'
               '            forecast = &WeatherForecast[race];\n')],
 'store_var_ptr': [('            CourseVariantPerRace[course][race] = variant;\n',
                    '            *(CourseVariantPerRace[course] + race) = variant;\n')],
 'r_first': [('    u8* forecast;\n', '    u8* forecast;\n    s32 r;\n'),
             ('            n = 0;\n'
              '            memset(candidates, 0, sizeof(candidates));\n'
              '            forecast = &WeatherForecast[race];\n',
              '            r = race;\n'
              '            n = 0;\n'
              '            memset(candidates, 0, sizeof(candidates));\n'
              '            forecast = &WeatherForecast[r];\n')],
 'r_first_store': [('    u8* forecast;\n', '    u8* forecast;\n    s32 r;\n'),
                   ('            n = 0;\n'
                    '            memset(candidates, 0, sizeof(candidates));\n'
                    '            forecast = &WeatherForecast[race];\n',
                    '            r = race;\n'
                    '            n = 0;\n'
                    '            memset(candidates, 0, sizeof(candidates));\n'
                    '            forecast = &WeatherForecast[r];\n'),
                   ('            CourseVariantPerRace[course][race] = variant;\n',
                    '            CourseVariantPerRace[course][r] = variant;\n')],
 'r_first_int': [('    u8* forecast;\n', '    u8* forecast;\n    int r;\n'),
                 ('            n = 0;\n'
                  '            memset(candidates, 0, sizeof(candidates));\n'
                  '            forecast = &WeatherForecast[race];\n',
                  '            r = race;\n'
                  '            n = 0;\n'
                  '            memset(candidates, 0, sizeof(candidates));\n'
                  '            forecast = &WeatherForecast[r];\n')],
 'h_all_s16': [('    s16 pick;\n'
                '    u8 n;\n'
                '    s16 variant;\n'
                '    u8 candidates[8];\n'
                '    u8* p;\n'
                '    u8* forecast;\n'
                '    s16 i;\n',
                ''),
               ('void PickWeatherVariantPerCourse(void) {\n',
                'static inline s16 PickWeatherVariant(s16 course, s16 race, s16 first, s16 count) {\n'
                '    s16 pick;\n'
                '    u8 n;\n'
                '    s16 variant;\n'
                '    u8 candidates[8];\n'
                '    u8* p;\n'
                '    u8* forecast;\n'
                '    s16 i;\n'
                '\n'
                '    n = 0;\n'
                '    memset(candidates, 0, sizeof(candidates));\n'
                '    forecast = &WeatherForecast[race];\n'
                '    p = candidates;\n'
                '    for (i = first; i < first + count; i++) {\n'
                '        if (*forecast == CourseVariantFiles[course][i].weatherType) {\n'
                '            *p++ = i;\n'
                '            n++;\n'
                '        }\n'
                '    }\n'
                '    if (n == 0 || n > count) {\n'
                '        variant = first;\n'
                '    } else {\n'
                '        if (GameKind.kind == 1 || PasswordScreenActive != 0) {\n'
                '            pick = 0;\n'
                '        } else {\n'
                '            pick = rand() % n;\n'
                '        }\n'
                '        variant = candidates[pick];\n'
                '    }\n'
                '    return variant;\n'
                '}\n'
                '\n'
                'void PickWeatherVariantPerCourse(void) {\n'),
               ('            n = 0;\n'
                '            memset(candidates, 0, sizeof(candidates));\n'
                '            forecast = &WeatherForecast[race];\n'
                '            p = candidates;\n'
                '            for (i = first; i < first + count; i++) {\n'
                '                if (*forecast == CourseVariantFiles[course][i].weatherType) {\n'
                '                    *p++ = i;\n'
                '                    n++;\n'
                '                }\n'
                '            }\n'
                '            if (n == 0 || n > count) {\n'
                '                variant = first;\n'
                '            } else {\n'
                '                if (GameKind.kind == 1 || PasswordScreenActive != 0) {\n'
                '                    pick = 0;\n'
                '                } else {\n'
                '                    pick = rand() % n;\n'
                '                }\n'
                '                variant = candidates[pick];\n'
                '            }\n'
                '            CourseVariantPerRace[course][race] = variant;\n',
                '            CourseVariantPerRace[course][race] = PickWeatherVariant(course, race, first, count);\n')],
 'h_race_s32': [('    s16 pick;\n'
                 '    u8 n;\n'
                 '    s16 variant;\n'
                 '    u8 candidates[8];\n'
                 '    u8* p;\n'
                 '    u8* forecast;\n'
                 '    s16 i;\n',
                 ''),
                ('void PickWeatherVariantPerCourse(void) {\n',
                 'static inline s16 PickWeatherVariant(s16 course, s32 race, s16 first, s16 count) {\n'
                 '    s16 pick;\n'
                 '    u8 n;\n'
                 '    s16 variant;\n'
                 '    u8 candidates[8];\n'
                 '    u8* p;\n'
                 '    u8* forecast;\n'
                 '    s16 i;\n'
                 '\n'
                 '    n = 0;\n'
                 '    memset(candidates, 0, sizeof(candidates));\n'
                 '    forecast = &WeatherForecast[race];\n'
                 '    p = candidates;\n'
                 '    for (i = first; i < first + count; i++) {\n'
                 '        if (*forecast == CourseVariantFiles[course][i].weatherType) {\n'
                 '            *p++ = i;\n'
                 '            n++;\n'
                 '        }\n'
                 '    }\n'
                 '    if (n == 0 || n > count) {\n'
                 '        variant = first;\n'
                 '    } else {\n'
                 '        if (GameKind.kind == 1 || PasswordScreenActive != 0) {\n'
                 '            pick = 0;\n'
                 '        } else {\n'
                 '            pick = rand() % n;\n'
                 '        }\n'
                 '        variant = candidates[pick];\n'
                 '    }\n'
                 '    return variant;\n'
                 '}\n'
                 '\n'
                 'void PickWeatherVariantPerCourse(void) {\n'),
                ('            n = 0;\n'
                 '            memset(candidates, 0, sizeof(candidates));\n'
                 '            forecast = &WeatherForecast[race];\n'
                 '            p = candidates;\n'
                 '            for (i = first; i < first + count; i++) {\n'
                 '                if (*forecast == CourseVariantFiles[course][i].weatherType) {\n'
                 '                    *p++ = i;\n'
                 '                    n++;\n'
                 '                }\n'
                 '            }\n'
                 '            if (n == 0 || n > count) {\n'
                 '                variant = first;\n'
                 '            } else {\n'
                 '                if (GameKind.kind == 1 || PasswordScreenActive != 0) {\n'
                 '                    pick = 0;\n'
                 '                } else {\n'
                 '                    pick = rand() % n;\n'
                 '                }\n'
                 '                variant = candidates[pick];\n'
                 '            }\n'
                 '            CourseVariantPerRace[course][race] = variant;\n',
                 '            CourseVariantPerRace[course][race] = PickWeatherVariant(course, race, first, count);\n')],
 'h_all_s32': [('    s16 pick;\n'
                '    u8 n;\n'
                '    s16 variant;\n'
                '    u8 candidates[8];\n'
                '    u8* p;\n'
                '    u8* forecast;\n'
                '    s16 i;\n',
                ''),
               ('void PickWeatherVariantPerCourse(void) {\n',
                'static inline s16 PickWeatherVariant(s32 course, s32 race, s32 first, s32 count) {\n'
                '    s16 pick;\n'
                '    u8 n;\n'
                '    s16 variant;\n'
                '    u8 candidates[8];\n'
                '    u8* p;\n'
                '    u8* forecast;\n'
                '    s16 i;\n'
                '\n'
                '    n = 0;\n'
                '    memset(candidates, 0, sizeof(candidates));\n'
                '    forecast = &WeatherForecast[race];\n'
                '    p = candidates;\n'
                '    for (i = first; i < first + count; i++) {\n'
                '        if (*forecast == CourseVariantFiles[course][i].weatherType) {\n'
                '            *p++ = i;\n'
                '            n++;\n'
                '        }\n'
                '    }\n'
                '    if (n == 0 || n > count) {\n'
                '        variant = first;\n'
                '    } else {\n'
                '        if (GameKind.kind == 1 || PasswordScreenActive != 0) {\n'
                '            pick = 0;\n'
                '        } else {\n'
                '            pick = rand() % n;\n'
                '        }\n'
                '        variant = candidates[pick];\n'
                '    }\n'
                '    return variant;\n'
                '}\n'
                '\n'
                'void PickWeatherVariantPerCourse(void) {\n'),
               ('            n = 0;\n'
                '            memset(candidates, 0, sizeof(candidates));\n'
                '            forecast = &WeatherForecast[race];\n'
                '            p = candidates;\n'
                '            for (i = first; i < first + count; i++) {\n'
                '                if (*forecast == CourseVariantFiles[course][i].weatherType) {\n'
                '                    *p++ = i;\n'
                '                    n++;\n'
                '                }\n'
                '            }\n'
                '            if (n == 0 || n > count) {\n'
                '                variant = first;\n'
                '            } else {\n'
                '                if (GameKind.kind == 1 || PasswordScreenActive != 0) {\n'
                '                    pick = 0;\n'
                '                } else {\n'
                '                    pick = rand() % n;\n'
                '                }\n'
                '                variant = candidates[pick];\n'
                '            }\n'
                '            CourseVariantPerRace[course][race] = variant;\n',
                '            CourseVariantPerRace[course][race] = PickWeatherVariant(course, race, first, count);\n')],
 'h_order2': [('    s16 pick;\n'
               '    u8 n;\n'
               '    s16 variant;\n'
               '    u8 candidates[8];\n'
               '    u8* p;\n'
               '    u8* forecast;\n'
               '    s16 i;\n',
               ''),
              ('void PickWeatherVariantPerCourse(void) {\n',
               'static inline s16 PickWeatherVariant(s16 first, s16 count, s16 course, s16 race) {\n'
               '    s16 pick;\n'
               '    u8 n;\n'
               '    s16 variant;\n'
               '    u8 candidates[8];\n'
               '    u8* p;\n'
               '    u8* forecast;\n'
               '    s16 i;\n'
               '\n'
               '    n = 0;\n'
               '    memset(candidates, 0, sizeof(candidates));\n'
               '    forecast = &WeatherForecast[race];\n'
               '    p = candidates;\n'
               '    for (i = first; i < first + count; i++) {\n'
               '        if (*forecast == CourseVariantFiles[course][i].weatherType) {\n'
               '            *p++ = i;\n'
               '            n++;\n'
               '        }\n'
               '    }\n'
               '    if (n == 0 || n > count) {\n'
               '        variant = first;\n'
               '    } else {\n'
               '        if (GameKind.kind == 1 || PasswordScreenActive != 0) {\n'
               '            pick = 0;\n'
               '        } else {\n'
               '            pick = rand() % n;\n'
               '        }\n'
               '        variant = candidates[pick];\n'
               '    }\n'
               '    return variant;\n'
               '}\n'
               '\n'
               'void PickWeatherVariantPerCourse(void) {\n'),
              ('            n = 0;\n'
               '            memset(candidates, 0, sizeof(candidates));\n'
               '            forecast = &WeatherForecast[race];\n'
               '            p = candidates;\n'
               '            for (i = first; i < first + count; i++) {\n'
               '                if (*forecast == CourseVariantFiles[course][i].weatherType) {\n'
               '                    *p++ = i;\n'
               '                    n++;\n'
               '                }\n'
               '            }\n'
               '            if (n == 0 || n > count) {\n'
               '                variant = first;\n'
               '            } else {\n'
               '                if (GameKind.kind == 1 || PasswordScreenActive != 0) {\n'
               '                    pick = 0;\n'
               '                } else {\n'
               '                    pick = rand() % n;\n'
               '                }\n'
               '                variant = candidates[pick];\n'
               '            }\n'
               '            CourseVariantPerRace[course][race] = variant;\n',
               '            CourseVariantPerRace[course][race] = PickWeatherVariant(first, count, course, race);\n')],
 'h_order2_s32': [('    s16 pick;\n'
                   '    u8 n;\n'
                   '    s16 variant;\n'
                   '    u8 candidates[8];\n'
                   '    u8* p;\n'
                   '    u8* forecast;\n'
                   '    s16 i;\n',
                   ''),
                  ('void PickWeatherVariantPerCourse(void) {\n',
                   'static inline s16 PickWeatherVariant(s32 first, s32 count, s32 course, s32 race) {\n'
                   '    s16 pick;\n'
                   '    u8 n;\n'
                   '    s16 variant;\n'
                   '    u8 candidates[8];\n'
                   '    u8* p;\n'
                   '    u8* forecast;\n'
                   '    s16 i;\n'
                   '\n'
                   '    n = 0;\n'
                   '    memset(candidates, 0, sizeof(candidates));\n'
                   '    forecast = &WeatherForecast[race];\n'
                   '    p = candidates;\n'
                   '    for (i = first; i < first + count; i++) {\n'
                   '        if (*forecast == CourseVariantFiles[course][i].weatherType) {\n'
                   '            *p++ = i;\n'
                   '            n++;\n'
                   '        }\n'
                   '    }\n'
                   '    if (n == 0 || n > count) {\n'
                   '        variant = first;\n'
                   '    } else {\n'
                   '        if (GameKind.kind == 1 || PasswordScreenActive != 0) {\n'
                   '            pick = 0;\n'
                   '        } else {\n'
                   '            pick = rand() % n;\n'
                   '        }\n'
                   '        variant = candidates[pick];\n'
                   '    }\n'
                   '    return variant;\n'
                   '}\n'
                   '\n'
                   'void PickWeatherVariantPerCourse(void) {\n'),
                  ('            n = 0;\n'
                   '            memset(candidates, 0, sizeof(candidates));\n'
                   '            forecast = &WeatherForecast[race];\n'
                   '            p = candidates;\n'
                   '            for (i = first; i < first + count; i++) {\n'
                   '                if (*forecast == CourseVariantFiles[course][i].weatherType) {\n'
                   '                    *p++ = i;\n'
                   '                    n++;\n'
                   '                }\n'
                   '            }\n'
                   '            if (n == 0 || n > count) {\n'
                   '                variant = first;\n'
                   '            } else {\n'
                   '                if (GameKind.kind == 1 || PasswordScreenActive != 0) {\n'
                   '                    pick = 0;\n'
                   '                } else {\n'
                   '                    pick = rand() % n;\n'
                   '                }\n'
                   '                variant = candidates[pick];\n'
                   '            }\n'
                   '            CourseVariantPerRace[course][race] = variant;\n',
                   '            CourseVariantPerRace[course][race] = PickWeatherVariant(first, count, course, '
                   'race);\n')],
 'h_race_int_first': [('    s16 pick;\n'
                       '    u8 n;\n'
                       '    s16 variant;\n'
                       '    u8 candidates[8];\n'
                       '    u8* p;\n'
                       '    u8* forecast;\n'
                       '    s16 i;\n',
                       ''),
                      ('void PickWeatherVariantPerCourse(void) {\n',
                       'static inline s16 PickWeatherVariant(s32 race, s16 course, s16 first, s16 count) {\n'
                       '    s16 pick;\n'
                       '    u8 n;\n'
                       '    s16 variant;\n'
                       '    u8 candidates[8];\n'
                       '    u8* p;\n'
                       '    u8* forecast;\n'
                       '    s16 i;\n'
                       '\n'
                       '    n = 0;\n'
                       '    memset(candidates, 0, sizeof(candidates));\n'
                       '    forecast = &WeatherForecast[race];\n'
                       '    p = candidates;\n'
                       '    for (i = first; i < first + count; i++) {\n'
                       '        if (*forecast == CourseVariantFiles[course][i].weatherType) {\n'
                       '            *p++ = i;\n'
                       '            n++;\n'
                       '        }\n'
                       '    }\n'
                       '    if (n == 0 || n > count) {\n'
                       '        variant = first;\n'
                       '    } else {\n'
                       '        if (GameKind.kind == 1 || PasswordScreenActive != 0) {\n'
                       '            pick = 0;\n'
                       '        } else {\n'
                       '            pick = rand() % n;\n'
                       '        }\n'
                       '        variant = candidates[pick];\n'
                       '    }\n'
                       '    return variant;\n'
                       '}\n'
                       '\n'
                       'void PickWeatherVariantPerCourse(void) {\n'),
                      ('            n = 0;\n'
                       '            memset(candidates, 0, sizeof(candidates));\n'
                       '            forecast = &WeatherForecast[race];\n'
                       '            p = candidates;\n'
                       '            for (i = first; i < first + count; i++) {\n'
                       '                if (*forecast == CourseVariantFiles[course][i].weatherType) {\n'
                       '                    *p++ = i;\n'
                       '                    n++;\n'
                       '                }\n'
                       '            }\n'
                       '            if (n == 0 || n > count) {\n'
                       '                variant = first;\n'
                       '            } else {\n'
                       '                if (GameKind.kind == 1 || PasswordScreenActive != 0) {\n'
                       '                    pick = 0;\n'
                       '                } else {\n'
                       '                    pick = rand() % n;\n'
                       '                }\n'
                       '                variant = candidates[pick];\n'
                       '            }\n'
                       '            CourseVariantPerRace[course][race] = variant;\n',
                       '            CourseVariantPerRace[course][race] = PickWeatherVariant(race, course, first, '
                       'count);\n')],
 'dst_first': [('    u8* forecast;\n', '    u8* forecast;\n    s16* dst;\n'),
               ('            n = 0;\n            memset(candidates, 0, sizeof(candidates));\n',
                '            dst = &CourseVariantPerRace[course][race];\n'
                '            n = 0;\n'
                '            memset(candidates, 0, sizeof(candidates));\n'),
               ('            CourseVariantPerRace[course][race] = variant;\n', '            *dst = variant;\n')],
 'dst_after_n': [('    u8* forecast;\n', '    u8* forecast;\n    s16* dst;\n'),
                 ('            n = 0;\n            memset(candidates, 0, sizeof(candidates));\n',
                  '            n = 0;\n'
                  '            dst = &CourseVariantPerRace[course][race];\n'
                  '            memset(candidates, 0, sizeof(candidates));\n'),
                 ('            CourseVariantPerRace[course][race] = variant;\n', '            *dst = variant;\n')],
 'fc_first': [('            n = 0;\n'
               '            memset(candidates, 0, sizeof(candidates));\n'
               '            forecast = &WeatherForecast[race];\n',
               '            forecast = &WeatherForecast[race];\n'
               '            n = 0;\n'
               '            memset(candidates, 0, sizeof(candidates));\n')],
 's32 r both': [('    s16 i;\n\n', '    s16 i;\n    s32 r;\n\n'),
                ('            n = 0;\n            memset(candidates',
                 '            r = race;\n            n = 0;\n            memset(candidates'),
                ('            forecast = &WeatherForecast[race];\n', '            forecast = &WeatherForecast[r];\n'),
                ('            CourseVariantPerRace[course][race] = variant;\n',
                 '            CourseVariantPerRace[course][r] = variant;\n')],
 's32 r store only': [('    s16 i;\n\n', '    s16 i;\n    s32 r;\n\n'),
                      ('            n = 0;\n            memset(candidates',
                       '            r = race;\n            n = 0;\n            memset(candidates'),
                      ('            CourseVariantPerRace[course][race] = variant;\n',
                       '            CourseVariantPerRace[course][r] = variant;\n')],
 's32 r forecast only': [('    s16 i;\n\n', '    s16 i;\n    s32 r;\n\n'),
                         ('            n = 0;\n            memset(candidates',
                          '            r = race;\n            n = 0;\n            memset(candidates'),
                         ('            forecast = &WeatherForecast[race];\n',
                          '            forecast = &WeatherForecast[r];\n')],
 's32 r both, after n': [('    s16 i;\n\n', '    s16 i;\n    s32 r;\n\n'),
                         ('            memset(candidates, 0, sizeof(candidates));\n            forecast',
                          '            r = race;\n'
                          '            memset(candidates, 0, sizeof(candidates));\n'
                          '            forecast'),
                         ('            forecast = &WeatherForecast[race];\n',
                          '            forecast = &WeatherForecast[r];\n'),
                         ('            CourseVariantPerRace[course][race] = variant;\n',
                          '            CourseVariantPerRace[course][r] = variant;\n')],
 'repl_kind': [('            WeatherDebugNames[GameKind.difficulty];\n',
                '            WeatherDebugNames[GameKind.kind];\n')],
 'end_kind': [('            WeatherDebugNames[GameKind.difficulty];\n', ''),
              ('            CourseVariantPerRace[course][race] = variant;\n',
               '            CourseVariantPerRace[course][race] = variant;\n'
               '            WeatherDebugNames[GameKind.kind];\n')],
 'if_kind': [('            WeatherDebugNames[GameKind.difficulty];\n', ''),
             ('            if (n == 0 || n > count) {\n',
              '            WeatherDebugNames[GameKind.kind];\n            if (n == 0 || n > count) {\n')],
 'repl_pw': [('            WeatherDebugNames[GameKind.difficulty];\n',
              '            WeatherDebugNames[PasswordScreenActive];\n')],
 'end_pw': [('            WeatherDebugNames[GameKind.difficulty];\n', ''),
            ('            CourseVariantPerRace[course][race] = variant;\n',
             '            CourseVariantPerRace[course][race] = variant;\n'
             '            WeatherDebugNames[PasswordScreenActive];\n')],
 'if_pw': [('            WeatherDebugNames[GameKind.difficulty];\n', ''),
           ('            if (n == 0 || n > count) {\n',
            '            WeatherDebugNames[PasswordScreenActive];\n            if (n == 0 || n > count) {\n')],
 'repl_diffraw': [('            WeatherDebugNames[GameKind.difficulty];\n', '            GameKind.difficulty;\n')],
 'end_diffraw': [('            WeatherDebugNames[GameKind.difficulty];\n', ''),
                 ('            CourseVariantPerRace[course][race] = variant;\n',
                  '            CourseVariantPerRace[course][race] = variant;\n            GameKind.difficulty;\n')],
 'if_diffraw': [('            WeatherDebugNames[GameKind.difficulty];\n', ''),
                ('            if (n == 0 || n > count) {\n',
                 '            GameKind.difficulty;\n            if (n == 0 || n > count) {\n')],
 'repl_gkcourse': [('            WeatherDebugNames[GameKind.difficulty];\n',
                    '            WeatherDebugNames[GameKind.course];\n')],
 'end_gkcourse': [('            WeatherDebugNames[GameKind.difficulty];\n', ''),
                  ('            CourseVariantPerRace[course][race] = variant;\n',
                   '            CourseVariantPerRace[course][race] = variant;\n'
                   '            WeatherDebugNames[GameKind.course];\n')],
 'if_gkcourse': [('            WeatherDebugNames[GameKind.difficulty];\n', ''),
                 ('            if (n == 0 || n > count) {\n',
                  '            WeatherDebugNames[GameKind.course];\n            if (n == 0 || n > count) {\n')],
 'repl_fc_raceminus': [('            WeatherDebugNames[GameKind.difficulty];\n',
                        '            WeatherDebugNames[WeatherForecast[race - 1]];\n')],
 'end_fc_raceminus': [('            WeatherDebugNames[GameKind.difficulty];\n', ''),
                      ('            CourseVariantPerRace[course][race] = variant;\n',
                       '            CourseVariantPerRace[course][race] = variant;\n'
                       '            WeatherDebugNames[WeatherForecast[race - 1]];\n')],
 'if_fc_raceminus': [('            WeatherDebugNames[GameKind.difficulty];\n', ''),
                     ('            if (n == 0 || n > count) {\n',
                      '            WeatherDebugNames[WeatherForecast[race - 1]];\n'
                      '            if (n == 0 || n > count) {\n')],
 'repl_cvpr': [('            WeatherDebugNames[GameKind.difficulty];\n',
                '            WeatherDebugNames[CourseVariantPerRace[course][race]];\n')],
 'end_cvpr': [('            WeatherDebugNames[GameKind.difficulty];\n', ''),
              ('            CourseVariantPerRace[course][race] = variant;\n',
               '            CourseVariantPerRace[course][race] = variant;\n'
               '            WeatherDebugNames[CourseVariantPerRace[course][race]];\n')],
 'if_cvpr': [('            WeatherDebugNames[GameKind.difficulty];\n', ''),
             ('            if (n == 0 || n > count) {\n',
              '            WeatherDebugNames[CourseVariantPerRace[course][race]];\n'
              '            if (n == 0 || n > count) {\n')],
 'repl_n': [('            WeatherDebugNames[GameKind.difficulty];\n', '            WeatherDebugNames[n];\n')],
 'end_n': [('            WeatherDebugNames[GameKind.difficulty];\n', ''),
           ('            CourseVariantPerRace[course][race] = variant;\n',
            '            CourseVariantPerRace[course][race] = variant;\n            WeatherDebugNames[n];\n')],
 'if_n': [('            WeatherDebugNames[GameKind.difficulty];\n', ''),
          ('            if (n == 0 || n > count) {\n',
           '            WeatherDebugNames[n];\n            if (n == 0 || n > count) {\n')],
 'repl_cands0': [('            WeatherDebugNames[GameKind.difficulty];\n',
                  '            WeatherDebugNames[candidates[0]];\n')],
 'end_cands0': [('            WeatherDebugNames[GameKind.difficulty];\n', ''),
                ('            CourseVariantPerRace[course][race] = variant;\n',
                 '            CourseVariantPerRace[course][race] = variant;\n'
                 '            WeatherDebugNames[candidates[0]];\n')],
 'if_cands0': [('            WeatherDebugNames[GameKind.difficulty];\n', ''),
               ('            if (n == 0 || n > count) {\n',
                '            WeatherDebugNames[candidates[0]];\n            if (n == 0 || n > count) {\n')],
 'd_end': [('            WeatherDebugNames[GameKind.difficulty];\n', ''),
           ('            CourseVariantPerRace[course][race] = variant;\n',
            '            CourseVariantPerRace[course][race] = variant;\n'
            '            WeatherDebugNames[GameKind.difficulty];\n')],
 'd_if': [('            WeatherDebugNames[GameKind.difficulty];\n', ''),
          ('            if (n == 0 || n > count) {\n',
           '            WeatherDebugNames[GameKind.difficulty];\n            if (n == 0 || n > count) {\n')],
 'd_first': [('            WeatherDebugNames[WeatherForecast[race]];\n'
              '            WeatherDebugNames[GameKind.difficulty];\n',
              '            WeatherDebugNames[GameKind.difficulty];\n'
              '            WeatherDebugNames[WeatherForecast[race]];\n')],
 'top_pick': [('            WeatherDebugNames[GameKind.difficulty];\n', '            WeatherDebugNames[pick];\n')],
 'aftermemset_pick': [('            WeatherDebugNames[GameKind.difficulty];\n', ''),
                      ('            memset(candidates, 0, sizeof(candidates));\n',
                       '            memset(candidates, 0, sizeof(candidates));\n'
                       '            WeatherDebugNames[pick];\n')],
 'top_d_pick': [('            WeatherDebugNames[GameKind.difficulty];\n',
                 '            WeatherDebugNames[GameKind.difficulty];\n            WeatherDebugNames[pick];\n')],
 'top_variant': [('            WeatherDebugNames[GameKind.difficulty];\n',
                  '            WeatherDebugNames[variant];\n')],
 'aftermemset_variant': [('            WeatherDebugNames[GameKind.difficulty];\n', ''),
                         ('            memset(candidates, 0, sizeof(candidates));\n',
                          '            memset(candidates, 0, sizeof(candidates));\n'
                          '            WeatherDebugNames[variant];\n')],
 'top_d_variant': [('            WeatherDebugNames[GameKind.difficulty];\n',
                    '            WeatherDebugNames[GameKind.difficulty];\n            WeatherDebugNames[variant];\n')],
 'top_cands_pick': [('            WeatherDebugNames[GameKind.difficulty];\n',
                     '            WeatherDebugNames[candidates[pick]];\n')],
 'aftermemset_cands_pick': [('            WeatherDebugNames[GameKind.difficulty];\n', ''),
                            ('            memset(candidates, 0, sizeof(candidates));\n',
                             '            memset(candidates, 0, sizeof(candidates));\n'
                             '            WeatherDebugNames[candidates[pick]];\n')],
 'top_d_cands_pick': [('            WeatherDebugNames[GameKind.difficulty];\n',
                       '            WeatherDebugNames[GameKind.difficulty];\n'
                       '            WeatherDebugNames[candidates[pick]];\n')],
 'second read files first weather': [('            WeatherDebugNames[GameKind.difficulty];\n',
                                      '            '
                                      'WeatherDebugNames[CourseVariantFiles[course][first].weatherType];\n')],
 'no second read': [('            WeatherDebugNames[GameKind.difficulty];\n', '')],
 'no dead reads': [('            WeatherDebugNames[WeatherForecast[race]];\n'
                    '            WeatherDebugNames[GameKind.difficulty];\n',
                    '')],
 'plain forecast dead read only': [('            WeatherDebugNames[WeatherForecast[race]];\n'
                                    '            WeatherDebugNames[GameKind.difficulty];\n',
                                    '            WeatherForecast[race];\n')],
 'top_two_reads': [('    s16 race;\n    s16 first;\n    s16 count;\n',
                    '    s16 first;\n    s16 count;\n    s16 race;\n'),
                   ('    u8 weather;\n', ''),
                   ('            weather = WeatherForecast[race];\n',
                    '            DEBUG_PRINT("forecast %s, difficulty %s\\n", '
                    'WeatherDebugNames[WeatherForecast[race]],\n'
                    '                        WeatherDebugNames[GameKind.difficulty]);\n'),
                   ('            DEBUG_PRINT("weather %s\\n", WeatherDebugNames[weather]);\n', '')],
 'race_third': [('    s16 race;\n    s16 first;\n    s16 count;\n', '    s16 first;\n    s16 count;\n    s16 race;\n')],
 'print_at_end': [('            DEBUG_PRINT("weather %s\\n", WeatherDebugNames[weather]);\n', ''),
                  ('            CourseVariantPerRace[course][race] = variant;\n',
                   '            CourseVariantPerRace[course][race] = variant;\n'
                   '            DEBUG_PRINT("weather %s\\n", WeatherDebugNames[weather]);\n')],
 'print_at_top': [('            DEBUG_PRINT("weather %s\\n", WeatherDebugNames[weather]);\n', ''),
                  ('            weather = WeatherForecast[race];\n',
                   '            weather = WeatherForecast[race];\n'
                   '            DEBUG_PRINT("weather %s\\n", WeatherDebugNames[weather]);\n')],
 'print_n': [('            DEBUG_PRINT("weather %s\\n", WeatherDebugNames[weather]);\n',
              '            DEBUG_PRINT("%d variants with weather %s\\n", n, WeatherDebugNames[weather]);\n')],
 'print_difficulty': [('            DEBUG_PRINT("weather %s\\n", WeatherDebugNames[weather]);\n',
                       '            DEBUG_PRINT("weather %s, difficulty %s\\n", WeatherDebugNames[weather], '
                       'WeatherDebugNames[GameKind.difficulty]);\n')],
 'weather_s16': [('    u8 weather;\n', '    s16 weather;\n')],
 'forecast_then_p': [('            p = candidates;\n            forecast = &WeatherForecast[race];\n',
                      '            forecast = &WeatherForecast[race];\n            p = candidates;\n')],
 'for_init_all': [('            p = candidates;\n            forecast = &WeatherForecast[race];\n', ''),
                  ('            for (i = first; i < first + count; i++) {',
                   '            for (i = first, p = candidates, forecast = &WeatherForecast[race]; i < first + count; '
                   'i++) {')],
 'i_before_p': [('            p = candidates;\n            forecast = &WeatherForecast[race];\n',
                 '            i = first;\n'
                 '            p = candidates;\n'
                 '            forecast = &WeatherForecast[race];\n'),
                ('            for (i = first; i < first + count; i++) {',
                 '            for (; i < first + count; i++) {')],
 'compare_weather': [('            p = candidates;\n            forecast = &WeatherForecast[race];\n',
                      '            p = candidates;\n'),
                     ('                if (*forecast == ', '                if (weather == ')],
 'forecast_inline': [('            p = candidates;\n            forecast = &WeatherForecast[race];\n',
                      '            p = candidates;\n'),
                     ('                if (*forecast == ', '                if (WeatherForecast[race] == ')],
 'candidates_n': [('            p = candidates;\n            forecast = &WeatherForecast[race];\n',
                   '            forecast = &WeatherForecast[race];\n'),
                  ('                    *p++ = i;\n                    n++;\n',
                   '                    candidates[n] = i;\n                    n++;\n')],
 'set_after_n': [('            weather = WeatherForecast[race];\n', ''),
                 ('            n = 0;\n', '            n = 0;\n            weather = WeatherForecast[race];\n')]}

TRIED = {'fc_value': "2026-12-04: 60/9 against the source's 51/7",
 'n_after_memset': "2026-12-04: 58/9 against the source's 51/7",
 'p_before_memset': "2026-12-04: 57/7 against the source's 51/7",
 'fc_offset': "2026-12-04: 53/10 against the source's 51/7",
 'memset_n': "2026-12-04: 51/7 against the source's 51/7",
 'store_var_ptr': "2026-12-04: 51/7 against the source's 51/7",
 'r_first': "2026-12-04: 53/10 against the source's 51/7",
 'r_first_store': "2026-12-04: 50/12 against the source's 51/7",
 'r_first_int': "2026-12-04: 53/10 against the source's 51/7",
 'h_all_s16': "2026-12-04: 59/7 against the source's 51/7",
 'h_race_s32': "2026-12-04: 59/7 against the source's 51/7",
 'h_all_s32': "2026-12-04: 66/12 against the source's 51/7",
 'h_order2': "2026-12-04: 59/7 against the source's 51/7",
 'h_order2_s32': "2026-12-04: 66/12 against the source's 51/7",
 'h_race_int_first': "2026-12-04: 59/7 against the source's 51/7",
 'dst_first': "2026-12-04: 53/10 against the source's 51/7",
 'dst_after_n': "2026-12-04: 53/10 against the source's 51/7",
 'fc_first': "2026-12-04: 56/7 against the source's 51/7",
 's32 r both': "2026-12-05: 50/12 against the source's 51/7",
 's32 r store only': "2026-12-05: 50/12 against the source's 51/7",
 's32 r forecast only': "2026-12-05: 53/10 against the source's 51/7",
 's32 r both, after n': "2026-12-05: 50/12 against the source's 51/7",
 'repl_kind': "2026-12-05: 41/4 against the source's 14/2",
 'end_kind': "2026-12-05: 41/4 against the source's 14/2",
 'if_kind': "2026-12-05: 48/6 against the source's 14/2",
 'repl_pw': "2026-12-05: 41/4 against the source's 14/2",
 'end_pw': "2026-12-05: 41/4 against the source's 14/2",
 'if_pw': "2026-12-05: 44/7 against the source's 14/2",
 'repl_diffraw': "2026-12-05: 41/4 against the source's 14/2",
 'end_diffraw': "2026-12-05: 41/4 against the source's 14/2",
 'if_diffraw': "2026-12-05: 41/4 against the source's 14/2",
 'repl_gkcourse': "2026-12-05: 41/4 against the source's 14/2",
 'end_gkcourse': "2026-12-05: 41/4 against the source's 14/2",
 'if_gkcourse': "2026-12-05: 41/4 against the source's 14/2",
 'repl_fc_raceminus': "2026-12-05: 41/4 against the source's 14/2",
 'end_fc_raceminus': "2026-12-05: 41/4 against the source's 14/2",
 'if_fc_raceminus': "2026-12-05: 41/4 against the source's 14/2",
 'repl_cvpr': "2026-12-05: 41/4 against the source's 14/2",
 'end_cvpr': "2026-12-05: 42/6 against the source's 14/2",
 'if_cvpr': "2026-12-05: 41/4 against the source's 14/2",
 'repl_n': "2026-12-05: 47/4 against the source's 14/2",
 'end_n': "2026-12-05: 41/4 against the source's 14/2",
 'if_n': "2026-12-05: 41/4 against the source's 14/2",
 'repl_cands0': "2026-12-05: 41/4 against the source's 14/2",
 'end_cands0': "2026-12-05: 41/4 against the source's 14/2",
 'if_cands0': "2026-12-05: 41/4 against the source's 14/2",
 'd_end': "2026-12-05: 14/2 against the source's 14/2",
 'd_if': "2026-12-05: 14/2 against the source's 14/2",
 'd_first': "2026-12-05: 14/2 against the source's 14/2",
 'top_pick': "2026-12-05: 33/2 against the source's 14/2",
 'aftermemset_pick': "2026-12-05: 33/2 against the source's 14/2",
 'top_d_pick': "2026-12-05: 56/9 against the source's 14/2",
 'top_variant': "2026-12-05: 41/4 against the source's 14/2",
 'aftermemset_variant': "2026-12-05: 25/2 against the source's 14/2",
 'top_d_variant': "2026-12-05: 48/4 against the source's 14/2",
 'top_cands_pick': "2026-12-05: 49/3 against the source's 14/2",
 'aftermemset_cands_pick': "2026-12-05: 30/2 against the source's 14/2",
 'top_d_cands_pick': "2026-12-05: 44/10 against the source's 14/2",
 'second read files first weather': "2026-12-05: 16/2 against the source's 14/2",
 'no second read': "2026-12-05: 41/4 against the source's 14/2",
 'no dead reads': "2026-12-05: 51/7 against the source's 14/2",
 'plain forecast dead read only': "2026-12-05: 50/5 against the source's 14/2",
 'top_two_reads': "2026-12-06: 14/2 against the source's 2/2",
 'race_third': "2026-12-06: 37/2 against the source's 2/2",
 'print_at_end': "2026-12-06: 19/8 against the source's 2/2",
 'print_at_top': "2026-12-06: 44/4 against the source's 2/2",
 'print_n': "2026-12-06: 2/2 against the source's 2/2",
 'print_difficulty': "2026-12-06: 45/7 against the source's 2/2",
 'weather_s16': "2026-12-06: 2/2 against the source's 2/2",
 'forecast_then_p': "2026-12-06: 2/2 against the source's 2/2",
 'for_init_all': "2026-12-06: 2/2 against the source's 2/2",
 'i_before_p': "2026-12-06: 2/2 against the source's 2/2",
 'compare_weather': "2026-12-06: 60/10 against the source's 2/2",
 'forecast_inline': "2026-12-06: 11/7 against the source's 2/2",
 'candidates_n': "2026-12-06: 4/4 against the source's 2/2",
 'set_after_n': "2026-12-06: 2/2 against the source's 2/2"}
