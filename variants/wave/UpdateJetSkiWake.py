# Spellings tried on wave:UpdateJetSkiWake, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'sep_stmts': [('            d->height = c->height = b->height = a->height = 0;\n'
                '            d->velocity = c->velocity = b->velocity = a->velocity = 0;\n'
                '        }\n'
                '        for (j = 0; j < 128; j++) {\n'
                '            cur = &JetSkiWakeArray.cells[WAKE_CELL(x0 + j, z0 - 1)];',
                '            a->height = 0;\n'
                '            b->height = 0;\n'
                '            c->height = 0;\n'
                '            d->height = 0;\n'
                '            a->velocity = 0;\n'
                '            b->velocity = 0;\n'
                '            c->velocity = 0;\n'
                '            d->velocity = 0;\n'
                '        }\n'
                '        for (j = 0; j < 128; j++) {\n'
                '            cur = &JetSkiWakeArray.cells[WAKE_CELL(x0 + j, z0 - 1)];')],
 'chain_one': [('            d->height = c->height = b->height = a->height = 0;\n'
                '            d->velocity = c->velocity = b->velocity = a->velocity = 0;\n'
                '        }\n'
                '        for (j = 0; j < 128; j++) {\n'
                '            cur = &JetSkiWakeArray.cells[WAKE_CELL(x0 + j, z0 - 1)];',
                '            d->velocity = c->velocity = b->velocity = a->velocity = d->height = c->height = b->height '
                '= a->height = 0;\n'
                '        }\n'
                '        for (j = 0; j < 128; j++) {\n'
                '            cur = &JetSkiWakeArray.cells[WAKE_CELL(x0 + j, z0 - 1)];')],
 'x0_first': [('        x0 = ((JetSkiWakeArray.state.wakeX[0] >> 5) - 64) & 0xFF;\n'
               '        z0 = ((JetSkiWakeArray.state.wakeZ[0] >> 5) - 64) & 0xFF;',
               '        z0 = ((JetSkiWakeArray.state.wakeZ[0] >> 5) - 64) & 0xFF;\n'
               '        x0 = ((JetSkiWakeArray.state.wakeX[0] >> 5) - 64) & 0xFF;')],
 'abdc': [('            c = &JetSkiWakeArray.cells[WAKE_CELL(x0 + k, z0 + 128)];\n'
           '            d = &JetSkiWakeArray.cells[WAKE_CELL(x0 + k, z0 - 1)];\n'
           '            d->height = c->height',
           '            d = &JetSkiWakeArray.cells[WAKE_CELL(x0 + k, z0 - 1)];\n'
           '            c = &JetSkiWakeArray.cells[WAKE_CELL(x0 + k, z0 + 128)];\n'
           '            d->height = c->height')],
 'dot*1000': [('            turn = 999.0f - 1000.0f * dot;\n', '            turn = 999.0f - dot * 1000.0f;\n')],
 'turn before prev': [('            JetSkiWakeArray.state.prevForward[i].x = JetSkis[i].forwardDir.x;\n'
                       '            JetSkiWakeArray.state.prevForward[i].y = JetSkis[i].forwardDir.y;\n'
                       '            JetSkiWakeArray.state.prevForward[i].z = JetSkis[i].forwardDir.z;\n'
                       '            turn = 999.0f - 1000.0f * dot;\n',
                       '            turn = 999.0f - 1000.0f * dot;\n'
                       '            JetSkiWakeArray.state.prevForward[i].x = JetSkis[i].forwardDir.x;\n'
                       '            JetSkiWakeArray.state.prevForward[i].y = JetSkis[i].forwardDir.y;\n'
                       '            JetSkiWakeArray.state.prevForward[i].z = JetSkis[i].forwardDir.z;\n')],
 'turn before z': [('            JetSkiWakeArray.state.prevForward[i].x = JetSkis[i].forwardDir.x;\n'
                    '            JetSkiWakeArray.state.prevForward[i].y = JetSkis[i].forwardDir.y;\n'
                    '            JetSkiWakeArray.state.prevForward[i].z = JetSkis[i].forwardDir.z;\n'
                    '            turn = 999.0f - 1000.0f * dot;\n',
                    '            JetSkiWakeArray.state.prevForward[i].x = JetSkis[i].forwardDir.x;\n'
                    '            JetSkiWakeArray.state.prevForward[i].y = JetSkis[i].forwardDir.y;\n'
                    '            turn = 999.0f - 1000.0f * dot;\n'
                    '            JetSkiWakeArray.state.prevForward[i].z = JetSkis[i].forwardDir.z;\n')],
 '-(1000*dot - 999)': [('            turn = 999.0f - 1000.0f * dot;\n',
                        '            turn = -(1000.0f * dot - 999.0f);\n')],
 'no parity var': [('    parity = FrameCounterMaybe & 1;\n', ''),
                   ('parity == 0) {', '(FrameCounterMaybe & 1) == 0) {'),
                   ('parity == 1) {', '(FrameCounterMaybe & 1) == 1) {')],
 'parity in loop': [('    parity = FrameCounterMaybe & 1;\n', ''),
                    ('    for (i = 0; i < NumHumanPlayers; i++) {\n        if (NumHumanPlayers < 4 || parity == 0) {',
                     '    for (i = 0; i < NumHumanPlayers; i++) {\n'
                     '        parity = FrameCounterMaybe & 1;\n'
                     '        if (NumHumanPlayers < 4 || parity == 0) {')],
 'grid_after_wet': [('        grid = JetSkiWakeArray.cells;\n'
                     '        if (!JetSkis[i].isWet) {\n'
                     '            continue;\n'
                     '        }\n',
                     '        if (!JetSkis[i].isWet) {\n'
                     '            continue;\n'
                     '        }\n'
                     '        grid = JetSkiWakeArray.cells;\n')],
 'grid_in_shared': [('        grid = JetSkiWakeArray.cells;\n'
                     '        if (!JetSkis[i].isWet) {\n'
                     '            continue;\n'
                     '        }\n',
                     '        if (!JetSkis[i].isWet) {\n            continue;\n        }\n'),
                    ('            intensity = 0;\n',
                     '            intensity = 0;\n            grid = JetSkiWakeArray.cells;\n')],
 'grid_in_shared_first': [('        grid = JetSkiWakeArray.cells;\n'
                           '        if (!JetSkis[i].isWet) {\n'
                           '            continue;\n'
                           '        }\n',
                           '        if (!JetSkis[i].isWet) {\n            continue;\n        }\n'),
                          ('                continue;\n            }\n            intensity = 0;',
                           '                continue;\n'
                           '            }\n'
                           '            grid = JetSkiWakeArray.cells;\n'
                           '            intensity = 0;')],
 'second border loop indexed like the first': [('        for (k = -1; k < 129; k++) {\n'
                                                '            a = &JetSkiWakeArray.cells[WAKE_CELL(x0 + 128, z0 + k)];\n'
                                                '            b = &JetSkiWakeArray.cells[WAKE_CELL(x0 - 1, z0 + k)];\n'
                                                '            c = &JetSkiWakeArray.cells[WAKE_CELL(x0 + k, z0 + 128)];\n'
                                                '            d = &JetSkiWakeArray.cells[WAKE_CELL(x0 + k, z0 - 1)];\n'
                                                '            d->height = c->height = b->height = a->height = 0;\n'
                                                '            d->velocity = c->velocity = b->velocity = a->velocity = '
                                                '0;\n'
                                                '        }\n',
                                                '        for (k = -1; k < 129; k++) {\n'
                                                '            JetSkiWakeArray.cells[WAKE_CELL(x0 + 128, z0 + k)].height '
                                                '= 0;\n'
                                                '            JetSkiWakeArray.cells[WAKE_CELL(x0 - 1, z0 + k)].height = '
                                                '0;\n'
                                                '            JetSkiWakeArray.cells[WAKE_CELL(x0 + k, z0 + 128)].height '
                                                '= 0;\n'
                                                '            JetSkiWakeArray.cells[WAKE_CELL(x0 + k, z0 - 1)].height = '
                                                '0;\n'
                                                '            JetSkiWakeArray.cells[WAKE_CELL(x0 + 128, z0 + '
                                                'k)].velocity = 0;\n'
                                                '            JetSkiWakeArray.cells[WAKE_CELL(x0 - 1, z0 + k)].velocity '
                                                '= 0;\n'
                                                '            JetSkiWakeArray.cells[WAKE_CELL(x0 + k, z0 + '
                                                '128)].velocity = 0;\n'
                                                '            JetSkiWakeArray.cells[WAKE_CELL(x0 + k, z0 - 1)].velocity '
                                                '= 0;\n'
                                                '        }\n')],
 'second border loop pointers in order bacd': [('        for (k = -1; k < 129; k++) {\n'
                                                '            a = &JetSkiWakeArray.cells[WAKE_CELL(x0 + 128, z0 + k)];\n'
                                                '            b = &JetSkiWakeArray.cells[WAKE_CELL(x0 - 1, z0 + k)];\n'
                                                '            c = &JetSkiWakeArray.cells[WAKE_CELL(x0 + k, z0 + 128)];\n'
                                                '            d = &JetSkiWakeArray.cells[WAKE_CELL(x0 + k, z0 - 1)];\n'
                                                '            d->height = c->height = b->height = a->height = 0;\n'
                                                '            d->velocity = c->velocity = b->velocity = a->velocity = '
                                                '0;\n'
                                                '        }\n',
                                                '        for (k = -1; k < 129; k++) {\n'
                                                '            b = &JetSkiWakeArray.cells[WAKE_CELL(x0 - 1, z0 + k)];\n'
                                                '            a = &JetSkiWakeArray.cells[WAKE_CELL(x0 + 128, z0 + k)];\n'
                                                '            c = &JetSkiWakeArray.cells[WAKE_CELL(x0 + k, z0 + 128)];\n'
                                                '            d = &JetSkiWakeArray.cells[WAKE_CELL(x0 + k, z0 - 1)];\n'
                                                '            d->height = c->height = b->height = a->height = 0;\n'
                                                '            d->velocity = c->velocity = b->velocity = a->velocity = '
                                                '0;\n'
                                                '        }\n')],
 'second border loop pointers in order bcad': [('        for (k = -1; k < 129; k++) {\n'
                                                '            a = &JetSkiWakeArray.cells[WAKE_CELL(x0 + 128, z0 + k)];\n'
                                                '            b = &JetSkiWakeArray.cells[WAKE_CELL(x0 - 1, z0 + k)];\n'
                                                '            c = &JetSkiWakeArray.cells[WAKE_CELL(x0 + k, z0 + 128)];\n'
                                                '            d = &JetSkiWakeArray.cells[WAKE_CELL(x0 + k, z0 - 1)];\n'
                                                '            d->height = c->height = b->height = a->height = 0;\n'
                                                '            d->velocity = c->velocity = b->velocity = a->velocity = '
                                                '0;\n'
                                                '        }\n',
                                                '        for (k = -1; k < 129; k++) {\n'
                                                '            b = &JetSkiWakeArray.cells[WAKE_CELL(x0 - 1, z0 + k)];\n'
                                                '            c = &JetSkiWakeArray.cells[WAKE_CELL(x0 + k, z0 + 128)];\n'
                                                '            a = &JetSkiWakeArray.cells[WAKE_CELL(x0 + 128, z0 + k)];\n'
                                                '            d = &JetSkiWakeArray.cells[WAKE_CELL(x0 + k, z0 - 1)];\n'
                                                '            d->height = c->height = b->height = a->height = 0;\n'
                                                '            d->velocity = c->velocity = b->velocity = a->velocity = '
                                                '0;\n'
                                                '        }\n')],
 'second border loop pointers in order cbad': [('        for (k = -1; k < 129; k++) {\n'
                                                '            a = &JetSkiWakeArray.cells[WAKE_CELL(x0 + 128, z0 + k)];\n'
                                                '            b = &JetSkiWakeArray.cells[WAKE_CELL(x0 - 1, z0 + k)];\n'
                                                '            c = &JetSkiWakeArray.cells[WAKE_CELL(x0 + k, z0 + 128)];\n'
                                                '            d = &JetSkiWakeArray.cells[WAKE_CELL(x0 + k, z0 - 1)];\n'
                                                '            d->height = c->height = b->height = a->height = 0;\n'
                                                '            d->velocity = c->velocity = b->velocity = a->velocity = '
                                                '0;\n'
                                                '        }\n',
                                                '        for (k = -1; k < 129; k++) {\n'
                                                '            c = &JetSkiWakeArray.cells[WAKE_CELL(x0 + k, z0 + 128)];\n'
                                                '            b = &JetSkiWakeArray.cells[WAKE_CELL(x0 - 1, z0 + k)];\n'
                                                '            a = &JetSkiWakeArray.cells[WAKE_CELL(x0 + 128, z0 + k)];\n'
                                                '            d = &JetSkiWakeArray.cells[WAKE_CELL(x0 + k, z0 - 1)];\n'
                                                '            d->height = c->height = b->height = a->height = 0;\n'
                                                '            d->velocity = c->velocity = b->velocity = a->velocity = '
                                                '0;\n'
                                                '        }\n')],
 'second border loop pointers in order acbd': [('        for (k = -1; k < 129; k++) {\n'
                                                '            a = &JetSkiWakeArray.cells[WAKE_CELL(x0 + 128, z0 + k)];\n'
                                                '            b = &JetSkiWakeArray.cells[WAKE_CELL(x0 - 1, z0 + k)];\n'
                                                '            c = &JetSkiWakeArray.cells[WAKE_CELL(x0 + k, z0 + 128)];\n'
                                                '            d = &JetSkiWakeArray.cells[WAKE_CELL(x0 + k, z0 - 1)];\n'
                                                '            d->height = c->height = b->height = a->height = 0;\n'
                                                '            d->velocity = c->velocity = b->velocity = a->velocity = '
                                                '0;\n'
                                                '        }\n',
                                                '        for (k = -1; k < 129; k++) {\n'
                                                '            a = &JetSkiWakeArray.cells[WAKE_CELL(x0 + 128, z0 + k)];\n'
                                                '            c = &JetSkiWakeArray.cells[WAKE_CELL(x0 + k, z0 + 128)];\n'
                                                '            b = &JetSkiWakeArray.cells[WAKE_CELL(x0 - 1, z0 + k)];\n'
                                                '            d = &JetSkiWakeArray.cells[WAKE_CELL(x0 + k, z0 - 1)];\n'
                                                '            d->height = c->height = b->height = a->height = 0;\n'
                                                '            d->velocity = c->velocity = b->velocity = a->velocity = '
                                                '0;\n'
                                                '        }\n')],
 'second border loop with its own pair': [('        for (j = 0; j < 128; j++) {\n'
                                           '            cur = &JetSkiWakeArray.cells[WAKE_CELL(x0 - 1, z0 + j)];\n'
                                           '            for (i = 0; i <= 128; i++) {\n'
                                           '                prev = cur;\n'
                                           '                cur = &JetSkiWakeArray.cells[WAKE_CELL(x0 + i, z0 + j)];\n'
                                           '                COUPLE_WAVE_CELLS(prev, cur, '
                                           'JetSkiWakeArray.state.diffShift, JetSkiWakeArray.state.sumShift);\n',
                                           '        for (j = 0; j < 128; j++) {\n'
                                           '            cur2 = &JetSkiWakeArray.cells[WAKE_CELL(x0 - 1, z0 + j)];\n'
                                           '            for (i = 0; i <= 128; i++) {\n'
                                           '                prev2 = cur2;\n'
                                           '                cur2 = &JetSkiWakeArray.cells[WAKE_CELL(x0 + i, z0 + j)];\n'
                                           '                COUPLE_WAVE_CELLS(prev2, cur2, '
                                           'JetSkiWakeArray.state.diffShift, JetSkiWakeArray.state.sumShift);\n'),
                                          ('    WaveCell* next;\n',
                                           '    WaveCell* next;\n    WaveCell* prev2;\n    WaveCell* cur2;\n')],
 '4-player column loop counters by axis': [('                here = &JetSkiWakeArray.state.grid[i][line];\n'
                                            '                next = here + JetSkiWakeArray.state.gridSize;\n'
                                            '                for (j = 1; j < JetSkiWakeArray.state.gridSize; j++) {\n'
                                            '                    COUPLE_WAVE_CELLS(here, next, '
                                            'JetSkiWakeArray.state.diffShift, JetSkiWakeArray.state.sumShift);\n'
                                            '                    here = next;\n'
                                            '                    next += JetSkiWakeArray.state.gridSize;\n',
                                            '                here = &JetSkiWakeArray.state.grid[i][line];\n'
                                            '                next = here + JetSkiWakeArray.state.gridSize;\n'
                                            '                for (z = 1; z < JetSkiWakeArray.state.gridSize; z++) {\n'
                                            '                    COUPLE_WAVE_CELLS(here, next, '
                                            'JetSkiWakeArray.state.diffShift, JetSkiWakeArray.state.sumShift);\n'
                                            '                    here = next;\n'
                                            '                    next += JetSkiWakeArray.state.gridSize;\n')],
 'here/next declared at the top': [('    WaveCell* next;\n', ''),
                                   ('    WaveCell* here;\n', ''),
                                   ('void UpdateJetSkiWake(void) {\n',
                                    'void UpdateJetSkiWake(void) {\n    WaveCell* here;\n    WaveCell* next;\n')],
 "4-player loops share the border loops' prev/cur": [('    WaveCell* here;\n    WaveCell* next;\n', ''),
                                                     ('                here = &JetSkiWakeArray.state.grid[i][line];\n'
                                                      '                next = here + JetSkiWakeArray.state.gridSize;\n',
                                                      '                prev = &JetSkiWakeArray.state.grid[i][line];\n'
                                                      '                cur = prev + JetSkiWakeArray.state.gridSize;\n'),
                                                     ('                    COUPLE_WAVE_CELLS(here, next, '
                                                      'JetSkiWakeArray.state.diffShift, '
                                                      'JetSkiWakeArray.state.sumShift);\n'
                                                      '                    here = next;\n'
                                                      '                    next += JetSkiWakeArray.state.gridSize;\n',
                                                      '                    COUPLE_WAVE_CELLS(prev, cur, '
                                                      'JetSkiWakeArray.state.diffShift, '
                                                      'JetSkiWakeArray.state.sumShift);\n'
                                                      '                    prev = cur;\n'
                                                      '                    cur += JetSkiWakeArray.state.gridSize;\n'),
                                                     ('                next = &JetSkiWakeArray.cells[line];\n'
                                                      '                COUPLE_WAVE_CELLS(here, next, '
                                                      'JetSkiWakeArray.state.diffShift, '
                                                      'JetSkiWakeArray.state.sumShift);\n',
                                                      '                cur = &JetSkiWakeArray.cells[line];\n'
                                                      '                COUPLE_WAVE_CELLS(prev, cur, '
                                                      'JetSkiWakeArray.state.diffShift, '
                                                      'JetSkiWakeArray.state.sumShift);\n'),
                                                     ('                here = &JetSkiWakeArray.state.grid[i][line << '
                                                      'JetSkiWakeArray.state.gridSizeLog2];\n'
                                                      '                next = here + 1;\n',
                                                      '                prev = &JetSkiWakeArray.state.grid[i][line << '
                                                      'JetSkiWakeArray.state.gridSizeLog2];\n'
                                                      '                cur = prev + 1;\n'),
                                                     ('                    COUPLE_WAVE_CELLS(here, next, '
                                                      'JetSkiWakeArray.state.diffShift, '
                                                      'JetSkiWakeArray.state.sumShift);\n'
                                                      '                    here = next;\n'
                                                      '                    next++;\n',
                                                      '                    COUPLE_WAVE_CELLS(prev, cur, '
                                                      'JetSkiWakeArray.state.diffShift, '
                                                      'JetSkiWakeArray.state.sumShift);\n'
                                                      '                    prev = cur;\n'
                                                      '                    cur++;\n'),
                                                     ('                next = &JetSkiWakeArray.state.grid[i][line << '
                                                      'JetSkiWakeArray.state.gridSizeLog2];\n'
                                                      '                COUPLE_WAVE_CELLS(here, next, '
                                                      'JetSkiWakeArray.state.diffShift, '
                                                      'JetSkiWakeArray.state.sumShift);\n',
                                                      '                cur = &JetSkiWakeArray.state.grid[i][line << '
                                                      'JetSkiWakeArray.state.gridSizeLog2];\n'
                                                      '                COUPLE_WAVE_CELLS(prev, cur, '
                                                      'JetSkiWakeArray.state.diffShift, '
                                                      'JetSkiWakeArray.state.sumShift);\n')],
 'row loop with the block locals instead of the column loop': [('                COUPLE_WAVE_CELLS(prev, cur, '
                                                                'JetSkiWakeArray.state.diffShift, '
                                                                'JetSkiWakeArray.state.sumShift);\n',
                                                                '                diff = (cur->height - prev->height) '
                                                                '>> JetSkiWakeArray.state.diffShift;\n'
                                                                '                sum = (cur->height + prev->height) >> '
                                                                'JetSkiWakeArray.state.sumShift;\n'
                                                                '                prev->velocity += diff - sum;\n'
                                                                '                cur->velocity -= diff + sum;\n'),
                                                               ('                prev = cur;\n'
                                                                '                cur = '
                                                                '&JetSkiWakeArray.cells[WAKE_CELL(x0 + i, z0 + j)];\n'
                                                                '                diff = (cur->height - prev->height) '
                                                                '>> JetSkiWakeArray.state.diffShift;\n'
                                                                '                sum = (cur->height + prev->height) >> '
                                                                'JetSkiWakeArray.state.sumShift;\n'
                                                                '                prev->velocity += diff - sum;\n'
                                                                '                cur->velocity -= diff + sum;\n',
                                                                '                prev = cur;\n'
                                                                '                cur = '
                                                                '&JetSkiWakeArray.cells[WAKE_CELL(x0 + i, z0 + j)];\n'
                                                                '                COUPLE_WAVE_CELLS(prev, cur, '
                                                                'JetSkiWakeArray.state.diffShift, '
                                                                'JetSkiWakeArray.state.sumShift);\n')],
 "all six couplings with the function's diff and sum": [('                COUPLE_WAVE_CELLS(prev, cur, '
                                                         'JetSkiWakeArray.state.diffShift, '
                                                         'JetSkiWakeArray.state.sumShift);\n',
                                                         '                diff = (cur->height - prev->height) >> '
                                                         'JetSkiWakeArray.state.diffShift;\n'
                                                         '                sum = (cur->height + prev->height) >> '
                                                         'JetSkiWakeArray.state.sumShift;\n'
                                                         '                prev->velocity += diff - sum;\n'
                                                         '                cur->velocity -= diff + sum;\n')],
 '4-player column loop counts with j, not n': [('for (n = 1; n < JetSkiWakeArray.state.gridSize; n++)',
                                                'for (j = 1; j < JetSkiWakeArray.state.gridSize; j++)'),
                                               ('    s32 n;\n', '')],
 'turn as a dot local, converted before the stores': [('            turnF = 999.0f - 1000.0f * '
                                                       '(JetSkiWakeArray.state.prevForward[i].x * '
                                                       'JetSkis[i].forwardDir.x +\n'
                                                       '                                        '
                                                       'JetSkiWakeArray.state.prevForward[i].y * '
                                                       'JetSkis[i].forwardDir.y +\n'
                                                       '                                        '
                                                       'JetSkiWakeArray.state.prevForward[i].z * '
                                                       'JetSkis[i].forwardDir.z);\n'
                                                       '            JetSkiWakeArray.state.prevForward[i].x = '
                                                       'JetSkis[i].forwardDir.x;\n'
                                                       '            JetSkiWakeArray.state.prevForward[i].y = '
                                                       'JetSkis[i].forwardDir.y;\n'
                                                       '            JetSkiWakeArray.state.prevForward[i].z = '
                                                       'JetSkis[i].forwardDir.z;\n'
                                                       '            turn = turnF;\n',
                                                       '            turnF = JetSkiWakeArray.state.prevForward[i].x * '
                                                       'JetSkis[i].forwardDir.x +\n'
                                                       '                    JetSkiWakeArray.state.prevForward[i].y * '
                                                       'JetSkis[i].forwardDir.y +\n'
                                                       '                    JetSkiWakeArray.state.prevForward[i].z * '
                                                       'JetSkis[i].forwardDir.z;\n'
                                                       '            JetSkiWakeArray.state.prevForward[i].x = '
                                                       'JetSkis[i].forwardDir.x;\n'
                                                       '            JetSkiWakeArray.state.prevForward[i].y = '
                                                       'JetSkis[i].forwardDir.y;\n'
                                                       '            JetSkiWakeArray.state.prevForward[i].z = '
                                                       'JetSkis[i].forwardDir.z;\n'
                                                       '            turn = 999.0f - 1000.0f * turnF;\n')],
 'clamp in one statement': [('            turn = MAX_ZERO(turn);\n            turn = CLAMP_MAX(turn, 8);\n',
                             '            turn = CLAMP_MAX(MAX_ZERO(turn), 8);\n')],
 'intensity = intensity + ...': [('        intensity += 256.0f', '        intensity = intensity + 256.0f')],
 'three wake cells through a pointer': [('            if (grid[cell0].height < 0x1800) {\n'
                                         '                grid[cell0].height += amount;\n'
                                         '                grid[cell0].velocity = 0;\n'
                                         '            }\n'
                                         '            if (grid[cell1].height < 0x1800) {\n'
                                         '                grid[cell1].height += amount;\n'
                                         '                grid[cell1].velocity = 0;\n'
                                         '            }\n'
                                         '            if (grid[cell2].height < 0x1800) {\n'
                                         '                grid[cell2].height += amount;\n'
                                         '                grid[cell2].velocity = 0;\n'
                                         '            }\n',
                                         '            prev = &grid[cell0];\n'
                                         '            if (prev->height < 0x1800) {\n'
                                         '                prev->height += amount;\n'
                                         '                prev->velocity = 0;\n'
                                         '            }\n'
                                         '            prev = &grid[cell1];\n'
                                         '            if (prev->height < 0x1800) {\n'
                                         '                prev->height += amount;\n'
                                         '                prev->velocity = 0;\n'
                                         '            }\n'
                                         '            prev = &grid[cell2];\n'
                                         '            if (prev->height < 0x1800) {\n'
                                         '                prev->height += amount;\n'
                                         '                prev->velocity = 0;\n'
                                         '            }\n')],
 'z <<= 1 before the or': [('            x |= z << 1;\n', '            z <<= 1;\n            x |= z;\n')],
 'grid set first in the else': [('            grid = JetSkiWakeArray.state.grid[i];\n        }\n', '        }\n'),
                                ('        } else {\n            if (FrameCounterMaybe == 0) {\n',
                                 '        } else {\n'
                                 '            grid = JetSkiWakeArray.state.grid[i];\n'
                                 '            if (FrameCounterMaybe == 0) {\n')]}

