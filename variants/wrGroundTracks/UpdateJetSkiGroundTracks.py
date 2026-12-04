# Spellings tried on wrGroundTracks:UpdateJetSkiGroundTracks, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'added first': [('        points = jetSki->hullPoints;\n        added = FALSE;\n',
                  '        added = FALSE;\n        points = jetSki->hullPoints;\n')],
 'sw_only': [('                leftIdx = GroundTrackHullPointIdxMaybe[3];\n'
              '                rightIdx = GroundTrackHullPointIdxMaybe2[0];\n',
              '                rightIdx = GroundTrackHullPointIdxMaybe2[0];\n'
              '                leftIdx = GroundTrackHullPointIdxMaybe[3];\n'),
             ('                leftIdx = GroundTrackHullPointIdxMaybe[0];\n'
              '                rightIdx = GroundTrackHullPointIdxMaybe2[3];\n',
              '                rightIdx = GroundTrackHullPointIdxMaybe2[3];\n'
              '                leftIdx = GroundTrackHullPointIdxMaybe[0];\n')],
 'reuse': [('                len = 1.0f / sqrtf(dx * dx + dz * dz);\n',
            '                len = sqrtf(dx * dx + dz * dz);\n                len = 1.0f / len;\n')],
 'inv': [('    f32 len;\n', '    f32 len;\n    f32 inv;\n'),
         ('                len = 1.0f / sqrtf(dx * dx + dz * dz);\n',
          '                len = sqrtf(dx * dx + dz * dz);\n                inv = 1.0f / len;\n'),
         ('                dx *= len;\n                dz *= len;\n',
          '                dx *= inv;\n                dz *= inv;\n')],
 'inv_first': [('    f32 len;\n', '    f32 inv;\n    f32 len;\n'),
               ('                len = 1.0f / sqrtf(dx * dx + dz * dz);\n',
                '                len = sqrtf(dx * dx + dz * dz);\n                inv = 1.0f / len;\n'),
               ('                dx *= len;\n                dz *= len;\n',
                '                dx *= inv;\n                dz *= inv;\n')],
 'sq': [('                len = 1.0f / sqrtf(dx * dx + dz * dz);\n',
         '                len = dx * dx + dz * dz;\n'
         '                len = sqrtf(len);\n'
         '                len = 1.0f / len;\n')],
 'cond_abs': [('            dotA = ABS(dotA);\n', ''),
              ('            dotB = ABS(dotB);\n', ''),
              ('            if (dotA > dotB) {\n', '            if (ABS(dotA) > ABS(dotB)) {\n')],
 'a_pos': [('            dotA = ABS(dotA);\n',
            '            if (dotA < 0.0f) {\n                dotA = -dotA;\n            }\n')],
 'b_pos': [('            dotB = ABS(dotB);\n',
            '            if (dotB < 0.0f) {\n                dotB = -dotB;\n            }\n')],
 'ab_pos': [('            dotA = ABS(dotA);\n',
             '            if (dotA < 0.0f) {\n                dotA = -dotA;\n            }\n'),
            ('            dotB = ABS(dotB);\n',
             '            if (dotB < 0.0f) {\n                dotB = -dotB;\n            }\n')],
 'tern': [('                if (CurWeatherParams->skyId != 1 && CurWeatherParams->skyId != 3 &&\n'
           '                    CurWeatherParams->skyId != 8 && CurWeatherParams->skyId != 9) {\n'
           '                    tex = lbl_8016DA20[type][0];\n'
           '                } else {\n'
           '                    tex = lbl_8016DA20[type][1];\n'
           '                }\n',
           '                tex = (CurWeatherParams->skyId != 1 && CurWeatherParams->skyId != 3 &&\n'
           '                       CurWeatherParams->skyId != 8 && CurWeatherParams->skyId != 9)\n'
           '                          ? lbl_8016DA20[type][0]\n'
           '                          : lbl_8016DA20[type][1];\n')],
 'tern_idx': [('                if (CurWeatherParams->skyId != 1 && CurWeatherParams->skyId != 3 &&\n'
               '                    CurWeatherParams->skyId != 8 && CurWeatherParams->skyId != 9) {\n'
               '                    tex = lbl_8016DA20[type][0];\n'
               '                } else {\n'
               '                    tex = lbl_8016DA20[type][1];\n'
               '                }\n',
               '                tex = lbl_8016DA20[type][(CurWeatherParams->skyId != 1 && CurWeatherParams->skyId != 3 '
               '&&\n'
               '                                         CurWeatherParams->skyId != 8 && CurWeatherParams->skyId != '
               '9)\n'
               '                                            ? 0\n'
               '                                            : 1];\n')],
 'if_5': [('        b5 = HullPointLeavesTrack(points, &GroundTrackHullPointIdxMaybe2[1]) ? 32 : 0;\n',
           '        if (HullPointLeavesTrack(points, &GroundTrackHullPointIdxMaybe2[1])) {\n'
           '            b5 = 32;\n'
           '        } else {\n'
           '            b5 = 0;\n'
           '        }\n')],
 'if_6': [('        b6 = HullPointLeavesTrack(points, &GroundTrackHullPointIdxMaybe2[2]) ? 64 : 0;\n',
           '        if (HullPointLeavesTrack(points, &GroundTrackHullPointIdxMaybe2[2])) {\n'
           '            b6 = 64;\n'
           '        } else {\n'
           '            b6 = 0;\n'
           '        }\n')],
 'if_7': [('        b7 = HullPointLeavesTrack(points, &GroundTrackHullPointIdxMaybe2[3]) ? 128 : 0;\n',
           '        if (HullPointLeavesTrack(points, &GroundTrackHullPointIdxMaybe2[3])) {\n'
           '            b7 = 128;\n'
           '        } else {\n'
           '            b7 = 0;\n'
           '        }\n')],
 'pts': [('                left = &jetSki->hullPoints[leftIdx];\n'
          '                right = &jetSki->hullPoints[rightIdx];\n',
          '                left = &points[leftIdx];\n                right = &points[rightIdx];\n')],
 'verts_first': [('                left = &jetSki->hullPoints[leftIdx];\n'
                  '                right = &jetSki->hullPoints[rightIdx];\n'
                  '                verts = JetSkiGroundTracksVerts[GameStateFrameCounter & 1][i];\n',
                  '                verts = JetSkiGroundTracksVerts[GameStateFrameCounter & 1][i];\n'
                  '                left = &jetSki->hullPoints[leftIdx];\n'
                  '                right = &jetSki->hullPoints[rightIdx];\n')],
 'verts_mid': [('                left = &jetSki->hullPoints[leftIdx];\n'
                '                right = &jetSki->hullPoints[rightIdx];\n'
                '                verts = JetSkiGroundTracksVerts[GameStateFrameCounter & 1][i];\n',
                '                left = &jetSki->hullPoints[leftIdx];\n'
                '                verts = JetSkiGroundTracksVerts[GameStateFrameCounter & 1][i];\n'
                '                right = &jetSki->hullPoints[rightIdx];\n')],
 'right_first': [('                left = &jetSki->hullPoints[leftIdx];\n'
                  '                right = &jetSki->hullPoints[rightIdx];\n',
                  '                right = &jetSki->hullPoints[rightIdx];\n'
                  '                left = &jetSki->hullPoints[leftIdx];\n')],
 'plus': [('                left = &jetSki->hullPoints[leftIdx];\n'
           '                right = &jetSki->hullPoints[rightIdx];\n',
           '                left = jetSki->hullPoints + leftIdx;\n'
           '                right = jetSki->hullPoints + rightIdx;\n')],
 'b7_inexpr': [('        b7 = HullPointLeavesTrack(points, &GroundTrackHullPointIdxMaybe2[3]) ? 128 : 0;\n', ''),
               ('        mask = b0 | b1 | b2 | b3 | b4 | b5 | b6 | b7;\n',
                '        mask = b0 | b1 | b2 | b3 | b4 | b5 | b6 | (HullPointLeavesTrack(points, '
                '&GroundTrackHullPointIdxMaybe2[3]) ? 128 : 0);\n'),
               ('    s32 b7;\n', '')],
 'mask_or_b7': [('        mask = b0 | b1 | b2 | b3 | b4 | b5 | b6 | b7;\n',
                 '        mask = b0 | b1 | b2 | b3 | b4 | b5 | b6;\n        mask |= b7;\n')],
 'mask_or_b67': [('        mask = b0 | b1 | b2 | b3 | b4 | b5 | b6 | b7;\n',
                  '        mask = b0 | b1 | b2 | b3 | b4 | b5;\n        mask |= b6;\n        mask |= b7;\n')],
 'mask_after_b6': [('        b7 = HullPointLeavesTrack(points, &GroundTrackHullPointIdxMaybe2[3]) ? 128 : 0;\n', ''),
                   ('        mask = b0 | b1 | b2 | b3 | b4 | b5 | b6 | b7;\n',
                    '        mask = b0 | b1 | b2 | b3 | b4 | b5 | b6;\n'
                    '        b7 = HullPointLeavesTrack(points, &GroundTrackHullPointIdxMaybe2[3]) ? 128 : 0;\n'
                    '        mask |= b7;\n')],
 'b67_u16': [('    s32 b6;\n    s32 b7;\n', '    u16 b6;\n    u16 b7;\n')],
 'b6_u16': [('    s32 b6;\n', '    u16 b6;\n')],
 'b7_u16': [('    s32 b7;\n', '    u16 b7;\n')],
 'b67_swapdecl': [('    s32 b6;\n    s32 b7;\n', '    s32 b7;\n    s32 b6;\n')],
 'b7_init': [('        b7 = HullPointLeavesTrack(points, &GroundTrackHullPointIdxMaybe2[3]) ? 128 : 0;\n',
              '        b7 = 0;\n'
              '        if (HullPointLeavesTrack(points, &GroundTrackHullPointIdxMaybe2[3])) {\n'
              '            b7 = 128;\n'
              '        }\n')],
 'b6_init': [('        b6 = HullPointLeavesTrack(points, &GroundTrackHullPointIdxMaybe2[2]) ? 64 : 0;\n',
              '        b6 = 0;\n'
              '        if (HullPointLeavesTrack(points, &GroundTrackHullPointIdxMaybe2[2])) {\n'
              '            b6 = 64;\n'
              '        }\n')],
 'mask_rev': [('        mask = b0 | b1 | b2 | b3 | b4 | b5 | b6 | b7;\n',
               '        mask = b7 | b6 | b5 | b4 | b3 | b2 | b1 | b0;\n')],
 'split1': [('        mask = b0 | b1 | b2 | b3 | b4 | b5 | b6 | b7;\n',
             '        mask = b0;\n'
             '        mask |= b1;\n'
             '        mask |= b2;\n'
             '        mask |= b3;\n'
             '        mask |= b4;\n'
             '        mask |= b5;\n'
             '        mask |= b6;\n'
             '        mask |= b7;\n')],
 'split2': [('        mask = b0 | b1 | b2 | b3 | b4 | b5 | b6 | b7;\n',
             '        mask = b0 | b1;\n'
             '        mask |= b2;\n'
             '        mask |= b3;\n'
             '        mask |= b4;\n'
             '        mask |= b5;\n'
             '        mask |= b6;\n'
             '        mask |= b7;\n')],
 'split3': [('        mask = b0 | b1 | b2 | b3 | b4 | b5 | b6 | b7;\n',
             '        mask = b0 | b1 | b2;\n'
             '        mask |= b3;\n'
             '        mask |= b4;\n'
             '        mask |= b5;\n'
             '        mask |= b6;\n'
             '        mask |= b7;\n')],
 'split4': [('        mask = b0 | b1 | b2 | b3 | b4 | b5 | b6 | b7;\n',
             '        mask = b0 | b1 | b2 | b3;\n'
             '        mask |= b4;\n'
             '        mask |= b5;\n'
             '        mask |= b6;\n'
             '        mask |= b7;\n')],
 'split5': [('        mask = b0 | b1 | b2 | b3 | b4 | b5 | b6 | b7;\n',
             '        mask = b0 | b1 | b2 | b3 | b4;\n'
             '        mask |= b5;\n'
             '        mask |= b6;\n'
             '        mask |= b7;\n')],
 'mask0_all': [('        mask = b0 | b1 | b2 | b3 | b4 | b5 | b6 | b7;\n',
                '        mask = 0;\n'
                '        mask |= b0;\n'
                '        mask |= b1;\n'
                '        mask |= b2;\n'
                '        mask |= b3;\n'
                '        mask |= b4;\n'
                '        mask |= b5;\n'
                '        mask |= b6;\n'
                '        mask |= b7;\n')],
 'b01_then': [('        mask = b0 | b1 | b2 | b3 | b4 | b5 | b6 | b7;\n',
               '        mask = b0 | b1;\n'
               '        mask |= b2 | b3 | b4 | b5;\n'
               '        mask |= b6;\n'
               '        mask |= b7;\n')],
 'split6_comb': [('        mask = b0 | b1 | b2 | b3 | b4 | b5 | b6 | b7;\n',
                  '        mask = b0 | b1 | b2 | b3 | b4 | b5;\n        mask |= b6 | b7;\n')],
 'b5_s16': [('    s32 b5;\n', '    s16 b5;\n')],
 'b5_u8': [('    s32 b5;\n', '    u8 b5;\n')],
 'b5_u32': [('    s32 b5;\n', '    u32 b5;\n')],
 'b5_int': [('    s32 b5;\n', '    int b5;\n')],
 'b5_s8': [('    s32 b5;\n', '    s8 b5;\n')],
 'b5_BOOL': [('    s32 b5;\n', '    BOOL b5;\n')],
 'b6_s16': [('    s32 b6;\n', '    s16 b6;\n')],
 'b6_u8': [('    s32 b6;\n', '    u8 b6;\n')],
 'b6_u32': [('    s32 b6;\n', '    u32 b6;\n')],
 'b6_int': [('    s32 b6;\n', '    int b6;\n')],
 'b6_s8': [('    s32 b6;\n', '    s8 b6;\n')],
 'b6_BOOL': [('    s32 b6;\n', '    BOOL b6;\n')],
 'b7_s16': [('    s32 b7;\n', '    s16 b7;\n')],
 'b7_u8': [('    s32 b7;\n', '    u8 b7;\n')],
 'b7_u32': [('    s32 b7;\n', '    u32 b7;\n')],
 'b7_int': [('    s32 b7;\n', '    int b7;\n')],
 'b7_s8': [('    s32 b7;\n', '    s8 b7;\n')],
 'b7_BOOL': [('    s32 b7;\n', '    BOOL b7;\n')],
 'all_u32': [('    s32 b0;\n', '    u32 b0;\n'),
             ('    s32 b1;\n', '    u32 b1;\n'),
             ('    s32 b2;\n', '    u32 b2;\n'),
             ('    s32 b3;\n', '    u32 b3;\n'),
             ('    s32 b4;\n', '    u32 b4;\n'),
             ('    s32 b5;\n', '    u32 b5;\n'),
             ('    s32 b6;\n', '    u32 b6;\n'),
             ('    s32 b7;\n', '    u32 b7;\n')],
 'all_int': [('    s32 b0;\n', '    int b0;\n'),
             ('    s32 b1;\n', '    int b1;\n'),
             ('    s32 b2;\n', '    int b2;\n'),
             ('    s32 b3;\n', '    int b3;\n'),
             ('    s32 b4;\n', '    int b4;\n'),
             ('    s32 b5;\n', '    int b5;\n'),
             ('    s32 b6;\n', '    int b6;\n'),
             ('    s32 b7;\n', '    int b7;\n')],
 'all_s16': [('    s32 b0;\n', '    s16 b0;\n'),
             ('    s32 b1;\n', '    s16 b1;\n'),
             ('    s32 b2;\n', '    s16 b2;\n'),
             ('    s32 b3;\n', '    s16 b3;\n'),
             ('    s32 b4;\n', '    s16 b4;\n'),
             ('    s32 b5;\n', '    s16 b5;\n'),
             ('    s32 b6;\n', '    s16 b6;\n'),
             ('    s32 b7;\n', '    s16 b7;\n')],
 'mask_u32': [('    u16 mask;\n', '    u32 mask;\n')],
 'mask_s32': [('    u16 mask;\n', '    s32 mask;\n')],
 'mask_u8': [('    u16 mask;\n', '    u8 mask;\n')]}

