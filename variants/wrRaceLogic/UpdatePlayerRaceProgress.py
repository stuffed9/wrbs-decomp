# Spellings tried on wrRaceLogic:UpdatePlayerRaceProgress, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'i count, j counter': [('                    numLaps = NumLaps;\n'
                         '                    if (numLaps > 9) {\n'
                         '                        numLaps = 9;\n'
                         '                    }\n'
                         '                    ctx->curTotalTimeMs = 0;\n'
                         '                    for (i = 0; i < numLaps; i++) {\n'
                         '                        ctx->curTotalTimeMs += ctx->lapTimes[i];\n'
                         '                    }\n'
                         '                    if (!isHuman) {\n',
                         '                    i = NumLaps;\n'
                         '                    if (i > 9) {\n'
                         '                        i = 9;\n'
                         '                    }\n'
                         '                    ctx->curTotalTimeMs = 0;\n'
                         '                    for (j = 0; j < i; j++) {\n'
                         '                        ctx->curTotalTimeMs += ctx->lapTimes[j];\n'
                         '                    }\n'
                         '                    if (!isHuman) {\n')],
 'j count': [('                    numLaps = NumLaps;\n'
              '                    if (numLaps > 9) {\n'
              '                        numLaps = 9;\n'
              '                    }\n'
              '                    ctx->curTotalTimeMs = 0;\n'
              '                    for (i = 0; i < numLaps; i++) {\n'
              '                        ctx->curTotalTimeMs += ctx->lapTimes[i];\n'
              '                    }\n'
              '                    if (!isHuman) {\n',
              '                    j = NumLaps;\n'
              '                    if (j > 9) {\n'
              '                        j = 9;\n'
              '                    }\n'
              '                    ctx->curTotalTimeMs = 0;\n'
              '                    for (i = 0; i < j; i++) {\n'
              '                        ctx->curTotalTimeMs += ctx->lapTimes[i];\n'
              '                    }\n'
              '                    if (!isHuman) {\n')],
 'idx_i': [('                    numLaps = NumLaps;\n'
            '                    if (numLaps > 9) {\n'
            '                        numLaps = 9;\n'
            '                    }\n'
            '                    ctx->curTotalTimeMs = 0;\n'
            '                    for (i = 0; i < numLaps; i++) {\n'
            '                        ctx->curTotalTimeMs += ctx->lapTimes[i];\n'
            '                    }',
            '                    idx = NumLaps;\n'
            '                    if (idx > 9) {\n'
            '                        idx = 9;\n'
            '                    }\n'
            '                    ctx->curTotalTimeMs = 0;\n'
            '                    for (i = 0; i < idx; i++) {\n'
            '                        ctx->curTotalTimeMs += ctx->lapTimes[i];\n'
            '                    }')],
 'type_i': [('                    numLaps = NumLaps;\n'
             '                    if (numLaps > 9) {\n'
             '                        numLaps = 9;\n'
             '                    }\n'
             '                    ctx->curTotalTimeMs = 0;\n'
             '                    for (i = 0; i < numLaps; i++) {\n'
             '                        ctx->curTotalTimeMs += ctx->lapTimes[i];\n'
             '                    }',
             '                    type = NumLaps;\n'
             '                    if (type > 9) {\n'
             '                        type = 9;\n'
             '                    }\n'
             '                    ctx->curTotalTimeMs = 0;\n'
             '                    for (i = 0; i < type; i++) {\n'
             '                        ctx->curTotalTimeMs += ctx->lapTimes[i];\n'
             '                    }')],
 'flags_i': [('                    numLaps = NumLaps;\n'
              '                    if (numLaps > 9) {\n'
              '                        numLaps = 9;\n'
              '                    }\n'
              '                    ctx->curTotalTimeMs = 0;\n'
              '                    for (i = 0; i < numLaps; i++) {\n'
              '                        ctx->curTotalTimeMs += ctx->lapTimes[i];\n'
              '                    }',
              '                    flags = NumLaps;\n'
              '                    if (flags > 9) {\n'
              '                        flags = 9;\n'
              '                    }\n'
              '                    ctx->curTotalTimeMs = 0;\n'
              '                    for (i = 0; i < flags; i++) {\n'
              '                        ctx->curTotalTimeMs += ctx->lapTimes[i];\n'
              '                    }')],
 'buoyIdx_i': [('                    numLaps = NumLaps;\n'
                '                    if (numLaps > 9) {\n'
                '                        numLaps = 9;\n'
                '                    }\n'
                '                    ctx->curTotalTimeMs = 0;\n'
                '                    for (i = 0; i < numLaps; i++) {\n'
                '                        ctx->curTotalTimeMs += ctx->lapTimes[i];\n'
                '                    }',
                '                    buoyIdx = NumLaps;\n'
                '                    if (buoyIdx > 9) {\n'
                '                        buoyIdx = 9;\n'
                '                    }\n'
                '                    ctx->curTotalTimeMs = 0;\n'
                '                    for (i = 0; i < buoyIdx; i++) {\n'
                '                        ctx->curTotalTimeMs += ctx->lapTimes[i];\n'
                '                    }')],
 'f1': [('            dx = PlayerX - buoy->position.x;\n'
         '            dz = PlayerZ - buoy->position.z;\n'
         '            dot = dx * fx + dz * fz;\n'
         '            dot = ABS(dot);\n'
         '            dx = JetSkis[player].prevFramePosition.x - buoy->position.x;\n'
         '            dz = JetSkis[player].prevFramePosition.z - buoy->position.z;\n',
         '            d1 = PlayerX - buoy->position.x;\n'
         '            d2 = PlayerZ - buoy->position.z;\n'
         '            dot = d1 * fx + d2 * fz;\n'
         '            dot = ABS(dot);\n'
         '            d1 = JetSkis[player].prevFramePosition.x - buoy->position.x;\n'
         '            d2 = JetSkis[player].prevFramePosition.z - buoy->position.z;\n')],
 'rev': [('    s16 playerA;\n    s16 playerB;\n    s16 otherA;\n    s16 otherB;\n',
          '    s16 otherB;\n    s16 otherA;\n    s16 playerB;\n    s16 playerA;\n')],
 'other_first': [('    s16 playerA;\n    s16 playerB;\n    s16 otherA;\n    s16 otherB;\n',
                  '    s16 otherA;\n    s16 otherB;\n    s16 playerA;\n    s16 playerB;\n')],
 'print_cpu_after_switch': [('            RacingLineSwitchPending[player] = 0;\n        } else if',
                             '            RacingLineSwitchPending[player] = 0;\n'
                             '            DEBUG_PRINT("cpu %d\\n", JetSkis[player].isCpuControlled);\n'
                             '        } else if')],
 'print_jetski_addr_voice': [('                            // TODO: both branches are the same in the asm\n',
                              '                            // TODO: both branches are the same in the asm\n'
                              '                            DEBUG_PRINT("jetski %p\\n", &JetSkis[player]);\n')],
 'ctx_last': [('    RaceContext* ctx = &RaceContexts[player];\n    Buoy* sfb;\n', '    Buoy* sfb;\n'),
              ('    f32 frac;\n\n', '    f32 frac;\n    RaceContext* ctx = &RaceContexts[player];\n\n')],
 'ctx_after_pastStart': [('    RaceContext* ctx = &RaceContexts[player];\n    Buoy* sfb;\n', '    Buoy* sfb;\n'),
                         ('    s32 pastStart;\n',
                          '    s32 pastStart;\n    RaceContext* ctx = &RaceContexts[player];\n')],
 'abs_inline': [('// TODO: registers and the frame are left',
                 'static inline f32 AbsF(f32 x) {\n'
                 '    return x >= 0 ? x : -x;\n'
                 '}\n'
                 '\n'
                 '// TODO: registers and the frame are left'),
                ('dot = ABS(dot);', 'dot = AbsF(dot);'),
                ('dist = ABS(dist);', 'dist = AbsF(dist);'),
                ('if (ABS(d1) < 150.0f)', 'if (AbsF(d1) < 150.0f)')],
 'seglen_chain': [('        segLen = sqrtf(dx * dx + dz * dz);\n',
                   '        segLen = dist = sqrtf(dx * dx + dz * dz);\n')],
 'numlaps_assign_in_cond': [('                    tmp = NumLaps;\n                    if (tmp > 9) {\n',
                             '                    if ((tmp = NumLaps) > 9) {\n')],
 'no_lap_prints': [('            DEBUG_PRINT("P%d: lap 3 racing line\\n", player + 1);\n', ''),
                   ('            DEBUG_PRINT("P%d: lap 2 racing line\\n", player + 1);\n', '')],
 'old_loop': [('    for (i = 0; i < ctx->lapProgressBoolsLength; i++, idx = buoys[idx].prevCourseIdx) {\n'
               '        d1 = PlayerX - buoys[idx].position.x;\n'
               '        d2 = PlayerZ - buoys[idx].position.z;\n'
               '        if (d1 * buoys[idx].forwardDirXZ.x + d2 * buoys[idx].forwardDirXZ.y <= segLen) {\n'
               '            continue;\n'
               '        }\n'
               '        dx = buoys[buoys[idx].nextCourseIdx].position.x - buoys[idx].position.x;\n'
               '        dz = buoys[buoys[idx].nextCourseIdx].position.z - buoys[idx].position.z;\n',
               '    for (i = 0; i < ctx->lapProgressBoolsLength; i++, idx = buoy->prevCourseIdx) {\n'
               '        buoy = &buoys[idx];\n'
               '        d1 = PlayerX - buoy->position.x;\n'
               '        d2 = PlayerZ - buoy->position.z;\n'
               '        if (d1 * buoy->forwardDirXZ.x + d2 * buoy->forwardDirXZ.y <= segLen) {\n'
               '            continue;\n'
               '        }\n'
               '        dz = buoys[buoy->nextCourseIdx].position.z - buoy->position.z;\n'
               '        dx = buoys[buoy->nextCourseIdx].position.x - buoy->position.x;\n')]}

