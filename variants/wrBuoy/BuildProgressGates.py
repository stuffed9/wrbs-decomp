# Spellings tried on wrBuoy:BuildProgressGates, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'inline_sqrt': [('                lenSq = ProgressGates[NumProgressGates].dirX * '
                  'ProgressGates[NumProgressGates].dirX\n'
                  '                            + ProgressGates[NumProgressGates].dirZ * '
                  'ProgressGates[NumProgressGates].dirZ;\n'
                  '                if ((len = sqrtf(lenSq)) > 0.001f) {',
                  '                if ((len = sqrtf(ProgressGates[NumProgressGates].dirX * '
                  'ProgressGates[NumProgressGates].dirX\n'
                  '                            + ProgressGates[NumProgressGates].dirZ * '
                  'ProgressGates[NumProgressGates].dirZ)) > 0.001f) {')],
 'len_stmt': [('                lenSq = ProgressGates[NumProgressGates].dirX * ProgressGates[NumProgressGates].dirX\n'
               '                            + ProgressGates[NumProgressGates].dirZ * '
               'ProgressGates[NumProgressGates].dirZ;\n'
               '                if ((len = sqrtf(lenSq)) > 0.001f) {',
               '                lenSq = ProgressGates[NumProgressGates].dirX * ProgressGates[NumProgressGates].dirX\n'
               '                            + ProgressGates[NumProgressGates].dirZ * '
               'ProgressGates[NumProgressGates].dirZ;\n'
               '                len = sqrtf(lenSq);\n'
               '                if (len > 0.001f) {')],
 'zx_order': [('                lenSq = ProgressGates[NumProgressGates].dirX * ProgressGates[NumProgressGates].dirX\n'
               '                            + ProgressGates[NumProgressGates].dirZ * '
               'ProgressGates[NumProgressGates].dirZ;\n'
               '                if ((len = sqrtf(lenSq)) > 0.001f) {',
               '                lenSq = ProgressGates[NumProgressGates].dirZ * ProgressGates[NumProgressGates].dirZ\n'
               '                            + ProgressGates[NumProgressGates].dirX * '
               'ProgressGates[NumProgressGates].dirX;\n'
               '                if ((len = sqrtf(lenSq)) > 0.001f) {')],
 'lensq_assign_in_sqrt': [('                lenSq = ProgressGates[NumProgressGates].dirX * '
                           'ProgressGates[NumProgressGates].dirX\n'
                           '                            + ProgressGates[NumProgressGates].dirZ * '
                           'ProgressGates[NumProgressGates].dirZ;\n'
                           '                if ((len = sqrtf(lenSq)) > 0.001f) {',
                           '                if ((len = sqrtf(lenSq = ProgressGates[NumProgressGates].dirX * '
                           'ProgressGates[NumProgressGates].dirX\n'
                           '                            + ProgressGates[NumProgressGates].dirZ * '
                           'ProgressGates[NumProgressGates].dirZ)) > 0.001f) {')],
 'div_recip': [('                    ProgressGates[NumProgressGates].dirX /= len;\n'
                '                    ProgressGates[NumProgressGates].dirZ /= len;',
                '                    ProgressGates[NumProgressGates].dirX = ProgressGates[NumProgressGates].dirX / '
                'len;\n'
                '                    ProgressGates[NumProgressGates].dirZ = ProgressGates[NumProgressGates].dirZ / '
                'len;')],
 'buoy_idx_i': [('- buoy->position.x;', '- TrackBuoyArray[i].position.x;'),
                ('- buoy->position.z;', '- TrackBuoyArray[i].position.z;')],
 'next_idx': [('                f32 lenSq;\n', '                f32 lenSq;\n                s16 next;\n'),
              ('                NumProgressGates++;\n                ProgressGates[NumProgressGates].x = extras[j].x;',
               '                next = (i + 1) % NumBuoys;\n'
               '                NumProgressGates++;\n'
               '                ProgressGates[NumProgressGates].x = extras[j].x;'),
              ('TrackBuoyArray[(i + 1) % NumBuoys].position.x', 'TrackBuoyArray[next].position.x'),
              ('TrackBuoyArray[(i + 1) % NumBuoys].position.z', 'TrackBuoyArray[next].position.z')],
 'loop_break_first': [('for (j = 0; j < 4 && extras[j].buoyIdx >= 0; j++) {\n            if (i == extras[j].buoyIdx) {',
                       'for (j = 0; j < 4; j++) {\n'
                       '            if (extras[j].buoyIdx < 0) {\n'
                       '                break;\n'
                       '            }\n'
                       '            if (i == extras[j].buoyIdx) {')],
 'dirs_first': [('                ProgressGates[NumProgressGates].x = extras[j].x;\n'
                 '                ProgressGates[NumProgressGates].z = extras[j].z;\n'
                 '                ProgressGates[NumProgressGates].dirX = TrackBuoyArray[(i + 1) % NumBuoys].position.x '
                 '- buoy->position.x;\n'
                 '                ProgressGates[NumProgressGates].dirZ = TrackBuoyArray[(i + 1) % NumBuoys].position.z '
                 '- buoy->position.z;',
                 '                ProgressGates[NumProgressGates].dirX = TrackBuoyArray[(i + 1) % NumBuoys].position.x '
                 '- buoy->position.x;\n'
                 '                ProgressGates[NumProgressGates].dirZ = TrackBuoyArray[(i + 1) % NumBuoys].position.z '
                 '- buoy->position.z;\n'
                 '                ProgressGates[NumProgressGates].x = extras[j].x;\n'
                 '                ProgressGates[NumProgressGates].z = extras[j].z;')],
 'preinc': [('                NumProgressGates++;\n                ProgressGates[NumProgressGates].x = extras[j].x;',
             '                ProgressGates[++NumProgressGates].x = extras[j].x;')],
 'buoy_in_block': [('    Buoy* buoy;\n    s16 i;\n\n    extras', '    s16 i;\n\n    extras'),
                   ('        s16 j;\n\n        buoy = &TrackBuoyArray[i];',
                    '        s16 j;\n        Buoy* buoy = &TrackBuoyArray[i];')],
 'next_ptr_both': [('                f32 lenSq;\n',
                    '                f32 lenSq;\n                Buoy* next = &TrackBuoyArray[(i + 1) % NumBuoys];\n'),
                   ('TrackBuoyArray[(i + 1) % NumBuoys].position.x - buoy->position.x',
                    'next->position.x - buoy->position.x'),
                   ('TrackBuoyArray[(i + 1) % NumBuoys].position.z - buoy->position.z',
                    'next->position.z - buoy->position.z')],
 'gate_ptr_inner': [('                NumProgressGates++;\n',
                     '                ProgressGate* gate;\n\n                NumProgressGates++;\n')]}

