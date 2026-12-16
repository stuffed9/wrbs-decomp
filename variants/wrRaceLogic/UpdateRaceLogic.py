# Spellings tried on wrRaceLogic:UpdateRaceLogic, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'block': [('    s32 notificationsDone;\n', ''),
           ('    if (IsStuntMode != 0) {\n        for (i = 0; i < NumCharactersInRace; i++) {',
            '    if (IsStuntMode != 0) {\n'
            '        s32 notificationsDone;\n'
            '\n'
            '        for (i = 0; i < NumCharactersInRace; i++) {')],
 's16': [('    s32 notificationsDone;\n', '    s16 notificationsDone;\n')],
 'allDone': [('    s32 notificationsDone;\n', ''),
             ('        notificationsDone = 1;', '        allDone = 1;'),
             ('                    notificationsDone = 0;', '                    allDone = 0;'),
             ('StuntModeFinishTrickPoints[0] == 0 && notificationsDone)',
              'StuntModeFinishTrickPoints[0] == 0 && allDone)')],
 'time': [('    s32 notificationsDone;\n', ''),
          ('        notificationsDone = 1;', '        time = 1;'),
          ('                    notificationsDone = 0;', '                    time = 0;'),
          ('StuntModeFinishTrickPoints[0] == 0 && notificationsDone)', 'StuntModeFinishTrickPoints[0] == 0 && time)')],
 'first': [('    s32 notificationsDone;\n', ''),
           ('    OSTime startTime;', '    s32 notificationsDone;\n    OSTime startTime;')],
 'assign_inside': [('    records = &lapRecords[CourseId];  ', '      '),
                   ('if (ctx->bestLapTimeMs < records->timeMs) {',
                    'if (ctx->bestLapTimeMs < lapRecords[CourseId].timeMs) { records = &lapRecords[CourseId];')],
 'both_global': [('if (ctx->bestLapTimeMs < records->timeMs) {',
                  'if (RaceContexts[0].bestLapTimeMs < records->timeMs) {'),
                 ('records->timeMs = ctx->bestLapTimeMs;', 'records->timeMs = RaceContexts[0].bestLapTimeMs;')],
 'cond_direct': [('if (ctx->bestLapTimeMs < records->timeMs) {',
                  'if (ctx->bestLapTimeMs < lapRecords[CourseId].timeMs) {')],
 'cond_global': [('if (ctx->bestLapTimeMs < records->timeMs) {',
                  'if (RaceContexts[0].bestLapTimeMs < records->timeMs) {')],
 'ctx_first': [('RaceResultsFinalized = 1;\n            ctx = &RaceContexts[0];',
                'ctx = &RaceContexts[0];\n            RaceResultsFinalized = 1;')],
 'finalized_last': [('RaceResultsFinalized = 1;\n            ctx = &RaceContexts[0];', 'ctx = &RaceContexts[0];'),
                    ('CourseNewLapRecord[CourseId] = NewLapRecordSet;',
                     'CourseNewLapRecord[CourseId] = NewLapRecordSet;\n            RaceResultsFinalized = 1;')],
 'flags_first': [('records->timeMs = ctx->bestLapTimeMs;  ',
                  'NewLapRecordSet = 1; NewBestLapFlag = 1; records->timeMs = ctx->bestLapTimeMs;'),
                 ('NewLapRecordSet = 1;  ', ' '),
                 ('NewBestLapFlag = 1;  ', ' ')],
 'flags_swap': [('NewLapRecordSet = 1; ', '@@A '),
                ('NewBestLapFlag = 1; ', 'NewLapRecordSet = 1;'),
                ('@@A ', 'NewBestLapFlag = 1; ')],
 'lap_global': [('records->timeMs = ctx->bestLapTimeMs;  ', 'records->timeMs = RaceContexts[0].bestLapTimeMs;')],
 'no_records_lap': [('    records = &lapRecords[CourseId];  ', '      '),
                    ('if (ctx->bestLapTimeMs < records->timeMs) {',
                     'if (ctx->bestLapTimeMs < lapRecords[CourseId].timeMs) {'),
                    ('records->timeMs = ctx->bestLapTimeMs;', 'lapRecords[CourseId].timeMs = ctx->bestLapTimeMs;'),
                    ('records->character = JetSkis[0].character;  ',
                     'lapRecords[CourseId].character = JetSkis[0].character;'),
                    ('records->weather = WeatherIndex;  ', 'lapRecords[CourseId].weather = WeatherIndex;')],
 'rec_lap': [('    records = &lapRecords[CourseId];  ', '    rec = &lapRecords[CourseId];  '),
             ('if (ctx->bestLapTimeMs < records->timeMs) {', 'if (ctx->bestLapTimeMs < rec->timeMs) {'),
             ('records->timeMs = ctx->bestLapTimeMs;', 'rec->timeMs = ctx->bestLapTimeMs;'),
             ('records->character = JetSkis[0].character;  ', 'rec->character = JetSkis[0].character;'),
             ('records->weather = WeatherIndex;  ', 'rec->weather = WeatherIndex;')],
 'stunt_rec_direct': [('rec = StuntRecordsNormal[CourseId];\n                            rec += j;',
                       'rec = &StuntRecordsNormal[CourseId][j];')],
 'stunt_rec_plus': [('rec = StuntRecordsNormal[CourseId];\n                            rec += j;',
                     'rec = StuntRecordsNormal[CourseId] + j;')],
 'stunt_records_row': [('rec = StuntRecordsNormal[CourseId];\n                            rec += j;',
                        'records = StuntRecordsNormal[CourseId];\n                            rec = &records[j];')],
 'stunt_records_row_plus': [('rec = StuntRecordsNormal[CourseId];\n                            rec += j;',
                             'records = StuntRecordsNormal[CourseId];\n'
                             '                            rec = records + j;')],
 'weather_first': [('records->character = JetSkis[0].character;  ', '@@A  '),
                   ('records->weather = WeatherIndex;  ', 'records->character = JetSkis[0].character;'),
                   ('@@A  ', 'records->weather = WeatherIndex;  ')],
 'time_expand': [('RaceContexts[i].time += 1.0f / 30;', 'RaceContexts[i].time = RaceContexts[i].time + 1.0f / 30;')],
 'hoist_hard': [('    TimeRecord* rec;\n',
                 '    TimeRecord* rec;\n    TimeRecord* hard;\n\n    hard = &BestLapRecordsHard[CourseId];\n'),
                ('    records = &lapRecords[CourseId];  ', '    records = lapRecords;             '),
                ('INSERT_TIME_RECORDS(BestLapRecordsNormal,', 'INSERT_TIME_RECORDS(&BestLapRecordsNormal[CourseId],'),
                ('INSERT_TIME_RECORDS(BestLapRecordsHard,', 'INSERT_TIME_RECORDS(hard,'),
                ('INSERT_TIME_RECORDS(BestLapRecordsExpert,', 'INSERT_TIME_RECORDS(&BestLapRecordsExpert[CourseId],')],
 'hoist_hard_t': [('RaceContexts[i].time += 1.0f / 30;', 'RaceContexts[i].time = RaceContexts[i].time + 1.0f / 30;'),
                  ('    TimeRecord* rec;\n',
                   '    TimeRecord* rec;\n    TimeRecord* hard;\n\n    hard = &BestLapRecordsHard[CourseId];\n'),
                  ('    records = &lapRecords[CourseId];  ', '    records = lapRecords;             '),
                  ('INSERT_TIME_RECORDS(BestLapRecordsNormal,', 'INSERT_TIME_RECORDS(&BestLapRecordsNormal[CourseId],'),
                  ('INSERT_TIME_RECORDS(BestLapRecordsHard,', 'INSERT_TIME_RECORDS(hard,'),
                  ('INSERT_TIME_RECORDS(BestLapRecordsExpert,',
                   'INSERT_TIME_RECORDS(&BestLapRecordsExpert[CourseId],')],
 'print_diff': [('    OSGetTime();\n    if (GameKind_80690fe6 == 0 && RaceContexts[0].raceFinished',
                 '    DEBUG_PRINT("UpdateRaceLogic: %lld\\n", OSGetTime() - startTime);\n'
                 '    if (GameKind_80690fe6 == 0 && RaceContexts[0].raceFinished')],
 'print_end': [('    OSTime startTime; // unused, needed for the stack frame size\n',
                '    OSTime startTime;\n    OSTime endTime;\n'),
               ('    OSGetTime();\n    if (GameKind_80690fe6 == 0 && RaceContexts[0].raceFinished',
                '    endTime = OSGetTime();\n'
                '    DEBUG_PRINT("UpdateRaceLogic: %lld\\n", endTime - startTime);\n'
                '    if (GameKind_80690fe6 == 0 && RaceContexts[0].raceFinished')],
 'print_end_only': [('    OSTime startTime; // unused, needed for the stack frame size\n',
                     '    OSTime startTime;\n    OSTime endTime;\n'),
                    ('    OSGetTime();\n    if (GameKind_80690fe6 == 0 && RaceContexts[0].raceFinished',
                     '    endTime = OSGetTime();\n    if (GameKind_80690fe6 == 0 && RaceContexts[0].raceFinished')],
 'print_start': [('    OSGetTime();\n    if (GameKind_80690fe6 == 0 && RaceContexts[0].raceFinished',
                  '    DEBUG_PRINT("UpdateRaceLogic: %lld\\n", startTime);\n'
                  '    OSGetTime();\n'
                  '    if (GameKind_80690fe6 == 0 && RaceContexts[0].raceFinished')],
 'print_us': [('    OSGetTime();\n    if (GameKind_80690fe6 == 0 && RaceContexts[0].raceFinished',
               '    DEBUG_PRINT("UpdateRaceLogic: %lld us\\n", OSTicksToMicroseconds(OSGetTime() - startTime));\n'
               '    if (GameKind_80690fe6 == 0 && RaceContexts[0].raceFinished')],
 'split_delta_from_ctx': [('RaceContexts[1].splitDeltaMs = time - rivalTime;',
                           'RaceContexts[1].splitDeltaMs = ctx->splitDeltaMs;'),
                          ('RaceContexts[0].splitDeltaMs = time - rivalTime;',
                           'RaceContexts[0].splitDeltaMs = ctx->splitDeltaMs;')],
 'split_delta_frames_from_ctx': [('RaceContexts[1].splitDeltaMs = time - rivalTime;',
                                  'RaceContexts[1].splitDeltaMs = ctx->splitDeltaMs;'),
                                 ('RaceContexts[0].splitDeltaMs = time - rivalTime;',
                                  'RaceContexts[0].splitDeltaMs = ctx->splitDeltaMs;'),
                                 ('RaceContexts[1].splitDisplayFramesLeft = 40;',
                                  'RaceContexts[1].splitDisplayFramesLeft = ctx->splitDisplayFramesLeft;'),
                                 ('RaceContexts[0].splitDisplayFramesLeft = 40;',
                                  'RaceContexts[0].splitDisplayFramesLeft = ctx->splitDisplayFramesLeft;')],
 'split_frames_from_ctx': [('RaceContexts[1].splitDisplayFramesLeft = 40;',
                            'RaceContexts[1].splitDisplayFramesLeft = ctx->splitDisplayFramesLeft;'),
                           ('RaceContexts[0].splitDisplayFramesLeft = 40;',
                            'RaceContexts[0].splitDisplayFramesLeft = ctx->splitDisplayFramesLeft;')],
 'print_old_lap': [('    records = '
                    '&lapRecords[CourseId];                                                                   \\\n',
                    '    records = '
                    '&lapRecords[CourseId];                                                                   \\\n'
                    '    DEBUG_PRINT("lap record %d\\n", records->timeMs);                                            '
                    '\\\n')],
 'print_lap_ptr': [('    records = '
                    '&lapRecords[CourseId];                                                                   \\\n',
                    '    records = '
                    '&lapRecords[CourseId];                                                                   \\\n'
                    '    DEBUG_PRINT("lap record %p\\n", records);                                            \\\n')],
 'print_new_lap': [('    records = '
                    '&lapRecords[CourseId];                                                                   \\\n',
                    '    records = '
                    '&lapRecords[CourseId];                                                                   \\\n'
                    '    DEBUG_PRINT("lap %d record %d\\n", ctx->bestLapTimeMs, '
                    'records->timeMs);                                            \\\n')],
 'notif_i': [('    s32 notificationsDone;\n    s16 p;\n', '    s32 notificationsDone;\n'),
             ('        for (p = 0; p < NumHumanPlayers; p++) {', '        for (i = 0; i < NumHumanPlayers; i++) {'),
             ('StuntScoreNotifications[p][j]', 'StuntScoreNotifications[i][j]')],
 'notif_counter_first': [('    s32 notificationsDone;\n    s16 p;\n', '    s32 notificationsDone;\n'),
                         ('    s16 i;\n', '    s16 p;\n    s16 i;\n')],
 'stunt_player_i': [('    s16 player;\n', ''),
                    ('            for (player = 0; player < NumHumanPlayers; player++) {\n'
                     '                NewStuntRecordPlace[player] = 0;',
                     '            for (i = 0; i < NumHumanPlayers; i++) {\n'
                     '                NewStuntRecordPlace[i] = 0;'),
                    ('                        if (StuntModeScorePlayer1[player] > '
                     'StuntRecordsNormal[CourseId][j].timeMs) {\n'
                     '                            NewStuntRecordPlace[player] = j + 1;',
                     '                        if (StuntModeScorePlayer1[i] > StuntRecordsNormal[CourseId][j].timeMs) '
                     '{\n'
                     '                            NewStuntRecordPlace[i] = j + 1;'),
                    ('                            rec->timeMs = StuntModeScorePlayer1[player];',
                     '                            rec->timeMs = StuntModeScorePlayer1[i];'),
                    ('        if (StuntModeScorePlayer1[player] > records[CourseId][j].timeMs) {',
                     '        if (StuntModeScorePlayer1[i] > records[CourseId][j].timeMs) {'),
                    ('            NewStuntRecordPlace[player] = j + 1;     ',
                     '            NewStuntRecordPlace[i] = j + 1;          '),
                    ('            records[CourseId][j].timeMs = StuntModeScorePlayer1[player];',
                     '            records[CourseId][j].timeMs = StuntModeScorePlayer1[i];     ')],
 'split_i': [('    s16 racer;\n', ''),
             ('        for (racer = 0; racer < NumCharactersInRace; racer++) {\n'
              '            ctx = &RaceContexts[racer];',
              '        for (i = 0; i < NumCharactersInRace; i++) {\n            ctx = &RaceContexts[i];'),
             ('                if (racer == 0) {', '                if (i == 0) {')],
 'all_done_first': [('    s16 allFinished;\n    s16 allDone;\n', '    s16 allDone;\n    s16 allFinished;\n')],
 'all_i': [('    s32 notificationsDone;\n    s16 p;\n', '    s32 notificationsDone;\n'),
           ('        for (p = 0; p < NumHumanPlayers; p++) {', '        for (i = 0; i < NumHumanPlayers; i++) {'),
           ('StuntScoreNotifications[p][j]', 'StuntScoreNotifications[i][j]'),
           ('    s16 player;\n', ''),
           ('            for (player = 0; player < NumHumanPlayers; player++) {\n'
            '                NewStuntRecordPlace[player] = 0;',
            '            for (i = 0; i < NumHumanPlayers; i++) {\n                NewStuntRecordPlace[i] = 0;'),
           ('                        if (StuntModeScorePlayer1[player] > StuntRecordsNormal[CourseId][j].timeMs) {\n'
            '                            NewStuntRecordPlace[player] = j + 1;',
            '                        if (StuntModeScorePlayer1[i] > StuntRecordsNormal[CourseId][j].timeMs) {\n'
            '                            NewStuntRecordPlace[i] = j + 1;'),
           ('                            rec->timeMs = StuntModeScorePlayer1[player];',
            '                            rec->timeMs = StuntModeScorePlayer1[i];'),
           ('        if (StuntModeScorePlayer1[player] > records[CourseId][j].timeMs) {',
            '        if (StuntModeScorePlayer1[i] > records[CourseId][j].timeMs) {'),
           ('            NewStuntRecordPlace[player] = j + 1;     ',
            '            NewStuntRecordPlace[i] = j + 1;          '),
           ('            records[CourseId][j].timeMs = StuntModeScorePlayer1[player];',
            '            records[CourseId][j].timeMs = StuntModeScorePlayer1[i];     '),
           ('    s16 racer;\n', ''),
           ('        for (racer = 0; racer < NumCharactersInRace; racer++) {\n            ctx = &RaceContexts[racer];',
            '        for (i = 0; i < NumCharactersInRace; i++) {\n            ctx = &RaceContexts[i];'),
           ('                if (racer == 0) {', '                if (i == 0) {')],
 'helper_done': [('// Inserts a stunt score into the top 3 of a course.',
                  'static s32 StuntScoreNotificationsDone(void) {\n'
                  '    s16 player;\n'
                  '    s16 j;\n'
                  '    s32 done;\n'
                  '\n'
                  '    done = 1;\n'
                  '    for (player = 0; player < NumHumanPlayers; player++) {\n'
                  '        for (j = 0; j < 4; j++) {\n'
                  '            if (StuntScoreNotifications[player][j].kind != 0) {\n'
                  '                done = 0;\n'
                  '                break;\n'
                  '            }\n'
                  '        }\n'
                  '        if (j < 4) {\n'
                  '            break;\n'
                  '        }\n'
                  '    }\n'
                  '    return done;\n'
                  '}\n'
                  '\n'
                  '// Inserts a stunt score into the top 3 of a course.'),
                 ('        notificationsDone = 1;\n'
                  '        for (p = 0; p < NumHumanPlayers; p++) {\n'
                  '            for (j = 0; j < 4; j++) {\n'
                  '                if (StuntScoreNotifications[p][j].kind != 0) {\n'
                  '                    notificationsDone = 0;\n'
                  '                    break;\n'
                  '                }\n'
                  '            }\n'
                  '            if (j < 4) {\n'
                  '                break;\n'
                  '            }\n'
                  '        }\n',
                  '        notificationsDone = StuntScoreNotificationsDone();\n'),
                 ('    s32 notificationsDone;\n    s16 p;\n', '    s32 notificationsDone;\n')],
 'helper_return': [('// Inserts a stunt score into the top 3 of a course.',
                    'static s32 StuntScoreNotificationsDone(void) {\n'
                    '    s16 player;\n'
                    '    s16 j;\n'
                    '\n'
                    '    for (player = 0; player < NumHumanPlayers; player++) {\n'
                    '        for (j = 0; j < 4; j++) {\n'
                    '            if (StuntScoreNotifications[player][j].kind != 0) {\n'
                    '                return 0;\n'
                    '            }\n'
                    '        }\n'
                    '    }\n'
                    '    return 1;\n'
                    '}\n'
                    '\n'
                    '// Inserts a stunt score into the top 3 of a course.'),
                   ('        notificationsDone = 1;\n'
                    '        for (p = 0; p < NumHumanPlayers; p++) {\n'
                    '            for (j = 0; j < 4; j++) {\n'
                    '                if (StuntScoreNotifications[p][j].kind != 0) {\n'
                    '                    notificationsDone = 0;\n'
                    '                    break;\n'
                    '                }\n'
                    '            }\n'
                    '            if (j < 4) {\n'
                    '                break;\n'
                    '            }\n'
                    '        }\n',
                    '        notificationsDone = StuntScoreNotificationsDone();\n'),
                   ('    s32 notificationsDone;\n    s16 p;\n', '    s32 notificationsDone;\n')],
 'helper_done_inline': [('// Inserts a stunt score into the top 3 of a course.',
                         'static inline s32 StuntScoreNotificationsDone(void) {\n'
                         '    s16 player;\n'
                         '    s16 j;\n'
                         '    s32 done;\n'
                         '\n'
                         '    done = 1;\n'
                         '    for (player = 0; player < NumHumanPlayers; player++) {\n'
                         '        for (j = 0; j < 4; j++) {\n'
                         '            if (StuntScoreNotifications[player][j].kind != 0) {\n'
                         '                done = 0;\n'
                         '                break;\n'
                         '            }\n'
                         '        }\n'
                         '        if (j < 4) {\n'
                         '            break;\n'
                         '        }\n'
                         '    }\n'
                         '    return done;\n'
                         '}\n'
                         '\n'
                         '// Inserts a stunt score into the top 3 of a course.'),
                        ('        notificationsDone = 1;\n'
                         '        for (p = 0; p < NumHumanPlayers; p++) {\n'
                         '            for (j = 0; j < 4; j++) {\n'
                         '                if (StuntScoreNotifications[p][j].kind != 0) {\n'
                         '                    notificationsDone = 0;\n'
                         '                    break;\n'
                         '                }\n'
                         '            }\n'
                         '            if (j < 4) {\n'
                         '                break;\n'
                         '            }\n'
                         '        }\n',
                         '        notificationsDone = StuntScoreNotificationsDone();\n'),
                        ('    s32 notificationsDone;\n    s16 p;\n', '    s32 notificationsDone;\n')],
 'inl_ctx': [('// Inserts the race time and the best lap of player 1 into the records of a course.\n'
              '#define INSERT_TIME_RECORDS(lapRecords, timeRecords)                                                   '
              '\\\n'
              '    records = &lapRecords[CourseId];                                                                   '
              '\\\n'
              '    if (ctx->bestLapTimeMs < records->timeMs) {                                                        '
              '\\\n'
              '        records->timeMs = ctx->bestLapTimeMs;                                                          '
              '\\\n'
              '        records->character = JetSkis[0].character;                                                     '
              '\\\n'
              '        records->weather = WeatherIndex;                                                               '
              '\\\n'
              '        NewLapRecordSet = '
              '1;                                                                              \\\n'
              '        NewBestLapFlag = 1;                                                                            '
              '\\\n'
              '    }                                                                                                  '
              '\\\n'
              '    records = timeRecords[CourseId];                                                                   '
              '\\\n'
              '    for (j = 0; j < 3; j++) {                                                                          '
              '\\\n'
              '        if (ctx->curTotalTimeMs < records[j].timeMs) {                                                 '
              '\\\n'
              '            rec = &records[j];                                                                         '
              '\\\n'
              '            NewTimeRecordPlace = j + '
              '1;                                                                      \\\n'
              '            for (k = 2; k > j; k--) {                                                                  '
              '\\\n'
              '                records[k] = records[k - 1];                                                           '
              '\\\n'
              '            }                                                                                          '
              '\\\n'
              '            rec->timeMs = ctx->curTotalTimeMs;                                                         '
              '\\\n'
              '            rec->character = JetSkis[0].character;                                                     '
              '\\\n'
              '            rec->weather = WeatherIndex;                                                               '
              '\\\n'
              '            NewBestTimeFlag = 1;                                                                       '
              '\\\n'
              '            NewBestTimeRank = j;                                                                       '
              '\\\n'
              '            if (j == 0) {                                                                              '
              '\\\n'
              '                for (k = 0; k < 9; k++) {                                                              '
              '\\\n'
              '                    BestTimeLapSplitsMs[CourseId][k] = ctx->lapCheckpointTimes[k].timesMs[0];          '
              '\\\n'
              '                }                                                                                      '
              '\\\n'
              '            }                                                                                          '
              '\\\n'
              '            break;                                                                                     '
              '\\\n'
              '        }                                                                                              '
              '\\\n'
              '    }\n'
              '\n',
              'static inline void InsertTimeRecords(RaceContext* ctx, TimeRecord* lapRecords, TimeRecord '
              '(*timeRecords)[3]) {\n'
              '    s16 j;\n'
              '    s16 k;\n'
              '    TimeRecord* records;\n'
              '    TimeRecord* rec;\n'
              '\n'
              '    records = &lapRecords[CourseId];\n'
              '    if (ctx->bestLapTimeMs < records->timeMs) {\n'
              '        records->timeMs = ctx->bestLapTimeMs;\n'
              '        records->character = JetSkis[0].character;\n'
              '        records->weather = WeatherIndex;\n'
              '        NewLapRecordSet = 1;\n'
              '        NewBestLapFlag = 1;\n'
              '    }\n'
              '    records = timeRecords[CourseId];\n'
              '    for (j = 0; j < 3; j++) {\n'
              '        if (ctx->curTotalTimeMs < records[j].timeMs) {\n'
              '            rec = &records[j];\n'
              '            NewTimeRecordPlace = j + 1;\n'
              '            for (k = 2; k > j; k--) {\n'
              '                records[k] = records[k - 1];\n'
              '            }\n'
              '            rec->timeMs = ctx->curTotalTimeMs;\n'
              '            rec->character = JetSkis[0].character;\n'
              '            rec->weather = WeatherIndex;\n'
              '            NewBestTimeFlag = 1;\n'
              '            NewBestTimeRank = j;\n'
              '            if (j == 0) {\n'
              '                for (k = 0; k < 9; k++) {\n'
              '                    BestTimeLapSplitsMs[CourseId][k] = ctx->lapCheckpointTimes[k].timesMs[0];\n'
              '                }\n'
              '            }\n'
              '            break;\n'
              '        }\n'
              '    }\n'
              '}\n'
              '\n'),
             ('INSERT_TIME_RECORDS(BestLapRecordsNormal, BestTimeRecordsNormal);',
              'InsertTimeRecords(ctx, BestLapRecordsNormal, BestTimeRecordsNormal);'),
             ('INSERT_TIME_RECORDS(BestLapRecordsHard, BestTimeRecordsHard);',
              'InsertTimeRecords(ctx, BestLapRecordsHard, BestTimeRecordsHard);'),
             ('INSERT_TIME_RECORDS(BestLapRecordsExpert, BestTimeRecordsExpert);',
              'InsertTimeRecords(ctx, BestLapRecordsExpert, BestTimeRecordsExpert);')],
 'inl_noctx': [('// Inserts the race time and the best lap of player 1 into the records of a course.\n'
                '#define INSERT_TIME_RECORDS(lapRecords, '
                'timeRecords)                                                   \\\n'
                '    records = '
                '&lapRecords[CourseId];                                                                   \\\n'
                '    if (ctx->bestLapTimeMs < records->timeMs) '
                '{                                                        \\\n'
                '        records->timeMs = '
                'ctx->bestLapTimeMs;                                                          \\\n'
                '        records->character = '
                'JetSkis[0].character;                                                     \\\n'
                '        records->weather = '
                'WeatherIndex;                                                               \\\n'
                '        NewLapRecordSet = '
                '1;                                                                              \\\n'
                '        NewBestLapFlag = '
                '1;                                                                            \\\n'
                '    '
                '}                                                                                                  '
                '\\\n'
                '    records = '
                'timeRecords[CourseId];                                                                   \\\n'
                '    for (j = 0; j < 3; j++) '
                '{                                                                          \\\n'
                '        if (ctx->curTotalTimeMs < records[j].timeMs) '
                '{                                                 \\\n'
                '            rec = '
                '&records[j];                                                                         \\\n'
                '            NewTimeRecordPlace = j + '
                '1;                                                                      \\\n'
                '            for (k = 2; k > j; k--) '
                '{                                                                  \\\n'
                '                records[k] = records[k - '
                '1];                                                           \\\n'
                '            '
                '}                                                                                          \\\n'
                '            rec->timeMs = '
                'ctx->curTotalTimeMs;                                                         \\\n'
                '            rec->character = '
                'JetSkis[0].character;                                                     \\\n'
                '            rec->weather = '
                'WeatherIndex;                                                               \\\n'
                '            NewBestTimeFlag = '
                '1;                                                                       \\\n'
                '            NewBestTimeRank = '
                'j;                                                                       \\\n'
                '            if (j == 0) '
                '{                                                                              \\\n'
                '                for (k = 0; k < 9; k++) '
                '{                                                              \\\n'
                '                    BestTimeLapSplitsMs[CourseId][k] = '
                'ctx->lapCheckpointTimes[k].timesMs[0];          \\\n'
                '                '
                '}                                                                                      \\\n'
                '            '
                '}                                                                                          \\\n'
                '            '
                'break;                                                                                     \\\n'
                '        '
                '}                                                                                              \\\n'
                '    }\n'
                '\n',
                'static inline void InsertTimeRecords(TimeRecord* lapRecords, TimeRecord (*timeRecords)[3]) {\n'
                '    RaceContext* ctx = &RaceContexts[0];\n'
                '    s16 j;\n'
                '    s16 k;\n'
                '    TimeRecord* records;\n'
                '    TimeRecord* rec;\n'
                '\n'
                '    records = &lapRecords[CourseId];\n'
                '    if (ctx->bestLapTimeMs < records->timeMs) {\n'
                '        records->timeMs = ctx->bestLapTimeMs;\n'
                '        records->character = JetSkis[0].character;\n'
                '        records->weather = WeatherIndex;\n'
                '        NewLapRecordSet = 1;\n'
                '        NewBestLapFlag = 1;\n'
                '    }\n'
                '    records = timeRecords[CourseId];\n'
                '    for (j = 0; j < 3; j++) {\n'
                '        if (ctx->curTotalTimeMs < records[j].timeMs) {\n'
                '            rec = &records[j];\n'
                '            NewTimeRecordPlace = j + 1;\n'
                '            for (k = 2; k > j; k--) {\n'
                '                records[k] = records[k - 1];\n'
                '            }\n'
                '            rec->timeMs = ctx->curTotalTimeMs;\n'
                '            rec->character = JetSkis[0].character;\n'
                '            rec->weather = WeatherIndex;\n'
                '            NewBestTimeFlag = 1;\n'
                '            NewBestTimeRank = j;\n'
                '            if (j == 0) {\n'
                '                for (k = 0; k < 9; k++) {\n'
                '                    BestTimeLapSplitsMs[CourseId][k] = ctx->lapCheckpointTimes[k].timesMs[0];\n'
                '                }\n'
                '            }\n'
                '            break;\n'
                '        }\n'
                '    }\n'
                '}\n'
                '\n'),
               ('INSERT_TIME_RECORDS(BestLapRecordsNormal, BestTimeRecordsNormal);',
                'InsertTimeRecords(BestLapRecordsNormal, BestTimeRecordsNormal);'),
               ('INSERT_TIME_RECORDS(BestLapRecordsHard, BestTimeRecordsHard);',
                'InsertTimeRecords(BestLapRecordsHard, BestTimeRecordsHard);'),
               ('INSERT_TIME_RECORDS(BestLapRecordsExpert, BestTimeRecordsExpert);',
                'InsertTimeRecords(BestLapRecordsExpert, BestTimeRecordsExpert);')],
 'inl_arr': [('// Inserts the race time and the best lap of player 1 into the records of a course.\n'
              '#define INSERT_TIME_RECORDS(lapRecords, timeRecords)                                                   '
              '\\\n'
              '    records = &lapRecords[CourseId];                                                                   '
              '\\\n'
              '    if (ctx->bestLapTimeMs < records->timeMs) {                                                        '
              '\\\n'
              '        records->timeMs = ctx->bestLapTimeMs;                                                          '
              '\\\n'
              '        records->character = JetSkis[0].character;                                                     '
              '\\\n'
              '        records->weather = WeatherIndex;                                                               '
              '\\\n'
              '        NewLapRecordSet = '
              '1;                                                                              \\\n'
              '        NewBestLapFlag = 1;                                                                            '
              '\\\n'
              '    }                                                                                                  '
              '\\\n'
              '    records = timeRecords[CourseId];                                                                   '
              '\\\n'
              '    for (j = 0; j < 3; j++) {                                                                          '
              '\\\n'
              '        if (ctx->curTotalTimeMs < records[j].timeMs) {                                                 '
              '\\\n'
              '            rec = &records[j];                                                                         '
              '\\\n'
              '            NewTimeRecordPlace = j + '
              '1;                                                                      \\\n'
              '            for (k = 2; k > j; k--) {                                                                  '
              '\\\n'
              '                records[k] = records[k - 1];                                                           '
              '\\\n'
              '            }                                                                                          '
              '\\\n'
              '            rec->timeMs = ctx->curTotalTimeMs;                                                         '
              '\\\n'
              '            rec->character = JetSkis[0].character;                                                     '
              '\\\n'
              '            rec->weather = WeatherIndex;                                                               '
              '\\\n'
              '            NewBestTimeFlag = 1;                                                                       '
              '\\\n'
              '            NewBestTimeRank = j;                                                                       '
              '\\\n'
              '            if (j == 0) {                                                                              '
              '\\\n'
              '                for (k = 0; k < 9; k++) {                                                              '
              '\\\n'
              '                    BestTimeLapSplitsMs[CourseId][k] = ctx->lapCheckpointTimes[k].timesMs[0];          '
              '\\\n'
              '                }                                                                                      '
              '\\\n'
              '            }                                                                                          '
              '\\\n'
              '            break;                                                                                     '
              '\\\n'
              '        }                                                                                              '
              '\\\n'
              '    }\n'
              '\n',
              'static inline void InsertTimeRecords(RaceContext* ctx, TimeRecord lapRecords[], TimeRecord '
              'timeRecords[][3]) {\n'
              '    s16 j;\n'
              '    s16 k;\n'
              '    TimeRecord* records;\n'
              '    TimeRecord* rec;\n'
              '\n'
              '    records = &lapRecords[CourseId];\n'
              '    if (ctx->bestLapTimeMs < records->timeMs) {\n'
              '        records->timeMs = ctx->bestLapTimeMs;\n'
              '        records->character = JetSkis[0].character;\n'
              '        records->weather = WeatherIndex;\n'
              '        NewLapRecordSet = 1;\n'
              '        NewBestLapFlag = 1;\n'
              '    }\n'
              '    records = timeRecords[CourseId];\n'
              '    for (j = 0; j < 3; j++) {\n'
              '        if (ctx->curTotalTimeMs < records[j].timeMs) {\n'
              '            rec = &records[j];\n'
              '            NewTimeRecordPlace = j + 1;\n'
              '            for (k = 2; k > j; k--) {\n'
              '                records[k] = records[k - 1];\n'
              '            }\n'
              '            rec->timeMs = ctx->curTotalTimeMs;\n'
              '            rec->character = JetSkis[0].character;\n'
              '            rec->weather = WeatherIndex;\n'
              '            NewBestTimeFlag = 1;\n'
              '            NewBestTimeRank = j;\n'
              '            if (j == 0) {\n'
              '                for (k = 0; k < 9; k++) {\n'
              '                    BestTimeLapSplitsMs[CourseId][k] = ctx->lapCheckpointTimes[k].timesMs[0];\n'
              '                }\n'
              '            }\n'
              '            break;\n'
              '        }\n'
              '    }\n'
              '}\n'
              '\n'),
             ('INSERT_TIME_RECORDS(BestLapRecordsNormal, BestTimeRecordsNormal);',
              'InsertTimeRecords(ctx, BestLapRecordsNormal, BestTimeRecordsNormal);'),
             ('INSERT_TIME_RECORDS(BestLapRecordsHard, BestTimeRecordsHard);',
              'InsertTimeRecords(ctx, BestLapRecordsHard, BestTimeRecordsHard);'),
             ('INSERT_TIME_RECORDS(BestLapRecordsExpert, BestTimeRecordsExpert);',
              'InsertTimeRecords(ctx, BestLapRecordsExpert, BestTimeRecordsExpert);')],
 'A': [('// Inserts a stunt score into the top 3 of a course.',
        'static inline void UpdateLapRecord(TimeRecord* record, s32 time) {\n'
        '    if (time < record->timeMs) {\n'
        '        record->timeMs = time;\n'
        '        record->character = JetSkis[0].character;\n'
        '        record->weather = WeatherIndex;\n'
        '        NewLapRecordSet = 1;\n'
        '        NewBestLapFlag = 1;\n'
        '    }\n'
        '}\n'
        '\n'
        '// Inserts a stunt score into the top 3 of a course.'),
       ('    records = &lapRecords[CourseId];                                                                   \\\n'
        '    if (ctx->bestLapTimeMs < records->timeMs) {                                                        \\\n'
        '        records->timeMs = ctx->bestLapTimeMs;                                                          \\\n'
        '        records->character = JetSkis[0].character;                                                     \\\n'
        '        records->weather = WeatherIndex;                                                               \\\n'
        '        NewLapRecordSet = 1;                                                                              \\\n'
        '        NewBestLapFlag = 1;                                                                            \\\n'
        '    }                                                                                                  \\\n',
        '    UpdateLapRecord(&lapRecords[CourseId], ctx->bestLapTimeMs); \\\n')],
 'B': [('// Inserts a stunt score into the top 3 of a course.',
        'static inline void UpdateLapRecord(TimeRecord* record, s32 time) {\n'
        '    if (time < record->timeMs) {\n'
        '        record->timeMs = time;\n'
        '        record->character = JetSkis[0].character;\n'
        '        record->weather = WeatherIndex;\n'
        '        NewLapRecordSet = 1;\n'
        '        NewBestLapFlag = 1;\n'
        '    }\n'
        '}\n'
        '\n'
        '// Inserts a stunt score into the top 3 of a course.'),
       ('    records = &lapRecords[CourseId];                                                                   \\\n'
        '    if (ctx->bestLapTimeMs < records->timeMs) {                                                        \\\n'
        '        records->timeMs = ctx->bestLapTimeMs;                                                          \\\n'
        '        records->character = JetSkis[0].character;                                                     \\\n'
        '        records->weather = WeatherIndex;                                                               \\\n'
        '        NewLapRecordSet = 1;                                                                              \\\n'
        '        NewBestLapFlag = 1;                                                                            \\\n'
        '    }                                                                                                  \\\n',
        '    records = &lapRecords[CourseId]; \\\n    UpdateLapRecord(records, ctx->bestLapTimeMs); \\\n')],
 'rec:lap': [('// Inserts a stunt score into the top 3 of a course.',
              'static inline void SetRecord(TimeRecord* rec, s32 time) {\n'
              '    rec->timeMs = time;\n'
              '    rec->character = JetSkis[0].character;\n'
              '    rec->weather = WeatherIndex;\n'
              '}\n'
              '\n'
              '// Inserts a stunt score into the top 3 of a course.'),
             ('        records->timeMs = ctx->bestLapTimeMs;                                                          '
              '\\\n'
              '        records->character = JetSkis[0].character;                                                     '
              '\\\n'
              '        records->weather = WeatherIndex;                                                               '
              '\\',
              '        SetRecord(records, '
              'ctx->bestLapTimeMs);                                                          \\')],
 'rec:time': [('// Inserts a stunt score into the top 3 of a course.',
               'static inline void SetRecord(TimeRecord* rec, s32 time) {\n'
               '    rec->timeMs = time;\n'
               '    rec->character = JetSkis[0].character;\n'
               '    rec->weather = WeatherIndex;\n'
               '}\n'
               '\n'
               '// Inserts a stunt score into the top 3 of a course.'),
              ('            rec->timeMs = ctx->curTotalTimeMs;                                                         '
               '\\\n'
               '            rec->character = JetSkis[0].character;                                                     '
               '\\\n'
               '            rec->weather = WeatherIndex;                                                               '
               '\\',
               '            SetRecord(rec, '
               'ctx->curTotalTimeMs);                                                         \\')],
 'rec:lap+time': [('// Inserts a stunt score into the top 3 of a course.',
                   'static inline void SetRecord(TimeRecord* rec, s32 time) {\n'
                   '    rec->timeMs = time;\n'
                   '    rec->character = JetSkis[0].character;\n'
                   '    rec->weather = WeatherIndex;\n'
                   '}\n'
                   '\n'
                   '// Inserts a stunt score into the top 3 of a course.'),
                  ('        records->timeMs = '
                   'ctx->bestLapTimeMs;                                                          \\\n'
                   '        records->character = '
                   'JetSkis[0].character;                                                     \\\n'
                   '        records->weather = '
                   'WeatherIndex;                                                               \\',
                   '        SetRecord(records, '
                   'ctx->bestLapTimeMs);                                                          \\'),
                  ('            rec->timeMs = '
                   'ctx->curTotalTimeMs;                                                         \\\n'
                   '            rec->character = '
                   'JetSkis[0].character;                                                     \\\n'
                   '            rec->weather = '
                   'WeatherIndex;                                                               \\',
                   '            SetRecord(rec, '
                   'ctx->curTotalTimeMs);                                                         \\')],
 'record:lap': [('// Inserts a stunt score into the top 3 of a course.',
                 'static inline void SetRecord(TimeRecord* record, s32 time) {\n'
                 '    record->timeMs = time;\n'
                 '    record->character = JetSkis[0].character;\n'
                 '    record->weather = WeatherIndex;\n'
                 '}\n'
                 '\n'
                 '// Inserts a stunt score into the top 3 of a course.'),
                ('        records->timeMs = '
                 'ctx->bestLapTimeMs;                                                          \\\n'
                 '        records->character = '
                 'JetSkis[0].character;                                                     \\\n'
                 '        records->weather = '
                 'WeatherIndex;                                                               \\',
                 '        SetRecord(records, '
                 'ctx->bestLapTimeMs);                                                          \\')],
 'record:time': [('// Inserts a stunt score into the top 3 of a course.',
                  'static inline void SetRecord(TimeRecord* record, s32 time) {\n'
                  '    record->timeMs = time;\n'
                  '    record->character = JetSkis[0].character;\n'
                  '    record->weather = WeatherIndex;\n'
                  '}\n'
                  '\n'
                  '// Inserts a stunt score into the top 3 of a course.'),
                 ('            rec->timeMs = '
                  'ctx->curTotalTimeMs;                                                         \\\n'
                  '            rec->character = '
                  'JetSkis[0].character;                                                     \\\n'
                  '            rec->weather = '
                  'WeatherIndex;                                                               \\',
                  '            SetRecord(rec, '
                  'ctx->curTotalTimeMs);                                                         \\')],
 'record:lap+time': [('// Inserts a stunt score into the top 3 of a course.',
                      'static inline void SetRecord(TimeRecord* record, s32 time) {\n'
                      '    record->timeMs = time;\n'
                      '    record->character = JetSkis[0].character;\n'
                      '    record->weather = WeatherIndex;\n'
                      '}\n'
                      '\n'
                      '// Inserts a stunt score into the top 3 of a course.'),
                     ('        records->timeMs = '
                      'ctx->bestLapTimeMs;                                                          \\\n'
                      '        records->character = '
                      'JetSkis[0].character;                                                     \\\n'
                      '        records->weather = '
                      'WeatherIndex;                                                               \\',
                      '        SetRecord(records, '
                      'ctx->bestLapTimeMs);                                                          \\'),
                     ('            rec->timeMs = '
                      'ctx->curTotalTimeMs;                                                         \\\n'
                      '            rec->character = '
                      'JetSkis[0].character;                                                     \\\n'
                      '            rec->weather = '
                      'WeatherIndex;                                                               \\',
                      '            SetRecord(rec, '
                      'ctx->curTotalTimeMs);                                                         \\')],
 'lvl3': [('void UpdateRaceLogic(void) {', '#pragma optimization_level 3\nvoid UpdateRaceLogic(void) {'),
          ('void UpdatePlayerCoursePosition(s16 player) {',
           '#pragma optimization_level reset\nvoid UpdatePlayerCoursePosition(s16 player) {')],
 'lvl2': [('void UpdateRaceLogic(void) {', '#pragma optimization_level 2\nvoid UpdateRaceLogic(void) {'),
          ('void UpdatePlayerCoursePosition(s16 player) {',
           '#pragma optimization_level reset\nvoid UpdatePlayerCoursePosition(s16 player) {')],
 'lvl1': [('void UpdateRaceLogic(void) {', '#pragma optimization_level 1\nvoid UpdateRaceLogic(void) {'),
          ('void UpdatePlayerCoursePosition(s16 player) {',
           '#pragma optimization_level reset\nvoid UpdatePlayerCoursePosition(s16 player) {')],
 'nocse': [('void UpdateRaceLogic(void) {', '#pragma opt_common_subs off\nvoid UpdateRaceLogic(void) {'),
           ('void UpdatePlayerCoursePosition(s16 player) {',
            '#pragma opt_common_subs reset\nvoid UpdatePlayerCoursePosition(s16 player) {')],
 'noprop': [('void UpdateRaceLogic(void) {', '#pragma opt_propagation off\nvoid UpdateRaceLogic(void) {'),
            ('void UpdatePlayerCoursePosition(s16 player) {',
             '#pragma opt_propagation reset\nvoid UpdatePlayerCoursePosition(s16 player) {')],
 'nolife': [('void UpdateRaceLogic(void) {', '#pragma opt_lifetimes off\nvoid UpdateRaceLogic(void) {'),
            ('void UpdatePlayerCoursePosition(s16 player) {',
             '#pragma opt_lifetimes reset\nvoid UpdatePlayerCoursePosition(s16 player) {')],
 'noinv': [('void UpdateRaceLogic(void) {', '#pragma opt_loop_invariants off\nvoid UpdateRaceLogic(void) {'),
           ('void UpdatePlayerCoursePosition(s16 player) {',
            '#pragma opt_loop_invariants reset\nvoid UpdatePlayerCoursePosition(s16 player) {')],
 'nosr': [('void UpdateRaceLogic(void) {', '#pragma opt_strength_reduction off\nvoid UpdateRaceLogic(void) {'),
          ('void UpdatePlayerCoursePosition(s16 player) {',
           '#pragma opt_strength_reduction reset\nvoid UpdatePlayerCoursePosition(s16 player) {')],
 'nodeadasg': [('void UpdateRaceLogic(void) {', '#pragma opt_dead_assignments off\nvoid UpdateRaceLogic(void) {'),
               ('void UpdatePlayerCoursePosition(s16 player) {',
                '#pragma opt_dead_assignments reset\nvoid UpdatePlayerCoursePosition(s16 player) {')],
 'nodeadcode': [('void UpdateRaceLogic(void) {', '#pragma opt_dead_code off\nvoid UpdateRaceLogic(void) {'),
                ('void UpdatePlayerCoursePosition(s16 player) {',
                 '#pragma opt_dead_code reset\nvoid UpdatePlayerCoursePosition(s16 player) {')],
 'nounroll': [('void UpdateRaceLogic(void) {', '#pragma opt_unroll_loops off\nvoid UpdateRaceLogic(void) {'),
              ('void UpdatePlayerCoursePosition(s16 player) {',
               '#pragma opt_unroll_loops reset\nvoid UpdatePlayerCoursePosition(s16 player) {')],
 'nopeep': [('void UpdateRaceLogic(void) {', '#pragma peephole off\nvoid UpdateRaceLogic(void) {'),
            ('void UpdatePlayerCoursePosition(s16 player) {',
             '#pragma peephole reset\nvoid UpdatePlayerCoursePosition(s16 player) {')],
 'nosched': [('void UpdateRaceLogic(void) {', '#pragma scheduling off\nvoid UpdateRaceLogic(void) {'),
             ('void UpdatePlayerCoursePosition(s16 player) {',
              '#pragma scheduling reset\nvoid UpdatePlayerCoursePosition(s16 player) {')],
 'optspeed': [('void UpdateRaceLogic(void) {', '#pragma optimize_for_size off\nvoid UpdateRaceLogic(void) {'),
              ('void UpdatePlayerCoursePosition(s16 player) {',
               '#pragma optimize_for_size reset\nvoid UpdatePlayerCoursePosition(s16 player) {')],
 'optsize': [('void UpdateRaceLogic(void) {', '#pragma optimize_for_size on\nvoid UpdateRaceLogic(void) {'),
             ('void UpdatePlayerCoursePosition(s16 player) {',
              '#pragma optimize_for_size reset\nvoid UpdatePlayerCoursePosition(s16 player) {')],
 'c0B': [('                            rec = StuntRecordsNormal[CourseId];\n                            rec += j;',
          '                            rec = &StuntRecordsNormal[CourseId][0];\n'
          '                            rec += j;')],
 'c0C': [('                            rec = StuntRecordsNormal[CourseId];\n                            rec += j;',
          '                            rec = StuntRecordsNormal[CourseId];\n'
          '                            rec = &rec[j];')],
 'c0D': [('                            rec = StuntRecordsNormal[CourseId];\n                            rec += j;',
          '                            rec = StuntRecordsNormal[CourseId];\n'
          '                            rec = rec + j;')],
 'c0F': [('                            rec = StuntRecordsNormal[CourseId];\n                            rec += j;',
          '                            rec = StuntRecordsNormal[CourseId];\n                            rec += k;')],
 'c0K': [('                            rec = StuntRecordsNormal[CourseId];\n                            rec += j;',
          '                            rec = &StuntRecordsNormal[CourseId][k];')],
 'c0L': [('                            rec = StuntRecordsNormal[CourseId];\n                            rec += j;',
          '                            rec = StuntRecordsNormal[CourseId] + k;')],
 'gk0_ptr': [('    if (GameKind_80690fe6 == 0) {\n'
              '        for (i = 0; i < NumCharactersInRace; i++) {\n'
              '            ctx = &RaceContexts[i];\n'
              '            if (ctx->splitState != 10) {\n'
              '                continue;\n'
              '            }',
              '    if (GameKind_80690fe6 == 0) {\n'
              '        for (i = 0, ctx = RaceContexts; i < NumCharactersInRace; i++, ctx++) {\n'
              '            if (ctx->splitState != 10) {\n'
              '                continue;\n'
              '            }')],
 'ann_ptr': [('    for (i = 0; i < NumHumanPlayers; i++) {\n        ctx = &RaceContexts[i];',
              '    for (i = 0, ctx = RaceContexts; i < NumHumanPlayers; i++, ctx++) {')],
 'setrec_lap': [('// Inserts a stunt score into the top 3 of a course.',
                 'static inline void SetRecord(TimeRecord* record, s32 time) {\n'
                 '    record->timeMs = time;\n'
                 '    record->character = JetSkis[0].character;\n'
                 '    record->weather = WeatherIndex;\n'
                 '}\n'
                 '\n'
                 '// Inserts a stunt score into the top 3 of a course.'),
                ('        records->timeMs = ctx->bestLapTimeMs;  ', '        SetRecord(records, ctx->bestLapTimeMs);'),
                ('        records->character = JetSkis[0].character;', '                                          '),
                ('        records->weather = WeatherIndex;', '                                ')],
 'setrec_time': [('// Inserts a stunt score into the top 3 of a course.',
                  'static inline void SetRecord(TimeRecord* record, s32 time) {\n'
                  '    record->timeMs = time;\n'
                  '    record->character = JetSkis[0].character;\n'
                  '    record->weather = WeatherIndex;\n'
                  '}\n'
                  '\n'
                  '// Inserts a stunt score into the top 3 of a course.'),
                 ('            rec->timeMs = ctx->curTotalTimeMs;', '            SetRecord(rec, ctx->curTotalTimeMs);'),
                 ('            rec->character = JetSkis[0].character;   ', '                                         '),
                 ('            rec->weather = WeatherIndex;  ', '                              ')],
 'setrec_stunt': [('// Inserts a stunt score into the top 3 of a course.',
                   'static inline void SetRecord(TimeRecord* record, s32 time) {\n'
                   '    record->timeMs = time;\n'
                   '    record->character = JetSkis[0].character;\n'
                   '    record->weather = WeatherIndex;\n'
                   '}\n'
                   '\n'
                   '// Inserts a stunt score into the top 3 of a course.'),
                  ('            records[CourseId][j].timeMs = StuntModeScorePlayer1[player];',
                   '            SetRecord(&records[CourseId][j], StuntModeScorePlayer1[player]);'),
                  ('            records[CourseId][j].character = JetSkis[0].character;', '  '),
                  ('            records[CourseId][j].weather = WeatherIndex; ', '  '),
                  ('                            rec = StuntRecordsNormal[CourseId];\n'
                   '                            rec += j;\n'
                   '                            rec->timeMs = StuntModeScorePlayer1[player];\n'
                   '                            rec->character = JetSkis[0].character;\n'
                   '                            rec->weather = WeatherIndex;\n',
                   '                            SetRecord(&StuntRecordsNormal[CourseId][j], '
                   'StuntModeScorePlayer1[player]);\n')],
 'setrec_all': [('// Inserts a stunt score into the top 3 of a course.',
                 'static inline void SetRecord(TimeRecord* record, s32 time) {\n'
                 '    record->timeMs = time;\n'
                 '    record->character = JetSkis[0].character;\n'
                 '    record->weather = WeatherIndex;\n'
                 '}\n'
                 '\n'
                 '// Inserts a stunt score into the top 3 of a course.'),
                ('        records->timeMs = ctx->bestLapTimeMs;  ', '        SetRecord(records, ctx->bestLapTimeMs);'),
                ('        records->character = JetSkis[0].character;', '                                          '),
                ('        records->weather = WeatherIndex;', '                                '),
                ('            rec->timeMs = ctx->curTotalTimeMs;', '            SetRecord(rec, ctx->curTotalTimeMs);'),
                ('            rec->character = JetSkis[0].character;   ', '                                         '),
                ('            rec->weather = WeatherIndex;  ', '                              '),
                ('            records[CourseId][j].timeMs = StuntModeScorePlayer1[player];',
                 '            SetRecord(&records[CourseId][j], StuntModeScorePlayer1[player]);'),
                ('            records[CourseId][j].character = JetSkis[0].character;', '  '),
                ('            records[CourseId][j].weather = WeatherIndex; ', '  '),
                ('                            rec = StuntRecordsNormal[CourseId];\n'
                 '                            rec += j;\n'
                 '                            rec->timeMs = StuntModeScorePlayer1[player];\n'
                 '                            rec->character = JetSkis[0].character;\n'
                 '                            rec->weather = WeatherIndex;\n',
                 '                            SetRecord(&StuntRecordsNormal[CourseId][j], '
                 'StuntModeScorePlayer1[player]);\n')],
 's0_records_plus': [('                            rec = StuntRecordsNormal[CourseId];\n'
                      '                            rec += j;\n'
                      '                            rec->timeMs = StuntModeScorePlayer1[player];\n'
                      '                            rec->character = JetSkis[0].character;\n'
                      '                            rec->weather = WeatherIndex;\n',
                      '                            records = StuntRecordsNormal[CourseId];\n'
                      '                            records += j;\n'
                      '                            records->timeMs = StuntModeScorePlayer1[player];\n'
                      '                            records->character = JetSkis[0].character;\n'
                      '                            records->weather = WeatherIndex;\n')],
 's0_records_idx': [('                            rec = StuntRecordsNormal[CourseId];\n'
                     '                            rec += j;\n'
                     '                            rec->timeMs = StuntModeScorePlayer1[player];\n'
                     '                            rec->character = JetSkis[0].character;\n'
                     '                            rec->weather = WeatherIndex;\n',
                     '                            records = StuntRecordsNormal[CourseId];\n'
                     '                            records[j].timeMs = StuntModeScorePlayer1[player];\n'
                     '                            records[j].character = JetSkis[0].character;\n'
                     '                            records[j].weather = WeatherIndex;\n')],
 's0_rec_idx': [('                            rec = StuntRecordsNormal[CourseId];\n'
                 '                            rec += j;\n'
                 '                            rec->timeMs = StuntModeScorePlayer1[player];\n'
                 '                            rec->character = JetSkis[0].character;\n'
                 '                            rec->weather = WeatherIndex;\n',
                 '                            rec = StuntRecordsNormal[CourseId];\n'
                 '                            rec[j].timeMs = StuntModeScorePlayer1[player];\n'
                 '                            rec[j].character = JetSkis[0].character;\n'
                 '                            rec[j].weather = WeatherIndex;\n')],
 's0_paren': [('                            rec = StuntRecordsNormal[CourseId];\n'
               '                            rec += j;\n'
               '                            rec->timeMs = StuntModeScorePlayer1[player];\n'
               '                            rec->character = JetSkis[0].character;\n'
               '                            rec->weather = WeatherIndex;\n',
               '                            (StuntRecordsNormal[CourseId] + j)->timeMs = '
               'StuntModeScorePlayer1[player];\n'
               '                            (StuntRecordsNormal[CourseId] + j)->character = JetSkis[0].character;\n'
               '                            (StuntRecordsNormal[CourseId] + j)->weather = WeatherIndex;\n')],
 's0_records_rec0': [('                            rec = StuntRecordsNormal[CourseId];\n'
                      '                            rec += j;\n'
                      '                            rec->timeMs = StuntModeScorePlayer1[player];\n'
                      '                            rec->character = JetSkis[0].character;\n'
                      '                            rec->weather = WeatherIndex;\n',
                      '                            records = &StuntRecordsNormal[CourseId][0];\n'
                      '                            records += j;\n'
                      '                            records->timeMs = StuntModeScorePlayer1[player];\n'
                      '                            records->character = JetSkis[0].character;\n'
                      '                            records->weather = WeatherIndex;\n')],
 's0_rec_then_records': [('                            rec = StuntRecordsNormal[CourseId];\n'
                          '                            rec += j;\n'
                          '                            rec->timeMs = StuntModeScorePlayer1[player];\n'
                          '                            rec->character = JetSkis[0].character;\n'
                          '                            rec->weather = WeatherIndex;\n',
                          '                            rec = StuntRecordsNormal[CourseId];\n'
                          '                            records = rec + j;\n'
                          '                            records->timeMs = StuntModeScorePlayer1[player];\n'
                          '                            records->character = JetSkis[0].character;\n'
                          '                            records->weather = WeatherIndex;\n')],
 's0_records_rec_eq': [('                            rec = StuntRecordsNormal[CourseId];\n'
                        '                            rec += j;\n'
                        '                            rec->timeMs = StuntModeScorePlayer1[player];\n'
                        '                            rec->character = JetSkis[0].character;\n'
                        '                            rec->weather = WeatherIndex;\n',
                        '                            records = StuntRecordsNormal[CourseId];\n'
                        '                            records += j;\n'
                        '                            rec = records;\n'
                        '                            rec->timeMs = StuntModeScorePlayer1[player];\n'
                        '                            rec->character = JetSkis[0].character;\n'
                        '                            rec->weather = WeatherIndex;\n')],
 's0_rec_pp': [('                            rec = StuntRecordsNormal[CourseId];\n'
                '                            rec += j;\n'
                '                            rec->timeMs = StuntModeScorePlayer1[player];\n'
                '                            rec->character = JetSkis[0].character;\n'
                '                            rec->weather = WeatherIndex;\n',
                '                            rec = StuntRecordsNormal[CourseId];\n'
                '                            rec += j;\n'
                '                            (rec + 0)->timeMs = StuntModeScorePlayer1[player];\n'
                '                            rec->character = JetSkis[0].character;\n'
                '                            rec->weather = WeatherIndex;\n')],
 's0_cast': [('                            rec = StuntRecordsNormal[CourseId];\n'
              '                            rec += j;\n'
              '                            rec->timeMs = StuntModeScorePlayer1[player];\n'
              '                            rec->character = JetSkis[0].character;\n'
              '                            rec->weather = WeatherIndex;\n',
              '                            rec = (TimeRecord*)StuntRecordsNormal[CourseId] + j;\n'
              '                            rec->timeMs = StuntModeScorePlayer1[player];\n'
              '                            rec->character = JetSkis[0].character;\n'
              '                            rec->weather = WeatherIndex;\n')],
 's0_cast2': [('                            rec = StuntRecordsNormal[CourseId];\n'
               '                            rec += j;\n'
               '                            rec->timeMs = StuntModeScorePlayer1[player];\n'
               '                            rec->character = JetSkis[0].character;\n'
               '                            rec->weather = WeatherIndex;\n',
               '                            rec = (TimeRecord*)&StuntRecordsNormal[CourseId] + j;\n'
               '                            rec->timeMs = StuntModeScorePlayer1[player];\n'
               '                            rec->character = JetSkis[0].character;\n'
               '                            rec->weather = WeatherIndex;\n')],
 's0_records_rec_copy': [('                            rec = StuntRecordsNormal[CourseId];\n'
                          '                            rec += j;\n'
                          '                            rec->timeMs = StuntModeScorePlayer1[player];\n'
                          '                            rec->character = JetSkis[0].character;\n'
                          '                            rec->weather = WeatherIndex;\n',
                          '                            records = StuntRecordsNormal[CourseId];\n'
                          '                            rec = records;\n'
                          '                            rec += j;\n'
                          '                            rec->timeMs = StuntModeScorePlayer1[player];\n'
                          '                            rec->character = JetSkis[0].character;\n'
                          '                            rec->weather = WeatherIndex;\n')],
 's0_rec_records_copy': [('                            rec = StuntRecordsNormal[CourseId];\n'
                          '                            rec += j;\n'
                          '                            rec->timeMs = StuntModeScorePlayer1[player];\n'
                          '                            rec->character = JetSkis[0].character;\n'
                          '                            rec->weather = WeatherIndex;\n',
                          '                            rec = StuntRecordsNormal[CourseId];\n'
                          '                            records = rec;\n'
                          '                            records += j;\n'
                          '                            records->timeMs = StuntModeScorePlayer1[player];\n'
                          '                            records->character = JetSkis[0].character;\n'
                          '                            records->weather = WeatherIndex;\n')],
 's0_ctx_style': [('                            rec = StuntRecordsNormal[CourseId];\n'
                   '                            rec += j;\n'
                   '                            rec->timeMs = StuntModeScorePlayer1[player];\n'
                   '                            rec->character = JetSkis[0].character;\n'
                   '                            rec->weather = WeatherIndex;\n',
                   '                            records = StuntRecordsNormal[CourseId];\n'
                   '                            rec = &records[j];\n'
                   '                            rec->timeMs = StuntModeScorePlayer1[player];\n'
                   '                            rec->character = JetSkis[0].character;\n'
                   '                            records[j].weather = WeatherIndex;\n')],
 'r_ctx': [('                RankOrder[i] = i;\n'
            '                scores[i] = StuntModeScorePlayer1[i];\n'
            '                if (RaceContexts[i].retireStatus != 0) {\n'
            '                    scores[i] = -1;\n'
            '                }\n',
            '                ctx = &RaceContexts[i];\n'
            '                RankOrder[i] = i;\n'
            '                scores[i] = StuntModeScorePlayer1[i];\n'
            '                if (ctx->retireStatus != 0) {\n'
            '                    scores[i] = -1;\n'
            '                }\n')],
 'r_ctx_first_rank_last': [('                RankOrder[i] = i;\n'
                            '                scores[i] = StuntModeScorePlayer1[i];\n'
                            '                if (RaceContexts[i].retireStatus != 0) {\n'
                            '                    scores[i] = -1;\n'
                            '                }\n',
                            '                scores[i] = StuntModeScorePlayer1[i];\n'
                            '                if (RaceContexts[i].retireStatus != 0) {\n'
                            '                    scores[i] = -1;\n'
                            '                }\n'
                            '                RankOrder[i] = i;\n')],
 'r_scores_first': [('                RankOrder[i] = i;\n'
                     '                scores[i] = StuntModeScorePlayer1[i];\n'
                     '                if (RaceContexts[i].retireStatus != 0) {\n'
                     '                    scores[i] = -1;\n'
                     '                }\n',
                     '                scores[i] = StuntModeScorePlayer1[i];\n'
                     '                RankOrder[i] = i;\n'
                     '                if (RaceContexts[i].retireStatus != 0) {\n'
                     '                    scores[i] = -1;\n'
                     '                }\n')],
 'r_ternary': [('                RankOrder[i] = i;\n'
                '                scores[i] = StuntModeScorePlayer1[i];\n'
                '                if (RaceContexts[i].retireStatus != 0) {\n'
                '                    scores[i] = -1;\n'
                '                }\n',
                '                RankOrder[i] = i;\n'
                '                scores[i] = RaceContexts[i].retireStatus != 0 ? -1 : StuntModeScorePlayer1[i];\n')],
 'r_retire_first': [('                RankOrder[i] = i;\n'
                     '                scores[i] = StuntModeScorePlayer1[i];\n'
                     '                if (RaceContexts[i].retireStatus != 0) {\n'
                     '                    scores[i] = -1;\n'
                     '                }\n',
                     '                RankOrder[i] = i;\n'
                     '                if (RaceContexts[i].retireStatus != 0) {\n'
                     '                    scores[i] = -1;\n'
                     '                } else {\n'
                     '                    scores[i] = StuntModeScorePlayer1[i];\n'
                     '                }\n')],
 'r_racer': [('            for (i = 0; i < NumCharactersInRace; i++) {\n'
              '                RankOrder[i] = i;\n'
              '                scores[i] = StuntModeScorePlayer1[i];\n'
              '                if (RaceContexts[i].retireStatus != 0) {\n'
              '                    scores[i] = -1;\n'
              '                }\n',
              '            for (racer = 0; racer < NumCharactersInRace; racer++) {\n'
              '                RankOrder[racer] = racer;\n'
              '                scores[racer] = StuntModeScorePlayer1[racer];\n'
              '                if (RaceContexts[racer].retireStatus != 0) {\n'
              '                    scores[racer] = -1;\n'
              '                }\n')],
 'r_player': [('            for (i = 0; i < NumCharactersInRace; i++) {\n'
               '                RankOrder[i] = i;\n'
               '                scores[i] = StuntModeScorePlayer1[i];\n'
               '                if (RaceContexts[i].retireStatus != 0) {\n'
               '                    scores[i] = -1;\n'
               '                }\n',
               '            for (player = 0; player < NumCharactersInRace; player++) {\n'
               '                RankOrder[player] = player;\n'
               '                scores[player] = StuntModeScorePlayer1[player];\n'
               '                if (RaceContexts[player].retireStatus != 0) {\n'
               '                    scores[player] = -1;\n'
               '                }\n')],
 'r_j': [('            for (i = 0; i < NumCharactersInRace; i++) {\n'
          '                RankOrder[i] = i;\n'
          '                scores[i] = StuntModeScorePlayer1[i];\n'
          '                if (RaceContexts[i].retireStatus != 0) {\n'
          '                    scores[i] = -1;\n'
          '                }\n',
          '            for (j = 0; j < NumCharactersInRace; j++) {\n'
          '                RankOrder[j] = j;\n'
          '                scores[j] = StuntModeScorePlayer1[j];\n'
          '                if (RaceContexts[j].retireStatus != 0) {\n'
          '                    scores[j] = -1;\n'
          '                }\n')],
 'r_ctxpp': [('            for (i = 0; i < NumCharactersInRace; i++) {\n'
              '                RankOrder[i] = i;\n'
              '                scores[i] = StuntModeScorePlayer1[i];\n'
              '                if (RaceContexts[i].retireStatus != 0) {\n'
              '                    scores[i] = -1;\n'
              '                }\n',
              '            ctx = RaceContexts;\n'
              '            for (i = 0; i < NumCharactersInRace; i++, ctx++) {\n'
              '                RankOrder[i] = i;\n'
              '                scores[i] = StuntModeScorePlayer1[i];\n'
              '                if (ctx->retireStatus != 0) {\n'
              '                    scores[i] = -1;\n'
              '                }\n')],
 'r_ctxpp_comma': [('            for (i = 0; i < NumCharactersInRace; i++) {\n'
                    '                RankOrder[i] = i;\n'
                    '                scores[i] = StuntModeScorePlayer1[i];\n'
                    '                if (RaceContexts[i].retireStatus != 0) {\n'
                    '                    scores[i] = -1;\n'
                    '                }\n',
                    '            for (i = 0, ctx = RaceContexts; i < NumCharactersInRace; i++, ctx++) {\n'
                    '                RankOrder[i] = i;\n'
                    '                scores[i] = StuntModeScorePlayer1[i];\n'
                    '                if (ctx->retireStatus != 0) {\n'
                    '                    scores[i] = -1;\n'
                    '                }\n')],
 'h779_score_f': [('            for (i = 0; i < NumCharactersInRace; i++) {\n'
                   '                RankOrder[i] = i;\n'
                   '            }\n'
                   '            for (i = 0; i < NumCharactersInRace - 1; i++) {\n'
                   '                for (j = i + 1; j < NumCharactersInRace; j++) {\n'
                   '                    if (RaceContexts[RankOrder[i]].rankScoreMaybe',
                   '            for (i = 0; i < NumCharactersInRace; i++) {\n'
                   '                RankOrder[i] = i;\n'
                   '                DEBUG_PRINT("racer %d score %f\\n", i, RaceContexts[i].rankScoreMaybe);\n'
                   '            }\n'
                   '            for (i = 0; i < NumCharactersInRace - 1; i++) {\n'
                   '                for (j = i + 1; j < NumCharactersInRace; j++) {\n'
                   '                    if (RaceContexts[RankOrder[i]].rankScoreMaybe')],
 'h779_rank_after': [('            for (i = 0; i < NumCharactersInRace; i++) {\n'
                      '                RankOrder[i] = i;\n'
                      '            }\n'
                      '            for (i = 0; i < NumCharactersInRace - 1; i++) {\n'
                      '                for (j = i + 1; j < NumCharactersInRace; j++) {\n'
                      '                    if (RaceContexts[RankOrder[i]].rankScoreMaybe',
                      '            for (i = 0; i < NumCharactersInRace; i++) {\n'
                      '                RankOrder[i] = i;\n'
                      '                DEBUG_PRINT("racer %d rank %d\\n", i, RaceContexts[i].rank);\n'
                      '            }\n'
                      '            for (i = 0; i < NumCharactersInRace - 1; i++) {\n'
                      '                for (j = i + 1; j < NumCharactersInRace; j++) {\n'
                      '                    if (RaceContexts[RankOrder[i]].rankScoreMaybe')],
 'race_rank_True': [('            for (i = 0; i < NumCharactersInRace; i++) {\n'
                     '                RaceContexts[RankOrder[i]].rank = i;\n'
                     '            }\n'
                     '            if (rank0 >',
                     '            for (i = 0; i < NumCharactersInRace; i++) {\n'
                     '                RaceContexts[RankOrder[i]].rank = i;\n'
                     '                DEBUG_PRINT("%d %d\\n", i, RaceContexts[i].rank);\n'
                     '            }\n'
                     '            if (rank0 >')],
 'race_score_True': [('            for (i = 0; i < NumCharactersInRace; i++) {\n'
                      '                RaceContexts[RankOrder[i]].rank = i;\n'
                      '            }\n'
                      '            if (rank0 >',
                      '            for (i = 0; i < NumCharactersInRace; i++) {\n'
                      '                RaceContexts[RankOrder[i]].rank = i;\n'
                      '                DEBUG_PRINT("%d %d\\n", i, RaceContexts[i].rankScoreMaybe);\n'
                      '            }\n'
                      '            if (rank0 >')],
 'sort_print_rankorder_j': [('                for (j = i + 1; j < NumCharactersInRace; j++) {\n'
                             '                    if (RaceContexts[RankOrder[i]].rankScoreMaybe',
                             '                for (j = i + 1; j < NumCharactersInRace; j++) {\n'
                             '                    DEBUG_PRINT("%d %d\\n", j, RankOrder[j]);\n'
                             '                    if (RaceContexts[RankOrder[i]].rankScoreMaybe')],
 'vs_time_print': [('            if (ctx->rank == 1) {\n'
                    '                time = ctx->lapCheckpointTimes[ctx->currentLap - '
                    '2].timesMs[ctx->nextStuntModeCheckpoint];\n',
                    '            if (ctx->rank == 1) {\n'
                    '                time = ctx->lapCheckpointTimes[ctx->currentLap - '
                    '2].timesMs[ctx->nextStuntModeCheckpoint];\n'
                    '                DEBUG_PRINT("time %d\\n", (int)time);\n')],
 'vs_time_print_no_score_print': [('            if (ctx->rank == 1) {\n'
                                   '                time = ctx->lapCheckpointTimes[ctx->currentLap - '
                                   '2].timesMs[ctx->nextStuntModeCheckpoint];\n',
                                   '            if (ctx->rank == 1) {\n'
                                   '                time = ctx->lapCheckpointTimes[ctx->currentLap - '
                                   '2].timesMs[ctx->nextStuntModeCheckpoint];\n'
                                   '                DEBUG_PRINT("time %d\\n", (int)time);\n'),
                                  ('                DEBUG_PRINT("racer %d score %f\\n", i, '
                                   'RaceContexts[i].rankScoreMaybe);\n',
                                   '')],
 'rival_print_plain_j': [('DEBUG_PRINT("rival %d\\n", (int)j);', 'DEBUG_PRINT("rival %d\\n", j);')],
 'first_loop_ctx': [('            for (i = 0; i < NumCharactersInRace; i++) {\n'
                     '                if (RaceContexts[i].raceFinished == 0 && RaceContexts[i].retireStatus == 0) {\n'
                     '                    RaceContexts[i].rankScoreMaybe = RaceContexts[i].buoyLapProgress;\n'
                     '                }\n'
                     '            }\n',
                     '            for (i = 0; i < NumCharactersInRace; i++) {\n'
                     '                ctx = &RaceContexts[i];\n'
                     '                if (ctx->raceFinished == 0 && ctx->retireStatus == 0) {\n'
                     '                    ctx->rankScoreMaybe = ctx->buoyLapProgress;\n'
                     '                }\n'
                     '            }\n')],
 'first_loop_swap': [('            for (i = 0; i < NumCharactersInRace; i++) {\n'
                      '                if (RaceContexts[i].raceFinished == 0 && RaceContexts[i].retireStatus == 0) {\n'
                      '                    RaceContexts[i].rankScoreMaybe = RaceContexts[i].buoyLapProgress;\n'
                      '                }\n'
                      '            }\n',
                      '            for (i = 0; i < NumCharactersInRace; i++) {\n'
                      '                if (RaceContexts[i].retireStatus == 0 && RaceContexts[i].raceFinished == 0) {\n'
                      '                    RaceContexts[i].rankScoreMaybe = RaceContexts[i].buoyLapProgress;\n'
                      '                }\n'
                      '            }\n')],
 'first_loop_nested': [('            for (i = 0; i < NumCharactersInRace; i++) {\n'
                        '                if (RaceContexts[i].raceFinished == 0 && RaceContexts[i].retireStatus == 0) '
                        '{\n'
                        '                    RaceContexts[i].rankScoreMaybe = RaceContexts[i].buoyLapProgress;\n'
                        '                }\n'
                        '            }\n',
                        '            for (i = 0; i < NumCharactersInRace; i++) {\n'
                        '                if (RaceContexts[i].raceFinished == 0) {\n'
                        '                    if (RaceContexts[i].retireStatus == 0) {\n'
                        '                        RaceContexts[i].rankScoreMaybe = RaceContexts[i].buoyLapProgress;\n'
                        '                    }\n'
                        '                }\n'
                        '            }\n')],
 'addr_carry_race_branch': [('                DEBUG_PRINT("racer %d score %f\\n", i, '
                             'RaceContexts[i].rankScoreMaybe);\n',
                             ''),
                            ('    } else {\n'
                             '        for (i = 0; i < NumCharactersInRace; i++) {\n'
                             '            RaceContexts[i].time += 1.0f / 30;\n',
                             '    } else {\n'
                             '        DEBUG_PRINT("%d\\n", (s32)RaceContexts / 2);\n'
                             '        for (i = 0; i < NumCharactersInRace; i++) {\n'
                             '            RaceContexts[i].time += 1.0f / 30;\n')],
 's2_race_loop_ctx': [('            RaceContexts[i].time += 1.0f / 30;\n',
                       '            ctx = &RaceContexts[i];\n            ctx->time += 1.0f / 30;\n')],
 's2_race_loop_ctxpp': [('        for (i = 0; i < NumCharactersInRace; i++) {\n'
                         '            RaceContexts[i].time += 1.0f / 30;\n',
                         '        ctx = RaceContexts;\n'
                         '        for (i = 0; i < NumCharactersInRace; i++, ctx++) {\n'
                         '            ctx->time += 1.0f / 30;\n')],
 's2_cond_ctx': [('        if (RaceResultsFinalized == 0 && RaceContexts[0].raceFinished != 0 && NumHumanPlayers == 1 '
                  '&&\n'
                  '            RecordsEnabled != 0) {\n'
                  '            RaceResultsFinalized = 1;\n'
                  '            ctx = &RaceContexts[0];\n',
                  '        ctx = &RaceContexts[0];\n'
                  '        if (RaceResultsFinalized == 0 && ctx->raceFinished != 0 && NumHumanPlayers == 1 &&\n'
                  '            RecordsEnabled != 0) {\n'
                  '            RaceResultsFinalized = 1;\n')],
 's2_cond_ctx+first': [('        if (RaceResultsFinalized == 0 && RaceContexts[0].raceFinished != 0 && NumHumanPlayers '
                        '== 1 &&\n'
                        '            RecordsEnabled != 0) {\n'
                        '            RaceResultsFinalized = 1;\n'
                        '            ctx = &RaceContexts[0];\n',
                        '        ctx = &RaceContexts[0];\n'
                        '        if (RaceResultsFinalized == 0 && ctx->raceFinished != 0 && NumHumanPlayers == 1 &&\n'
                        '            RecordsEnabled != 0) {\n'
                        '            RaceResultsFinalized = 1;\n'),
                       ('                if (RaceContexts[i].raceFinished == 0 && RaceContexts[i].retireStatus == 0) '
                        '{\n'
                        '                    RaceContexts[i].rankScoreMaybe = RaceContexts[i].buoyLapProgress;\n',
                        '                ctx = &RaceContexts[i];\n'
                        '                if (ctx->raceFinished == 0 && ctx->retireStatus == 0) {\n'
                        '                    ctx->rankScoreMaybe = ctx->buoyLapProgress;\n')],
 's2_rb_ctx_index': [('        for (i = 0; i < NumCharactersInRace; i++) {\n'
                      '            RaceContexts[i].time += 1.0f / 30;\n',
                      '        ctx = RaceContexts;\n'
                      '        for (i = 0; i < NumCharactersInRace; i++) {\n'
                      '            ctx[i].time += 1.0f / 30;\n')],
 's2_fl_ctx_index': [('        if (IsStuntMode == 0) {\n'
                      '            for (i = 0; i < NumCharactersInRace; i++) {\n'
                      '                if (RaceContexts[i].raceFinished == 0 && RaceContexts[i].retireStatus == 0) {\n'
                      '                    RaceContexts[i].rankScoreMaybe = RaceContexts[i].buoyLapProgress;\n',
                      '        if (IsStuntMode == 0) {\n'
                      '            ctx = RaceContexts;\n'
                      '            for (i = 0; i < NumCharactersInRace; i++) {\n'
                      '                if (ctx[i].raceFinished == 0 && ctx[i].retireStatus == 0) {\n'
                      '                    ctx[i].rankScoreMaybe = ctx[i].buoyLapProgress;\n')],
 's2_lap_time': [('    if (ctx->bestLapTimeMs < records->timeMs) '
                  '{                                                        \\\n'
                  '        records->timeMs = '
                  'ctx->bestLapTimeMs;                                                          \\\n',
                  '    time = '
                  'ctx->bestLapTimeMs;                                                                         \\\n'
                  '    if (time < records->timeMs) '
                  '{                                                                      \\\n'
                  '        records->timeMs = '
                  'time;                                                                        \\\n')],
 's2_total_time': [('    records = '
                    'timeRecords[CourseId];                                                                   \\\n',
                    '    records = '
                    'timeRecords[CourseId];                                                                   \\\n'
                    '    time = '
                    'ctx->curTotalTimeMs;                                                                        \\\n'),
                   ('        if (ctx->curTotalTimeMs < records[j].timeMs) '
                    '{                                                 \\\n',
                    '        if (time < records[j].timeMs) '
                    '{                                                                \\\n'),
                   ('            rec->timeMs = '
                    'ctx->curTotalTimeMs;                                                         \\\n',
                    '            rec->timeMs = '
                    'time;                                                                        \\\n')],
 's2_pp_ctx_first': [('        for (i = 0; i < NumCharactersInRace; i++) {\n'
                      '            RaceContexts[i].time += 1.0f / 30;\n'
                      '            UpdatePlayerCoursePosition(i);\n'
                      '            UpdatePlayerRaceProgress(i);\n'
                      '        }\n',
                      '        for (i = 0, ctx = RaceContexts; i < NumCharactersInRace; ctx++, i++) {\n'
                      '            ctx->time += 1.0f / 30;\n'
                      '            UpdatePlayerCoursePosition(i);\n'
                      '            UpdatePlayerRaceProgress(i);\n'
                      '        }\n')],
 's2_pp_body_end': [('        for (i = 0; i < NumCharactersInRace; i++) {\n'
                     '            RaceContexts[i].time += 1.0f / 30;\n'
                     '            UpdatePlayerCoursePosition(i);\n'
                     '            UpdatePlayerRaceProgress(i);\n'
                     '        }\n',
                     '        ctx = RaceContexts;\n'
                     '        for (i = 0; i < NumCharactersInRace; i++) {\n'
                     '            ctx->time += 1.0f / 30;\n'
                     '            UpdatePlayerCoursePosition(i);\n'
                     '            UpdatePlayerRaceProgress(i);\n'
                     '            ctx++;\n'
                     '        }\n')],
 's2_fl_pp': [('            for (i = 0; i < NumCharactersInRace; i++) {\n'
               '                if (RaceContexts[i].raceFinished == 0 && RaceContexts[i].retireStatus == 0) {\n'
               '                    RaceContexts[i].rankScoreMaybe = RaceContexts[i].buoyLapProgress;\n'
               '                }\n'
               '            }\n',
               '            for (i = 0, ctx = RaceContexts; i < NumCharactersInRace; ctx++, i++) {\n'
               '                if (ctx->raceFinished == 0 && ctx->retireStatus == 0) {\n'
               '                    ctx->rankScoreMaybe = ctx->buoyLapProgress;\n'
               '                }\n'
               '            }\n')],
 's2_rival_ptr': [('    s16 racer;\n', '    s16 racer;\n    RaceContext* rival;\n'),
                  ('                for (j = 0; j < NumCharactersInRace; j++) {\n'
                   '                    if (ctx->rank - 1 == RaceContexts[j].rank) {\n'
                   '                        break;\n'
                   '                    }\n'
                   '                }\n'
                   '                DEBUG_PRINT("rival %d\\n", (int)j);\n'
                   '                rivalTime = RaceContexts[j].lapCheckpointTimes[ctx->currentLap - '
                   '2].timesMs[ctx->nextStuntModeCheckpoint];\n',
                   '                for (j = 0; j < NumCharactersInRace; j++) {\n'
                   '                    if (ctx->rank - 1 == RaceContexts[j].rank) {\n'
                   '                        break;\n'
                   '                    }\n'
                   '                }\n'
                   '                rival = &RaceContexts[j];\n'
                   '                rivalTime = rival->lapCheckpointTimes[ctx->currentLap - '
                   '2].timesMs[ctx->nextStuntModeCheckpoint];\n')],
 's2_rival_ptr_print': [('    s16 racer;\n', '    s16 racer;\n    RaceContext* rival;\n'),
                        ('                for (j = 0; j < NumCharactersInRace; j++) {\n'
                         '                    if (ctx->rank - 1 == RaceContexts[j].rank) {\n'
                         '                        break;\n'
                         '                    }\n'
                         '                }\n'
                         '                DEBUG_PRINT("rival %d\\n", (int)j);\n'
                         '                rivalTime = RaceContexts[j].lapCheckpointTimes[ctx->currentLap - '
                         '2].timesMs[ctx->nextStuntModeCheckpoint];\n',
                         '                for (j = 0; j < NumCharactersInRace; j++) {\n'
                         '                    if (ctx->rank - 1 == RaceContexts[j].rank) {\n'
                         '                        break;\n'
                         '                    }\n'
                         '                }\n'
                         '                rival = &RaceContexts[j];\n'
                         '                DEBUG_PRINT("rival %d\\n", (int)j);\n'
                         '                rivalTime = rival->lapCheckpointTimes[ctx->currentLap - '
                         '2].timesMs[ctx->nextStuntModeCheckpoint];\n')],
 's2_for_cond': [('                for (j = 0; j < NumCharactersInRace; j++) {\n'
                  '                    if (ctx->rank - 1 == RaceContexts[j].rank) {\n'
                  '                        break;\n'
                  '                    }\n'
                  '                }\n'
                  '                DEBUG_PRINT("rival %d\\n", (int)j);\n'
                  '                rivalTime = RaceContexts[j].lapCheckpointTimes[ctx->currentLap - '
                  '2].timesMs[ctx->nextStuntModeCheckpoint];\n',
                  '                for (j = 0; j < NumCharactersInRace && ctx->rank - 1 != RaceContexts[j].rank; j++) '
                  '{\n'
                  '                }\n'
                  '                rivalTime = RaceContexts[j].lapCheckpointTimes[ctx->currentLap - '
                  '2].timesMs[ctx->nextStuntModeCheckpoint];\n')],
 's2_for_cond_ne': [('                for (j = 0; j < NumCharactersInRace; j++) {\n'
                     '                    if (ctx->rank - 1 == RaceContexts[j].rank) {\n'
                     '                        break;\n'
                     '                    }\n'
                     '                }\n'
                     '                DEBUG_PRINT("rival %d\\n", (int)j);\n'
                     '                rivalTime = RaceContexts[j].lapCheckpointTimes[ctx->currentLap - '
                     '2].timesMs[ctx->nextStuntModeCheckpoint];\n',
                     '                for (j = 0; j < NumCharactersInRace; j++) {\n'
                     '                    if (RaceContexts[j].rank == ctx->rank - 1) {\n'
                     '                        break;\n'
                     '                    }\n'
                     '                }\n'
                     '                rivalTime = RaceContexts[j].lapCheckpointTimes[ctx->currentLap - '
                     '2].timesMs[ctx->nextStuntModeCheckpoint];\n')],
 's2_print_rank': [('                for (j = 0; j < NumCharactersInRace; j++) {\n'
                    '                    if (ctx->rank - 1 == RaceContexts[j].rank) {\n'
                    '                        break;\n'
                    '                    }\n'
                    '                }\n'
                    '                DEBUG_PRINT("rival %d\\n", (int)j);\n'
                    '                rivalTime = RaceContexts[j].lapCheckpointTimes[ctx->currentLap - '
                    '2].timesMs[ctx->nextStuntModeCheckpoint];\n',
                    '                for (j = 0; j < NumCharactersInRace; j++) {\n'
                    '                    if (ctx->rank - 1 == RaceContexts[j].rank) {\n'
                    '                        break;\n'
                    '                    }\n'
                    '                }\n'
                    '                DEBUG_PRINT("rival %d rank %d\\n", (int)j, (int)RaceContexts[j].rank);\n'
                    '                rivalTime = RaceContexts[j].lapCheckpointTimes[ctx->currentLap - '
                    '2].timesMs[ctx->nextStuntModeCheckpoint];\n')],
 's2_r0arrow_all': [('    rank0 = RaceContexts[0].rank;\n', '    rank0 = RaceContexts->rank;\n'),
                    ('            if (rank0 > RaceContexts[0].rank) {\n',
                     '            if (rank0 > RaceContexts->rank) {\n'),
                    ('            } else if (rank0 < RaceContexts[0].rank) {\n',
                     '            } else if (rank0 < RaceContexts->rank) {\n'),
                    ('RaceContexts[0].rankDelta = 1;', 'RaceContexts->rankDelta = 1;'),
                    ('RaceContexts[0].rankDelta = 2;', 'RaceContexts->rankDelta = 2;'),
                    ('RaceContexts[0].rankDelta = 0;', 'RaceContexts->rankDelta = 0;')],
 's2_keepSP_arrcond_ctxbody': [('                if (RaceContexts[i].raceFinished == 0 && RaceContexts[i].retireStatus '
                                '== 0) {\n'
                                '                    RaceContexts[i].rankScoreMaybe = '
                                'RaceContexts[i].buoyLapProgress;\n'
                                '                }\n'
                                '            }\n',
                                '                if (RaceContexts[i].raceFinished == 0 && RaceContexts[i].retireStatus '
                                '== 0) {\n'
                                '                    ctx = &RaceContexts[i];\n'
                                '                    ctx->rankScoreMaybe = ctx->buoyLapProgress;\n'
                                '                }\n'
                                '            }\n')],
 's2_keepSP_ctx_printinbody': [('                if (RaceContexts[i].raceFinished == 0 && RaceContexts[i].retireStatus '
                                '== 0) {\n'
                                '                    RaceContexts[i].rankScoreMaybe = '
                                'RaceContexts[i].buoyLapProgress;\n'
                                '                }\n'
                                '            }\n',
                                '                ctx = &RaceContexts[i];\n'
                                '                if (ctx->raceFinished == 0 && ctx->retireStatus == 0) {\n'
                                '                    ctx->rankScoreMaybe = ctx->buoyLapProgress;\n'
                                '                    DEBUG_PRINT("racer %d score %f\\n", i, ctx->rankScoreMaybe);\n'
                                '                }\n'
                                '            }\n')],
 's2_noSP_ctx_printinbody': [('                DEBUG_PRINT("racer %d score %f\\n", i, '
                              'RaceContexts[i].rankScoreMaybe);\n',
                              ''),
                             ('                if (RaceContexts[i].raceFinished == 0 && RaceContexts[i].retireStatus '
                              '== 0) {\n'
                              '                    RaceContexts[i].rankScoreMaybe = RaceContexts[i].buoyLapProgress;\n'
                              '                }\n'
                              '            }\n',
                              '                ctx = &RaceContexts[i];\n'
                              '                if (ctx->raceFinished == 0 && ctx->retireStatus == 0) {\n'
                              '                    ctx->rankScoreMaybe = ctx->buoyLapProgress;\n'
                              '                    DEBUG_PRINT("racer %d score %f\\n", i, ctx->rankScoreMaybe);\n'
                              '                }\n'
                              '            }\n')],
 's2_noscore_747_u8': [('                DEBUG_PRINT("racer %d score %f\\n", i, RaceContexts[i].rankScoreMaybe);\n',
                        ''),
                       ('    } else {\n'
                        '        for (i = 0; i < NumCharactersInRace; i++) {\n'
                        '            RaceContexts[i].time',
                        '    } else {\n'
                        '        DEBUG_PRINT("x %d\\n", (u8)RaceContexts);\n'
                        '        for (i = 0; i < NumCharactersInRace; i++) {\n'
                        '            RaceContexts[i].time')],
 's2_noscore_778_u8': [('                DEBUG_PRINT("racer %d score %f\\n", i, RaceContexts[i].rankScoreMaybe);\n',
                        ''),
                       ('        if (IsStuntMode == 0) {\n'
                        '            for (i = 0; i < NumCharactersInRace; i++) {\n'
                        '                if (RaceContexts[i].raceFinished == 0',
                        '        if (IsStuntMode == 0) {\n'
                        '            DEBUG_PRINT("x %d\\n", (u8)RaceContexts);\n'
                        '            for (i = 0; i < NumCharactersInRace; i++) {\n'
                        '                if (RaceContexts[i].raceFinished == 0')],
 's2_noscore_747_s32ne0': [('                DEBUG_PRINT("racer %d score %f\\n", i, RaceContexts[i].rankScoreMaybe);\n',
                            ''),
                           ('    } else {\n'
                            '        for (i = 0; i < NumCharactersInRace; i++) {\n'
                            '            RaceContexts[i].time',
                            '    } else {\n'
                            '        DEBUG_PRINT("x %d\\n", RaceContexts != 0);\n'
                            '        for (i = 0; i < NumCharactersInRace; i++) {\n'
                            '            RaceContexts[i].time')],
 's2_noscore_778_s32div2': [('                DEBUG_PRINT("racer %d score %f\\n", i, '
                             'RaceContexts[i].rankScoreMaybe);\n',
                             ''),
                            ('        if (IsStuntMode == 0) {\n'
                             '            for (i = 0; i < NumCharactersInRace; i++) {\n'
                             '                if (RaceContexts[i].raceFinished == 0',
                             '        if (IsStuntMode == 0) {\n'
                             '            DEBUG_PRINT("x %d\\n", (s32)RaceContexts / 2);\n'
                             '            for (i = 0; i < NumCharactersInRace; i++) {\n'
                             '                if (RaceContexts[i].raceFinished == 0')]}