TRIED = {'sep_stmts': "2026-12-04: 245/44 against the source's 245/44; seeded from an earlier agent's scratch file",
 'chain_one': "2026-12-04: 245/44 against the source's 245/44; seeded from an earlier agent's scratch file",
 'x0_first': "2026-12-04: 252/50 against the source's 245/44; seeded from an earlier agent's scratch file",
 'abdc': "2026-12-04: 246/46 against the source's 245/44; seeded from an earlier agent's scratch file",
 'dot*1000': "2026-12-04: 245/44 against the source's 245/44; seeded from an earlier agent's scratch file",
 'turn before prev': "2026-12-04: 277/81 against the source's 245/44; seeded from an earlier agent's scratch file",
 'turn before z': "2026-12-04: 240/44 against the source's 245/44; seeded from an earlier agent's scratch file",
 '-(1000*dot - 999)': "2026-12-04: 251/50 against the source's 245/44; seeded from an earlier agent's scratch file",
 'no parity var': "2026-12-04: 280/79 against the source's 245/44; seeded from an earlier agent's scratch file",
 'parity in loop': "2026-12-04: 243/42 against the source's 245/44; seeded from an earlier agent's scratch file",
 'grid_after_wet': "2026-12-04: 145/4 against the source's 143/0",
 'grid_in_shared': "2026-12-04: 372/5 against the source's 143/0",
 'grid_in_shared_first': "2026-12-04: 372/5 against the source's 143/0",
 'second border loop indexed like the first': "2026-12-04: 180/37 against the source's 143/0",
 'second border loop pointers in order bacd': "2026-12-04: 155/0 against the source's 143/0",
 'second border loop pointers in order bcad': "2026-12-04: 174/0 against the source's 143/0",
 'second border loop pointers in order cbad': "2026-12-04: 176/0 against the source's 143/0",
 'second border loop pointers in order acbd': "2026-12-04: 159/0 against the source's 143/0",
 'second border loop with its own pair': "2026-12-05: 120/0 against the source's 119/0",
 '4-player column loop counters by axis': "2026-12-05: 119/0 against the source's 119/0",
 'here/next declared at the top': "2026-12-05: 142/0 against the source's 119/0",
 "4-player loops share the border loops' prev/cur": "2026-12-05: 143/0 against the source's 119/0",
 'row loop with the block locals instead of the column loop': "2026-12-10: 86/0 against the source's 86/0; 2026-12-10 "
                                                              'session (inline helpers, JetSki*/state pointers, '
                                                              'col/row and x/z counters, block-scoped declarations in '
                                                              'the jetski loop, case statement orders, split into '
                                                              'static inlines: all worse or tied)',
 "all six couplings with the function's diff and sum": "2026-12-10: 102/0 against the source's 86/0; 2026-12-10 "
                                                       'session (inline helpers, JetSki*/state pointers, col/row and '
                                                       'x/z counters, block-scoped declarations in the jetski loop, '
                                                       'case statement orders, split into static inlines: all worse or '
                                                       'tied)',
 '4-player column loop counts with j, not n': "2026-12-10: 100/0 against the source's 86/0; 2026-12-10 session (inline "
                                              'helpers, JetSki*/state pointers, col/row and x/z counters, block-scoped '
                                              'declarations in the jetski loop, case statement orders, split into '
                                              'static inlines: all worse or tied)',
 'turn as a dot local, converted before the stores': "2026-12-10: 91/0 against the source's 86/0; 2026-12-10 session "
                                                     '(inline helpers, JetSki*/state pointers, col/row and x/z '
                                                     'counters, block-scoped declarations in the jetski loop, case '
                                                     'statement orders, split into static inlines: all worse or tied)',
 'clamp in one statement': "2026-12-10: 88/0 against the source's 86/0; 2026-12-10 session (inline helpers, "
                           'JetSki*/state pointers, col/row and x/z counters, block-scoped declarations in the jetski '
                           'loop, case statement orders, split into static inlines: all worse or tied)',
 'intensity = intensity + ...': "2026-12-10: 89/0 against the source's 86/0; 2026-12-10 session (inline helpers, "
                                'JetSki*/state pointers, col/row and x/z counters, block-scoped declarations in the '
                                'jetski loop, case statement orders, split into static inlines: all worse or tied)',
 'three wake cells through a pointer': "2026-12-10: 86/0 against the source's 86/0; 2026-12-10 session (inline "
                                       'helpers, JetSki*/state pointers, col/row and x/z counters, block-scoped '
                                       'declarations in the jetski loop, case statement orders, split into static '
                                       'inlines: all worse or tied)',
 'z <<= 1 before the or': "2026-12-10: 88/0 against the source's 86/0; 2026-12-10 session (inline helpers, "
                          'JetSki*/state pointers, col/row and x/z counters, block-scoped declarations in the jetski '
                          'loop, case statement orders, split into static inlines: all worse or tied)',
 'grid set first in the else': "2026-12-10: 93/5 against the source's 86/0; 2026-12-10 session (inline helpers, "
                               'JetSki*/state pointers, col/row and x/z counters, block-scoped declarations in the '
                               'jetski loop, case statement orders, split into static inlines: all worse or tied)'}
