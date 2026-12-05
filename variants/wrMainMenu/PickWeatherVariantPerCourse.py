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
                          '            CourseVariantPerRace[course][r] = variant;\n')]}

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
 's32 r both, after n': "2026-12-05: 50/12 against the source's 51/7"}
