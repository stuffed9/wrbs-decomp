# Spellings tried on wrResult:RaceResultsScreenInit, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'expand3': [('        ChampionshipCareerPoints[3] += careerPoints;\n',
              '        ChampionshipCareerPoints[3] = ChampionshipCareerPoints[3] + careerPoints;\n')],
 'expandboth': [('        ChampionshipCareerPoints[3] += careerPoints;\n',
                 '        ChampionshipCareerPoints[3] = ChampionshipCareerPoints[3] + careerPoints;\n'),
                ('        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n',
                 '        ChampionshipCareerPoints[CourseDifficulty] = ChampionshipCareerPoints[CourseDifficulty] + '
                 'careerPoints;\n')],
 'cp_u32': [('    s32 careerPoints;\n', '    u32 careerPoints;\n')],
 'swap_order': [('        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                 '        ChampionshipCareerPoints[3] += careerPoints;\n',
                 '        ChampionshipCareerPoints[3] += careerPoints;\n'
                 '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n')],
 'ACBD': [('        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
           '        ChampionshipCareerPoints[3] += careerPoints;\n'
           '        SavedChampionshipCareerPoints[CourseDifficulty] = ChampionshipCareerPoints[CourseDifficulty];\n'
           '        SavedChampionshipCareerPoints[3] = ChampionshipCareerPoints[3];\n',
           '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
           '        SavedChampionshipCareerPoints[CourseDifficulty] = ChampionshipCareerPoints[CourseDifficulty];\n'
           '        ChampionshipCareerPoints[3] += careerPoints;\n'
           '        SavedChampionshipCareerPoints[3] = ChampionshipCareerPoints[3];\n')],
 'ABDC': [('        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
           '        ChampionshipCareerPoints[3] += careerPoints;\n'
           '        SavedChampionshipCareerPoints[CourseDifficulty] = ChampionshipCareerPoints[CourseDifficulty];\n'
           '        SavedChampionshipCareerPoints[3] = ChampionshipCareerPoints[3];\n',
           '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
           '        ChampionshipCareerPoints[3] += careerPoints;\n'
           '        SavedChampionshipCareerPoints[3] = ChampionshipCareerPoints[3];\n'
           '        SavedChampionshipCareerPoints[CourseDifficulty] = ChampionshipCareerPoints[CourseDifficulty];\n')],
 'BDAC': [('        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
           '        ChampionshipCareerPoints[3] += careerPoints;\n'
           '        SavedChampionshipCareerPoints[CourseDifficulty] = ChampionshipCareerPoints[CourseDifficulty];\n'
           '        SavedChampionshipCareerPoints[3] = ChampionshipCareerPoints[3];\n',
           '        ChampionshipCareerPoints[3] += careerPoints;\n'
           '        SavedChampionshipCareerPoints[3] = ChampionshipCareerPoints[3];\n'
           '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
           '        SavedChampionshipCareerPoints[CourseDifficulty] = ChampionshipCareerPoints[CourseDifficulty];\n')],
 'BADC': [('        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
           '        ChampionshipCareerPoints[3] += careerPoints;\n'
           '        SavedChampionshipCareerPoints[CourseDifficulty] = ChampionshipCareerPoints[CourseDifficulty];\n'
           '        SavedChampionshipCareerPoints[3] = ChampionshipCareerPoints[3];\n',
           '        ChampionshipCareerPoints[3] += careerPoints;\n'
           '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
           '        SavedChampionshipCareerPoints[3] = ChampionshipCareerPoints[3];\n'
           '        SavedChampionshipCareerPoints[CourseDifficulty] = ChampionshipCareerPoints[CourseDifficulty];\n')],
 'probe_use_after': [('        setCardData(CourseVariantUnlocked, 0x122E, sizeof(CourseVariantUnlocked));\n',
                      '        setCardData(CourseVariantUnlocked, 0x122E, sizeof(CourseVariantUnlocked));\n'
                      '        PasswordScore = ChampionshipCareerPoints[1];\n')],
 'tt_is_cp': [('    s32 totalTimeMs;\n', ''),
              ('            totalTimeMs = 300000;\n', '            careerPoints = 300000;\n'),
              ('            totalTimeMs = RaceContexts[0].curTotalTimeMs;\n',
               '            careerPoints = RaceContexts[0].curTotalTimeMs;\n'),
              ('        PasswordTotalTimeMs += totalTimeMs;\n', '        PasswordTotalTimeMs += careerPoints;\n')],
 'tt_is_bestLap': [('    s32 totalTimeMs;\n', ''),
                   ('            totalTimeMs = 300000;\n', '            bestLap = 300000;\n'),
                   ('            totalTimeMs = RaceContexts[0].curTotalTimeMs;\n',
                    '            bestLap = RaceContexts[0].curTotalTimeMs;\n'),
                   ('        PasswordTotalTimeMs += totalTimeMs;\n', '        PasswordTotalTimeMs += bestLap;\n')],
 'cp_bestLap': [('    s32 careerPoints;\n', ''),
                ('        careerPoints = points * (CourseDifficulty + 1);\n'
                 '        if (NewBestLapFlag) {\n'
                 '            careerPoints += 5;\n'
                 '        }\n'
                 '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                 '        ChampionshipCareerPoints[3] += careerPoints;\n',
                 '        bestLap = points * (CourseDifficulty + 1);\n'
                 '        if (NewBestLapFlag) {\n'
                 '            bestLap += 5;\n'
                 '        }\n'
                 '        ChampionshipCareerPoints[CourseDifficulty] += bestLap;\n'
                 '        ChampionshipCareerPoints[3] += bestLap;\n')],
 'copy_3u': [('        SavedChampionshipCareerPoints[3] = ChampionshipCareerPoints[3];\n',
              '        SavedChampionshipCareerPoints[3u] = ChampionshipCareerPoints[3u];\n')],
 'add_3u': [('        ChampionshipCareerPoints[3] += careerPoints;\n',
             '        ChampionshipCareerPoints[3u] += careerPoints;\n')],
 'enum_both': [('void RaceResultsScreenInit(void) {',
                'enum { DIFF_NORMAL, DIFF_HARD, DIFF_EXPERT, DIFF_TOTAL };\nvoid RaceResultsScreenInit(void) {'),
               ('        ChampionshipCareerPoints[3] += careerPoints;\n',
                '        ChampionshipCareerPoints[DIFF_TOTAL] += careerPoints;\n'),
               ('        SavedChampionshipCareerPoints[3] = ChampionshipCareerPoints[3];\n',
                '        SavedChampionshipCareerPoints[DIFF_TOTAL] = ChampionshipCareerPoints[DIFF_TOTAL];\n')],
 'enum_add': [('void RaceResultsScreenInit(void) {',
               'enum { DIFF_NORMAL, DIFF_HARD, DIFF_EXPERT, DIFF_TOTAL };\nvoid RaceResultsScreenInit(void) {'),
              ('        ChampionshipCareerPoints[3] += careerPoints;\n',
               '        ChampionshipCareerPoints[DIFF_TOTAL] += careerPoints;\n')],
 'enum_copy': [('void RaceResultsScreenInit(void) {',
                'enum { DIFF_NORMAL, DIFF_HARD, DIFF_EXPERT, DIFF_TOTAL };\nvoid RaceResultsScreenInit(void) {'),
               ('        SavedChampionshipCareerPoints[3] = ChampionshipCareerPoints[3];\n',
                '        SavedChampionshipCareerPoints[DIFF_TOTAL] = ChampionshipCareerPoints[DIFF_TOTAL];\n')],
 'sizeof_both': [('        ChampionshipCareerPoints[3] += careerPoints;\n',
                  '        ChampionshipCareerPoints[(sizeof(ChampionshipCareerPoints) / '
                  'sizeof(ChampionshipCareerPoints[0]) - 1)] += careerPoints;\n'),
                 ('        SavedChampionshipCareerPoints[3] = ChampionshipCareerPoints[3];\n',
                  '        SavedChampionshipCareerPoints[(sizeof(ChampionshipCareerPoints) / '
                  'sizeof(ChampionshipCareerPoints[0]) - 1)] = '
                  'ChampionshipCareerPoints[(sizeof(ChampionshipCareerPoints) / sizeof(ChampionshipCareerPoints[0]) - '
                  '1)];\n')],
 'sizeof_add': [('        ChampionshipCareerPoints[3] += careerPoints;\n',
                 '        ChampionshipCareerPoints[(sizeof(ChampionshipCareerPoints) / '
                 'sizeof(ChampionshipCareerPoints[0]) - 1)] += careerPoints;\n')],
 '3L_copy': [('        SavedChampionshipCareerPoints[3] = ChampionshipCareerPoints[3];\n',
              '        SavedChampionshipCareerPoints[3L] = ChampionshipCareerPoints[3L];\n')],
 'copy_3u_cdu': [('        SavedChampionshipCareerPoints[3] = ChampionshipCareerPoints[3];\n',
                  '        SavedChampionshipCareerPoints[3u] = ChampionshipCareerPoints[3u];\n'),
                 ('        SavedChampionshipCareerPoints[CourseDifficulty] = '
                  'ChampionshipCareerPoints[CourseDifficulty];\n',
                  '        SavedChampionshipCareerPoints[(u16)CourseDifficulty] = '
                  'ChampionshipCareerPoints[(u16)CourseDifficulty];\n')],
 'copy_3u_cdint': [('        SavedChampionshipCareerPoints[3] = ChampionshipCareerPoints[3];\n',
                    '        SavedChampionshipCareerPoints[3u] = ChampionshipCareerPoints[3u];\n'),
                   ('        SavedChampionshipCareerPoints[CourseDifficulty] = '
                    'ChampionshipCareerPoints[CourseDifficulty];\n',
                    '        SavedChampionshipCareerPoints[(s32)CourseDifficulty] = '
                    'ChampionshipCareerPoints[(s32)CourseDifficulty];\n')],
 'copy(int)': [('        SavedChampionshipCareerPoints[CourseDifficulty] = '
                'ChampionshipCareerPoints[CourseDifficulty];\n',
                '        SavedChampionshipCareerPoints[(int)CourseDifficulty] = '
                'ChampionshipCareerPoints[(int)CourseDifficulty];\n')],
 'add(int)': [('        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n',
               '        ChampionshipCareerPoints[(int)CourseDifficulty] += careerPoints;\n')],
 'copy(long)': [('        SavedChampionshipCareerPoints[CourseDifficulty] = '
                 'ChampionshipCareerPoints[CourseDifficulty];\n',
                 '        SavedChampionshipCareerPoints[(long)CourseDifficulty] = '
                 'ChampionshipCareerPoints[(long)CourseDifficulty];\n')],
 'add(long)': [('        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n',
                '        ChampionshipCareerPoints[(long)CourseDifficulty] += careerPoints;\n')],
 'copy(u32)': [('        SavedChampionshipCareerPoints[CourseDifficulty] = '
                'ChampionshipCareerPoints[CourseDifficulty];\n',
                '        SavedChampionshipCareerPoints[(u32)CourseDifficulty] = '
                'ChampionshipCareerPoints[(u32)CourseDifficulty];\n')],
 'add(u32)': [('        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n',
               '        ChampionshipCareerPoints[(u32)CourseDifficulty] += careerPoints;\n')],
 'copy(unsigned int)': [('        SavedChampionshipCareerPoints[CourseDifficulty] = '
                         'ChampionshipCareerPoints[CourseDifficulty];\n',
                         '        SavedChampionshipCareerPoints[(unsigned int)CourseDifficulty] = '
                         'ChampionshipCareerPoints[(unsigned int)CourseDifficulty];\n')],
 'add(unsigned int)': [('        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n',
                        '        ChampionshipCareerPoints[(unsigned int)CourseDifficulty] += careerPoints;\n')],
 'copy(s16)': [('        SavedChampionshipCareerPoints[CourseDifficulty] = '
                'ChampionshipCareerPoints[CourseDifficulty];\n',
                '        SavedChampionshipCareerPoints[(s16)CourseDifficulty] = '
                'ChampionshipCareerPoints[(s16)CourseDifficulty];\n')],
 'add(s16)': [('        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n',
               '        ChampionshipCareerPoints[(s16)CourseDifficulty] += careerPoints;\n')],
 'copy(short)': [('        SavedChampionshipCareerPoints[CourseDifficulty] = '
                  'ChampionshipCareerPoints[CourseDifficulty];\n',
                  '        SavedChampionshipCareerPoints[(short)CourseDifficulty] = '
                  'ChampionshipCareerPoints[(short)CourseDifficulty];\n')],
 'add(short)': [('        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n',
                 '        ChampionshipCareerPoints[(short)CourseDifficulty] += careerPoints;\n')],
 'copy(u8)': [('        SavedChampionshipCareerPoints[CourseDifficulty] = '
               'ChampionshipCareerPoints[CourseDifficulty];\n',
               '        SavedChampionshipCareerPoints[(u8)CourseDifficulty] = '
               'ChampionshipCareerPoints[(u8)CourseDifficulty];\n')],
 'add(u8)': [('        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n',
              '        ChampionshipCareerPoints[(u8)CourseDifficulty] += careerPoints;\n')],
 'copy(s8)': [('        SavedChampionshipCareerPoints[CourseDifficulty] = '
               'ChampionshipCareerPoints[CourseDifficulty];\n',
               '        SavedChampionshipCareerPoints[(s8)CourseDifficulty] = '
               'ChampionshipCareerPoints[(s8)CourseDifficulty];\n')],
 'add(s8)': [('        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n',
              '        ChampionshipCareerPoints[(s8)CourseDifficulty] += careerPoints;\n')],
 'career': [('    s32 totalTimeMs;\n', '    s32 totalTimeMs;\n    s32* career;\n'),
            ('        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
             '        ChampionshipCareerPoints[3] += careerPoints;\n'
             '        SavedChampionshipCareerPoints[CourseDifficulty] = ChampionshipCareerPoints[CourseDifficulty];\n'
             '        SavedChampionshipCareerPoints[3] = ChampionshipCareerPoints[3];\n',
             '        career = ChampionshipCareerPoints;\n'
             '        career[CourseDifficulty] += careerPoints;\n'
             '        career[3] += careerPoints;\n'
             '        SavedChampionshipCareerPoints[CourseDifficulty] = career[CourseDifficulty];\n'
             '        SavedChampionshipCareerPoints[3] = career[3];\n')],
 'career_first': [('    s32 i;\n', '    s32* career;\n    s32 i;\n'),
                  ('        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                   '        ChampionshipCareerPoints[3] += careerPoints;\n'
                   '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                   'ChampionshipCareerPoints[CourseDifficulty];\n'
                   '        SavedChampionshipCareerPoints[3] = ChampionshipCareerPoints[3];\n',
                   '        career = ChampionshipCareerPoints;\n'
                   '        career[CourseDifficulty] += careerPoints;\n'
                   '        career[3] += careerPoints;\n'
                   '        SavedChampionshipCareerPoints[CourseDifficulty] = career[CourseDifficulty];\n'
                   '        SavedChampionshipCareerPoints[3] = career[3];\n')],
 'career_saved': [('    s32 totalTimeMs;\n', '    s32 totalTimeMs;\n    s32* career;\n    s32* saved;\n'),
                  ('        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                   '        ChampionshipCareerPoints[3] += careerPoints;\n'
                   '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                   'ChampionshipCareerPoints[CourseDifficulty];\n'
                   '        SavedChampionshipCareerPoints[3] = ChampionshipCareerPoints[3];\n',
                   '        career = ChampionshipCareerPoints;\n'
                   '        career[CourseDifficulty] += careerPoints;\n'
                   '        career[3] += careerPoints;\n'
                   '        saved = SavedChampionshipCareerPoints;\n'
                   '        saved[CourseDifficulty] = career[CourseDifficulty];\n'
                   '        saved[3] = career[3];\n')],
 'career_saved_first': [('    s32 i;\n', '    s32* career;\n    s32* saved;\n    s32 i;\n'),
                        ('        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                         '        ChampionshipCareerPoints[3] += careerPoints;\n'
                         '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                         'ChampionshipCareerPoints[CourseDifficulty];\n'
                         '        SavedChampionshipCareerPoints[3] = ChampionshipCareerPoints[3];\n',
                         '        career = ChampionshipCareerPoints;\n'
                         '        career[CourseDifficulty] += careerPoints;\n'
                         '        career[3] += careerPoints;\n'
                         '        saved = SavedChampionshipCareerPoints;\n'
                         '        saved[CourseDifficulty] = career[CourseDifficulty];\n'
                         '        saved[3] = career[3];\n')],
 's32_top_all': [('    s32 i;\n', '    s32 difficulty;\n    s32 i;\n'),
                 ('        careerPoints = points * (CourseDifficulty + 1);\n'
                  '        if (NewBestLapFlag) {\n'
                  '            careerPoints += 5;\n'
                  '        }\n'
                  '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                  '        ChampionshipCareerPoints[3] += careerPoints;\n'
                  '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                  'ChampionshipCareerPoints[CourseDifficulty];\n',
                  '        difficulty = CourseDifficulty;\n'
                  '        careerPoints = points * (difficulty + 1);\n'
                  '        if (NewBestLapFlag) {\n'
                  '            careerPoints += 5;\n'
                  '        }\n'
                  '        ChampionshipCareerPoints[difficulty] += careerPoints;\n'
                  '        ChampionshipCareerPoints[3] += careerPoints;\n'
                  '        SavedChampionshipCareerPoints[difficulty] = ChampionshipCareerPoints[difficulty];\n')],
 's32_top_noMul': [('    s32 i;\n', '    s32 difficulty;\n    s32 i;\n'),
                   ('        careerPoints = points * (CourseDifficulty + 1);\n'
                    '        if (NewBestLapFlag) {\n'
                    '            careerPoints += 5;\n'
                    '        }\n'
                    '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                    '        ChampionshipCareerPoints[3] += careerPoints;\n'
                    '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                    'ChampionshipCareerPoints[CourseDifficulty];\n',
                    '        difficulty = CourseDifficulty;\n'
                    '        careerPoints = points * (CourseDifficulty + 1);\n'
                    '        if (NewBestLapFlag) {\n'
                    '            careerPoints += 5;\n'
                    '        }\n'
                    '        ChampionshipCareerPoints[difficulty] += careerPoints;\n'
                    '        ChampionshipCareerPoints[3] += careerPoints;\n'
                    '        SavedChampionshipCareerPoints[difficulty] = ChampionshipCareerPoints[difficulty];\n')],
 's32_top_copyOnly': [('    s32 i;\n', '    s32 difficulty;\n    s32 i;\n'),
                      ('        careerPoints = points * (CourseDifficulty + 1);\n'
                       '        if (NewBestLapFlag) {\n'
                       '            careerPoints += 5;\n'
                       '        }\n'
                       '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                       '        ChampionshipCareerPoints[3] += careerPoints;\n'
                       '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                       'ChampionshipCareerPoints[CourseDifficulty];\n',
                       '        difficulty = CourseDifficulty;\n'
                       '        careerPoints = points * (CourseDifficulty + 1);\n'
                       '        if (NewBestLapFlag) {\n'
                       '            careerPoints += 5;\n'
                       '        }\n'
                       '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                       '        ChampionshipCareerPoints[3] += careerPoints;\n'
                       '        SavedChampionshipCareerPoints[difficulty] = ChampionshipCareerPoints[difficulty];\n')],
 's32_top_mulAdd': [('    s32 i;\n', '    s32 difficulty;\n    s32 i;\n'),
                    ('        careerPoints = points * (CourseDifficulty + 1);\n'
                     '        if (NewBestLapFlag) {\n'
                     '            careerPoints += 5;\n'
                     '        }\n'
                     '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                     '        ChampionshipCareerPoints[3] += careerPoints;\n'
                     '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                     'ChampionshipCareerPoints[CourseDifficulty];\n',
                     '        difficulty = CourseDifficulty;\n'
                     '        careerPoints = points * (difficulty + 1);\n'
                     '        if (NewBestLapFlag) {\n'
                     '            careerPoints += 5;\n'
                     '        }\n'
                     '        ChampionshipCareerPoints[difficulty] += careerPoints;\n'
                     '        ChampionshipCareerPoints[3] += careerPoints;\n'
                     '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                     'ChampionshipCareerPoints[CourseDifficulty];\n')],
 's32_last_all': [('    s32 totalTimeMs;\n', '    s32 totalTimeMs;\n    s32 difficulty;\n'),
                  ('        careerPoints = points * (CourseDifficulty + 1);\n'
                   '        if (NewBestLapFlag) {\n'
                   '            careerPoints += 5;\n'
                   '        }\n'
                   '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                   '        ChampionshipCareerPoints[3] += careerPoints;\n'
                   '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                   'ChampionshipCareerPoints[CourseDifficulty];\n',
                   '        difficulty = CourseDifficulty;\n'
                   '        careerPoints = points * (difficulty + 1);\n'
                   '        if (NewBestLapFlag) {\n'
                   '            careerPoints += 5;\n'
                   '        }\n'
                   '        ChampionshipCareerPoints[difficulty] += careerPoints;\n'
                   '        ChampionshipCareerPoints[3] += careerPoints;\n'
                   '        SavedChampionshipCareerPoints[difficulty] = ChampionshipCareerPoints[difficulty];\n')],
 's32_last_noMul': [('    s32 totalTimeMs;\n', '    s32 totalTimeMs;\n    s32 difficulty;\n'),
                    ('        careerPoints = points * (CourseDifficulty + 1);\n'
                     '        if (NewBestLapFlag) {\n'
                     '            careerPoints += 5;\n'
                     '        }\n'
                     '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                     '        ChampionshipCareerPoints[3] += careerPoints;\n'
                     '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                     'ChampionshipCareerPoints[CourseDifficulty];\n',
                     '        difficulty = CourseDifficulty;\n'
                     '        careerPoints = points * (CourseDifficulty + 1);\n'
                     '        if (NewBestLapFlag) {\n'
                     '            careerPoints += 5;\n'
                     '        }\n'
                     '        ChampionshipCareerPoints[difficulty] += careerPoints;\n'
                     '        ChampionshipCareerPoints[3] += careerPoints;\n'
                     '        SavedChampionshipCareerPoints[difficulty] = ChampionshipCareerPoints[difficulty];\n')],
 's32_last_copyOnly': [('    s32 totalTimeMs;\n', '    s32 totalTimeMs;\n    s32 difficulty;\n'),
                       ('        careerPoints = points * (CourseDifficulty + 1);\n'
                        '        if (NewBestLapFlag) {\n'
                        '            careerPoints += 5;\n'
                        '        }\n'
                        '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                        '        ChampionshipCareerPoints[3] += careerPoints;\n'
                        '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                        'ChampionshipCareerPoints[CourseDifficulty];\n',
                        '        difficulty = CourseDifficulty;\n'
                        '        careerPoints = points * (CourseDifficulty + 1);\n'
                        '        if (NewBestLapFlag) {\n'
                        '            careerPoints += 5;\n'
                        '        }\n'
                        '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                        '        ChampionshipCareerPoints[3] += careerPoints;\n'
                        '        SavedChampionshipCareerPoints[difficulty] = ChampionshipCareerPoints[difficulty];\n')],
 's32_last_mulAdd': [('    s32 totalTimeMs;\n', '    s32 totalTimeMs;\n    s32 difficulty;\n'),
                     ('        careerPoints = points * (CourseDifficulty + 1);\n'
                      '        if (NewBestLapFlag) {\n'
                      '            careerPoints += 5;\n'
                      '        }\n'
                      '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                      '        ChampionshipCareerPoints[3] += careerPoints;\n'
                      '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                      'ChampionshipCareerPoints[CourseDifficulty];\n',
                      '        difficulty = CourseDifficulty;\n'
                      '        careerPoints = points * (difficulty + 1);\n'
                      '        if (NewBestLapFlag) {\n'
                      '            careerPoints += 5;\n'
                      '        }\n'
                      '        ChampionshipCareerPoints[difficulty] += careerPoints;\n'
                      '        ChampionshipCareerPoints[3] += careerPoints;\n'
                      '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                      'ChampionshipCareerPoints[CourseDifficulty];\n')],
 'int_top_all': [('    s32 i;\n', '    int difficulty;\n    s32 i;\n'),
                 ('        careerPoints = points * (CourseDifficulty + 1);\n'
                  '        if (NewBestLapFlag) {\n'
                  '            careerPoints += 5;\n'
                  '        }\n'
                  '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                  '        ChampionshipCareerPoints[3] += careerPoints;\n'
                  '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                  'ChampionshipCareerPoints[CourseDifficulty];\n',
                  '        difficulty = CourseDifficulty;\n'
                  '        careerPoints = points * (difficulty + 1);\n'
                  '        if (NewBestLapFlag) {\n'
                  '            careerPoints += 5;\n'
                  '        }\n'
                  '        ChampionshipCareerPoints[difficulty] += careerPoints;\n'
                  '        ChampionshipCareerPoints[3] += careerPoints;\n'
                  '        SavedChampionshipCareerPoints[difficulty] = ChampionshipCareerPoints[difficulty];\n')],
 'int_top_noMul': [('    s32 i;\n', '    int difficulty;\n    s32 i;\n'),
                   ('        careerPoints = points * (CourseDifficulty + 1);\n'
                    '        if (NewBestLapFlag) {\n'
                    '            careerPoints += 5;\n'
                    '        }\n'
                    '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                    '        ChampionshipCareerPoints[3] += careerPoints;\n'
                    '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                    'ChampionshipCareerPoints[CourseDifficulty];\n',
                    '        difficulty = CourseDifficulty;\n'
                    '        careerPoints = points * (CourseDifficulty + 1);\n'
                    '        if (NewBestLapFlag) {\n'
                    '            careerPoints += 5;\n'
                    '        }\n'
                    '        ChampionshipCareerPoints[difficulty] += careerPoints;\n'
                    '        ChampionshipCareerPoints[3] += careerPoints;\n'
                    '        SavedChampionshipCareerPoints[difficulty] = ChampionshipCareerPoints[difficulty];\n')],
 'int_top_copyOnly': [('    s32 i;\n', '    int difficulty;\n    s32 i;\n'),
                      ('        careerPoints = points * (CourseDifficulty + 1);\n'
                       '        if (NewBestLapFlag) {\n'
                       '            careerPoints += 5;\n'
                       '        }\n'
                       '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                       '        ChampionshipCareerPoints[3] += careerPoints;\n'
                       '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                       'ChampionshipCareerPoints[CourseDifficulty];\n',
                       '        difficulty = CourseDifficulty;\n'
                       '        careerPoints = points * (CourseDifficulty + 1);\n'
                       '        if (NewBestLapFlag) {\n'
                       '            careerPoints += 5;\n'
                       '        }\n'
                       '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                       '        ChampionshipCareerPoints[3] += careerPoints;\n'
                       '        SavedChampionshipCareerPoints[difficulty] = ChampionshipCareerPoints[difficulty];\n')],
 'int_top_mulAdd': [('    s32 i;\n', '    int difficulty;\n    s32 i;\n'),
                    ('        careerPoints = points * (CourseDifficulty + 1);\n'
                     '        if (NewBestLapFlag) {\n'
                     '            careerPoints += 5;\n'
                     '        }\n'
                     '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                     '        ChampionshipCareerPoints[3] += careerPoints;\n'
                     '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                     'ChampionshipCareerPoints[CourseDifficulty];\n',
                     '        difficulty = CourseDifficulty;\n'
                     '        careerPoints = points * (difficulty + 1);\n'
                     '        if (NewBestLapFlag) {\n'
                     '            careerPoints += 5;\n'
                     '        }\n'
                     '        ChampionshipCareerPoints[difficulty] += careerPoints;\n'
                     '        ChampionshipCareerPoints[3] += careerPoints;\n'
                     '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                     'ChampionshipCareerPoints[CourseDifficulty];\n')],
 'int_last_all': [('    s32 totalTimeMs;\n', '    s32 totalTimeMs;\n    int difficulty;\n'),
                  ('        careerPoints = points * (CourseDifficulty + 1);\n'
                   '        if (NewBestLapFlag) {\n'
                   '            careerPoints += 5;\n'
                   '        }\n'
                   '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                   '        ChampionshipCareerPoints[3] += careerPoints;\n'
                   '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                   'ChampionshipCareerPoints[CourseDifficulty];\n',
                   '        difficulty = CourseDifficulty;\n'
                   '        careerPoints = points * (difficulty + 1);\n'
                   '        if (NewBestLapFlag) {\n'
                   '            careerPoints += 5;\n'
                   '        }\n'
                   '        ChampionshipCareerPoints[difficulty] += careerPoints;\n'
                   '        ChampionshipCareerPoints[3] += careerPoints;\n'
                   '        SavedChampionshipCareerPoints[difficulty] = ChampionshipCareerPoints[difficulty];\n')],
 'int_last_noMul': [('    s32 totalTimeMs;\n', '    s32 totalTimeMs;\n    int difficulty;\n'),
                    ('        careerPoints = points * (CourseDifficulty + 1);\n'
                     '        if (NewBestLapFlag) {\n'
                     '            careerPoints += 5;\n'
                     '        }\n'
                     '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                     '        ChampionshipCareerPoints[3] += careerPoints;\n'
                     '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                     'ChampionshipCareerPoints[CourseDifficulty];\n',
                     '        difficulty = CourseDifficulty;\n'
                     '        careerPoints = points * (CourseDifficulty + 1);\n'
                     '        if (NewBestLapFlag) {\n'
                     '            careerPoints += 5;\n'
                     '        }\n'
                     '        ChampionshipCareerPoints[difficulty] += careerPoints;\n'
                     '        ChampionshipCareerPoints[3] += careerPoints;\n'
                     '        SavedChampionshipCareerPoints[difficulty] = ChampionshipCareerPoints[difficulty];\n')],
 'int_last_copyOnly': [('    s32 totalTimeMs;\n', '    s32 totalTimeMs;\n    int difficulty;\n'),
                       ('        careerPoints = points * (CourseDifficulty + 1);\n'
                        '        if (NewBestLapFlag) {\n'
                        '            careerPoints += 5;\n'
                        '        }\n'
                        '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                        '        ChampionshipCareerPoints[3] += careerPoints;\n'
                        '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                        'ChampionshipCareerPoints[CourseDifficulty];\n',
                        '        difficulty = CourseDifficulty;\n'
                        '        careerPoints = points * (CourseDifficulty + 1);\n'
                        '        if (NewBestLapFlag) {\n'
                        '            careerPoints += 5;\n'
                        '        }\n'
                        '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                        '        ChampionshipCareerPoints[3] += careerPoints;\n'
                        '        SavedChampionshipCareerPoints[difficulty] = ChampionshipCareerPoints[difficulty];\n')],
 'int_last_mulAdd': [('    s32 totalTimeMs;\n', '    s32 totalTimeMs;\n    int difficulty;\n'),
                     ('        careerPoints = points * (CourseDifficulty + 1);\n'
                      '        if (NewBestLapFlag) {\n'
                      '            careerPoints += 5;\n'
                      '        }\n'
                      '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                      '        ChampionshipCareerPoints[3] += careerPoints;\n'
                      '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                      'ChampionshipCareerPoints[CourseDifficulty];\n',
                      '        difficulty = CourseDifficulty;\n'
                      '        careerPoints = points * (difficulty + 1);\n'
                      '        if (NewBestLapFlag) {\n'
                      '            careerPoints += 5;\n'
                      '        }\n'
                      '        ChampionshipCareerPoints[difficulty] += careerPoints;\n'
                      '        ChampionshipCareerPoints[3] += careerPoints;\n'
                      '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                      'ChampionshipCareerPoints[CourseDifficulty];\n')],
 's16_top_all': [('    s32 i;\n', '    s16 difficulty;\n    s32 i;\n'),
                 ('        careerPoints = points * (CourseDifficulty + 1);\n'
                  '        if (NewBestLapFlag) {\n'
                  '            careerPoints += 5;\n'
                  '        }\n'
                  '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                  '        ChampionshipCareerPoints[3] += careerPoints;\n'
                  '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                  'ChampionshipCareerPoints[CourseDifficulty];\n',
                  '        difficulty = CourseDifficulty;\n'
                  '        careerPoints = points * (difficulty + 1);\n'
                  '        if (NewBestLapFlag) {\n'
                  '            careerPoints += 5;\n'
                  '        }\n'
                  '        ChampionshipCareerPoints[difficulty] += careerPoints;\n'
                  '        ChampionshipCareerPoints[3] += careerPoints;\n'
                  '        SavedChampionshipCareerPoints[difficulty] = ChampionshipCareerPoints[difficulty];\n')],
 's16_top_noMul': [('    s32 i;\n', '    s16 difficulty;\n    s32 i;\n'),
                   ('        careerPoints = points * (CourseDifficulty + 1);\n'
                    '        if (NewBestLapFlag) {\n'
                    '            careerPoints += 5;\n'
                    '        }\n'
                    '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                    '        ChampionshipCareerPoints[3] += careerPoints;\n'
                    '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                    'ChampionshipCareerPoints[CourseDifficulty];\n',
                    '        difficulty = CourseDifficulty;\n'
                    '        careerPoints = points * (CourseDifficulty + 1);\n'
                    '        if (NewBestLapFlag) {\n'
                    '            careerPoints += 5;\n'
                    '        }\n'
                    '        ChampionshipCareerPoints[difficulty] += careerPoints;\n'
                    '        ChampionshipCareerPoints[3] += careerPoints;\n'
                    '        SavedChampionshipCareerPoints[difficulty] = ChampionshipCareerPoints[difficulty];\n')],
 's16_top_copyOnly': [('    s32 i;\n', '    s16 difficulty;\n    s32 i;\n'),
                      ('        careerPoints = points * (CourseDifficulty + 1);\n'
                       '        if (NewBestLapFlag) {\n'
                       '            careerPoints += 5;\n'
                       '        }\n'
                       '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                       '        ChampionshipCareerPoints[3] += careerPoints;\n'
                       '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                       'ChampionshipCareerPoints[CourseDifficulty];\n',
                       '        difficulty = CourseDifficulty;\n'
                       '        careerPoints = points * (CourseDifficulty + 1);\n'
                       '        if (NewBestLapFlag) {\n'
                       '            careerPoints += 5;\n'
                       '        }\n'
                       '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                       '        ChampionshipCareerPoints[3] += careerPoints;\n'
                       '        SavedChampionshipCareerPoints[difficulty] = ChampionshipCareerPoints[difficulty];\n')],
 's16_top_mulAdd': [('    s32 i;\n', '    s16 difficulty;\n    s32 i;\n'),
                    ('        careerPoints = points * (CourseDifficulty + 1);\n'
                     '        if (NewBestLapFlag) {\n'
                     '            careerPoints += 5;\n'
                     '        }\n'
                     '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                     '        ChampionshipCareerPoints[3] += careerPoints;\n'
                     '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                     'ChampionshipCareerPoints[CourseDifficulty];\n',
                     '        difficulty = CourseDifficulty;\n'
                     '        careerPoints = points * (difficulty + 1);\n'
                     '        if (NewBestLapFlag) {\n'
                     '            careerPoints += 5;\n'
                     '        }\n'
                     '        ChampionshipCareerPoints[difficulty] += careerPoints;\n'
                     '        ChampionshipCareerPoints[3] += careerPoints;\n'
                     '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                     'ChampionshipCareerPoints[CourseDifficulty];\n')],
 's16_last_all': [('    s32 totalTimeMs;\n', '    s32 totalTimeMs;\n    s16 difficulty;\n'),
                  ('        careerPoints = points * (CourseDifficulty + 1);\n'
                   '        if (NewBestLapFlag) {\n'
                   '            careerPoints += 5;\n'
                   '        }\n'
                   '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                   '        ChampionshipCareerPoints[3] += careerPoints;\n'
                   '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                   'ChampionshipCareerPoints[CourseDifficulty];\n',
                   '        difficulty = CourseDifficulty;\n'
                   '        careerPoints = points * (difficulty + 1);\n'
                   '        if (NewBestLapFlag) {\n'
                   '            careerPoints += 5;\n'
                   '        }\n'
                   '        ChampionshipCareerPoints[difficulty] += careerPoints;\n'
                   '        ChampionshipCareerPoints[3] += careerPoints;\n'
                   '        SavedChampionshipCareerPoints[difficulty] = ChampionshipCareerPoints[difficulty];\n')],
 's16_last_noMul': [('    s32 totalTimeMs;\n', '    s32 totalTimeMs;\n    s16 difficulty;\n'),
                    ('        careerPoints = points * (CourseDifficulty + 1);\n'
                     '        if (NewBestLapFlag) {\n'
                     '            careerPoints += 5;\n'
                     '        }\n'
                     '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                     '        ChampionshipCareerPoints[3] += careerPoints;\n'
                     '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                     'ChampionshipCareerPoints[CourseDifficulty];\n',
                     '        difficulty = CourseDifficulty;\n'
                     '        careerPoints = points * (CourseDifficulty + 1);\n'
                     '        if (NewBestLapFlag) {\n'
                     '            careerPoints += 5;\n'
                     '        }\n'
                     '        ChampionshipCareerPoints[difficulty] += careerPoints;\n'
                     '        ChampionshipCareerPoints[3] += careerPoints;\n'
                     '        SavedChampionshipCareerPoints[difficulty] = ChampionshipCareerPoints[difficulty];\n')],
 's16_last_copyOnly': [('    s32 totalTimeMs;\n', '    s32 totalTimeMs;\n    s16 difficulty;\n'),
                       ('        careerPoints = points * (CourseDifficulty + 1);\n'
                        '        if (NewBestLapFlag) {\n'
                        '            careerPoints += 5;\n'
                        '        }\n'
                        '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                        '        ChampionshipCareerPoints[3] += careerPoints;\n'
                        '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                        'ChampionshipCareerPoints[CourseDifficulty];\n',
                        '        difficulty = CourseDifficulty;\n'
                        '        careerPoints = points * (CourseDifficulty + 1);\n'
                        '        if (NewBestLapFlag) {\n'
                        '            careerPoints += 5;\n'
                        '        }\n'
                        '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                        '        ChampionshipCareerPoints[3] += careerPoints;\n'
                        '        SavedChampionshipCareerPoints[difficulty] = ChampionshipCareerPoints[difficulty];\n')],
 's16_last_mulAdd': [('    s32 totalTimeMs;\n', '    s32 totalTimeMs;\n    s16 difficulty;\n'),
                     ('        careerPoints = points * (CourseDifficulty + 1);\n'
                      '        if (NewBestLapFlag) {\n'
                      '            careerPoints += 5;\n'
                      '        }\n'
                      '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                      '        ChampionshipCareerPoints[3] += careerPoints;\n'
                      '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                      'ChampionshipCareerPoints[CourseDifficulty];\n',
                      '        difficulty = CourseDifficulty;\n'
                      '        careerPoints = points * (difficulty + 1);\n'
                      '        if (NewBestLapFlag) {\n'
                      '            careerPoints += 5;\n'
                      '        }\n'
                      '        ChampionshipCareerPoints[difficulty] += careerPoints;\n'
                      '        ChampionshipCareerPoints[3] += careerPoints;\n'
                      '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                      'ChampionshipCareerPoints[CourseDifficulty];\n')],
 'u32_top_all': [('    s32 i;\n', '    u32 difficulty;\n    s32 i;\n'),
                 ('        careerPoints = points * (CourseDifficulty + 1);\n'
                  '        if (NewBestLapFlag) {\n'
                  '            careerPoints += 5;\n'
                  '        }\n'
                  '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                  '        ChampionshipCareerPoints[3] += careerPoints;\n'
                  '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                  'ChampionshipCareerPoints[CourseDifficulty];\n',
                  '        difficulty = CourseDifficulty;\n'
                  '        careerPoints = points * (difficulty + 1);\n'
                  '        if (NewBestLapFlag) {\n'
                  '            careerPoints += 5;\n'
                  '        }\n'
                  '        ChampionshipCareerPoints[difficulty] += careerPoints;\n'
                  '        ChampionshipCareerPoints[3] += careerPoints;\n'
                  '        SavedChampionshipCareerPoints[difficulty] = ChampionshipCareerPoints[difficulty];\n')],
 'u32_top_noMul': [('    s32 i;\n', '    u32 difficulty;\n    s32 i;\n'),
                   ('        careerPoints = points * (CourseDifficulty + 1);\n'
                    '        if (NewBestLapFlag) {\n'
                    '            careerPoints += 5;\n'
                    '        }\n'
                    '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                    '        ChampionshipCareerPoints[3] += careerPoints;\n'
                    '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                    'ChampionshipCareerPoints[CourseDifficulty];\n',
                    '        difficulty = CourseDifficulty;\n'
                    '        careerPoints = points * (CourseDifficulty + 1);\n'
                    '        if (NewBestLapFlag) {\n'
                    '            careerPoints += 5;\n'
                    '        }\n'
                    '        ChampionshipCareerPoints[difficulty] += careerPoints;\n'
                    '        ChampionshipCareerPoints[3] += careerPoints;\n'
                    '        SavedChampionshipCareerPoints[difficulty] = ChampionshipCareerPoints[difficulty];\n')],
 'u32_top_copyOnly': [('    s32 i;\n', '    u32 difficulty;\n    s32 i;\n'),
                      ('        careerPoints = points * (CourseDifficulty + 1);\n'
                       '        if (NewBestLapFlag) {\n'
                       '            careerPoints += 5;\n'
                       '        }\n'
                       '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                       '        ChampionshipCareerPoints[3] += careerPoints;\n'
                       '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                       'ChampionshipCareerPoints[CourseDifficulty];\n',
                       '        difficulty = CourseDifficulty;\n'
                       '        careerPoints = points * (CourseDifficulty + 1);\n'
                       '        if (NewBestLapFlag) {\n'
                       '            careerPoints += 5;\n'
                       '        }\n'
                       '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                       '        ChampionshipCareerPoints[3] += careerPoints;\n'
                       '        SavedChampionshipCareerPoints[difficulty] = ChampionshipCareerPoints[difficulty];\n')],
 'u32_top_mulAdd': [('    s32 i;\n', '    u32 difficulty;\n    s32 i;\n'),
                    ('        careerPoints = points * (CourseDifficulty + 1);\n'
                     '        if (NewBestLapFlag) {\n'
                     '            careerPoints += 5;\n'
                     '        }\n'
                     '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                     '        ChampionshipCareerPoints[3] += careerPoints;\n'
                     '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                     'ChampionshipCareerPoints[CourseDifficulty];\n',
                     '        difficulty = CourseDifficulty;\n'
                     '        careerPoints = points * (difficulty + 1);\n'
                     '        if (NewBestLapFlag) {\n'
                     '            careerPoints += 5;\n'
                     '        }\n'
                     '        ChampionshipCareerPoints[difficulty] += careerPoints;\n'
                     '        ChampionshipCareerPoints[3] += careerPoints;\n'
                     '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                     'ChampionshipCareerPoints[CourseDifficulty];\n')],
 'u32_last_all': [('    s32 totalTimeMs;\n', '    s32 totalTimeMs;\n    u32 difficulty;\n'),
                  ('        careerPoints = points * (CourseDifficulty + 1);\n'
                   '        if (NewBestLapFlag) {\n'
                   '            careerPoints += 5;\n'
                   '        }\n'
                   '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                   '        ChampionshipCareerPoints[3] += careerPoints;\n'
                   '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                   'ChampionshipCareerPoints[CourseDifficulty];\n',
                   '        difficulty = CourseDifficulty;\n'
                   '        careerPoints = points * (difficulty + 1);\n'
                   '        if (NewBestLapFlag) {\n'
                   '            careerPoints += 5;\n'
                   '        }\n'
                   '        ChampionshipCareerPoints[difficulty] += careerPoints;\n'
                   '        ChampionshipCareerPoints[3] += careerPoints;\n'
                   '        SavedChampionshipCareerPoints[difficulty] = ChampionshipCareerPoints[difficulty];\n')],
 'u32_last_noMul': [('    s32 totalTimeMs;\n', '    s32 totalTimeMs;\n    u32 difficulty;\n'),
                    ('        careerPoints = points * (CourseDifficulty + 1);\n'
                     '        if (NewBestLapFlag) {\n'
                     '            careerPoints += 5;\n'
                     '        }\n'
                     '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                     '        ChampionshipCareerPoints[3] += careerPoints;\n'
                     '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                     'ChampionshipCareerPoints[CourseDifficulty];\n',
                     '        difficulty = CourseDifficulty;\n'
                     '        careerPoints = points * (CourseDifficulty + 1);\n'
                     '        if (NewBestLapFlag) {\n'
                     '            careerPoints += 5;\n'
                     '        }\n'
                     '        ChampionshipCareerPoints[difficulty] += careerPoints;\n'
                     '        ChampionshipCareerPoints[3] += careerPoints;\n'
                     '        SavedChampionshipCareerPoints[difficulty] = ChampionshipCareerPoints[difficulty];\n')],
 'u32_last_copyOnly': [('    s32 totalTimeMs;\n', '    s32 totalTimeMs;\n    u32 difficulty;\n'),
                       ('        careerPoints = points * (CourseDifficulty + 1);\n'
                        '        if (NewBestLapFlag) {\n'
                        '            careerPoints += 5;\n'
                        '        }\n'
                        '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                        '        ChampionshipCareerPoints[3] += careerPoints;\n'
                        '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                        'ChampionshipCareerPoints[CourseDifficulty];\n',
                        '        difficulty = CourseDifficulty;\n'
                        '        careerPoints = points * (CourseDifficulty + 1);\n'
                        '        if (NewBestLapFlag) {\n'
                        '            careerPoints += 5;\n'
                        '        }\n'
                        '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                        '        ChampionshipCareerPoints[3] += careerPoints;\n'
                        '        SavedChampionshipCareerPoints[difficulty] = ChampionshipCareerPoints[difficulty];\n')],
 'u32_last_mulAdd': [('    s32 totalTimeMs;\n', '    s32 totalTimeMs;\n    u32 difficulty;\n'),
                     ('        careerPoints = points * (CourseDifficulty + 1);\n'
                      '        if (NewBestLapFlag) {\n'
                      '            careerPoints += 5;\n'
                      '        }\n'
                      '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                      '        ChampionshipCareerPoints[3] += careerPoints;\n'
                      '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                      'ChampionshipCareerPoints[CourseDifficulty];\n',
                      '        difficulty = CourseDifficulty;\n'
                      '        careerPoints = points * (difficulty + 1);\n'
                      '        if (NewBestLapFlag) {\n'
                      '            careerPoints += 5;\n'
                      '        }\n'
                      '        ChampionshipCareerPoints[difficulty] += careerPoints;\n'
                      '        ChampionshipCareerPoints[3] += careerPoints;\n'
                      '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                      'ChampionshipCareerPoints[CourseDifficulty];\n')],
 'u16_top_all': [('    s32 i;\n', '    u16 difficulty;\n    s32 i;\n'),
                 ('        careerPoints = points * (CourseDifficulty + 1);\n'
                  '        if (NewBestLapFlag) {\n'
                  '            careerPoints += 5;\n'
                  '        }\n'
                  '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                  '        ChampionshipCareerPoints[3] += careerPoints;\n'
                  '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                  'ChampionshipCareerPoints[CourseDifficulty];\n',
                  '        difficulty = CourseDifficulty;\n'
                  '        careerPoints = points * (difficulty + 1);\n'
                  '        if (NewBestLapFlag) {\n'
                  '            careerPoints += 5;\n'
                  '        }\n'
                  '        ChampionshipCareerPoints[difficulty] += careerPoints;\n'
                  '        ChampionshipCareerPoints[3] += careerPoints;\n'
                  '        SavedChampionshipCareerPoints[difficulty] = ChampionshipCareerPoints[difficulty];\n')],
 'u16_top_noMul': [('    s32 i;\n', '    u16 difficulty;\n    s32 i;\n'),
                   ('        careerPoints = points * (CourseDifficulty + 1);\n'
                    '        if (NewBestLapFlag) {\n'
                    '            careerPoints += 5;\n'
                    '        }\n'
                    '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                    '        ChampionshipCareerPoints[3] += careerPoints;\n'
                    '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                    'ChampionshipCareerPoints[CourseDifficulty];\n',
                    '        difficulty = CourseDifficulty;\n'
                    '        careerPoints = points * (CourseDifficulty + 1);\n'
                    '        if (NewBestLapFlag) {\n'
                    '            careerPoints += 5;\n'
                    '        }\n'
                    '        ChampionshipCareerPoints[difficulty] += careerPoints;\n'
                    '        ChampionshipCareerPoints[3] += careerPoints;\n'
                    '        SavedChampionshipCareerPoints[difficulty] = ChampionshipCareerPoints[difficulty];\n')],
 'u16_top_copyOnly': [('    s32 i;\n', '    u16 difficulty;\n    s32 i;\n'),
                      ('        careerPoints = points * (CourseDifficulty + 1);\n'
                       '        if (NewBestLapFlag) {\n'
                       '            careerPoints += 5;\n'
                       '        }\n'
                       '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                       '        ChampionshipCareerPoints[3] += careerPoints;\n'
                       '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                       'ChampionshipCareerPoints[CourseDifficulty];\n',
                       '        difficulty = CourseDifficulty;\n'
                       '        careerPoints = points * (CourseDifficulty + 1);\n'
                       '        if (NewBestLapFlag) {\n'
                       '            careerPoints += 5;\n'
                       '        }\n'
                       '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                       '        ChampionshipCareerPoints[3] += careerPoints;\n'
                       '        SavedChampionshipCareerPoints[difficulty] = ChampionshipCareerPoints[difficulty];\n')],
 'u16_top_mulAdd': [('    s32 i;\n', '    u16 difficulty;\n    s32 i;\n'),
                    ('        careerPoints = points * (CourseDifficulty + 1);\n'
                     '        if (NewBestLapFlag) {\n'
                     '            careerPoints += 5;\n'
                     '        }\n'
                     '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                     '        ChampionshipCareerPoints[3] += careerPoints;\n'
                     '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                     'ChampionshipCareerPoints[CourseDifficulty];\n',
                     '        difficulty = CourseDifficulty;\n'
                     '        careerPoints = points * (difficulty + 1);\n'
                     '        if (NewBestLapFlag) {\n'
                     '            careerPoints += 5;\n'
                     '        }\n'
                     '        ChampionshipCareerPoints[difficulty] += careerPoints;\n'
                     '        ChampionshipCareerPoints[3] += careerPoints;\n'
                     '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                     'ChampionshipCareerPoints[CourseDifficulty];\n')],
 'u16_last_all': [('    s32 totalTimeMs;\n', '    s32 totalTimeMs;\n    u16 difficulty;\n'),
                  ('        careerPoints = points * (CourseDifficulty + 1);\n'
                   '        if (NewBestLapFlag) {\n'
                   '            careerPoints += 5;\n'
                   '        }\n'
                   '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                   '        ChampionshipCareerPoints[3] += careerPoints;\n'
                   '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                   'ChampionshipCareerPoints[CourseDifficulty];\n',
                   '        difficulty = CourseDifficulty;\n'
                   '        careerPoints = points * (difficulty + 1);\n'
                   '        if (NewBestLapFlag) {\n'
                   '            careerPoints += 5;\n'
                   '        }\n'
                   '        ChampionshipCareerPoints[difficulty] += careerPoints;\n'
                   '        ChampionshipCareerPoints[3] += careerPoints;\n'
                   '        SavedChampionshipCareerPoints[difficulty] = ChampionshipCareerPoints[difficulty];\n')],
 'u16_last_noMul': [('    s32 totalTimeMs;\n', '    s32 totalTimeMs;\n    u16 difficulty;\n'),
                    ('        careerPoints = points * (CourseDifficulty + 1);\n'
                     '        if (NewBestLapFlag) {\n'
                     '            careerPoints += 5;\n'
                     '        }\n'
                     '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                     '        ChampionshipCareerPoints[3] += careerPoints;\n'
                     '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                     'ChampionshipCareerPoints[CourseDifficulty];\n',
                     '        difficulty = CourseDifficulty;\n'
                     '        careerPoints = points * (CourseDifficulty + 1);\n'
                     '        if (NewBestLapFlag) {\n'
                     '            careerPoints += 5;\n'
                     '        }\n'
                     '        ChampionshipCareerPoints[difficulty] += careerPoints;\n'
                     '        ChampionshipCareerPoints[3] += careerPoints;\n'
                     '        SavedChampionshipCareerPoints[difficulty] = ChampionshipCareerPoints[difficulty];\n')],
 'u16_last_copyOnly': [('    s32 totalTimeMs;\n', '    s32 totalTimeMs;\n    u16 difficulty;\n'),
                       ('        careerPoints = points * (CourseDifficulty + 1);\n'
                        '        if (NewBestLapFlag) {\n'
                        '            careerPoints += 5;\n'
                        '        }\n'
                        '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                        '        ChampionshipCareerPoints[3] += careerPoints;\n'
                        '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                        'ChampionshipCareerPoints[CourseDifficulty];\n',
                        '        difficulty = CourseDifficulty;\n'
                        '        careerPoints = points * (CourseDifficulty + 1);\n'
                        '        if (NewBestLapFlag) {\n'
                        '            careerPoints += 5;\n'
                        '        }\n'
                        '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                        '        ChampionshipCareerPoints[3] += careerPoints;\n'
                        '        SavedChampionshipCareerPoints[difficulty] = ChampionshipCareerPoints[difficulty];\n')],
 'u16_last_mulAdd': [('    s32 totalTimeMs;\n', '    s32 totalTimeMs;\n    u16 difficulty;\n'),
                     ('        careerPoints = points * (CourseDifficulty + 1);\n'
                      '        if (NewBestLapFlag) {\n'
                      '            careerPoints += 5;\n'
                      '        }\n'
                      '        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n'
                      '        ChampionshipCareerPoints[3] += careerPoints;\n'
                      '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                      'ChampionshipCareerPoints[CourseDifficulty];\n',
                      '        difficulty = CourseDifficulty;\n'
                      '        careerPoints = points * (difficulty + 1);\n'
                      '        if (NewBestLapFlag) {\n'
                      '            careerPoints += 5;\n'
                      '        }\n'
                      '        ChampionshipCareerPoints[difficulty] += careerPoints;\n'
                      '        ChampionshipCareerPoints[3] += careerPoints;\n'
                      '        SavedChampionshipCareerPoints[CourseDifficulty] = '
                      'ChampionshipCareerPoints[CourseDifficulty];\n')],
 'tt_ternary': [('        if (RaceContexts[0].retireStatus) {\n'
                 '            totalTimeMs = 300000;\n'
                 '        } else {\n'
                 '            totalTimeMs = RaceContexts[0].curTotalTimeMs;\n'
                 '        }\n'
                 '        PasswordTotalTimeMs += totalTimeMs;\n',
                 '        PasswordTotalTimeMs += RaceContexts[0].retireStatus ? 300000 : '
                 'RaceContexts[0].curTotalTimeMs;\n'),
                ('    s32 totalTimeMs;\n', '')],
 'tt_ternary_local': [('        if (RaceContexts[0].retireStatus) {\n'
                       '            totalTimeMs = 300000;\n'
                       '        } else {\n'
                       '            totalTimeMs = RaceContexts[0].curTotalTimeMs;\n'
                       '        }\n'
                       '        PasswordTotalTimeMs += totalTimeMs;\n',
                       '        totalTimeMs = RaceContexts[0].retireStatus ? 300000 : RaceContexts[0].curTotalTimeMs;\n'
                       '        PasswordTotalTimeMs += totalTimeMs;\n')],
 'tt_if_direct': [('        if (RaceContexts[0].retireStatus) {\n'
                   '            totalTimeMs = 300000;\n'
                   '        } else {\n'
                   '            totalTimeMs = RaceContexts[0].curTotalTimeMs;\n'
                   '        }\n'
                   '        PasswordTotalTimeMs += totalTimeMs;\n',
                   '        if (RaceContexts[0].retireStatus) {\n'
                   '            PasswordTotalTimeMs += 300000;\n'
                   '        } else {\n'
                   '            PasswordTotalTimeMs += RaceContexts[0].curTotalTimeMs;\n'
                   '        }\n'),
                  ('    s32 totalTimeMs;\n', '')],
 'pr_both': [('", ChampionshipCareerPoints[CourseDifficulty]);',
              '", ChampionshipCareerPoints[CourseDifficulty], ChampionshipCareerPoints[3]);')],
 'pr_total': [('", ChampionshipCareerPoints[CourseDifficulty]);', '", ChampionshipCareerPoints[3]);')],
 'pr_total_first': [('", ChampionshipCareerPoints[CourseDifficulty]);',
                     '", ChampionshipCareerPoints[3], ChampionshipCareerPoints[CourseDifficulty]);')],
 'pr_saved': [('", ChampionshipCareerPoints[CourseDifficulty]);',
               '", SavedChampionshipCareerPoints[CourseDifficulty]);')],
 'pr_saved_both': [('", ChampionshipCareerPoints[CourseDifficulty]);',
                    '", SavedChampionshipCareerPoints[CourseDifficulty], SavedChampionshipCareerPoints[3]);')],
 'pr_cp_pts': [('", ChampionshipCareerPoints[CourseDifficulty]);',
                '", careerPoints, ChampionshipCareerPoints[CourseDifficulty]);')],
 'pr_pts_cp': [('", ChampionshipCareerPoints[CourseDifficulty]);',
                '", ChampionshipCareerPoints[CourseDifficulty], careerPoints);')],
 'pr_cp_both': [('", ChampionshipCareerPoints[CourseDifficulty]);',
                 '", careerPoints, ChampionshipCareerPoints[CourseDifficulty], ChampionshipCareerPoints[3]);')],
 'pr_unl': [('", ChampionshipCareerPoints[CourseDifficulty]);',
             '", ChampionshipCareerPoints[CourseDifficulty], CourseVariantUnlocked[CourseId][WeatherIndex]);')],
 'pr_last': [('        DEBUG_PRINT("career points %d\\n", ChampionshipCareerPoints[CourseDifficulty]);\n', ''),
             ('        setCardData(CourseVariantUnlocked, 0x122E, sizeof(CourseVariantUnlocked));\n',
              '        setCardData(CourseVariantUnlocked, 0x122E, sizeof(CourseVariantUnlocked));\n'
              '        DEBUG_PRINT("career points %d", ChampionshipCareerPoints[CourseDifficulty]);\n')],
 'pr_before_card': [('        DEBUG_PRINT("career points %d\\n", ChampionshipCareerPoints[CourseDifficulty]);\n', ''),
                    ('        setCardData(SavedChampionshipCareerPoints, 0x3376, '
                     'sizeof(SavedChampionshipCareerPoints));\n',
                     '        DEBUG_PRINT("career points %d\\n", ChampionshipCareerPoints[CourseDifficulty]);\n'
                     '        setCardData(SavedChampionshipCareerPoints, 0x3376, '
                     'sizeof(SavedChampionshipCareerPoints));\n')],
 'pr_after_unl_and_before_card': [('        setCardData(SavedChampionshipCareerPoints, 0x3376, '
                                   'sizeof(SavedChampionshipCareerPoints));\n',
                                   '        DEBUG_PRINT("career points %d\\n", '
                                   'ChampionshipCareerPoints[CourseDifficulty]);\n'
                                   '        setCardData(SavedChampionshipCareerPoints, 0x3376, '
                                   'sizeof(SavedChampionshipCareerPoints));\n')],
 'unl_before_card': [('        DEBUG_PRINT("career points %d\\n", ChampionshipCareerPoints[CourseDifficulty]);\n', ''),
                     ('        setCardData(SavedChampionshipCareerPoints, 0x3376, '
                      'sizeof(SavedChampionshipCareerPoints));\n'
                      '        CourseVariantUnlocked[CourseId][WeatherIndex] = 1;\n',
                      '        CourseVariantUnlocked[CourseId][WeatherIndex] = 1;\n'
                      '        setCardData(SavedChampionshipCareerPoints, 0x3376, '
                      'sizeof(SavedChampionshipCareerPoints));\n'
                      '        DEBUG_PRINT("career points %d\\n", ChampionshipCareerPoints[CourseDifficulty]);\n')],
 'unl_tt': [('        CourseVariantUnlocked[CourseId][WeatherIndex] = 1;\n',
             '        CourseVariantUnlocked[CourseId][WeatherIndex] = 1;\n'
             '        DEBUG_PRINT("time %d\\n", RaceContexts[0].curTotalTimeMs);\n')],
 'pr_time_after': [('        PasswordTotalTimeMs += totalTimeMs;\n',
                    '        PasswordTotalTimeMs += totalTimeMs;\n'
                    '        DEBUG_PRINT("score %d time %d\\n", PasswordScore, PasswordTotalTimeMs);\n')],
 'pr_time_after2': [('        PasswordTotalTimeMs += totalTimeMs;\n',
                     '        PasswordTotalTimeMs += totalTimeMs;\n'
                     '        DEBUG_PRINT("time %d\\n", PasswordTotalTimeMs);\n')],
 'pr_score_after': [('        PasswordScore += points;\n',
                     '        PasswordScore += points;\n        DEBUG_PRINT("score %d\\n", PasswordScore);\n')],
 'tt_i': [('            totalTimeMs = 300000;\n', '            i = 300000;\n'),
          ('            totalTimeMs = RaceContexts[0].curTotalTimeMs;\n',
           '            i = RaceContexts[0].curTotalTimeMs;\n'),
          ('        PasswordTotalTimeMs += totalTimeMs;\n', '        PasswordTotalTimeMs += i;\n')],
 'tt_points_tmp': [('            totalTimeMs = 300000;\n', '            careerPoints = 300000;\n'),
                   ('            totalTimeMs = RaceContexts[0].curTotalTimeMs;\n',
                    '            careerPoints = RaceContexts[0].curTotalTimeMs;\n'),
                   ('        PasswordTotalTimeMs += totalTimeMs;\n', '        PasswordTotalTimeMs += careerPoints;\n'),
                   ('        careerPoints = points * (CourseDifficulty + 1);\n',
                    '        bestLap = points * (CourseDifficulty + 1);\n'),
                   ('            careerPoints += 5;\n', '            bestLap += 5;\n'),
                   ('        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n',
                    '        ChampionshipCareerPoints[CourseDifficulty] += bestLap;\n'),
                   ('        ChampionshipCareerPoints[3] += careerPoints;\n',
                    '        ChampionshipCareerPoints[3] += bestLap;\n')],
 'all_bestLap': [('            totalTimeMs = 300000;\n', '            bestLap = 300000;\n'),
                 ('            totalTimeMs = RaceContexts[0].curTotalTimeMs;\n',
                  '            bestLap = RaceContexts[0].curTotalTimeMs;\n'),
                 ('        PasswordTotalTimeMs += totalTimeMs;\n', '        PasswordTotalTimeMs += bestLap;\n'),
                 ('        careerPoints = points * (CourseDifficulty + 1);\n',
                  '        bestLap = points * (CourseDifficulty + 1);\n'),
                 ('            careerPoints += 5;\n', '            bestLap += 5;\n'),
                 ('        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n',
                  '        ChampionshipCareerPoints[CourseDifficulty] += bestLap;\n'),
                 ('        ChampionshipCareerPoints[3] += careerPoints;\n',
                  '        ChampionshipCareerPoints[3] += bestLap;\n')],
 'all_i': [('            totalTimeMs = 300000;\n', '            i = 300000;\n'),
           ('            totalTimeMs = RaceContexts[0].curTotalTimeMs;\n',
            '            i = RaceContexts[0].curTotalTimeMs;\n'),
           ('        PasswordTotalTimeMs += totalTimeMs;\n', '        PasswordTotalTimeMs += i;\n'),
           ('        careerPoints = points * (CourseDifficulty + 1);\n',
            '        i = points * (CourseDifficulty + 1);\n'),
           ('            careerPoints += 5;\n', '            i += 5;\n'),
           ('        ChampionshipCareerPoints[CourseDifficulty] += careerPoints;\n',
            '        ChampionshipCareerPoints[CourseDifficulty] += i;\n'),
           ('        ChampionshipCareerPoints[3] += careerPoints;\n', '        ChampionshipCareerPoints[3] += i;\n')],
 'tt_u32': [('    s32 totalTimeMs;\n', '    u32 totalTimeMs;\n')],
 'tt_inner_decl': [('    s32 totalTimeMs;\n', ''),
                   ('        PasswordScore += points;\n',
                    '        s32 totalTimeMs;\n\n        PasswordScore += points;\n')],
 'tt_add_each': [('            totalTimeMs = 300000;\n'
                  '        } else {\n'
                  '            totalTimeMs = RaceContexts[0].curTotalTimeMs;\n'
                  '        }\n'
                  '        PasswordTotalTimeMs += totalTimeMs;\n',
                  '            PasswordTotalTimeMs += 300000;\n'
                  '        } else {\n'
                  '            PasswordTotalTimeMs += RaceContexts[0].curTotalTimeMs;\n'
                  '        }\n')],
 'neg_if': [('        PasswordScore += points;\n'
             '        if (RaceContexts[0].retireStatus) {\n'
             '            totalTimeMs = 300000;\n'
             '        } else {\n'
             '            totalTimeMs = RaceContexts[0].curTotalTimeMs;\n'
             '        }\n'
             '        PasswordTotalTimeMs += totalTimeMs;\n',
             '        PasswordScore += points;\n'
             '        if (!RaceContexts[0].retireStatus) {\n'
             '            totalTimeMs = RaceContexts[0].curTotalTimeMs;\n'
             '        } else {\n'
             '            totalTimeMs = 300000;\n'
             '        }\n'
             '        PasswordTotalTimeMs += totalTimeMs;\n')],
 'init_then_if': [('        PasswordScore += points;\n'
                   '        if (RaceContexts[0].retireStatus) {\n'
                   '            totalTimeMs = 300000;\n'
                   '        } else {\n'
                   '            totalTimeMs = RaceContexts[0].curTotalTimeMs;\n'
                   '        }\n'
                   '        PasswordTotalTimeMs += totalTimeMs;\n',
                   '        PasswordScore += points;\n'
                   '        totalTimeMs = 300000;\n'
                   '        if (!RaceContexts[0].retireStatus) {\n'
                   '            totalTimeMs = RaceContexts[0].curTotalTimeMs;\n'
                   '        }\n'
                   '        PasswordTotalTimeMs += totalTimeMs;\n')],
 'score_mid': [('        PasswordScore += points;\n'
                '        if (RaceContexts[0].retireStatus) {\n'
                '            totalTimeMs = 300000;\n'
                '        } else {\n'
                '            totalTimeMs = RaceContexts[0].curTotalTimeMs;\n'
                '        }\n'
                '        PasswordTotalTimeMs += totalTimeMs;\n',
                '        if (RaceContexts[0].retireStatus) {\n'
                '            totalTimeMs = 300000;\n'
                '        } else {\n'
                '            totalTimeMs = RaceContexts[0].curTotalTimeMs;\n'
                '        }\n'
                '        PasswordScore += points;\n'
                '        PasswordTotalTimeMs += totalTimeMs;\n')],
 'score_last': [('        PasswordScore += points;\n'
                 '        if (RaceContexts[0].retireStatus) {\n'
                 '            totalTimeMs = 300000;\n'
                 '        } else {\n'
                 '            totalTimeMs = RaceContexts[0].curTotalTimeMs;\n'
                 '        }\n'
                 '        PasswordTotalTimeMs += totalTimeMs;\n',
                 '        if (RaceContexts[0].retireStatus) {\n'
                 '            totalTimeMs = 300000;\n'
                 '        } else {\n'
                 '            totalTimeMs = RaceContexts[0].curTotalTimeMs;\n'
                 '        }\n'
                 '        PasswordTotalTimeMs += totalTimeMs;\n'
                 '        PasswordScore += points;\n')],
 'ptr_arrow': [('        PasswordScore += points;\n'
                '        if (RaceContexts[0].retireStatus) {\n'
                '            totalTimeMs = 300000;\n'
                '        } else {\n'
                '            totalTimeMs = RaceContexts[0].curTotalTimeMs;\n'
                '        }\n'
                '        PasswordTotalTimeMs += totalTimeMs;\n',
                '        PasswordScore += points;\n'
                '        if (RaceContexts[0].retireStatus) {\n'
                '            totalTimeMs = 300000;\n'
                '        } else {\n'
                '            totalTimeMs = RaceContexts->curTotalTimeMs;\n'
                '        }\n'
                '        PasswordTotalTimeMs += totalTimeMs;\n')],
 'retire_ne0': [('        PasswordScore += points;\n'
                 '        if (RaceContexts[0].retireStatus) {\n'
                 '            totalTimeMs = 300000;\n'
                 '        } else {\n'
                 '            totalTimeMs = RaceContexts[0].curTotalTimeMs;\n'
                 '        }\n'
                 '        PasswordTotalTimeMs += totalTimeMs;\n',
                 '        PasswordScore += points;\n'
                 '        if (RaceContexts[0].retireStatus != 0) {\n'
                 '            totalTimeMs = 300000;\n'
                 '        } else {\n'
                 '            totalTimeMs = RaceContexts[0].curTotalTimeMs;\n'
                 '        }\n'
                 '        PasswordTotalTimeMs += totalTimeMs;\n')],
 'tt_eq_expanded': [('        PasswordScore += points;\n'
                     '        if (RaceContexts[0].retireStatus) {\n'
                     '            totalTimeMs = 300000;\n'
                     '        } else {\n'
                     '            totalTimeMs = RaceContexts[0].curTotalTimeMs;\n'
                     '        }\n'
                     '        PasswordTotalTimeMs += totalTimeMs;\n',
                     '        PasswordScore += points;\n'
                     '        if (RaceContexts[0].retireStatus) {\n'
                     '            totalTimeMs = 300000;\n'
                     '        } else {\n'
                     '            totalTimeMs = RaceContexts[0].curTotalTimeMs;\n'
                     '        }\n'
                     '        PasswordTotalTimeMs = PasswordTotalTimeMs + totalTimeMs;\n')],
 'tt_eq_rev': [('        PasswordScore += points;\n'
                '        if (RaceContexts[0].retireStatus) {\n'
                '            totalTimeMs = 300000;\n'
                '        } else {\n'
                '            totalTimeMs = RaceContexts[0].curTotalTimeMs;\n'
                '        }\n'
                '        PasswordTotalTimeMs += totalTimeMs;\n',
                '        PasswordScore += points;\n'
                '        if (RaceContexts[0].retireStatus) {\n'
                '            totalTimeMs = 300000;\n'
                '        } else {\n'
                '            totalTimeMs = RaceContexts[0].curTotalTimeMs;\n'
                '        }\n'
                '        PasswordTotalTimeMs = totalTimeMs + PasswordTotalTimeMs;\n')],
 'tt_s16': [('    s32 totalTimeMs;\n', '    s16 totalTimeMs;\n')],
 'tt_s64_cast': [('    s32 totalTimeMs;\n', '    s64 totalTimeMs;\n'),
                 ('PasswordTotalTimeMs += totalTimeMs;', 'PasswordTotalTimeMs += (s32)totalTimeMs;')],
 'tt_s64': [('    s32 totalTimeMs;\n', '    s64 totalTimeMs;\n')],
 'tt_s64_addto': [('    s32 totalTimeMs;\n', '    s64 totalTimeMs;\n'),
                  ('PasswordTotalTimeMs += totalTimeMs;',
                   'totalTimeMs += PasswordTotalTimeMs;\n        PasswordTotalTimeMs = totalTimeMs;')]}

TRIED = {'expand3': "2026-12-04: 29/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 'expandboth': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 'cp_u32': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 'swap_order': "2026-12-04: 44/18 against the source's 26/10; seeded from an earlier agent's scratch file",
 'ACBD': "2026-12-04: 29/13 against the source's 26/10; seeded from an earlier agent's scratch file",
 'ABDC': "2026-12-04: 31/13 against the source's 26/10; seeded from an earlier agent's scratch file",
 'BDAC': "2026-12-04: 31/15 against the source's 26/10; seeded from an earlier agent's scratch file",
 'BADC': "2026-12-04: 41/18 against the source's 26/10; seeded from an earlier agent's scratch file",
 'probe_use_after': "2026-12-04: 26/6 against the source's 26/10; seeded from an earlier agent's scratch file",
 'tt_is_cp': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 'tt_is_bestLap': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 'cp_bestLap': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 'copy_3u': "2026-12-04: 16/4 against the source's 26/10; seeded from an earlier agent's scratch file",
 'add_3u': "2026-12-04: 16/4 against the source's 26/10; seeded from an earlier agent's scratch file",
 'enum_both': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 'enum_add': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 'enum_copy': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 'sizeof_both': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 'sizeof_add': "2026-12-04: 16/4 against the source's 26/10; seeded from an earlier agent's scratch file",
 '3L_copy': "2026-12-04: 16/4 against the source's 26/10; seeded from an earlier agent's scratch file",
 'copy_3u_cdu': "2026-12-04: 31/17 against the source's 26/10; seeded from an earlier agent's scratch file",
 'copy_3u_cdint': "2026-12-04: 16/4 against the source's 26/10; seeded from an earlier agent's scratch file",
 'copy(int)': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 'add(int)': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 'copy(long)': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 'add(long)': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 'copy(u32)': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 'add(u32)': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 'copy(unsigned int)': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 'add(unsigned int)': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 'copy(s16)': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 'add(s16)': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 'copy(short)': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 'add(short)': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 'copy(u8)': "2026-12-04: 33/19 against the source's 26/10; seeded from an earlier agent's scratch file",
 'add(u8)': "2026-12-04: 32/12 against the source's 26/10; seeded from an earlier agent's scratch file",
 'copy(s8)': "2026-12-04: 33/21 against the source's 26/10; seeded from an earlier agent's scratch file",
 'add(s8)': "2026-12-04: 33/12 against the source's 26/10; seeded from an earlier agent's scratch file",
 'career': "2026-12-04: 35/24 against the source's 26/10; seeded from an earlier agent's scratch file",
 'career_first': "2026-12-04: 35/24 against the source's 26/10; seeded from an earlier agent's scratch file",
 'career_saved': "2026-12-04: 35/24 against the source's 26/10; seeded from an earlier agent's scratch file",
 'career_saved_first': "2026-12-04: 35/24 against the source's 26/10; seeded from an earlier agent's scratch file",
 's32_top_all': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 's32_top_noMul': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 's32_top_copyOnly': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 's32_top_mulAdd': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 's32_last_all': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 's32_last_noMul': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 's32_last_copyOnly': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 's32_last_mulAdd': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 'int_top_all': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 'int_top_noMul': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 'int_top_copyOnly': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 'int_top_mulAdd': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 'int_last_all': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 'int_last_noMul': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 'int_last_copyOnly': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 'int_last_mulAdd': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 's16_top_all': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 's16_top_noMul': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 's16_top_copyOnly': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 's16_top_mulAdd': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 's16_last_all': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 's16_last_noMul': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 's16_last_copyOnly': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 's16_last_mulAdd': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 'u32_top_all': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 'u32_top_noMul': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 'u32_top_copyOnly': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 'u32_top_mulAdd': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 'u32_last_all': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 'u32_last_noMul': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 'u32_last_copyOnly': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 'u32_last_mulAdd': "2026-12-04: 26/10 against the source's 26/10; seeded from an earlier agent's scratch file",
 'u16_top_all': "2026-12-04: 27/12 against the source's 26/10; seeded from an earlier agent's scratch file",
 'u16_top_noMul': "2026-12-04: 26/11 against the source's 26/10; seeded from an earlier agent's scratch file",
 'u16_top_copyOnly': "2026-12-04: 33/19 against the source's 26/10; seeded from an earlier agent's scratch file",
 'u16_top_mulAdd': "2026-12-04: 33/13 against the source's 26/10; seeded from an earlier agent's scratch file",
 'u16_last_all': "2026-12-04: 27/12 against the source's 26/10; seeded from an earlier agent's scratch file",
 'u16_last_noMul': "2026-12-04: 26/11 against the source's 26/10; seeded from an earlier agent's scratch file",
 'u16_last_copyOnly': "2026-12-04: 33/19 against the source's 26/10; seeded from an earlier agent's scratch file",
 'u16_last_mulAdd': "2026-12-04: 33/13 against the source's 26/10; seeded from an earlier agent's scratch file",
 'tt_ternary': "2026-12-05: 26/10 against the source's 26/10",
 'tt_ternary_local': "2026-12-05: 35/24 against the source's 26/10",
 'tt_if_direct': "2026-12-05: 52/36 against the source's 26/10",
 'pr_both': "2026-12-06: 3/0 against the source's 3/0",
 'pr_total': "2026-12-06: 26/10 against the source's 3/0",
 'pr_total_first': "2026-12-06: 3/0 against the source's 3/0",
 'pr_saved': "2026-12-06: 38/6 against the source's 3/0",
 'pr_saved_both': "2026-12-06: 38/6 against the source's 3/0",
 'pr_cp_pts': "2026-12-06: 3/0 against the source's 3/0",
 'pr_pts_cp': "2026-12-06: 3/0 against the source's 3/0",
 'pr_cp_both': "2026-12-06: 3/0 against the source's 3/0",
 'pr_unl': "2026-12-06: 8/4 against the source's 3/0",
 'pr_last': "2026-12-06: 24/4 against the source's 3/0",
 'pr_before_card': "2026-12-06: 26/10 against the source's 3/0",
 'pr_after_unl_and_before_card': "2026-12-06: 3/0 against the source's 3/0",
 'unl_before_card': "2026-12-06: 63/31 against the source's 3/0",
 'unl_tt': "2026-12-06: 3/0 against the source's 3/0",
 'pr_time_after': "2026-12-06: 3/0 against the source's 3/0",
 'pr_time_after2': "2026-12-06: 3/0 against the source's 3/0",
 'pr_score_after': "2026-12-06: 3/0 against the source's 3/0",
 'tt_i': "2026-12-06: 14/15 against the source's 3/0",
 'tt_points_tmp': "2026-12-06: 14/15 against the source's 3/0",
 'all_bestLap': "2026-12-06: 14/15 against the source's 3/0",
 'all_i': "2026-12-06: 14/15 against the source's 3/0",
 'tt_u32': "2026-12-06: 3/0 against the source's 3/0",
 'tt_inner_decl': "2026-12-06: 3/0 against the source's 3/0",
 'tt_add_each': "2026-12-06: 40/41 against the source's 3/0",
 'neg_if': "2026-12-06: 8/9 against the source's 3/0; 2026-12-06 wt3",
 'init_then_if': "2026-12-06: 30/28 against the source's 3/0; 2026-12-06 wt3",
 'score_mid': "2026-12-06: 9/6 against the source's 3/0; 2026-12-06 wt3",
 'score_last': "2026-12-06: 9/6 against the source's 3/0; 2026-12-06 wt3",
 'ptr_arrow': "2026-12-06: 3/0 against the source's 3/0; 2026-12-06 wt3",
 'retire_ne0': "2026-12-06: 3/0 against the source's 3/0; 2026-12-06 wt3",
 'tt_eq_expanded': "2026-12-06: 3/0 against the source's 3/0; 2026-12-06 wt3",
 'tt_eq_rev': "2026-12-06: 3/0 against the source's 3/0; 2026-12-06 wt3",
 'tt_s16': "2026-12-06: 7/4 against the source's 3/0; 2026-12-06 wt3",
 'tt_s64_cast': "2026-12-06: 3/0 against the source's 3/0; 2026-12-06 wt3",
 'tt_s64': "2026-12-06: 3/3 against the source's 3/0; diagnostic: s64 gives tt r5 (hi word r4) but adds li/srawi and "
           'addc; fakematch',
 'tt_s64_addto': "2026-12-06: 5/3 against the source's 3/0; diagnostic: s64 gives tt r5 (hi word r4) but adds li/srawi "
                 'and addc; fakematch'}