TRIED = {'block': "2026-12-04: 232/7 against the source's 232/7; seeded from an earlier agent's scratch file",
 's16': "2026-12-04: 232/8 against the source's 232/7; seeded from an earlier agent's scratch file",
 'allDone': "2026-12-04: 232/8 against the source's 232/7; seeded from an earlier agent's scratch file",
 'time': "2026-12-04: 232/7 against the source's 232/7; seeded from an earlier agent's scratch file",
 'first': "2026-12-04: 229/7 against the source's 232/7; seeded from an earlier agent's scratch file",
 'assign_inside': "2026-12-05: 232/7 against the source's 232/7",
 'both_global': "2026-12-05: 232/10 against the source's 232/7",
 'cond_direct': "2026-12-05: 232/7 against the source's 232/7",
 'cond_global': "2026-12-05: 200/19 against the source's 232/7",
 'ctx_first': "2026-12-05: 232/7 against the source's 232/7",
 'finalized_last': "2026-12-05: 234/14 against the source's 232/7",
 'flags_first': "2026-12-05: 238/28 against the source's 232/7",
 'flags_swap': "2026-12-05: 232/13 against the source's 232/7",
 'lap_global': "2026-12-05: 197/16 against the source's 232/7",
 'no_records_lap': "2026-12-05: 250/25 against the source's 232/7",
 'rec_lap': "2026-12-05: 232/7 against the source's 232/7",
 'stunt_rec_direct': "2026-12-05: 240/18 against the source's 232/7",
 'stunt_rec_plus': "2026-12-05: 240/18 against the source's 232/7",
 'stunt_records_row': "2026-12-05: 240/18 against the source's 232/7",
 'stunt_records_row_plus': "2026-12-05: 240/18 against the source's 232/7",
 'weather_first': "2026-12-05: 235/25 against the source's 232/7",
 'time_expand': "2026-12-07: 233/7 against the source's 232/7",
 'hoist_hard': "2026-12-07: 245/16 against the source's 232/7; fakematch",
 'hoist_hard_t': "2026-12-07: 246/16 against the source's 232/7; fakematch",
 'print_diff': "2026-12-07: 604/6 against the source's 232/7",
 'print_end': "2026-12-07: 604/6 against the source's 232/7",
 'print_end_only': "2026-12-07: 239/14 against the source's 232/7",
 'print_start': "2026-12-07: 232/7 against the source's 232/7",
 'print_us': "2026-12-07: 629/27 against the source's 232/7",
 'split_delta_from_ctx': "2026-12-07: 204/9 against the source's 232/7",
 'split_delta_frames_from_ctx': "2026-12-07: 235/11 against the source's 232/7",
 'split_frames_from_ctx': "2026-12-07: 200/9 against the source's 232/7",
 'print_old_lap': "2026-12-07: 232/7 against the source's 232/7",
 'print_lap_ptr': "2026-12-07: 232/7 against the source's 232/7",
 'print_new_lap': "2026-12-07: 232/7 against the source's 232/7",
 'notif_i': "2026-12-10: 145/7 against the source's 135/7; 2026-12-10",
 'notif_counter_first': "2026-12-10: 145/7 against the source's 135/7; 2026-12-10",
 'stunt_player_i': "2026-12-10: 181/7 against the source's 135/7; 2026-12-10",
 'split_i': "2026-12-10: 169/7 against the source's 135/7; 2026-12-10",
 'all_done_first': "2026-12-10: 142/7 against the source's 135/7; 2026-12-10",
 'all_i': "2026-12-10: 225/7 against the source's 135/7; 2026-12-10",
 'helper_done': "2026-12-10: 179/20 against the source's 135/7; 2026-12-10",
 'helper_return': "2026-12-10: 607/445 against the source's 135/7; 2026-12-10",
 'helper_done_inline': "2026-12-10: 179/20 against the source's 135/7; 2026-12-10",
 'inl_ctx': "2026-12-10: 218/9 against the source's 135/7; 2026-12-10",
 'inl_noctx': "2026-12-10: 197/25 against the source's 135/7; 2026-12-10",
 'inl_arr': "2026-12-10: 218/9 against the source's 135/7; 2026-12-10",
 'A': "2026-12-10: 135/7 against the source's 135/7; 2026-12-10",
 'B': "2026-12-10: 135/7 against the source's 135/7; 2026-12-10",
 'rec:lap': "2026-12-10: 144/16 against the source's 135/7; 2026-12-10",
 'rec:time': "2026-12-10: 144/16 against the source's 135/7; 2026-12-10",
 'rec:lap+time': "2026-12-10: 144/16 against the source's 135/7; 2026-12-10",
 'record:lap': "2026-12-10: 144/16 against the source's 135/7; 2026-12-10",
 'record:time': "2026-12-10: 144/16 against the source's 135/7; 2026-12-10",
 'record:lap+time': "2026-12-10: 144/16 against the source's 135/7; 2026-12-10",
 'lvl3': "2026-12-10: 174/7 against the source's 135/7; 2026-12-10",
 'lvl2': "2026-12-10: 1561/950 against the source's 135/7; 2026-12-10",
 'lvl1': "2026-12-10: 1811/1231 against the source's 135/7; 2026-12-10",
 'nocse': "2026-12-10: 415/72 against the source's 135/7; 2026-12-10",
 'noprop': "2026-12-10: 777/231 against the source's 135/7; 2026-12-10",
 'nolife': "2026-12-10: 456/11 against the source's 135/7; 2026-12-10",
 'noinv': "2026-12-10: 377/16 against the source's 135/7; 2026-12-10",
 'nosr': "2026-12-10: 848/398 against the source's 135/7; 2026-12-10",
 'nodeadasg': "2026-12-10: 144/16 against the source's 135/7; 2026-12-10",
 'nodeadcode': "2026-12-10: 135/7 against the source's 135/7; 2026-12-10",
 'nounroll': "2026-12-10: 511/353 against the source's 135/7; 2026-12-10",
 'nopeep': "2026-12-10: 838/677 against the source's 135/7; 2026-12-10",
 'nosched': "2026-12-10: 571/330 against the source's 135/7; 2026-12-10",
 'optspeed': "2026-12-10: 135/7 against the source's 135/7; 2026-12-10",
 'optsize': "2026-12-10: 1454/796 against the source's 135/7; 2026-12-10",
 'c0B': "2026-12-10: 135/7 against the source's 135/7; 2026-12-10",
 'c0C': "2026-12-10: 135/7 against the source's 135/7; 2026-12-10",
 'c0D': "2026-12-10: 135/7 against the source's 135/7; 2026-12-10",
 'c0F': "2026-12-10: 139/7 against the source's 135/7; 2026-12-10",
 'c0K': "2026-12-10: 149/18 against the source's 135/7; 2026-12-10",
 'c0L': "2026-12-10: 149/18 against the source's 135/7; 2026-12-10",
 'gk0_ptr': "2026-12-10: 273/23 against the source's 135/7; 2026-12-10",
 'ann_ptr': "2026-12-10: 148/9 against the source's 135/7; 2026-12-10",
 'setrec_lap': "2026-12-11: 95/14 against the source's 86/5",
 'setrec_time': "2026-12-11: 95/14 against the source's 86/5",
 'setrec_stunt': "2026-12-11: 117/25 against the source's 86/5",
 'setrec_all': "2026-12-11: 117/25 against the source's 86/5",
 's0_records_plus': "2026-12-11: 86/5 against the source's 86/5",
 's0_records_idx': "2026-12-11: 101/16 against the source's 86/5",
 's0_rec_idx': "2026-12-11: 101/16 against the source's 86/5",
 's0_paren': "2026-12-11: 101/16 against the source's 86/5",
 's0_records_rec0': "2026-12-11: 86/5 against the source's 86/5",
 's0_rec_then_records': "2026-12-11: 100/16 against the source's 86/5",
 's0_records_rec_eq': "2026-12-11: 86/5 against the source's 86/5",
 's0_rec_pp': "2026-12-11: 86/5 against the source's 86/5",
 's0_cast': "2026-12-11: 100/16 against the source's 86/5",
 's0_cast2': "2026-12-11: 100/16 against the source's 86/5",
 's0_records_rec_copy': "2026-12-11: 86/5 against the source's 86/5",
 's0_rec_records_copy': "2026-12-11: 86/5 against the source's 86/5",
 's0_ctx_style': "2026-12-11: 100/16 against the source's 86/5",
 'r_ctx': "2026-12-11: 86/5 against the source's 86/5",
 'r_ctx_first_rank_last': "2026-12-11: 96/8 against the source's 86/5",
 'r_scores_first': "2026-12-11: 94/9 against the source's 86/5",
 'r_ternary': "2026-12-11: 351/215 against the source's 86/5",
 'r_retire_first': "2026-12-11: 286/214 against the source's 86/5",
 'r_racer': "2026-12-11: 120/5 against the source's 86/5",
 'r_player': "2026-12-11: 86/5 against the source's 86/5",
 'r_j': "2026-12-11: 86/5 against the source's 86/5",
 'r_ctxpp': "2026-12-11: 130/9 against the source's 86/5",
 'r_ctxpp_comma': "2026-12-11: 130/9 against the source's 86/5",
 'h779_score_f': "2026-12-11: 93/5 against the source's 86/5",
 'h779_rank_after': "2026-12-11: 93/5 against the source's 86/5",
 'race_rank_True': "2026-12-11: 93/5 against the source's 86/5",
 'race_score_True': "2026-12-11: 93/5 against the source's 86/5",
 'sort_print_rankorder_j': "2026-12-11: 105/6 against the source's 86/5",
 'vs_time_print': "2026-12-16: 10/2 against the source's 8/0",
 'vs_time_print_no_score_print': "2026-12-16: 2/2 against the source's 8/0",
 'rival_print_plain_j': "2026-12-16: 89/5 against the source's 8/0",
 'first_loop_ctx': "2026-12-16: 1/1 against the source's 8/0",
 'first_loop_swap': "2026-12-16: 8/2 against the source's 8/0",
 'first_loop_nested': "2026-12-16: 8/0 against the source's 8/0",
 'addr_carry_race_branch': "2026-12-16: 0/0 against the source's 8/0; fakematch",
 's2_race_loop_ctx': "2026-12-16: 8/0 against the source's 8/0",
 's2_race_loop_ctxpp': "2026-12-16: 17/2 against the source's 8/0",
 's2_cond_ctx': "2026-12-16: 11/3 against the source's 8/0",
 's2_cond_ctx+first': "2026-12-16: 4/4 against the source's 8/0",
 's2_rb_ctx_index': "2026-12-16: 8/0 against the source's 8/0",
 's2_fl_ctx_index': "2026-12-16: 83/6 against the source's 8/0",
 's2_lap_time': "2026-12-16: 133/5 against the source's 8/0",
 's2_total_time': "2026-12-16: 50/24 against the source's 8/0",
 's2_pp_ctx_first': "2026-12-16: 17/0 against the source's 8/0",
 's2_pp_body_end': "2026-12-16: 17/0 against the source's 8/0",
 's2_fl_pp': "2026-12-16: 91/6 against the source's 8/0",
 's2_rival_ptr': "2026-12-16: 91/7 against the source's 8/0",
 's2_rival_ptr_print': "2026-12-16: 10/2 against the source's 8/0",
 's2_for_cond': "2026-12-16: 100/16 against the source's 8/0",
 's2_for_cond_ne': "2026-12-16: 89/5 against the source's 8/0",
 's2_print_rank': "2026-12-16: 13/3 against the source's 8/0",
 's2_r0arrow_all': "2026-12-16: 8/0 against the source's 8/0",
 's2_keepSP_arrcond_ctxbody': "2026-12-16: 1/1 against the source's 8/0",
 's2_keepSP_ctx_printinbody': "2026-12-16: 1/1 against the source's 8/0",
 's2_noSP_ctx_printinbody': "2026-12-16: 83/6 against the source's 8/0",
 's2_noscore_747_u8': "2026-12-16: 0/0 against the source's 8/0; fakematch",
 's2_noscore_778_u8': "2026-12-16: 0/0 against the source's 8/0; fakematch",
 's2_noscore_747_s32ne0': "2026-12-16: 0/0 against the source's 8/0; fakematch",
 's2_noscore_778_s32div2': "2026-12-16: 0/0 against the source's 8/0; fakematch"}