TRIED = {'inline_sqrt': "2026-12-04: 27/21 against the source's 3/3; seeded from an earlier agent's scratch file",
 'len_stmt': "2026-12-04: 10/10 against the source's 3/3; seeded from an earlier agent's scratch file",
 'zx_order': "2026-12-04: 5/5 against the source's 3/3; seeded from an earlier agent's scratch file",
 'lensq_assign_in_sqrt': "2026-12-04: 16/12 against the source's 3/3; seeded from an earlier agent's scratch file",
 'div_recip': "2026-12-04: 8/5 against the source's 3/3; seeded from an earlier agent's scratch file",
 'buoy_idx_i': "2026-12-04: 3/3 against the source's 3/3; seeded from an earlier agent's scratch file",
 'next_idx': "2026-12-04: 15/15 against the source's 3/3; seeded from an earlier agent's scratch file",
 'loop_break_first': "2026-12-04: 19/19 against the source's 3/3; seeded from an earlier agent's scratch file",
 'dirs_first': "2026-12-04: 100/33 against the source's 3/3; seeded from an earlier agent's scratch file",
 'preinc': "2026-12-04: 40/19 against the source's 3/3; seeded from an earlier agent's scratch file",
 'buoy_in_block': "2026-12-04: 3/3 against the source's 3/3; seeded from an earlier agent's scratch file",
 'next_ptr_both': "2026-12-04: 40/18 against the source's 3/3; seeded from an earlier agent's scratch file",
 'gate_ptr_inner': "2026-12-04: 13/13 against the source's 3/3; seeded from an earlier agent's scratch file"}
