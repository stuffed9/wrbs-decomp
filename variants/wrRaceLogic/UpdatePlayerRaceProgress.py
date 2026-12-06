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
               '        dx = buoys[buoy->nextCourseIdx].position.x - buoy->position.x;\n')],
 'areas_in_place': [('    sameArea = AreasOverlap(&playerA, &playerB, &otherA, &otherB);\n',
                     '    if (playerA != -1 && (playerA == otherA || playerA == otherB)) {\n'
                     '        sameArea = 1;\n'
                     '    } else if (playerB != -1 && (playerB == otherA || playerB == otherB)) {\n'
                     '        sameArea = 1;\n'
                     '    } else {\n'
                     '        sameArea = 0;\n'
                     '    }\n')],
 'areas_by_value': [('static inline s16 AreasOverlap(s16* a1, s16* b1, s16* a2, s16* b2) {\n'
                     '    if (*a1 != -1 && (*a1 == *a2 || *a1 == *b2)) {\n'
                     '        return 1;\n'
                     '    }\n'
                     '    if (*b1 != -1 && (*b1 == *a2 || *b1 == *b2)) {\n'
                     '        return 1;\n'
                     '    }\n',
                     'static inline s16 AreasOverlap(s16 a1, s16 b1, s16 a2, s16 b2) {\n'
                     '    if (a1 != -1 && (a1 == a2 || a1 == b2)) {\n'
                     '        return 1;\n'
                     '    }\n'
                     '    if (b1 != -1 && (b1 == a2 || b1 == b2)) {\n'
                     '        return 1;\n'
                     '    }\n'),
                    ('    sameArea = AreasOverlap(&playerA, &playerB, &otherA, &otherB);\n',
                     '    sameArea = AreasOverlap(playerA, playerB, otherA, otherB);\n')],
 'areas_named_result': [('static inline s16 AreasOverlap(s16* a1, s16* b1, s16* a2, s16* b2) {\n'
                         '    if (*a1 != -1 && (*a1 == *a2 || *a1 == *b2)) {\n'
                         '        return 1;\n'
                         '    }\n'
                         '    if (*b1 != -1 && (*b1 == *a2 || *b1 == *b2)) {\n'
                         '        return 1;\n'
                         '    }\n'
                         '    return 0;\n'
                         '}\n',
                         'static inline s16 AreasOverlap(s16* a1, s16* b1, s16* a2, s16* b2) {\n'
                         '    s16 same;\n'
                         '\n'
                         '    if (*a1 != -1 && (*a1 == *a2 || *a1 == *b2)) {\n'
                         '        same = 1;\n'
                         '    } else if (*b1 != -1 && (*b1 == *a2 || *b1 == *b2)) {\n'
                         '        same = 1;\n'
                         '    } else {\n'
                         '        same = 0;\n'
                         '    }\n'
                         '    return same;\n'
                         '}\n')],
 'areas_single_or': [('static inline s16 AreasOverlap(s16* a1, s16* b1, s16* a2, s16* b2) {\n'
                      '    if (*a1 != -1 && (*a1 == *a2 || *a1 == *b2)) {\n'
                      '        return 1;\n'
                      '    }\n'
                      '    if (*b1 != -1 && (*b1 == *a2 || *b1 == *b2)) {\n'
                      '        return 1;\n'
                      '    }\n'
                      '    return 0;\n'
                      '}\n',
                      'static inline s16 AreasOverlap(s16* a1, s16* b1, s16* a2, s16* b2) {\n'
                      '    return (*a1 != -1 && (*a1 == *a2 || *a1 == *b2)) || (*b1 != -1 && (*b1 == *a2 || *b1 == '
                      '*b2));\n'
                      '}\n')],
 'within_helper_abs': [('// TODO: registers and the frame are left (87 masked',
                        '// fabricated\n'
                        'static inline s32 IsWithinLine(Buoy* buoy, f32 x, f32 z) {\n'
                        '    f32 dx;\n'
                        '    f32 dz;\n'
                        '    f32 side;\n'
                        '    s32 within;\n'
                        '\n'
                        '    if (buoy->isLine != 1) {\n'
                        '        within = 0;\n'
                        '    } else {\n'
                        '        dx = x - buoy->linePoint2.x;\n'
                        '        dz = z - buoy->linePoint2.z;\n'
                        '        side = dx * buoy->sideDirXZ.x + dz * buoy->sideDirXZ.y;\n'
                        '        if (StartGridSideFlippedMaybe == 0) {\n'
                        '            within = side <= 2.0f * buoy->halfWidth + LineCrossingMargin;\n'
                        '        } else {\n'
                        '            within = side >= -LineCrossingMargin;\n'
                        '        }\n'
                        '    }\n'
                        '    return within;\n'
                        '}\n'
                        '\n'
                        'static inline f32 AbsF(f32 x) {\n'
                        '    return x >= 0 ? x : -x;\n'
                        '}\n'
                        '\n'
                        '// TODO: registers and the frame are left (87 masked'),
                       ('        sfb = &buoys[StartFinishBuoyIndex];\n'
                        '        if (sfb->isLine != 1) {\n'
                        '            within = 0;\n'
                        '        } else {\n'
                        '            dx = PlayerX - sfb->linePoint2.x;\n'
                        '            dz = PlayerZ - sfb->linePoint2.z;\n'
                        '            side = dx * sfb->sideDirXZ.x + dz * sfb->sideDirXZ.y;\n'
                        '            if (StartGridSideFlippedMaybe == 0) {\n'
                        '                within = side <= 2.0f * sfb->halfWidth + LineCrossingMargin;\n'
                        '            } else {\n'
                        '                within = side >= -LineCrossingMargin;\n'
                        '            }\n'
                        '        }\n'
                        '        if (within && PointsShareAABB',
                        '        sfb = &buoys[StartFinishBuoyIndex];\n'
                        '        within = IsWithinLine(sfb, PlayerX, PlayerZ);\n'
                        '        if (within && PointsShareAABB'),
                       ('            dot = ABS(dot);\n', '            dot = AbsF(dot);\n'),
                       ('            dist = ABS(dist);\n', '            dist = AbsF(dist);\n'),
                       ('    if (ABS(d1) < 150.0f) {\n', '    if (AbsF(d1) < 150.0f) {\n')],
 'no_type_local': [('    s16 otherB;\n    s16 type;\n', '    s16 otherB;\n'),
                   ('        type = buoy->type;\n', ''),
                   ('if ((type == 0 && ctx->buoyCrossSide == 0) || (type == 1 && ctx->buoyCrossSide == 1))',
                    'if ((buoy->type == 0 && ctx->buoyCrossSide == 0) || (buoy->type == 1 && ctx->buoyCrossSide == '
                    '1))'),
                   ('                            if (type == 0) {\n',
                    '                            if (buoy->type == 0) {\n'),
                   ('} else if ((u16)type <= 1 && buoy->isTrackBuoy != 0) {',
                    '} else if ((u16)buoy->type <= 1 && buoy->isTrackBuoy != 0) {'),
                   ('                        if (type == 0) {\n', '                        if (buoy->type == 0) {\n')],
 'voice_jetski_written_out': [('                                    jetSki = &JetSkis[player];\n'
                               '                                    if (jetSki->turboMeter < TURBO_METER_MAX && '
                               'GameKind.difficulty == 0 &&\n'
                               '                                        (RaceContexts[player].turboPassiveSpeedBoost & '
                               '3) != 2 &&\n'
                               '                                        jetSki->anim != ANIM_FALLEN && jetSki->anim != '
                               'ANIM_HOLD_ON) {\n'
                               '                                        QueueVoiceSfx(1, jetSki->turboMeter * 4 / 76, '
                               '8, 0, 2, 0);\n'
                               '                                    }\n',
                               '                                    if (JetSkis[player].turboMeter < TURBO_METER_MAX '
                               '&& GameKind.difficulty == 0 &&\n'
                               '                                        (RaceContexts[player].turboPassiveSpeedBoost & '
                               '3) != 2 &&\n'
                               '                                        JetSkis[player].anim != ANIM_FALLEN && '
                               'JetSkis[player].anim != ANIM_HOLD_ON) {\n'
                               '                                        QueueVoiceSfx(1, JetSkis[player].turboMeter * '
                               '4 / 76, 8, 0, 2, 0);\n'
                               '                                    }\n'),
                              ('                                    jetSki = &JetSkis[player];\n'
                               '                                    if (jetSki->turboMeter < TURBO_METER_MAX && '
                               'GameKind.difficulty == 0 &&\n'
                               '                                        (RaceContexts[player].turboPassiveSpeedBoost & '
                               '3) != 2 &&\n'
                               '                                        jetSki->anim != ANIM_FALLEN && jetSki->anim != '
                               'ANIM_HOLD_ON) {\n'
                               '                                        QueueVoiceSfx(1, jetSki->turboMeter * 4 / 76, '
                               '8, 0, 2, 0);\n'
                               '                                    }\n',
                               '                                    if (JetSkis[player].turboMeter < TURBO_METER_MAX '
                               '&& GameKind.difficulty == 0 &&\n'
                               '                                        (RaceContexts[player].turboPassiveSpeedBoost & '
                               '3) != 2 &&\n'
                               '                                        JetSkis[player].anim != ANIM_FALLEN && '
                               'JetSkis[player].anim != ANIM_HOLD_ON) {\n'
                               '                                        QueueVoiceSfx(1, JetSkis[player].turboMeter * '
                               '4 / 76, 8, 0, 2, 0);\n'
                               '                                    }\n'),
                              ('    JetSki* jetSki;\n', '')],
 'voice_ctx_boost': [('                                    jetSki = &JetSkis[player];\n'
                      '                                    if (jetSki->turboMeter < TURBO_METER_MAX && '
                      'GameKind.difficulty == 0 &&\n'
                      '                                        (RaceContexts[player].turboPassiveSpeedBoost & 3) != 2 '
                      '&&\n'
                      '                                        jetSki->anim != ANIM_FALLEN && jetSki->anim != '
                      'ANIM_HOLD_ON) {\n'
                      '                                        QueueVoiceSfx(1, jetSki->turboMeter * 4 / 76, 8, 0, 2, '
                      '0);\n'
                      '                                    }\n',
                      '                                    jetSki = &JetSkis[player];\n'
                      '                                    if (jetSki->turboMeter < TURBO_METER_MAX && '
                      'GameKind.difficulty == 0 &&\n'
                      '                                        (ctx->turboPassiveSpeedBoost & 3) != 2 &&\n'
                      '                                        jetSki->anim != ANIM_FALLEN && jetSki->anim != '
                      'ANIM_HOLD_ON) {\n'
                      '                                        QueueVoiceSfx(1, jetSki->turboMeter * 4 / 76, 8, 0, 2, '
                      '0);\n'
                      '                                    }\n'),
                     ('                                    jetSki = &JetSkis[player];\n'
                      '                                    if (jetSki->turboMeter < TURBO_METER_MAX && '
                      'GameKind.difficulty == 0 &&\n'
                      '                                        (RaceContexts[player].turboPassiveSpeedBoost & 3) != 2 '
                      '&&\n'
                      '                                        jetSki->anim != ANIM_FALLEN && jetSki->anim != '
                      'ANIM_HOLD_ON) {\n'
                      '                                        QueueVoiceSfx(1, jetSki->turboMeter * 4 / 76, 8, 0, 2, '
                      '0);\n'
                      '                                    }\n',
                      '                                    jetSki = &JetSkis[player];\n'
                      '                                    if (jetSki->turboMeter < TURBO_METER_MAX && '
                      'GameKind.difficulty == 0 &&\n'
                      '                                        (ctx->turboPassiveSpeedBoost & 3) != 2 &&\n'
                      '                                        jetSki->anim != ANIM_FALLEN && jetSki->anim != '
                      'ANIM_HOLD_ON) {\n'
                      '                                        QueueVoiceSfx(1, jetSki->turboMeter * 4 / 76, 8, 0, 2, '
                      '0);\n'
                      '                                    }\n')],
 'voice_helper': [('// fabricated: the same test as PointsShareAABB',
                   '// fabricated\n'
                   'static inline void QueueBuoyTurboVoice(s16 player) {\n'
                   '    JetSki* jetSki = &JetSkis[player];\n'
                   '\n'
                   '    if (jetSki->turboMeter < TURBO_METER_MAX && GameKind.difficulty == 0 &&\n'
                   '        (RaceContexts[player].turboPassiveSpeedBoost & 3) != 2 && jetSki->anim != ANIM_FALLEN &&\n'
                   '        jetSki->anim != ANIM_HOLD_ON) {\n'
                   '        QueueVoiceSfx(1, jetSki->turboMeter * 4 / 76, 8, 0, 2, 0);\n'
                   '    }\n'
                   '}\n'
                   '\n'
                   '// fabricated: the same test as PointsShareAABB'),
                  ('                            if (type == 0) {\n'
                   '                                if (sfxPlayed == 0) {\n'
                   '                                    PlaySfx(0x10, 0x7F, 0x40);\n'
                   '                                }\n'
                   '                                if (PitCrewVoiceEnabledMaybe != 0 && ctx->smthBuoyMissed != 0) {\n'
                   '                                    jetSki = &JetSkis[player];\n'
                   '                                    if (jetSki->turboMeter < TURBO_METER_MAX && '
                   'GameKind.difficulty == 0 &&\n'
                   '                                        (RaceContexts[player].turboPassiveSpeedBoost & 3) != 2 &&\n'
                   '                                        jetSki->anim != ANIM_FALLEN && jetSki->anim != '
                   'ANIM_HOLD_ON) {\n'
                   '                                        QueueVoiceSfx(1, jetSki->turboMeter * 4 / 76, 8, 0, 2, '
                   '0);\n'
                   '                                    }\n'
                   '                                }\n'
                   '                            } else {\n'
                   '                                if (sfxPlayed == 0) {\n'
                   '                                    PlaySfx(0x10, 0x7F, 0x40);\n'
                   '                                }\n'
                   '                                if (PitCrewVoiceEnabledMaybe != 0 && ctx->smthBuoyMissed != 0) {\n'
                   '                                    jetSki = &JetSkis[player];\n'
                   '                                    if (jetSki->turboMeter < TURBO_METER_MAX && '
                   'GameKind.difficulty == 0 &&\n'
                   '                                        (RaceContexts[player].turboPassiveSpeedBoost & 3) != 2 &&\n'
                   '                                        jetSki->anim != ANIM_FALLEN && jetSki->anim != '
                   'ANIM_HOLD_ON) {\n'
                   '                                        QueueVoiceSfx(1, jetSki->turboMeter * 4 / 76, 8, 0, 2, '
                   '0);\n'
                   '                                    }\n'
                   '                                }\n'
                   '                            }\n',
                   '                            if (type == 0) {\n'
                   '                                if (sfxPlayed == 0) {\n'
                   '                                    PlaySfx(0x10, 0x7F, 0x40);\n'
                   '                                }\n'
                   '                                if (PitCrewVoiceEnabledMaybe != 0 && ctx->smthBuoyMissed != 0) {\n'
                   '                                    QueueBuoyTurboVoice(player);\n'
                   '                                }\n'
                   '                            } else {\n'
                   '                                if (sfxPlayed == 0) {\n'
                   '                                    PlaySfx(0x10, 0x7F, 0x40);\n'
                   '                                }\n'
                   '                                if (PitCrewVoiceEnabledMaybe != 0 && ctx->smthBuoyMissed != 0) {\n'
                   '                                    QueueBuoyTurboVoice(player);\n'
                   '                                }\n'
                   '                            }\n')],
 'seglen_plain': [('        if ((segLen = sqrtf(dx * dx + dz * dz)) > 0.0f) {',
                   '        segLen = sqrtf(dx * dx + dz * dz);\n        if (segLen > 0.0f) {')],
 'no_meter': [('                                    jetSki = &JetSkis[player];\n'
               '                                    meter = jetSki->turboMeter;\n'
               '                                    if (meter < TURBO_METER_MAX && GameKind.difficulty == 0 &&\n'
               '                                        (RaceContexts[player].turboPassiveSpeedBoost & 3) != 2 &&\n'
               '                                        jetSki->anim != ANIM_FALLEN && jetSki->anim != ANIM_HOLD_ON) '
               '{\n'
               '                                        QueueVoiceSfx(1, meter * 4 / 76, 8, 0, 2, 0);\n'
               '                                    }\n',
               '                                    jetSki = &JetSkis[player];\n'
               '                                    if (jetSki->turboMeter < TURBO_METER_MAX && GameKind.difficulty == '
               '0 &&\n'
               '                                        (RaceContexts[player].turboPassiveSpeedBoost & 3) != 2 &&\n'
               '                                        jetSki->anim != ANIM_FALLEN && jetSki->anim != ANIM_HOLD_ON) '
               '{\n'
               '                                        QueueVoiceSfx(1, jetSki->turboMeter * 4 / 76, 8, 0, 2, 0);\n'
               '                                    }\n'),
              ('                                    jetSki = &JetSkis[player];\n'
               '                                    meter = jetSki->turboMeter;\n'
               '                                    if (meter < TURBO_METER_MAX && GameKind.difficulty == 0 &&\n'
               '                                        (RaceContexts[player].turboPassiveSpeedBoost & 3) != 2 &&\n'
               '                                        jetSki->anim != ANIM_FALLEN && jetSki->anim != ANIM_HOLD_ON) '
               '{\n'
               '                                        QueueVoiceSfx(1, meter * 4 / 76, 8, 0, 2, 0);\n'
               '                                    }\n',
               '                                    jetSki = &JetSkis[player];\n'
               '                                    if (jetSki->turboMeter < TURBO_METER_MAX && GameKind.difficulty == '
               '0 &&\n'
               '                                        (RaceContexts[player].turboPassiveSpeedBoost & 3) != 2 &&\n'
               '                                        jetSki->anim != ANIM_FALLEN && jetSki->anim != ANIM_HOLD_ON) '
               '{\n'
               '                                        QueueVoiceSfx(1, jetSki->turboMeter * 4 / 76, 8, 0, 2, 0);\n'
               '                                    }\n'),
              ('    s32 meter;\n', '')],
 'sfb_local': [('    dx = PlayerX - buoys[StartFinishBuoyIndex].position.x;\n'
                '    dz = PlayerZ - buoys[StartFinishBuoyIndex].position.z;\n'
                '    d1 = dx * buoys[StartFinishBuoyIndex].forwardDirXZ.x + dz * '
                'buoys[StartFinishBuoyIndex].forwardDirXZ.y;\n',
                '    sfb = &buoys[StartFinishBuoyIndex];\n'
                '    dx = PlayerX - sfb->position.x;\n'
                '    dz = PlayerZ - sfb->position.z;\n'
                '    d1 = dx * sfb->forwardDirXZ.x + dz * sfb->forwardDirXZ.y;\n'),
               ('    Breakable* breakable;\n', '    Buoy* sfb;\n    Breakable* breakable;\n')],
 'type_block': [('    s16 type;\n', ''), ('        type = buoy->type;\n', '        s16 type = buoy->type;\n\n')],
 'type_s32': [('    s16 type;\n', '    s32 type;\n')],
 'buoy_before_idx': [('    buoyIdx = ctx->nextLapProgress;\n    buoy = &RacingLineLap1BuoyArray[buoyIdx];\n',
                      '    buoy = &RacingLineLap1BuoyArray[ctx->nextLapProgress];\n'
                      '    buoyIdx = ctx->nextLapProgress;\n')],
 'buoyIdx_s32': [('    s16 buoyIdx;\n', '    s32 buoyIdx;\n')],
 'area_j_call_42': [('    s16 sameArea;\n', ''), ('    s32 j;\n', '    s32 j;\n    s16 sameArea;\n')],
 'area_ins_call_42': [('    s16 sameArea;\n', ''), ('    s32 inside;\n', '    s32 inside;\n    s16 sameArea;\n')],
 'area_j_in1_42': [('    s16 sameArea;\n', ''),
                   ('    s32 j;\n', '    s32 j;\n    s16 sameArea;\n'),
                   ('    sameArea = AreasOverlap(&playerA, &playerB, &otherA, &otherB);\n',
                    '    if (playerA != -1 && (playerA == otherA || playerA == otherB)) {\n'
                    '        sameArea = 1;\n'
                    '    } else if (playerB != -1 && (playerB == otherA || playerB == otherB)) {\n'
                    '        sameArea = 1;\n'
                    '    } else {\n'
                    '        sameArea = 0;\n'
                    '    }\n')],
 'area_stay_in3_42': [('    sameArea = AreasOverlap(&playerA, &playerB, &otherA, &otherB);\n',
                       '    sameArea = (playerA != -1 && (playerA == otherA || playerA == otherB)) ||\n'
                       '               (playerB != -1 && (playerB == otherA || playerB == otherB));\n')],
 'area_j_named_42': [('    s16 sameArea;\n', ''),
                     ('    s32 j;\n', '    s32 j;\n    s16 sameArea;\n'),
                     ('static inline s16 AreasOverlap(s16* a1, s16* b1, s16* a2, s16* b2) {\n'
                      '    if (*a1 != -1 && (*a1 == *a2 || *a1 == *b2)) {\n'
                      '        return 1;\n'
                      '    }\n'
                      '    if (*b1 != -1 && (*b1 == *a2 || *b1 == *b2)) {\n'
                      '        return 1;\n'
                      '    }\n'
                      '    return 0;\n'
                      '}',
                      'static inline s16 AreasOverlap(s16* a1, s16* b1, s16* a2, s16* b2) {\n'
                      '    s16 same;\n'
                      '\n'
                      '    if (*a1 != -1 && (*a1 == *a2 || *a1 == *b2)) {\n'
                      '        same = 1;\n'
                      '    } else if (*b1 != -1 && (*b1 == *a2 || *b1 == *b2)) {\n'
                      '        same = 1;\n'
                      '    } else {\n'
                      '        same = 0;\n'
                      '    }\n'
                      '    return same;\n'
                      '}')],
 'type_before_passed': [('    s16 type;\n', ''), ('    s32 passed;\n', '    s16 type;\n    s32 passed;\n')],
 'inplace_sa_after_j_type_first_pad44': [('    sameArea = AreasOverlap(&playerA, &playerB, &otherA, &otherB);\n',
                                          '    if (playerA != -1 && (playerA == otherA || playerA == otherB)) {\n'
                                          '        sameArea = 1;\n'
                                          '    } else if (playerB != -1 && (playerB == otherA || playerB == otherB)) '
                                          '{\n'
                                          '        sameArea = 1;\n'
                                          '    } else {\n'
                                          '        sameArea = 0;\n'
                                          '    }\n'),
                                         ('    PAD_STACK(42);\n', '    PAD_STACK(44);\n'),
                                         ('    s16 sameArea;\n', ''),
                                         ('    s32 j;\n', '    s32 j;\n    s16 sameArea;\n'),
                                         ('    s16 type;\n', ''),
                                         ('    s32 passed;\n', '    s16 type;\n    s32 passed;\n')],
 'inplace_base_inside0': [('    sameArea = AreasOverlap(&playerA, &playerB, &otherA, &otherB);\n',
                           '    if (playerA != -1 && (playerA == otherA || playerA == otherB)) {\n'
                           '        sameArea = 1;\n'
                           '    } else if (playerB != -1 && (playerB == otherA || playerB == otherB)) {\n'
                           '        sameArea = 1;\n'
                           '    } else {\n'
                           '        sameArea = 0;\n'
                           '    }\n'),
                          ('    PAD_STACK(42);\n', '    PAD_STACK(44);\n'),
                          ('    s16 sameArea;\n', ''),
                          ('    s32 j;\n', '    s32 j;\n    s16 sameArea;\n'),
                          ('    s16 type;\n', ''),
                          ('    s32 passed;\n', '    s16 type;\n    s32 passed;\n'),
                          ('        type = buoy->type;\n', '        type = buoy->type;\n        inside = 0;\n')],
 'inplace_base_sa_store_after_armed': [('    sameArea = AreasOverlap(&playerA, &playerB, &otherA, &otherB);\n',
                                        '    if (playerA != -1 && (playerA == otherA || playerA == otherB)) {\n'
                                        '        sameArea = 1;\n'
                                        '    } else if (playerB != -1 && (playerB == otherA || playerB == otherB)) {\n'
                                        '        sameArea = 1;\n'
                                        '    } else {\n'
                                        '        sameArea = 0;\n'
                                        '    }\n'),
                                       ('    PAD_STACK(42);\n', '    PAD_STACK(44);\n'),
                                       ('    s16 sameArea;\n', ''),
                                       ('    s32 j;\n', '    s32 j;\n    s16 sameArea;\n'),
                                       ('    s16 type;\n', ''),
                                       ('    s32 passed;\n', '    s16 type;\n    s32 passed;\n'),
                                       ('            if (sameArea != 0) {\n'
                                        '                ctx->nearestRacingLineIdx = buoyIdx;\n'
                                        '            }\n',
                                        ''),
                                       ('            ctx->buoyCrossSide = -1;\n            ctx->buoyCrossArmed = 1;\n',
                                        '            ctx->buoyCrossSide = -1;\n'
                                        '            ctx->buoyCrossArmed = 1;\n'
                                        '            if (sameArea != 0) {\n'
                                        '                ctx->nearestRacingLineIdx = buoyIdx;\n'
                                        '            }\n')],
 'areas_ret_s32_sa_s32_pad44': [('static inline s16 AreasOverlap(', 'static inline s32 AreasOverlap('),
                                ('    s16 sameArea;\n', '    s32 sameArea;\n'),
                                ('    PAD_STACK(42);\n', '    PAD_STACK(44);\n')],
 'areas_ret_u16_pad44': [('static inline s16 AreasOverlap(', 'static inline u16 AreasOverlap('),
                         ('    PAD_STACK(42);\n', '    PAD_STACK(44);\n')],
 'sa_if_call': [('    sameArea = AreasOverlap(&playerA, &playerB, &otherA, &otherB);\n',
                 '    sameArea = 0;\n'
                 '    if (AreasOverlap(&playerA, &playerB, &otherA, &otherB)) {\n'
                 '        sameArea = 1;\n'
                 '    }\n')]}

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
 'old_loop': "2026-12-06: 389/39 against the source's 350/39; 2026-12-06 wt3",
 'areas_in_place': "2026-12-06: 312/10 against the source's 22/0; wt5 session",
 'areas_by_value': "2026-12-06: 96/42 against the source's 87/39",
 'areas_named_result': "2026-12-06: 87/39 against the source's 87/39",
 'areas_single_or': "2026-12-06: 111/59 against the source's 87/39",
 'within_helper_abs': "2026-12-06: 88/40 against the source's 87/39",
 'no_type_local': "2026-12-06: 132/45 against the source's 87/39",
 'voice_jetski_written_out': "2026-12-06: 93/41 against the source's 87/39",
 'voice_ctx_boost': "2026-12-06: 404/43 against the source's 87/39",
 'voice_helper': "2026-12-06: 87/39 against the source's 87/39",
 'seglen_plain': "2026-12-06: 25/2 against the source's 22/0; wt5 session",
 'no_meter': "2026-12-06: 32/0 against the source's 22/0; wt5 session",
 'sfb_local': "2026-12-06: 37/0 against the source's 22/0; wt5 session",
 'type_block': "2026-12-06: 58/0 against the source's 22/0; wt5 session",
 'type_s32': "2026-12-06: 22/3 against the source's 22/0; wt5 session",
 'buoy_before_idx': "2026-12-06: 22/0 against the source's 22/0; wt5 session",
 'buoyIdx_s32': "2026-12-06: 22/0 against the source's 22/0; wt5 session",
 'area_j_call_42': "2026-12-06: 22/0 against the source's 22/0; wt5 session",
 'area_ins_call_42': "2026-12-06: 22/0 against the source's 22/0; wt5 session",
 'area_j_in1_42': "2026-12-06: 312/10 against the source's 22/0; wt5 session",
 'area_stay_in3_42': "2026-12-06: 350/30 against the source's 22/0; wt5 session",
 'area_j_named_42': "2026-12-06: 41/19 against the source's 22/0; wt5 session",
 'type_before_passed': "2026-12-06: 27/0 against the source's 22/0",
 'inplace_sa_after_j_type_first_pad44': "2026-12-06: 289/0 against the source's 22/0",
 'inplace_base_inside0': "2026-12-06: 42/1 against the source's 22/0",
 'inplace_base_sa_store_after_armed': "2026-12-06: 299/11 against the source's 22/0",
 'areas_ret_s32_sa_s32_pad44': "2026-12-06: 22/2 against the source's 22/0",
 'areas_ret_u16_pad44': "2026-12-06: 22/0 against the source's 22/0",
 'sa_if_call': "2026-12-06: 727/336 against the source's 22/0"}
