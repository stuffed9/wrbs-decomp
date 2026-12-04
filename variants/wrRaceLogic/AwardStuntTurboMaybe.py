# Spellings tried on wrRaceLogic:AwardStuntTurboMaybe, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'local_after': [('void AwardStuntTurboMaybe(JetSki* jetSki, s32 racer, s32 anim, s32 frame) {\n'
                  '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n',
                  'void AwardStuntTurboMaybe(JetSki* jetSki, s32 racer, s32 animArg, s32 frame) {\n'
                  '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                  '    s32 anim;\n')],
 'local_before': [('void AwardStuntTurboMaybe(JetSki* jetSki, s32 racer, s32 anim, s32 frame) {\n'
                   '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n',
                   'void AwardStuntTurboMaybe(JetSki* jetSki, s32 racer, s32 animArg, s32 frame) {\n'
                   '    s32 anim;\n'
                   '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n')],
 'local_init': [('void AwardStuntTurboMaybe(JetSki* jetSki, s32 racer, s32 anim, s32 frame) {\n'
                 '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n',
                 'void AwardStuntTurboMaybe(JetSki* jetSki, s32 racer, s32 animArg, s32 frame) {\n'
                 '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                 '    s32 anim;\n'),
                ('    anim = jetSki->anim;\n    if (anim == ANIM_HANDSTAND)',
                 '    if ((anim = jetSki->anim) == ANIM_HANDSTAND)')],
 'riderAnim_local': [('void AwardStuntTurboMaybe(JetSki* jetSki, s32 racer, s32 anim, s32 frame) {\n'
                      '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n',
                      'void AwardStuntTurboMaybe(JetSki* jetSki, s32 racer, s32 animArg, s32 frame) {\n'
                      '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                      '    RiderAnim anim;\n')],
 'skel_late': [('void AwardStuntTurboMaybe(JetSki* jetSki, s32 racer, s32 anim, s32 frame) {\n'
                '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n',
                'void AwardStuntTurboMaybe(JetSki* jetSki, s32 racer, s32 anim, s32 frame) {\n    s32 skeleton;\n'),
               ('    anim = jetSki->anim;\n    if (anim == ANIM_HANDSTAND)',
                '    skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                '    anim = jetSki->anim;\n'
                '    if (anim == ANIM_HANDSTAND)')],
 'inline_cancan': [('               frame == RIDER_ANIM_LAST_FRAME(skeleton, anim)) {',
                    '               frame == RiderAnimLastFrame(skeleton, anim)) {')],
 'jetski_cancan': [('               frame == RIDER_ANIM_LAST_FRAME(skeleton, anim)) {',
                    '               frame == JETSKI_ANIM_LAST_FRAME(jetSki, skeleton, anim)) {')],
 'field_cancan': [('               frame == RIDER_ANIM_LAST_FRAME(skeleton, anim)) {',
                   '               frame == RIDER_ANIM_LAST_FRAME(skeleton, jetSki->anim)) {')],
 'field_all_cancan': [('    } else if ((anim == ANIM_LEFT_CANCAN || anim == ANIM_RIGHT_CANCAN) &&\n'
                       '               frame == RIDER_ANIM_LAST_FRAME(skeleton, anim)) {',
                       '    } else if ((jetSki->anim == ANIM_LEFT_CANCAN || jetSki->anim == ANIM_RIGHT_CANCAN) &&\n'
                       '               frame == RIDER_ANIM_LAST_FRAME(skeleton, jetSki->anim)) {')],
 'probe_paramuse': [('    if (jetSki->turboFramesLeft > 0) {\n        return;\n    }\n    anim = jetSki->anim;',
                     '    if (jetSki->turboFramesLeft > 0 || anim < 0) {\n'
                     '        return;\n'
                     '    }\n'
                     '    anim = jetSki->anim;')],
 'probe_reuse': [('    if (jetSki->turboFramesLeft > 0) {\n        return;\n    }\n    anim = jetSki->anim;',
                  '    anim = jetSki->turboFramesLeft;\n'
                  '    if (anim > 0) {\n'
                  '        return;\n'
                  '    }\n'
                  '    anim = jetSki->anim;')],
 'dead_first': [('    if (jetSki->turboFramesLeft > 0) {\n        return;\n    }\n    anim = jetSki->anim;',
                 '    anim = jetSki->anim;\n'
                 '    if (jetSki->turboFramesLeft > 0) {\n'
                 '        return;\n'
                 '    }\n'
                 '    anim = jetSki->anim;')],
 'frame_reuse_nope': [('    if (jetSki->turboFramesLeft > 0) {\n        return;\n    }\n    anim = jetSki->anim;',
                       '    if (jetSki->turboFramesLeft > 0) {\n'
                       '        return;\n'
                       '    }\n'
                       '    anim = jetSki->anim;\n'
                       '    if (0) {}')],
 'local_init (2)': [('void AwardStuntTurboMaybe(JetSki* jetSki, s32 racer, s32 anim, s32 frame) {\n'
                     '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n',
                     'void AwardStuntTurboMaybe(JetSki* jetSki, s32 racer, s32 animArg, s32 frame) {\n'
                     '    s32 skeleton = jetSki->e00_riderOrSkeletonIndexMaybe;\n'
                     '    s32 anim = jetSki->anim;\n'),
                    ('    anim = jetSki->anim;\n    if (anim == ANIM_HANDSTAND)', '    if (anim == ANIM_HANDSTAND)')],
 'no_early': [('    if (jetSki->turboFramesLeft > 0) {\n        return;\n    }\n    anim = jetSki->anim;\n',
               '    if (jetSki->turboFramesLeft > 0) {\n'
               '        return;\n'
               '    } else {\n'
               '    anim = jetSki->anim;\n'
               '    }\n')],
 'swap eq': [('    } else if ((anim == ANIM_LEFT_CANCAN || anim == ANIM_RIGHT_CANCAN) &&\n'
              '               frame == RIDER_ANIM_LAST_FRAME(skeleton, anim)) {\n',
              '    } else if ((anim == ANIM_LEFT_CANCAN || anim == ANIM_RIGHT_CANCAN) &&\n'
              '               RIDER_ANIM_LAST_FRAME(skeleton, anim) == frame) {\n')],
 'range': [('    } else if ((anim == ANIM_LEFT_CANCAN || anim == ANIM_RIGHT_CANCAN) &&\n'
            '               frame == RIDER_ANIM_LAST_FRAME(skeleton, anim)) {\n',
            '    } else if (anim >= ANIM_LEFT_CANCAN && anim <= ANIM_RIGHT_CANCAN && frame == '
            'RIDER_ANIM_LAST_FRAME(skeleton, anim)) {\n')],
 'index first': [('    } else if ((anim == ANIM_LEFT_CANCAN || anim == ANIM_RIGHT_CANCAN) &&\n'
                  '               frame == RIDER_ANIM_LAST_FRAME(skeleton, anim)) {\n',
                  '    } else if ((anim == ANIM_LEFT_CANCAN || anim == ANIM_RIGHT_CANCAN) &&\n'
                  '               frame == (RiderAnimSets[skeleton])[IS_TRACKED_RIDER_ANIM(anim) ? anim : '
                  'ANIM_JANKY]->tracks[0]->numFrames - 1) {\n')]}

TRIED = {'local_after': "2026-12-04: 8/1 against the source's 8/1; seeded from an earlier agent's scratch file",
 'local_before': "2026-12-04: 8/1 against the source's 8/1; seeded from an earlier agent's scratch file",
 'local_init': "2026-12-04: 8/1 against the source's 8/1; seeded from an earlier agent's scratch file",
 'riderAnim_local': "2026-12-04: 8/1 against the source's 8/1; seeded from an earlier agent's scratch file",
 'skel_late': "2026-12-04: 13/4 against the source's 8/1; seeded from an earlier agent's scratch file",
 'inline_cancan': "2026-12-04: 15/8 against the source's 8/1; seeded from an earlier agent's scratch file",
 'jetski_cancan': "2026-12-04: 8/1 against the source's 8/1; seeded from an earlier agent's scratch file",
 'field_cancan': "2026-12-04: 82/2 against the source's 8/1; seeded from an earlier agent's scratch file",
 'field_all_cancan': "2026-12-04: 8/1 against the source's 8/1; seeded from an earlier agent's scratch file",
 'probe_paramuse': "2026-12-04: 120/113 against the source's 8/1; seeded from an earlier agent's scratch file",
 'probe_reuse': "2026-12-04: 0/0 against the source's 8/1; seeded from an earlier agent's scratch file",
 'dead_first': "2026-12-04: 8/1 against the source's 8/1; seeded from an earlier agent's scratch file",
 'frame_reuse_nope': "2026-12-04: 8/1 against the source's 8/1; seeded from an earlier agent's scratch file",
 'local_init (2)': "2026-12-04: 10/3 against the source's 8/1; seeded from an earlier agent's scratch file",
 'no_early': "2026-12-04: 8/1 against the source's 8/1; seeded from an earlier agent's scratch file",
 'swap eq': "2026-12-04: 8/1 against the source's 8/1; seeded from an earlier agent's scratch file",
 'range': "2026-12-04: 11/4 against the source's 8/1; seeded from an earlier agent's scratch file",
 'index first': "2026-12-04: 8/1 against the source's 8/1; seeded from an earlier agent's scratch file"}