TRIED = {'i count, j counter': "2026-12-04: 541/147 against the source's 401/47; seeded from an earlier agent's scratch file",
 'j count': "2026-12-04: 504/158 against the source's 401/47; seeded from an earlier agent's scratch file",
 'idx_i': "2026-12-04: 413/47 against the source's 401/47; seeded from an earlier agent's scratch file",
 'type_i': "2026-12-04: 398/46 against the source's 401/47; seeded from an earlier agent's scratch file",
 'flags_i': "2026-12-04: 398/46 against the source's 401/47; seeded from an earlier agent's scratch file",
 'buoyIdx_i': "2026-12-04: 435/52 against the source's 401/47; seeded from an earlier agent's scratch file",
 'f1': "2026-12-04: 574/62 against the source's 401/47; seeded from an earlier agent's scratch file",
 'rev': "2026-12-04: 401/47 against the source's 401/47; seeded from an earlier agent's scratch file",
 'other_first': "2026-12-04: 401/47 against the source's 401/47; seeded from an earlier agent's scratch file",
 'print_cpu_after_switch': "2026-12-06: 361/43 against the source's 350/39; 2026-12-06 wt3",
 'print_jetski_addr_voice': "2026-12-06: 343/42 against the source's 350/39; 2026-12-06 wt3",
 'ctx_last': "2026-12-06: 350/39 against the source's 350/39; 2026-12-06 wt3",
 'ctx_after_pastStart': "2026-12-06: 350/39 against the source's 350/39; 2026-12-06 wt3",
 'abs_inline': "2026-12-06: 348/37 against the source's 350/39; 2026-12-06 wt3",
 'seglen_chain': "2026-12-06: 363/37 against the source's 350/39; 2026-12-06 wt3",
 'numlaps_assign_in_cond': "2026-12-06: 350/39 against the source's 350/39; 2026-12-06 wt3",
 'no_lap_prints': "2026-12-06: 355/46 against the source's 350/39; 2026-12-06 wt3",
 'old_loop': "2026-12-06: 389/39 against the source's 350/39; 2026-12-06 wt3"}
