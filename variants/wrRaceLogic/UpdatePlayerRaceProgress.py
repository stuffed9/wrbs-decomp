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
                  '    s16 otherA;\n    s16 otherB;\n    s16 playerA;\n    s16 playerB;\n')]}

TRIED = {'i count, j counter': "2026-12-04: 541/147 against the source's 401/47; seeded from an earlier agent's scratch file",
 'j count': "2026-12-04: 504/158 against the source's 401/47; seeded from an earlier agent's scratch file",
 'idx_i': "2026-12-04: 413/47 against the source's 401/47; seeded from an earlier agent's scratch file",
 'type_i': "2026-12-04: 398/46 against the source's 401/47; seeded from an earlier agent's scratch file",
 'flags_i': "2026-12-04: 398/46 against the source's 401/47; seeded from an earlier agent's scratch file",
 'buoyIdx_i': "2026-12-04: 435/52 against the source's 401/47; seeded from an earlier agent's scratch file",
 'f1': "2026-12-04: 574/62 against the source's 401/47; seeded from an earlier agent's scratch file",
 'rev': "2026-12-04: 401/47 against the source's 401/47; seeded from an earlier agent's scratch file",
 'other_first': "2026-12-04: 401/47 against the source's 401/47; seeded from an earlier agent's scratch file"}
