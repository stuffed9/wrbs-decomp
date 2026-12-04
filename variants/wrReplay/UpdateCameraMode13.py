# Spellings tried on wrReplay:UpdateCameraMode13, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'swap prev cur': [('        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &prev, CosSmoothstep(t - '
                    '1.0f / (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0)));\n'
                    '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s);\n',
                    '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s);\n'
                    '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &prev, CosSmoothstep(t - '
                    '1.0f / (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0)));\n')],
 'cur CosSmoothstep(t)': [('        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s);\n',
                           '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, '
                           'CosSmoothstep(t));\n')],
 'next >=': [('if (next > 1.0f) {', 'if (next >= 1.0f) {')],
 'cur s2 local': [('    f32 waveY;\n', '    f32 waveY;\n    f32 s2;\n'),
                  ('    if (t >= 1.0f) {\n', '    s2 = s;\n    if (t >= 1.0f) {\n'),
                  ('        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s);\n',
                   '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s2);\n')],
 'cur s2 in branch': [('    f32 waveY;\n', '    f32 waveY;\n    f32 s2;\n'),
                      ('    if (t >= 1.0f) {\n', '    if (t >= 1.0f) {\n        s2 = s;\n'),
                      ('        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s);\n',
                       '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s2);\n')],
 'pos s2': [('    f32 waveY;\n', '    f32 waveY;\n    f32 s2;\n'),
            ('    u = 1.0f - s;\n', '    u = 1.0f - s;\n    s2 = s;\n'),
            ('&CurrentShots[PlayerWindowToRender].pos, s);', '&CurrentShots[PlayerWindowToRender].pos, s2);')],
 'GetCubicBezier local u in b0, b1': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                                       '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n',
                                       '    f32 u = 1.0f - t;\n'
                                       '    f32 b0 = (1.0f - t) * (1.0f - t) * u;\n'
                                       '    f32 b1 = 3.0f * t * u * (1.0f - t);\n')],
 'helper with u (b1 u*u), cur': [('void UpdateCameraMode13(void) {\n',
                                  'static void GetCubicBezierU(Vec* ctrl, Vec* out, f32 t, f32 u) {\n'
                                  '    f32 b0 = (1.0f - t) * (1.0f - t) * u;\n'
                                  '    f32 b1 = 3.0f * t * u * u;\n'
                                  '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                                  '    f32 b3 = t * t * t;\n'
                                  '\n'
                                  '    out->x = b0 * ctrl[0].x + b1 * ctrl[1].x + b2 * ctrl[2].x + b3 * ctrl[3].x;\n'
                                  '    out->y = b0 * ctrl[0].y + b1 * ctrl[1].y + b2 * ctrl[2].y + b3 * ctrl[3].y;\n'
                                  '    out->z = b0 * ctrl[0].z + b1 * ctrl[1].z + b2 * ctrl[2].z + b3 * ctrl[3].z;\n'
                                  '}\n'
                                  '\n'
                                  'void UpdateCameraMode13(void) {\n'),
                                 ('        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s);\n',
                                  '        GetCubicBezierU(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s, '
                                  'u);\n')],
 'helper with u, cur': [('void UpdateCameraMode13(void) {\n',
                         'static void GetCubicBezierU(Vec* ctrl, Vec* out, f32 t, f32 u) {\n'
                         '    f32 b0 = (1.0f - t) * (1.0f - t) * u;\n'
                         '    f32 b1 = 3.0f * t * u * (1.0f - t);\n'
                         '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                         '    f32 b3 = t * t * t;\n'
                         '\n'
                         '    out->x = b0 * ctrl[0].x + b1 * ctrl[1].x + b2 * ctrl[2].x + b3 * ctrl[3].x;\n'
                         '    out->y = b0 * ctrl[0].y + b1 * ctrl[1].y + b2 * ctrl[2].y + b3 * ctrl[3].y;\n'
                         '    out->z = b0 * ctrl[0].z + b1 * ctrl[1].z + b2 * ctrl[2].z + b3 * ctrl[3].z;\n'
                         '}\n'
                         '\n'
                         'void UpdateCameraMode13(void) {\n'),
                        ('        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s);\n',
                         '        GetCubicBezierU(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s, u);\n')],
 'helper with u, pos': [('void UpdateCameraMode13(void) {\n',
                         'static void GetCubicBezierU(Vec* ctrl, Vec* out, f32 t, f32 u) {\n'
                         '    f32 b0 = (1.0f - t) * (1.0f - t) * u;\n'
                         '    f32 b1 = 3.0f * t * u * (1.0f - t);\n'
                         '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                         '    f32 b3 = t * t * t;\n'
                         '\n'
                         '    out->x = b0 * ctrl[0].x + b1 * ctrl[1].x + b2 * ctrl[2].x + b3 * ctrl[3].x;\n'
                         '    out->y = b0 * ctrl[0].y + b1 * ctrl[1].y + b2 * ctrl[2].y + b3 * ctrl[3].y;\n'
                         '    out->z = b0 * ctrl[0].z + b1 * ctrl[1].z + b2 * ctrl[2].z + b3 * ctrl[3].z;\n'
                         '}\n'
                         '\n'
                         'void UpdateCameraMode13(void) {\n'),
                        ('    GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                         '&CurrentShots[PlayerWindowToRender].pos, s);\n',
                         '    GetCubicBezierU(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                         '&CurrentShots[PlayerWindowToRender].pos, s, u);\n')],
 'next in waveY': [('        next = t + 1.0f / (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0);\n'
                    '        if (next > 1.0f) {\n'
                    '            next = 1.0f;\n'
                    '        }\n'
                    '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                    '&CurrentShots[PlayerWindowToRender].lookAt, CosSmoothstep(next));\n',
                    '        waveY = t + 1.0f / (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0);\n'
                    '        if (waveY > 1.0f) {\n'
                    '            waveY = 1.0f;\n'
                    '        }\n'
                    '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                    '&CurrentShots[PlayerWindowToRender].lookAt, CosSmoothstep(waveY));\n'),
                   ('    f32 next;\n', '')]}

TRIED = {'swap prev cur': "2026-12-04: 221/96 against the source's 183/44; seeded from an earlier agent's scratch file",
 'cur CosSmoothstep(t)': "2026-12-04: 231/138 against the source's 183/44; seeded from an earlier agent's scratch file",
 'next >=': "2026-12-04: 185/46 against the source's 183/44; seeded from an earlier agent's scratch file",
 'cur s2 local': "2026-12-04: 183/49 against the source's 183/44; seeded from an earlier agent's scratch file",
 'cur s2 in branch': "2026-12-04: 183/49 against the source's 183/44; seeded from an earlier agent's scratch file",
 'pos s2': "2026-12-04: 183/49 against the source's 183/44; seeded from an earlier agent's scratch file",
 'GetCubicBezier local u in b0, b1': "2026-12-04: 53/30 against the source's 183/44; body no developer writes; shows "
                                     'the trees the original had; fakematch',
 'helper with u (b1 u*u), cur': "2026-12-04: 3/1 against the source's 183/44; body no developer writes; shows the "
                                'trees the original had; fakematch',
 'helper with u, cur': "2026-12-04: 3/1 against the source's 183/44; body no developer writes; shows the trees the "
                       'original had; fakematch',
 'helper with u, pos': "2026-12-04: 3/1 against the source's 183/44; body no developer writes; shows the trees the "
                       'original had; fakematch',
 'next in waveY': "2026-12-04: 180/43 against the source's 183/44; later web for next; 0 with a helper-with-u entry"}
