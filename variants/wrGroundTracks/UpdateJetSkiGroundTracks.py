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
           '                right = jetSki->hullPoints + rightIdx;\n')]}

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
 'if_7': "2026-12-04: 153/22 against the source's 129/2; seeded from an earlier agent's scratch file",
 'pts': "2026-12-04: 188/23 against the source's 129/2; seeded from an earlier agent's scratch file",
 'verts_first': "2026-12-04: 129/2 against the source's 129/2; seeded from an earlier agent's scratch file",
 'verts_mid': "2026-12-04: 129/2 against the source's 129/2; seeded from an earlier agent's scratch file",
 'right_first': "2026-12-04: 129/2 against the source's 129/2; seeded from an earlier agent's scratch file",
 'plus': "2026-12-04: 129/2 against the source's 129/2; seeded from an earlier agent's scratch file"}
