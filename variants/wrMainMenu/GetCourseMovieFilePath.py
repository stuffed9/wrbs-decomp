# Spellings tried on wrMainMenu:GetCourseMovieFilePath, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'cast_cpp': [('return MovieFilePathList[course][weather][difficulty];',
               'return ((char**)MovieFilePathList[course][weather])[difficulty];'),
              ('return MovieFilePathList[course][weather][GameKind.difficulty];',
               'return ((char**)MovieFilePathList[course][weather])[GameKind.difficulty];'),
              ('return MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]][GameKind.difficulty];',
               'return '
               '((char**)MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]])[GameKind.difficulty];')],
 'cast_void': [('return MovieFilePathList[course][weather][difficulty];',
                'return ((char**)(void*)MovieFilePathList[course][weather])[difficulty];'),
               ('return MovieFilePathList[course][weather][GameKind.difficulty];',
                'return ((char**)(void*)MovieFilePathList[course][weather])[GameKind.difficulty];'),
               ('return MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]][GameKind.difficulty];',
                'return '
                '((char**)(void*)MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]])[GameKind.difficulty];')],
 'cast_const': [('return MovieFilePathList[course][weather][difficulty];',
                 'return ((const char**)MovieFilePathList[course][weather])[difficulty];'),
                ('return MovieFilePathList[course][weather][GameKind.difficulty];',
                 'return ((const char**)MovieFilePathList[course][weather])[GameKind.difficulty];'),
                ('return MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]][GameKind.difficulty];',
                 'return ((const '
                 'char**)MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]])[GameKind.difficulty];')],
 'cast_rowp': [('return MovieFilePathList[course][weather][difficulty];',
                'return (*(char*(*)[3])MovieFilePathList[course][weather])[difficulty];'),
               ('return MovieFilePathList[course][weather][GameKind.difficulty];',
                'return (*(char*(*)[3])MovieFilePathList[course][weather])[GameKind.difficulty];'),
               ('return MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]][GameKind.difficulty];',
                'return '
                '(*(char*(*)[3])MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]])[GameKind.difficulty];')],
 'cast_u32': [('return MovieFilePathList[course][weather][difficulty];',
               'return ((char**)(u32)MovieFilePathList[course][weather])[difficulty];'),
              ('return MovieFilePathList[course][weather][GameKind.difficulty];',
               'return ((char**)(u32)MovieFilePathList[course][weather])[GameKind.difficulty];'),
              ('return MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]][GameKind.difficulty];',
               'return '
               '((char**)(u32)MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]])[GameKind.difficulty];')],
 'amp': [('return MovieFilePathList[course][weather][difficulty];',
          'return (&MovieFilePathList[course][weather][0])[difficulty];'),
         ('return MovieFilePathList[course][weather][GameKind.difficulty];',
          'return (&MovieFilePathList[course][weather][0])[GameKind.difficulty];'),
         ('return MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]][GameKind.difficulty];',
          'return (&MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]][0])[GameKind.difficulty];')],
 'cast_s32idx': [('return MovieFilePathList[course][weather][difficulty];',
                  'return MovieFilePathList[course][weather][(s32)difficulty];'),
                 ('return MovieFilePathList[course][weather][GameKind.difficulty];',
                  'return MovieFilePathList[course][weather][(s32)GameKind.difficulty];'),
                 ('return MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]][GameKind.difficulty];',
                  'return MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]][(s32)GameKind.difficulty];')],
 'cast_u16idx': [('return MovieFilePathList[course][weather][difficulty];',
                  'return MovieFilePathList[course][weather][(u16)difficulty];'),
                 ('return MovieFilePathList[course][weather][GameKind.difficulty];',
                  'return MovieFilePathList[course][weather][(u16)GameKind.difficulty];'),
                 ('return MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]][GameKind.difficulty];',
                  'return MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]][(u16)GameKind.difficulty];')],
 'row': [('    s16 difficulty;\n', '    s16 difficulty;\n    char** paths;\n'),
         ('return MovieFilePathList[course][weather][difficulty];',
          'paths = MovieFilePathList[course][weather]; return paths[difficulty];'),
         ('return MovieFilePathList[course][weather][GameKind.difficulty];',
          'paths = MovieFilePathList[course][weather]; return paths[GameKind.difficulty];'),
         ('return MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]][GameKind.difficulty];',
          'paths = MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]]; return '
          'paths[GameKind.difficulty];')],
 'coursetab': [('    s16 difficulty;\n', '    s16 difficulty;\n    char* (*paths)[3];\n'),
               ('return MovieFilePathList[course][weather][difficulty];',
                'paths = MovieFilePathList[course]; return paths[weather][difficulty];'),
               ('return MovieFilePathList[course][weather][GameKind.difficulty];',
                'paths = MovieFilePathList[course]; return paths[weather][GameKind.difficulty];'),
               ('return MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]][GameKind.difficulty];',
                'paths = MovieFilePathList[course]; return '
                'paths[WeatherForecast[WeatherOrRaceIndex]][GameKind.difficulty];')],
 'h_pp_s16': [('char* GetCourseMovieFilePath(void) {',
               'static inline char* PickMoviePath(char** paths, s16 d) { return paths[d]; }\n'
               '\n'
               'char* GetCourseMovieFilePath(void) {'),
              ('return MovieFilePathList[course][weather][difficulty];',
               'return PickMoviePath(MovieFilePathList[course][weather], difficulty);'),
              ('return MovieFilePathList[course][weather][GameKind.difficulty];',
               'return PickMoviePath(MovieFilePathList[course][weather], GameKind.difficulty);'),
              ('return MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]][GameKind.difficulty];',
               'return PickMoviePath(MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]], '
               'GameKind.difficulty);')],
 'h_pp_int': [('char* GetCourseMovieFilePath(void) {',
               'static inline char* PickMoviePath(char** paths, int d) { return paths[d]; }\n'
               '\n'
               'char* GetCourseMovieFilePath(void) {'),
              ('return MovieFilePathList[course][weather][difficulty];',
               'return PickMoviePath(MovieFilePathList[course][weather], difficulty);'),
              ('return MovieFilePathList[course][weather][GameKind.difficulty];',
               'return PickMoviePath(MovieFilePathList[course][weather], GameKind.difficulty);'),
              ('return MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]][GameKind.difficulty];',
               'return PickMoviePath(MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]], '
               'GameKind.difficulty);')],
 'h_arr_s32': [('char* GetCourseMovieFilePath(void) {',
                'static inline char* PickMoviePath(char* paths[3], s32 d) { return paths[d]; }\n'
                '\n'
                'char* GetCourseMovieFilePath(void) {'),
               ('return MovieFilePathList[course][weather][difficulty];',
                'return PickMoviePath(MovieFilePathList[course][weather], difficulty);'),
               ('return MovieFilePathList[course][weather][GameKind.difficulty];',
                'return PickMoviePath(MovieFilePathList[course][weather], GameKind.difficulty);'),
               ('return MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]][GameKind.difficulty];',
                'return PickMoviePath(MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]], '
                'GameKind.difficulty);')],
 'h_course': [('char* GetCourseMovieFilePath(void) {',
               'static inline char* PickMoviePath(char* (*paths)[3], s16 w, s16 d) { return paths[w][d]; }\n'
               '\n'
               'char* GetCourseMovieFilePath(void) {'),
              ('return MovieFilePathList[course][weather][difficulty];',
               'return PickMoviePath(MovieFilePathList[course], weather, difficulty);'),
              ('return MovieFilePathList[course][weather][GameKind.difficulty];',
               'return PickMoviePath(MovieFilePathList[course], weather, GameKind.difficulty);'),
              ('return MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]][GameKind.difficulty];',
               'return PickMoviePath(MovieFilePathList[course], WeatherForecast[WeatherOrRaceIndex], '
               'GameKind.difficulty);')],
 'diff_after': [('        return MovieFilePathList[course][weather][GameKind.difficulty];',
                 '        difficulty = GameKind.difficulty;\n'
                 '        return MovieFilePathList[course][weather][difficulty];')],
 'diff_before': [('        weather = '
                  'CourseVariantFiles[course][StuntCourseVariants[course][GameKind.difficulty]].weatherType;\n'
                  '        return MovieFilePathList[course][weather][GameKind.difficulty];',
                  '        difficulty = GameKind.difficulty;\n'
                  '        weather = '
                  'CourseVariantFiles[course][StuntCourseVariants[course][GameKind.difficulty]].weatherType;\n'
                  '        return MovieFilePathList[course][weather][difficulty];')],
 'diff_before2': [('        weather = '
                   'CourseVariantFiles[course][StuntCourseVariants[course][GameKind.difficulty]].weatherType;\n'
                   '        return MovieFilePathList[course][weather][GameKind.difficulty];',
                   '        difficulty = GameKind.difficulty;\n'
                   '        weather = '
                   'CourseVariantFiles[course][StuntCourseVariants[course][difficulty]].weatherType;\n'
                   '        return MovieFilePathList[course][weather][difficulty];')],
 'label': [('        return MovieFilePathList[course][weather][GameKind.difficulty];',
            '    lbl:\n        return MovieFilePathList[course][weather][GameKind.difficulty];')],
 'register_row': [('    s16 difficulty;\n', '    s16 difficulty;\n    register char** row;\n'),
                  ('return MovieFilePathList[course][weather][difficulty];',
                   'row = MovieFilePathList[course][weather];\n        return row[difficulty];'),
                  ('return MovieFilePathList[course][weather][GameKind.difficulty];',
                   'row = MovieFilePathList[course][weather];\n        return row[GameKind.difficulty];'),
                  ('return MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]][GameKind.difficulty];',
                   'row = MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]];\n'
                   '        return row[GameKind.difficulty];')],
 'pa_course': [('    s16 difficulty;\n', '    s16 difficulty;\n    char* (*movies)[3];\n'),
               ('return MovieFilePathList[course][weather][difficulty];',
                'movies = MovieFilePathList[course];\n        return movies[weather][difficulty];'),
               ('return MovieFilePathList[course][weather][GameKind.difficulty];',
                'movies = MovieFilePathList[course];\n        return movies[weather][GameKind.difficulty];'),
               ('return MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]][GameKind.difficulty];',
                'movies = MovieFilePathList[course];\n'
                '        return movies[WeatherForecast[WeatherOrRaceIndex]][GameKind.difficulty];')],
 'ptr_arith': [('return MovieFilePathList[course][weather][difficulty];',
                'return *(*(*(MovieFilePathList + course) + weather) + difficulty);'),
               ('return MovieFilePathList[course][weather][GameKind.difficulty];',
                'return *(*(*(MovieFilePathList + course) + weather) + GameKind.difficulty);'),
               ('return MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]][GameKind.difficulty];',
                'return *(*(*(MovieFilePathList + course) + WeatherForecast[WeatherOrRaceIndex]) + '
                'GameKind.difficulty);')],
 'dead_row0': [('return MovieFilePathList[course][weather][difficulty];',
                'MovieFilePathList[course][weather][0];\n'
                '        return MovieFilePathList[course][weather][difficulty];'),
               ('return MovieFilePathList[course][weather][GameKind.difficulty];',
                'MovieFilePathList[course][weather][0];\n'
                '        return MovieFilePathList[course][weather][GameKind.difficulty];'),
               ('return MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]][GameKind.difficulty];',
                'MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]][0];\n'
                '        return MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]][GameKind.difficulty];')],
 'dead_full': [('return MovieFilePathList[course][weather][difficulty];',
                'MovieFilePathList[course][weather][difficulty];\n'
                '        return MovieFilePathList[course][weather][difficulty];'),
               ('return MovieFilePathList[course][weather][GameKind.difficulty];',
                'MovieFilePathList[course][weather][GameKind.difficulty];\n'
                '        return MovieFilePathList[course][weather][GameKind.difficulty];'),
               ('return MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]][GameKind.difficulty];',
                'MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]][GameKind.difficulty];\n'
                '        return MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]][GameKind.difficulty];')],
 'assert_nonnull': [('return MovieFilePathList[course][weather][difficulty];',
                     'if (MovieFilePathList[course][weather][difficulty] == NULL) {}\n'
                     '        return MovieFilePathList[course][weather][difficulty];'),
                    ('return MovieFilePathList[course][weather][GameKind.difficulty];',
                     'if (MovieFilePathList[course][weather][GameKind.difficulty] == NULL) {}\n'
                     '        return MovieFilePathList[course][weather][GameKind.difficulty];'),
                    ('return MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]][GameKind.difficulty];',
                     'if (MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]][GameKind.difficulty] == NULL) '
                     '{}\n'
                     '        return '
                     'MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]][GameKind.difficulty];')],
 'local_voidcast': [('    s16 difficulty;\n', '    s16 difficulty;\n    char* path;\n'),
                    ('return MovieFilePathList[course][weather][difficulty];',
                     'path = MovieFilePathList[course][weather][difficulty];\n'
                     '        (void)path;\n'
                     '        return path;'),
                    ('return MovieFilePathList[course][weather][GameKind.difficulty];',
                     'path = MovieFilePathList[course][weather][GameKind.difficulty];\n'
                     '        (void)path;\n'
                     '        return path;'),
                    ('return MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]][GameKind.difficulty];',
                     'path = MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]][GameKind.difficulty];\n'
                     '        (void)path;\n'
                     '        return path;')],
 'local_selfassign': [('    s16 difficulty;\n', '    s16 difficulty;\n    char* path;\n'),
                      ('return MovieFilePathList[course][weather][difficulty];',
                       'path = MovieFilePathList[course][weather][difficulty];\n        path;\n        return path;'),
                      ('return MovieFilePathList[course][weather][GameKind.difficulty];',
                       'path = MovieFilePathList[course][weather][GameKind.difficulty];\n'
                       '        path;\n'
                       '        return path;'),
                      ('return MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]][GameKind.difficulty];',
                       'path = MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]][GameKind.difficulty];\n'
                       '        path;\n'
                       '        return path;')],
 'dead_full_void': [('return MovieFilePathList[course][weather][difficulty];',
                     '(void)MovieFilePathList[course][weather][difficulty];\n'
                     '        return MovieFilePathList[course][weather][difficulty];'),
                    ('return MovieFilePathList[course][weather][GameKind.difficulty];',
                     '(void)MovieFilePathList[course][weather][GameKind.difficulty];\n'
                     '        return MovieFilePathList[course][weather][GameKind.difficulty];'),
                    ('return MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]][GameKind.difficulty];',
                     '(void)MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]][GameKind.difficulty];\n'
                     '        return '
                     'MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]][GameKind.difficulty];')],
 'local_twice_ret_expr': [('    s16 difficulty;\n', '    s16 difficulty;\n    char* path;\n'),
                          ('return MovieFilePathList[course][weather][difficulty];',
                           'path = MovieFilePathList[course][weather][difficulty];\n'
                           '        return MovieFilePathList[course][weather][difficulty];'),
                          ('return MovieFilePathList[course][weather][GameKind.difficulty];',
                           'path = MovieFilePathList[course][weather][GameKind.difficulty];\n'
                           '        return MovieFilePathList[course][weather][GameKind.difficulty];'),
                          ('return '
                           'MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]][GameKind.difficulty];',
                           'path = '
                           'MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]][GameKind.difficulty];\n'
                           '        return '
                           'MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]][GameKind.difficulty];')],
 'local_ternary': [('    s16 difficulty;\n', '    s16 difficulty;\n    char* path;\n'),
                   ('return MovieFilePathList[course][weather][difficulty];',
                    'path = MovieFilePathList[course][weather][difficulty];\n'
                    '        return path != NULL ? path : NULL;'),
                   ('return MovieFilePathList[course][weather][GameKind.difficulty];',
                    'path = MovieFilePathList[course][weather][GameKind.difficulty];\n'
                    '        return path != NULL ? path : NULL;'),
                   ('return MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]][GameKind.difficulty];',
                    'path = MovieFilePathList[course][WeatherForecast[WeatherOrRaceIndex]][GameKind.difficulty];\n'
                    '        return path != NULL ? path : NULL;')],
 'w_s32': [('    s16 weather;\n', '    s32 weather;\n')],
 'w_int': [('    s16 weather;\n', '    int weather;\n')],
 'w_u8': [('    s16 weather;\n', '    u8 weather;\n')],
 'all_s32': [('    s16 course;\n    s16 weather;\n    s16 difficulty;\n',
              '    s32 course;\n    s32 weather;\n    s32 difficulty;\n')],
 'wd_s32': [('    s16 weather;\n    s16 difficulty;\n', '    s32 weather;\n    s32 difficulty;\n')],
 'variant': [('    s16 difficulty;\n', '    s16 difficulty;\n    s16 variant;\n'),
             ('        weather = '
              'CourseVariantFiles[course][StuntCourseVariants[course][GameKind.difficulty]].weatherType;\n',
              '        variant = StuntCourseVariants[course][GameKind.difficulty];\n'
              '        weather = CourseVariantFiles[course][variant].weatherType;\n')],
 'variant_first': [('    s16 course;\n', '    s16 variant;\n    s16 course;\n'),
                   ('        weather = '
                    'CourseVariantFiles[course][StuntCourseVariants[course][GameKind.difficulty]].weatherType;\n',
                    '        variant = StuntCourseVariants[course][GameKind.difficulty];\n'
                    '        weather = CourseVariantFiles[course][variant].weatherType;\n')]}

