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
                     '        if (NumHumanPlayers < 4 || parity == 0) {')]}

TRIED = {'sep_stmts': "2026-12-04: 245/44 against the source's 245/44; seeded from an earlier agent's scratch file",
 'chain_one': "2026-12-04: 245/44 against the source's 245/44; seeded from an earlier agent's scratch file",
 'x0_first': "2026-12-04: 252/50 against the source's 245/44; seeded from an earlier agent's scratch file",
 'abdc': "2026-12-04: 246/46 against the source's 245/44; seeded from an earlier agent's scratch file",
 'dot*1000': "2026-12-04: 245/44 against the source's 245/44; seeded from an earlier agent's scratch file",
 'turn before prev': "2026-12-04: 277/81 against the source's 245/44; seeded from an earlier agent's scratch file",
 'turn before z': "2026-12-04: 240/44 against the source's 245/44; seeded from an earlier agent's scratch file",
 '-(1000*dot - 999)': "2026-12-04: 251/50 against the source's 245/44; seeded from an earlier agent's scratch file",
 'no parity var': "2026-12-04: 280/79 against the source's 245/44; seeded from an earlier agent's scratch file",
 'parity in loop': "2026-12-04: 243/42 against the source's 245/44; seeded from an earlier agent's scratch file"}
