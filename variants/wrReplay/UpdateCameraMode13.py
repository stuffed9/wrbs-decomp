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
                   ('    f32 next;\n', '')],
 'cur manual uuu': [('        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s);\n',
                     '        cur.x = u * u * u * CurrentShots[PlayerWindowToRender].ctrlPoints[0].x + 3.0f * s * u * '
                     'u * CurrentShots[PlayerWindowToRender].ctrlPoints[1].x + 3.0f * s * s * u * '
                     'CurrentShots[PlayerWindowToRender].ctrlPoints[2].x + s * s * s * '
                     'CurrentShots[PlayerWindowToRender].ctrlPoints[3].x;\n'
                     '        cur.y = u * u * u * CurrentShots[PlayerWindowToRender].ctrlPoints[0].y + 3.0f * s * u * '
                     'u * CurrentShots[PlayerWindowToRender].ctrlPoints[1].y + 3.0f * s * s * u * '
                     'CurrentShots[PlayerWindowToRender].ctrlPoints[2].y + s * s * s * '
                     'CurrentShots[PlayerWindowToRender].ctrlPoints[3].y;\n'
                     '        cur.z = u * u * u * CurrentShots[PlayerWindowToRender].ctrlPoints[0].z + 3.0f * s * u * '
                     'u * CurrentShots[PlayerWindowToRender].ctrlPoints[1].z + 3.0f * s * s * u * '
                     'CurrentShots[PlayerWindowToRender].ctrlPoints[2].z + s * s * s * '
                     'CurrentShots[PlayerWindowToRender].ctrlPoints[3].z;\n')],
 'cur manual uuu2': [('        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s);\n',
                      '        cur.x = u * u * u * CurrentShots[PlayerWindowToRender].ctrlPoints[0].x + 3.0f * u * u * '
                      's * CurrentShots[PlayerWindowToRender].ctrlPoints[1].x + 3.0f * u * s * s * '
                      'CurrentShots[PlayerWindowToRender].ctrlPoints[2].x + s * s * s * '
                      'CurrentShots[PlayerWindowToRender].ctrlPoints[3].x;\n'
                      '        cur.y = u * u * u * CurrentShots[PlayerWindowToRender].ctrlPoints[0].y + 3.0f * u * u * '
                      's * CurrentShots[PlayerWindowToRender].ctrlPoints[1].y + 3.0f * u * s * s * '
                      'CurrentShots[PlayerWindowToRender].ctrlPoints[2].y + s * s * s * '
                      'CurrentShots[PlayerWindowToRender].ctrlPoints[3].y;\n'
                      '        cur.z = u * u * u * CurrentShots[PlayerWindowToRender].ctrlPoints[0].z + 3.0f * u * u * '
                      's * CurrentShots[PlayerWindowToRender].ctrlPoints[1].z + 3.0f * u * s * s * '
                      'CurrentShots[PlayerWindowToRender].ctrlPoints[2].z + s * s * s * '
                      'CurrentShots[PlayerWindowToRender].ctrlPoints[3].z;\n')],
 'cur manual weights locals': [('    f32 waveY;\n',
                                '    f32 waveY;\n    f32 b0;\n    f32 b1;\n    f32 b2;\n    f32 b3;\n'),
                               ('        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s);\n',
                                '        b0 = u * u * u;\n'
                                '        b1 = 3.0f * s * u * u;\n'
                                '        b2 = 3.0f * s * s * u;\n'
                                '        b3 = s * s * s;\n'
                                '        cur.x = b0 * CurrentShots[PlayerWindowToRender].ctrlPoints[0].x + b1 * '
                                'CurrentShots[PlayerWindowToRender].ctrlPoints[1].x + b2 * '
                                'CurrentShots[PlayerWindowToRender].ctrlPoints[2].x + b3 * '
                                'CurrentShots[PlayerWindowToRender].ctrlPoints[3].x;\n'
                                '        cur.y = b0 * CurrentShots[PlayerWindowToRender].ctrlPoints[0].y + b1 * '
                                'CurrentShots[PlayerWindowToRender].ctrlPoints[1].y + b2 * '
                                'CurrentShots[PlayerWindowToRender].ctrlPoints[2].y + b3 * '
                                'CurrentShots[PlayerWindowToRender].ctrlPoints[3].y;\n'
                                '        cur.z = b0 * CurrentShots[PlayerWindowToRender].ctrlPoints[0].z + b1 * '
                                'CurrentShots[PlayerWindowToRender].ctrlPoints[1].z + b2 * '
                                'CurrentShots[PlayerWindowToRender].ctrlPoints[2].z + b3 * '
                                'CurrentShots[PlayerWindowToRender].ctrlPoints[3].z;\n')],
 'pos manual uuu': [('    GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                     '&CurrentShots[PlayerWindowToRender].pos, s);\n',
                     '    CurrentShots[PlayerWindowToRender].pos.x = u * u * u * '
                     'CurrentShots[PlayerWindowToRender].ctrlPoints[0].x + 3.0f * s * u * u * '
                     'CurrentShots[PlayerWindowToRender].ctrlPoints[1].x + 3.0f * s * s * u * '
                     'CurrentShots[PlayerWindowToRender].ctrlPoints[2].x + s * s * s * '
                     'CurrentShots[PlayerWindowToRender].ctrlPoints[3].x;\n'
                     '    CurrentShots[PlayerWindowToRender].pos.y = u * u * u * '
                     'CurrentShots[PlayerWindowToRender].ctrlPoints[0].y + 3.0f * s * u * u * '
                     'CurrentShots[PlayerWindowToRender].ctrlPoints[1].y + 3.0f * s * s * u * '
                     'CurrentShots[PlayerWindowToRender].ctrlPoints[2].y + s * s * s * '
                     'CurrentShots[PlayerWindowToRender].ctrlPoints[3].y;\n'
                     '    CurrentShots[PlayerWindowToRender].pos.z = u * u * u * '
                     'CurrentShots[PlayerWindowToRender].ctrlPoints[0].z + 3.0f * s * u * u * '
                     'CurrentShots[PlayerWindowToRender].ctrlPoints[1].z + 3.0f * s * s * u * '
                     'CurrentShots[PlayerWindowToRender].ctrlPoints[2].z + s * s * s * '
                     'CurrentShots[PlayerWindowToRender].ctrlPoints[3].z;\n')],
 'pos manual uuu2': [('    GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                      '&CurrentShots[PlayerWindowToRender].pos, s);\n',
                      '    CurrentShots[PlayerWindowToRender].pos.x = u * u * u * '
                      'CurrentShots[PlayerWindowToRender].ctrlPoints[0].x + 3.0f * u * u * s * '
                      'CurrentShots[PlayerWindowToRender].ctrlPoints[1].x + 3.0f * u * s * s * '
                      'CurrentShots[PlayerWindowToRender].ctrlPoints[2].x + s * s * s * '
                      'CurrentShots[PlayerWindowToRender].ctrlPoints[3].x;\n'
                      '    CurrentShots[PlayerWindowToRender].pos.y = u * u * u * '
                      'CurrentShots[PlayerWindowToRender].ctrlPoints[0].y + 3.0f * u * u * s * '
                      'CurrentShots[PlayerWindowToRender].ctrlPoints[1].y + 3.0f * u * s * s * '
                      'CurrentShots[PlayerWindowToRender].ctrlPoints[2].y + s * s * s * '
                      'CurrentShots[PlayerWindowToRender].ctrlPoints[3].y;\n'
                      '    CurrentShots[PlayerWindowToRender].pos.z = u * u * u * '
                      'CurrentShots[PlayerWindowToRender].ctrlPoints[0].z + 3.0f * u * u * s * '
                      'CurrentShots[PlayerWindowToRender].ctrlPoints[1].z + 3.0f * u * s * s * '
                      'CurrentShots[PlayerWindowToRender].ctrlPoints[2].z + s * s * s * '
                      'CurrentShots[PlayerWindowToRender].ctrlPoints[3].z;\n')],
 'cur 1-u': [('        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s);\n',
              '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, 1.0f - u);\n')],
 'pos 1-u': [('    GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
              '&CurrentShots[PlayerWindowToRender].pos, s);\n',
              '    GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
              '&CurrentShots[PlayerWindowToRender].pos, 1.0f - u);\n')],
 'u after pos': [('    u = 1.0f - s;\n'
                  '    CurrentShots[PlayerWindowToRender].fov = u * CurrentShots[PlayerWindowToRender].fovStart + s * '
                  'CurrentShots[PlayerWindowToRender].fovEnd;\n'
                  '    GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                  '&CurrentShots[PlayerWindowToRender].pos, s);\n',
                  '    CurrentShots[PlayerWindowToRender].fov = (1.0f - s) * '
                  'CurrentShots[PlayerWindowToRender].fovStart + s * CurrentShots[PlayerWindowToRender].fovEnd;\n'
                  '    GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                  '&CurrentShots[PlayerWindowToRender].pos, s);\n'
                  '    u = 1.0f - s;\n')],
 'u, fov after pos': [('    u = 1.0f - s;\n'
                       '    CurrentShots[PlayerWindowToRender].fov = u * CurrentShots[PlayerWindowToRender].fovStart + '
                       's * CurrentShots[PlayerWindowToRender].fovEnd;\n'
                       '    GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                       '&CurrentShots[PlayerWindowToRender].pos, s);\n',
                       '    GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                       '&CurrentShots[PlayerWindowToRender].pos, s);\n'
                       '    u = 1.0f - s;\n'
                       '    CurrentShots[PlayerWindowToRender].fov = u * CurrentShots[PlayerWindowToRender].fovStart + '
                       's * CurrentShots[PlayerWindowToRender].fovEnd;\n')],
 'u after cur branch': [('    u = 1.0f - s;\n'
                         '    CurrentShots[PlayerWindowToRender].fov = u * CurrentShots[PlayerWindowToRender].fovStart '
                         '+ s * CurrentShots[PlayerWindowToRender].fovEnd;\n',
                         '    CurrentShots[PlayerWindowToRender].fov = (1.0f - s) * '
                         'CurrentShots[PlayerWindowToRender].fovStart + s * '
                         'CurrentShots[PlayerWindowToRender].fovEnd;\n'),
                        ('    CurrentShots[PlayerWindowToRender].pitch = u *',
                         '    u = 1.0f - s;\n    CurrentShots[PlayerWindowToRender].pitch = u *')],
 'u before pos, fov first': [('    u = 1.0f - s;\n'
                              '    CurrentShots[PlayerWindowToRender].fov = u * '
                              'CurrentShots[PlayerWindowToRender].fovStart + s * '
                              'CurrentShots[PlayerWindowToRender].fovEnd;\n',
                              '    CurrentShots[PlayerWindowToRender].fov = (1.0f - s) * '
                              'CurrentShots[PlayerWindowToRender].fovStart + s * '
                              'CurrentShots[PlayerWindowToRender].fovEnd;\n'
                              '    u = 1.0f - s;\n')],
 'next in t': [('        next = t + 1.0f / (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0);\n'
                '        if (next > 1.0f) {\n'
                '            next = 1.0f;\n'
                '        }\n'
                '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                '&CurrentShots[PlayerWindowToRender].lookAt, CosSmoothstep(next));\n',
                '        t = t + 1.0f / (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0);\n'
                '        if (t > 1.0f) {\n'
                '            t = 1.0f;\n'
                '        }\n'
                '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                '&CurrentShots[PlayerWindowToRender].lookAt, CosSmoothstep(t));\n'),
               ('    f32 next;\n', '')],
 'next in t +=': [('        next = t + 1.0f / (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0);\n'
                   '        if (next > 1.0f) {\n'
                   '            next = 1.0f;\n'
                   '        }\n'
                   '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                   '&CurrentShots[PlayerWindowToRender].lookAt, CosSmoothstep(next));\n',
                   '        t += 1.0f / (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0);\n'
                   '        if (t > 1.0f) {\n'
                   '            t = 1.0f;\n'
                   '        }\n'
                   '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                   '&CurrentShots[PlayerWindowToRender].lookAt, CosSmoothstep(t));\n'),
                  ('    f32 next;\n', '')],
 'local u all': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                  '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                  '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                  '    f32 b3 = t * t * t;\n',
                  '    f32 u = 1.0f - t;\n'
                  '    f32 b0 = u * u * u;\n'
                  '    f32 b1 = 3.0f * t * u * u;\n'
                  '    f32 b2 = 3.0f * t * t * u;\n'
                  '    f32 b3 = t * t * t;\n')],
 'local u all, decl first': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                              '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                              '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                              '    f32 b3 = t * t * t;\n',
                              '    f32 u = 1.0f - t;\n'
                              '    f32 b0, b1, b2, b3;\n'
                              '    b0 = u * u * u;\n'
                              '    b1 = 3.0f * t * u * u;\n'
                              '    b2 = 3.0f * t * t * u;\n'
                              '    b3 = t * t * t;\n')],
 'u2 t2': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
            '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
            '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
            '    f32 b3 = t * t * t;\n',
            '    f32 u = 1.0f - t;\n'
            '    f32 u2 = u * u;\n'
            '    f32 t2 = t * t;\n'
            '    f32 b0 = u2 * u;\n'
            '    f32 b1 = 3.0f * t * u2;\n'
            '    f32 b2 = 3.0f * t2 * u;\n'
            '    f32 b3 = t2 * t;\n')],
 'param u reassigned': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                         '    f32 b3 = t * t * t;\n',
                         '    f32 u = 1.0f - t;\n'
                         '    f32 b0 = u * u * u;\n'
                         '    f32 b1 = 3.0f * u * u * t;\n'
                         '    f32 b2 = 3.0f * u * t * t;\n'
                         '    f32 b3 = t * t * t;\n')],
 'inline weights': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                     '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                     '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                     '    f32 b3 = t * t * t;\n'
                     '\n'
                     '    out->x = b0 * ctrl[0].x + b1 * ctrl[1].x + b2 * ctrl[2].x + b3 * ctrl[3].x;\n'
                     '    out->y = b0 * ctrl[0].y + b1 * ctrl[1].y + b2 * ctrl[2].y + b3 * ctrl[3].y;\n'
                     '    out->z = b0 * ctrl[0].z + b1 * ctrl[1].z + b2 * ctrl[2].z + b3 * ctrl[3].z;\n',
                     '    f32 u = 1.0f - t;\n'
                     '\n'
                     '    out->x = u * u * u * ctrl[0].x + 3.0f * t * u * u * ctrl[1].x + 3.0f * t * t * u * ctrl[2].x '
                     '+ t * t * t * ctrl[3].x;\n'
                     '    out->y = u * u * u * ctrl[0].y + 3.0f * t * u * u * ctrl[1].y + 3.0f * t * t * u * ctrl[2].y '
                     '+ t * t * t * ctrl[3].y;\n'
                     '    out->z = u * u * u * ctrl[0].z + 3.0f * t * u * u * ctrl[1].z + 3.0f * t * t * u * ctrl[2].z '
                     '+ t * t * t * ctrl[3].z;\n')],
 'b order 3210': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                   '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                   '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                   '    f32 b3 = t * t * t;\n',
                   '    f32 b3 = t * t * t;\n'
                   '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                   '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                   '    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n')],
 'helper allu cur': [('void UpdateCameraMode13(void) {\n',
                      'static void GetCubicBezierU(Vec* ctrl, Vec* out, f32 t, f32 u) {\n'
                      '    f32 b0 = u * u * u;\n'
                      '    f32 b1 = 3.0f * t * u * u;\n'
                      '    f32 b2 = 3.0f * t * t * u;\n'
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
 'helper allu pos': [('void UpdateCameraMode13(void) {\n',
                      'static void GetCubicBezierU(Vec* ctrl, Vec* out, f32 t, f32 u) {\n'
                      '    f32 b0 = u * u * u;\n'
                      '    f32 b1 = 3.0f * t * u * u;\n'
                      '    f32 b2 = 3.0f * t * t * u;\n'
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
 'kill store via cast before cur': [('        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, '
                                     's);\n',
                                     '        *(s32*)&CurrentShots[PlayerWindowToRender].lookAt.x = 0;\n'
                                     '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, '
                                     's);\n')],
 'kill call before cur': [('        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s);\n',
                           '        PSMTXIdentity(CurViewMtx);\n'
                           '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s);\n')],
 'kill store via cast before branch': [('    if (t >= 1.0f) {\n',
                                        '    *(s32*)&CurrentShots[PlayerWindowToRender].lookAt.x = 0;\n'
                                        '    if (t >= 1.0f) {\n')],
 'kill reassign u before cur': [('        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s);\n',
                                 '        u = 1.0f - s;\n'
                                 '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s);\n')],
 'kill reassign s before cur': [('        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s);\n',
                                 '        s = s;\n'
                                 '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s);\n')],
 'next ternary': [('        next = t + 1.0f / (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0);\n'
                   '        if (next > 1.0f) {\n'
                   '            next = 1.0f;\n'
                   '        }\n'
                   '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                   '&CurrentShots[PlayerWindowToRender].lookAt, CosSmoothstep(next));\n',
                   '        next = t + 1.0f / (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0);\n'
                   '        next = next > 1.0f ? 1.0f : next;\n'
                   '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                   '&CurrentShots[PlayerWindowToRender].lookAt, CosSmoothstep(next));\n')],
 'next ternary inline': [('        next = t + 1.0f / (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0);\n'
                          '        if (next > 1.0f) {\n'
                          '            next = 1.0f;\n'
                          '        }\n'
                          '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                          '&CurrentShots[PlayerWindowToRender].lookAt, CosSmoothstep(next));\n',
                          '        next = t + 1.0f / (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0) > '
                          '1.0f ? 1.0f : t + 1.0f / (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0);\n'
                          '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                          '&CurrentShots[PlayerWindowToRender].lookAt, CosSmoothstep(next));\n')],
 'next block local': [('        next = t + 1.0f / (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0);\n'
                       '        if (next > 1.0f) {\n'
                       '            next = 1.0f;\n'
                       '        }\n'
                       '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                       '&CurrentShots[PlayerWindowToRender].lookAt, CosSmoothstep(next));\n',
                       '        f32 next = t + 1.0f / (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0);\n'
                       '        if (next > 1.0f) {\n'
                       '            next = 1.0f;\n'
                       '        }\n'
                       '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                       '&CurrentShots[PlayerWindowToRender].lookAt, CosSmoothstep(next));\n'),
                      ('    f32 next;\n', '')],
 'next if else': [('        next = t + 1.0f / (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0);\n'
                   '        if (next > 1.0f) {\n'
                   '            next = 1.0f;\n'
                   '        }\n'
                   '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                   '&CurrentShots[PlayerWindowToRender].lookAt, CosSmoothstep(next));\n',
                   '        if (t + 1.0f / (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0) > 1.0f) {\n'
                   '            next = 1.0f;\n'
                   '        } else {\n'
                   '            next = t + 1.0f / (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0);\n'
                   '        }\n'
                   '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                   '&CurrentShots[PlayerWindowToRender].lookAt, CosSmoothstep(next));\n')],
 'next decl first': [('    f32 next;\n', ''), ('    Vec up = {', '    f32 next;\n    Vec up = {')],
 'next decl after t': [('    f32 next;\n', ''), ('    f32 t;\n', '    f32 t;\n    f32 next;\n')],
 'next decl last': [('    f32 next;\n', ''), ('    f32 waveY;\n', '    f32 waveY;\n    f32 next;\n')],
 'next in s?': [('        next = t + 1.0f / (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0);\n'
                 '        if (next > 1.0f) {\n'
                 '            next = 1.0f;\n'
                 '        }\n'
                 '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                 '&CurrentShots[PlayerWindowToRender].lookAt, CosSmoothstep(next));\n',
                 '        next = t + 1.0f / (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0);\n'
                 '        if (next > 1.0f) {\n'
                 '            next = 1.0f;\n'
                 '        }\n'
                 '        next = CosSmoothstep(next);\n'
                 '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                 '&CurrentShots[PlayerWindowToRender].lookAt, CosSmoothstep(next));\n')],
 'cse off whole function': [('void UpdateCameraMode13(void) {',
                             '#pragma opt_common_subs off\nvoid UpdateCameraMode13(void) {')],
 'cse off pair around cur': [('        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s);\n',
                              '#pragma opt_common_subs off\n'
                              '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s);\n'
                              '#pragma opt_common_subs on\n')]}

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
 'next in waveY': "2026-12-04: 180/43 against the source's 183/44; later web for next; 0 with a helper-with-u entry",
 'cur manual uuu': "2026-12-05: 292/148 against the source's 183/44",
 'cur manual uuu2': "2026-12-05: 325/142 against the source's 183/44",
 'cur manual weights locals': "2026-12-05: 292/153 against the source's 183/44",
 'pos manual uuu': "2026-12-05: 153/69 against the source's 183/44",
 'pos manual uuu2': "2026-12-05: 200/69 against the source's 183/44",
 'cur 1-u': "2026-12-05: 165/59 against the source's 183/44",
 'pos 1-u': "2026-12-05: 174/76 against the source's 183/44",
 'u after pos': "2026-12-05: 183/49 against the source's 183/44",
 'u, fov after pos': "2026-12-05: 227/85 against the source's 183/44",
 'u after cur branch': "2026-12-05: 183/49 against the source's 183/44",
 'u before pos, fov first': "2026-12-05: 183/49 against the source's 183/44",
 'next in t': "2026-12-05: 184/44 against the source's 183/44",
 'next in t +=': "2026-12-05: 184/44 against the source's 183/44",
 'local u all': "2026-12-05: 125/45 against the source's 183/44",
 'local u all, decl first': "2026-12-05: 125/45 against the source's 183/44",
 'u2 t2': "2026-12-05: 236/80 against the source's 183/44",
 'param u reassigned': "2026-12-05: 202/70 against the source's 183/44",
 'inline weights': "2026-12-05: 204/66 against the source's 183/44",
 'b order 3210': "2026-12-05: 239/48 against the source's 183/44",
 'helper allu cur': "2026-12-05: 148/35 against the source's 183/44; fakematch",
 'helper allu pos': "2026-12-05: 148/35 against the source's 183/44; fakematch",
 'kill store via cast before cur': "2026-12-06: 225/102 against the source's 183/44; fakematch",
 'kill call before cur': "2026-12-06: 230/97 against the source's 183/44; fakematch",
 'kill store via cast before branch': "2026-12-06: 195/65 against the source's 183/44; fakematch",
 'kill reassign u before cur': "2026-12-06: 183/44 against the source's 183/44; fakematch",
 'kill reassign s before cur': "2026-12-06: 170/57 against the source's 183/44; fakematch",
 'next ternary': "2026-12-06: 204/50 against the source's 183/44",
 'next ternary inline': "2026-12-06: 191/51 against the source's 183/44",
 'next block local': "2026-12-06: 183/44 against the source's 183/44",
 'next if else': "2026-12-06: 189/50 against the source's 183/44",
 'next decl first': "2026-12-06: 183/44 against the source's 183/44",
 'next decl after t': "2026-12-06: 183/44 against the source's 183/44",
 'next decl last': "2026-12-06: 183/44 against the source's 183/44",
 'next in s?': "2026-12-06: 191/45 against the source's 183/44",
 'cse off whole function': "2026-12-07: 622/414 against the source's 183/44; fakematch",
 'cse off pair around cur': "2026-12-07: 183/44 against the source's 183/44; fakematch"}