TRIED = {'cast_cpp': "2026-12-04: 16/6 against the source's 16/6; seeded from an earlier agent's scratch file",
 'cast_void': "2026-12-04: 16/6 against the source's 16/6; seeded from an earlier agent's scratch file",
 'cast_const': "2026-12-04: 16/6 against the source's 16/6; seeded from an earlier agent's scratch file",
 'cast_rowp': "2026-12-04: 16/6 against the source's 16/6; seeded from an earlier agent's scratch file",
 'cast_u32': "2026-12-04: 16/6 against the source's 16/6; seeded from an earlier agent's scratch file",
 'amp': "2026-12-04: 16/6 against the source's 16/6; seeded from an earlier agent's scratch file",
 'cast_s32idx': "2026-12-04: 16/6 against the source's 16/6; seeded from an earlier agent's scratch file",
 'cast_u16idx': "2026-12-04: 40/39 against the source's 16/6; seeded from an earlier agent's scratch file",
 'row': "2026-12-04: 16/6 against the source's 16/6; seeded from an earlier agent's scratch file",
 'coursetab': "2026-12-04: 16/6 against the source's 16/6; seeded from an earlier agent's scratch file",
 'h_pp_s16': "2026-12-04: 16/6 against the source's 16/6; seeded from an earlier agent's scratch file",
 'h_pp_int': "2026-12-04: 16/6 against the source's 16/6; seeded from an earlier agent's scratch file",
 'h_arr_s32': "2026-12-04: 16/6 against the source's 16/6; seeded from an earlier agent's scratch file",
 'h_course': "2026-12-04: 17/7 against the source's 16/6; seeded from an earlier agent's scratch file",
 'diff_after': "2026-12-04: 16/6 against the source's 16/6; seeded from an earlier agent's scratch file",
 'diff_before': "2026-12-04: 16/6 against the source's 16/6; seeded from an earlier agent's scratch file",
 'diff_before2': "2026-12-04: 16/6 against the source's 16/6; seeded from an earlier agent's scratch file",
 'label': "2026-12-04: 16/6 against the source's 16/6; seeded from an earlier agent's scratch file",
 'register_row': "2026-12-04: 16/6 against the source's 16/6; seeded from an earlier agent's scratch file",
 'pa_course': "2026-12-04: 16/6 against the source's 16/6; seeded from an earlier agent's scratch file",
 'ptr_arith': "2026-12-04: 16/6 against the source's 16/6; seeded from an earlier agent's scratch file",
 'dead_row0': "2026-12-04: 20/10 against the source's 16/6; seeded from an earlier agent's scratch file",
 'dead_full': "2026-12-04: 4/0 against the source's 16/6; seeded from an earlier agent's scratch file",
 'assert_nonnull': "2026-12-04: 16/6 against the source's 16/6; seeded from an earlier agent's scratch file",
 'local_voidcast': "2026-12-04: 28/20 against the source's 16/6; seeded from an earlier agent's scratch file",
 'local_selfassign': "2026-12-04: 16/6 against the source's 16/6; seeded from an earlier agent's scratch file",
 'dead_full_void': "2026-12-04: 22/18 against the source's 16/6; seeded from an earlier agent's scratch file",
 'local_twice_ret_expr': "2026-12-04: 10/6 against the source's 16/6; seeded from an earlier agent's scratch file",
 'local_ternary': "2026-12-04: 45/37 against the source's 16/6; seeded from an earlier agent's scratch file",
 'w_s32': "2026-12-05: 21/11 against the source's 12/6",
 'w_int': "2026-12-05: 21/11 against the source's 12/6",
 'w_u8': "2026-12-05: 21/11 against the source's 12/6",
 'all_s32': "2026-12-05: 28/13 against the source's 12/6",
 'wd_s32': "2026-12-05: 28/13 against the source's 12/6",
 'variant': "2026-12-05: 12/6 against the source's 12/6",
 'variant_first': "2026-12-05: 12/6 against the source's 12/6"}