TRIED = {'added first': "2026-12-04: 129/2 against the source's 129/2; seeded from an earlier agent's scratch file",
 'sw_only': "2026-12-04: 137/2 against the source's 129/2; seeded from an earlier agent's scratch file",
 'reuse': "2026-12-04: 129/2 against the source's 129/2; seeded from an earlier agent's scratch file",
 'inv': "2026-12-04: 138/11 against the source's 129/2; seeded from an earlier agent's scratch file",
 'inv_first': "2026-12-04: 138/11 against the source's 129/2; seeded from an earlier agent's scratch file",
 'sq': "2026-12-04: 218/119 against the source's 129/2; seeded from an earlier agent's scratch file",
 'cond_abs': "2026-12-04: 228/37 against the source's 129/2; seeded from an earlier agent's scratch file",
 'a_pos': "2026-12-04: 210/121 against the source's 129/2; seeded from an earlier agent's scratch file",
 'b_pos': "2026-12-04: 203/114 against the source's 129/2; seeded from an earlier agent's scratch file",
 'ab_pos': "2026-12-04: 216/87 against the source's 129/2; seeded from an earlier agent's scratch file",
 'tern': "2026-12-04: 185/46 against the source's 129/2; seeded from an earlier agent's scratch file",
 'tern_idx': "2026-12-04: 201/60 against the source's 129/2; seeded from an earlier agent's scratch file",
 'if_5': "2026-12-04: 153/22 against the source's 129/2; seeded from an earlier agent's scratch file",
 'if_6': "2026-12-04: 282/22 against the source's 129/2; seeded from an earlier agent's scratch file",
 'if_7': "2026-12-05: 49/22 against the source's 25/2",
 'pts': "2026-12-04: 188/23 against the source's 129/2; seeded from an earlier agent's scratch file",
 'verts_first': "2026-12-04: 129/2 against the source's 129/2; seeded from an earlier agent's scratch file",
 'verts_mid': "2026-12-04: 129/2 against the source's 129/2; seeded from an earlier agent's scratch file",
 'right_first': "2026-12-04: 129/2 against the source's 129/2; seeded from an earlier agent's scratch file",
 'plus': "2026-12-04: 129/2 against the source's 129/2; seeded from an earlier agent's scratch file",
 'b7_inexpr': "2026-12-05: 48/22 against the source's 25/2",
 'mask_or_b7': "2026-12-05: 34/3 against the source's 25/2",
 'mask_or_b67': "2026-12-05: 12/1 against the source's 25/2",
 'mask_after_b6': "2026-12-05: 96/29 against the source's 25/2",
 'b67_u16': "2026-12-05: 32/6 against the source's 25/2",
 'b6_u16': "2026-12-05: 40/14 against the source's 25/2",
 'b7_u16': "2026-12-05: 33/10 against the source's 25/2",
 'b67_swapdecl': "2026-12-05: 25/2 against the source's 25/2",
 'b7_init': "2026-12-05: 264/167 against the source's 25/2",
 'b6_init': "2026-12-05: 233/178 against the source's 25/2",
 'mask_rev': "2026-12-05: 33/2 against the source's 25/2",
 'split1': "2026-12-05: 25/2 against the source's 25/2",
 'split2': "2026-12-05: 24/1 against the source's 25/2",
 'split3': "2026-12-05: 24/1 against the source's 25/2",
 'split4': "2026-12-05: 23/1 against the source's 25/2",
 'split5': "2026-12-05: 13/1 against the source's 25/2",
 'mask0_all': "2026-12-05: 24/1 against the source's 25/2",
 'b01_then': "2026-12-05: 32/1 against the source's 25/2",
 'split6_comb': "2026-12-05: 12/1 against the source's 25/2",
 'b5_s16': "2026-12-05: 122/18 against the source's 25/2",
 'b5_u8': "2026-12-05: 122/18 against the source's 25/2",
 'b5_u32': "2026-12-05: 25/2 against the source's 25/2",
 'b5_int': "2026-12-05: 34/11 against the source's 25/2",
 'b5_s8': "2026-12-05: 122/18 against the source's 25/2",
 'b5_BOOL': "2026-12-05: 34/11 against the source's 25/2",
 'b6_s16': "2026-12-05: 40/14 against the source's 25/2",
 'b6_u8': "2026-12-05: 34/8 against the source's 25/2",
 'b6_u32': "2026-12-05: 25/2 against the source's 25/2",
 'b6_int': "2026-12-05: 34/11 against the source's 25/2",
 'b6_s8': "2026-12-05: 34/8 against the source's 25/2",
 'b6_BOOL': "2026-12-05: 34/11 against the source's 25/2",
 'b7_s16': "2026-12-05: 33/10 against the source's 25/2",
 'b7_u8': "2026-12-05: 50/23 against the source's 25/2",
 'b7_u32': "2026-12-05: 25/2 against the source's 25/2",
 'b7_int': "2026-12-05: 25/2 against the source's 25/2",
 'b7_s8': "2026-12-05: 50/23 against the source's 25/2",
 'b7_BOOL': "2026-12-05: 25/2 against the source's 25/2",
 'all_u32': "2026-12-05: 25/2 against the source's 25/2",
 'all_int': "2026-12-05: 49/22 against the source's 25/2",
 'all_s16': "2026-12-05: 215/30 against the source's 25/2",
 'mask_u32': "2026-12-05: 91/5 against the source's 25/2",
 'mask_s32': "2026-12-05: 26/4 against the source's 25/2",
 'mask_u8': "2026-12-05: 26/3 against the source's 25/2"}
