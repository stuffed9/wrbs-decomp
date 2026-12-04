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
            ('&CurrentShots[PlayerWindowToRender].pos, s);', '&CurrentShots[PlayerWindowToRender].pos, s2);')]}

TRIED = {'swap prev cur': "2026-12-04: 221/96 against the source's 183/44; seeded from an earlier agent's scratch file",
 'cur CosSmoothstep(t)': "2026-12-04: 231/138 against the source's 183/44; seeded from an earlier agent's scratch file",
 'next >=': "2026-12-04: 185/46 against the source's 183/44; seeded from an earlier agent's scratch file",
 'cur s2 local': "2026-12-04: 183/49 against the source's 183/44; seeded from an earlier agent's scratch file",
 'cur s2 in branch': "2026-12-04: 183/49 against the source's 183/44; seeded from an earlier agent's scratch file",
 'pos s2': "2026-12-04: 183/49 against the source's 183/44; seeded from an earlier agent's scratch file"}
