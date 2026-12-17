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
                              '#pragma opt_common_subs on\n')],
 'u0 t30 uu0 tt0 df1': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                         '    f32 b3 = t * t * t;\n',
                         '    f32 b0, b1, b2, b3;\n'
                         '\n'
                         '    b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                         '    b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                         '    b2 = 3.0f * t * t * (1.0f - t);\n'
                         '    b3 = t * t * t;\n')],
 'u0 t30 uu0 tt1 df0': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                         '    f32 b3 = t * t * t;\n',
                         '    f32 tt = t * t;\n'
                         '    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                         '    f32 b3 = tt * t;\n')],
 'u0 t30 uu0 tt1 df1': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                         '    f32 b3 = t * t * t;\n',
                         '    f32 tt, b0, b1, b2, b3;\n'
                         '\n'
                         '    tt = t * t;\n'
                         '    b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                         '    b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                         '    b2 = 3.0f * t * t * (1.0f - t);\n'
                         '    b3 = tt * t;\n')],
 'u0 t30 uu1 tt0 df0': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                         '    f32 b3 = t * t * t;\n',
                         '    f32 uu = (1.0f - t) * (1.0f - t);\n'
                         '    f32 b0 = uu * (1.0f - t);\n'
                         '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                         '    f32 b3 = t * t * t;\n')],
 'u0 t30 uu1 tt0 df1': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                         '    f32 b3 = t * t * t;\n',
                         '    f32 uu, b0, b1, b2, b3;\n'
                         '\n'
                         '    uu = (1.0f - t) * (1.0f - t);\n'
                         '    b0 = uu * (1.0f - t);\n'
                         '    b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                         '    b2 = 3.0f * t * t * (1.0f - t);\n'
                         '    b3 = t * t * t;\n')],
 'u0 t30 uu1 tt1 df0': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                         '    f32 b3 = t * t * t;\n',
                         '    f32 uu = (1.0f - t) * (1.0f - t);\n'
                         '    f32 tt = t * t;\n'
                         '    f32 b0 = uu * (1.0f - t);\n'
                         '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                         '    f32 b3 = tt * t;\n')],
 'u0 t30 uu1 tt1 df1': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                         '    f32 b3 = t * t * t;\n',
                         '    f32 uu, tt, b0, b1, b2, b3;\n'
                         '\n'
                         '    uu = (1.0f - t) * (1.0f - t);\n'
                         '    tt = t * t;\n'
                         '    b0 = uu * (1.0f - t);\n'
                         '    b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                         '    b2 = 3.0f * t * t * (1.0f - t);\n'
                         '    b3 = tt * t;\n')],
 'u0 t31 uu0 tt0 df0': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                         '    f32 b3 = t * t * t;\n',
                         '    f32 t3 = 3.0f * t;\n'
                         '    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b1 = t3 * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b2 = t3 * t * (1.0f - t);\n'
                         '    f32 b3 = t * t * t;\n')],
 'u0 t31 uu0 tt0 df1': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                         '    f32 b3 = t * t * t;\n',
                         '    f32 t3, b0, b1, b2, b3;\n'
                         '\n'
                         '    t3 = 3.0f * t;\n'
                         '    b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                         '    b1 = t3 * (1.0f - t) * (1.0f - t);\n'
                         '    b2 = t3 * t * (1.0f - t);\n'
                         '    b3 = t * t * t;\n')],
 'u0 t31 uu0 tt1 df0': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                         '    f32 b3 = t * t * t;\n',
                         '    f32 t3 = 3.0f * t;\n'
                         '    f32 tt = t * t;\n'
                         '    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b1 = t3 * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b2 = t3 * t * (1.0f - t);\n'
                         '    f32 b3 = tt * t;\n')],
 'u0 t31 uu0 tt1 df1': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                         '    f32 b3 = t * t * t;\n',
                         '    f32 t3, tt, b0, b1, b2, b3;\n'
                         '\n'
                         '    t3 = 3.0f * t;\n'
                         '    tt = t * t;\n'
                         '    b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                         '    b1 = t3 * (1.0f - t) * (1.0f - t);\n'
                         '    b2 = t3 * t * (1.0f - t);\n'
                         '    b3 = tt * t;\n')],
 'u0 t31 uu1 tt0 df0': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                         '    f32 b3 = t * t * t;\n',
                         '    f32 t3 = 3.0f * t;\n'
                         '    f32 uu = (1.0f - t) * (1.0f - t);\n'
                         '    f32 b0 = uu * (1.0f - t);\n'
                         '    f32 b1 = t3 * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b2 = t3 * t * (1.0f - t);\n'
                         '    f32 b3 = t * t * t;\n')],
 'u0 t31 uu1 tt0 df1': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                         '    f32 b3 = t * t * t;\n',
                         '    f32 t3, uu, b0, b1, b2, b3;\n'
                         '\n'
                         '    t3 = 3.0f * t;\n'
                         '    uu = (1.0f - t) * (1.0f - t);\n'
                         '    b0 = uu * (1.0f - t);\n'
                         '    b1 = t3 * (1.0f - t) * (1.0f - t);\n'
                         '    b2 = t3 * t * (1.0f - t);\n'
                         '    b3 = t * t * t;\n')],
 'u0 t31 uu1 tt1 df0': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                         '    f32 b3 = t * t * t;\n',
                         '    f32 t3 = 3.0f * t;\n'
                         '    f32 uu = (1.0f - t) * (1.0f - t);\n'
                         '    f32 tt = t * t;\n'
                         '    f32 b0 = uu * (1.0f - t);\n'
                         '    f32 b1 = t3 * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b2 = t3 * t * (1.0f - t);\n'
                         '    f32 b3 = tt * t;\n')],
 'u0 t31 uu1 tt1 df1': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                         '    f32 b3 = t * t * t;\n',
                         '    f32 t3, uu, tt, b0, b1, b2, b3;\n'
                         '\n'
                         '    t3 = 3.0f * t;\n'
                         '    uu = (1.0f - t) * (1.0f - t);\n'
                         '    tt = t * t;\n'
                         '    b0 = uu * (1.0f - t);\n'
                         '    b1 = t3 * (1.0f - t) * (1.0f - t);\n'
                         '    b2 = t3 * t * (1.0f - t);\n'
                         '    b3 = tt * t;\n')],
 'u1 t30 uu0 tt0 df1': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                         '    f32 b3 = t * t * t;\n',
                         '    f32 u, b0, b1, b2, b3;\n'
                         '\n'
                         '    u = 1.0f - t;\n'
                         '    b0 = u * u * u;\n'
                         '    b1 = 3.0f * t * u * u;\n'
                         '    b2 = 3.0f * t * t * u;\n'
                         '    b3 = t * t * t;\n')],
 'u1 t30 uu0 tt1 df0': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                         '    f32 b3 = t * t * t;\n',
                         '    f32 u = 1.0f - t;\n'
                         '    f32 tt = t * t;\n'
                         '    f32 b0 = u * u * u;\n'
                         '    f32 b1 = 3.0f * t * u * u;\n'
                         '    f32 b2 = 3.0f * t * t * u;\n'
                         '    f32 b3 = tt * t;\n')],
 'u1 t30 uu0 tt1 df1': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                         '    f32 b3 = t * t * t;\n',
                         '    f32 u, tt, b0, b1, b2, b3;\n'
                         '\n'
                         '    u = 1.0f - t;\n'
                         '    tt = t * t;\n'
                         '    b0 = u * u * u;\n'
                         '    b1 = 3.0f * t * u * u;\n'
                         '    b2 = 3.0f * t * t * u;\n'
                         '    b3 = tt * t;\n')],
 'u1 t30 uu1 tt0 df0': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                         '    f32 b3 = t * t * t;\n',
                         '    f32 u = 1.0f - t;\n'
                         '    f32 uu = u * u;\n'
                         '    f32 b0 = uu * u;\n'
                         '    f32 b1 = 3.0f * t * u * u;\n'
                         '    f32 b2 = 3.0f * t * t * u;\n'
                         '    f32 b3 = t * t * t;\n')],
 'u1 t30 uu1 tt0 df1': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                         '    f32 b3 = t * t * t;\n',
                         '    f32 u, uu, b0, b1, b2, b3;\n'
                         '\n'
                         '    u = 1.0f - t;\n'
                         '    uu = u * u;\n'
                         '    b0 = uu * u;\n'
                         '    b1 = 3.0f * t * u * u;\n'
                         '    b2 = 3.0f * t * t * u;\n'
                         '    b3 = t * t * t;\n')],
 'u1 t30 uu1 tt1 df0': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                         '    f32 b3 = t * t * t;\n',
                         '    f32 u = 1.0f - t;\n'
                         '    f32 uu = u * u;\n'
                         '    f32 tt = t * t;\n'
                         '    f32 b0 = uu * u;\n'
                         '    f32 b1 = 3.0f * t * u * u;\n'
                         '    f32 b2 = 3.0f * t * t * u;\n'
                         '    f32 b3 = tt * t;\n')],
 'u1 t30 uu1 tt1 df1': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                         '    f32 b3 = t * t * t;\n',
                         '    f32 u, uu, tt, b0, b1, b2, b3;\n'
                         '\n'
                         '    u = 1.0f - t;\n'
                         '    uu = u * u;\n'
                         '    tt = t * t;\n'
                         '    b0 = uu * u;\n'
                         '    b1 = 3.0f * t * u * u;\n'
                         '    b2 = 3.0f * t * t * u;\n'
                         '    b3 = tt * t;\n')],
 'u1 t31 uu0 tt0 df0': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                         '    f32 b3 = t * t * t;\n',
                         '    f32 u = 1.0f - t;\n'
                         '    f32 t3 = 3.0f * t;\n'
                         '    f32 b0 = u * u * u;\n'
                         '    f32 b1 = t3 * u * u;\n'
                         '    f32 b2 = t3 * t * u;\n'
                         '    f32 b3 = t * t * t;\n')],
 'u1 t31 uu0 tt0 df1': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                         '    f32 b3 = t * t * t;\n',
                         '    f32 u, t3, b0, b1, b2, b3;\n'
                         '\n'
                         '    u = 1.0f - t;\n'
                         '    t3 = 3.0f * t;\n'
                         '    b0 = u * u * u;\n'
                         '    b1 = t3 * u * u;\n'
                         '    b2 = t3 * t * u;\n'
                         '    b3 = t * t * t;\n')],
 'u1 t31 uu0 tt1 df0': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                         '    f32 b3 = t * t * t;\n',
                         '    f32 u = 1.0f - t;\n'
                         '    f32 t3 = 3.0f * t;\n'
                         '    f32 tt = t * t;\n'
                         '    f32 b0 = u * u * u;\n'
                         '    f32 b1 = t3 * u * u;\n'
                         '    f32 b2 = t3 * t * u;\n'
                         '    f32 b3 = tt * t;\n')],
 'u1 t31 uu0 tt1 df1': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                         '    f32 b3 = t * t * t;\n',
                         '    f32 u, t3, tt, b0, b1, b2, b3;\n'
                         '\n'
                         '    u = 1.0f - t;\n'
                         '    t3 = 3.0f * t;\n'
                         '    tt = t * t;\n'
                         '    b0 = u * u * u;\n'
                         '    b1 = t3 * u * u;\n'
                         '    b2 = t3 * t * u;\n'
                         '    b3 = tt * t;\n')],
 'u1 t31 uu1 tt0 df0': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                         '    f32 b3 = t * t * t;\n',
                         '    f32 u = 1.0f - t;\n'
                         '    f32 t3 = 3.0f * t;\n'
                         '    f32 uu = u * u;\n'
                         '    f32 b0 = uu * u;\n'
                         '    f32 b1 = t3 * u * u;\n'
                         '    f32 b2 = t3 * t * u;\n'
                         '    f32 b3 = t * t * t;\n')],
 'u1 t31 uu1 tt0 df1': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                         '    f32 b3 = t * t * t;\n',
                         '    f32 u, t3, uu, b0, b1, b2, b3;\n'
                         '\n'
                         '    u = 1.0f - t;\n'
                         '    t3 = 3.0f * t;\n'
                         '    uu = u * u;\n'
                         '    b0 = uu * u;\n'
                         '    b1 = t3 * u * u;\n'
                         '    b2 = t3 * t * u;\n'
                         '    b3 = t * t * t;\n')],
 'u1 t31 uu1 tt1 df0': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                         '    f32 b3 = t * t * t;\n',
                         '    f32 u = 1.0f - t;\n'
                         '    f32 t3 = 3.0f * t;\n'
                         '    f32 uu = u * u;\n'
                         '    f32 tt = t * t;\n'
                         '    f32 b0 = uu * u;\n'
                         '    f32 b1 = t3 * u * u;\n'
                         '    f32 b2 = t3 * t * u;\n'
                         '    f32 b3 = tt * t;\n')],
 'u1 t31 uu1 tt1 df1': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                         '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                         '    f32 b3 = t * t * t;\n',
                         '    f32 u, t3, uu, tt, b0, b1, b2, b3;\n'
                         '\n'
                         '    u = 1.0f - t;\n'
                         '    t3 = 3.0f * t;\n'
                         '    uu = u * u;\n'
                         '    tt = t * t;\n'
                         '    b0 = uu * u;\n'
                         '    b1 = t3 * u * u;\n'
                         '    b2 = t3 * t * u;\n'
                         '    b3 = tt * t;\n')],
 'no u': [('void UpdateCameraMode13(void) {\n'
           '    Vec up = { 0.0f, 1.0f, 0.0f };\n'
           '    Mtx rot;\n'
           '    Vec cur;\n'
           '    Vec prev;\n'
           '    f32 t;\n'
           '    f32 s;\n'
           '    f32 u;\n'
           '    f32 next;\n'
           '    f32 waveY;\n'
           '\n'
           '    if (CameraCutFlag[PlayerWindowToRender]) {\n'
           '        CurrentShots[PlayerWindowToRender].elapsedTimeFrames = 0.0f;\n'
           '    }\n'
           '    if (IntroCameraActive && NextGameState == 5) {\n'
           '        if (NumReplayCameraShots - 1 == CurrentShotIndex[PlayerWindowToRender]) {\n'
           '            CurrentShots[PlayerWindowToRender].ctrlPoints[3].x = Cameras[PlayerWindowToRender].camPos.x;\n'
           '            CurrentShots[PlayerWindowToRender].ctrlPoints[3].y = Cameras[PlayerWindowToRender].camPos.y;\n'
           '            CurrentShots[PlayerWindowToRender].ctrlPoints[3].z = Cameras[PlayerWindowToRender].camPos.z;\n'
           '            CurrentShots[PlayerWindowToRender].fovEnd = Cameras[PlayerWindowToRender].currentFov;\n'
           '        }\n'
           '    }\n'
           '    t = (CurrentShots[PlayerWindowToRender].elapsedTimeFrames - 30.0f * '
           'CurrentShots[PlayerWindowToRender].segDurationSecs1) /\n'
           '        (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0);\n'
           '    if (t < 0.0f) {\n'
           '        t = 0.0f;\n'
           '    } else if (t > 1.0f - 1.0f / (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0)) {\n'
           '        t = 1.0f - 1.0f / (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0);\n'
           '    }\n'
           '    s = CosSmoothstep(t);\n'
           '    if (IntroCameraActive && NextGameState == 5) {\n'
           '        if (NumReplayCameraShots - 1 == CurrentShotIndex[PlayerWindowToRender]) {\n'
           '            ((f32*)CurrentShots[PlayerWindowToRender].nextShots)[0] = s * '
           'Cameras[PlayerWindowToRender].field9_0x60;\n'
           '            ((f32*)CurrentShots[PlayerWindowToRender].nextShots)[1] = s * '
           'Cameras[PlayerWindowToRender].tiltMaybe;\n'
           '            IntroCamProjOffsetActive = 1;\n'
           '        }\n'
           '    }\n'
           '    u = 1.0f - s;\n'
           '    CurrentShots[PlayerWindowToRender].fov = u * CurrentShots[PlayerWindowToRender].fovStart + s * '
           'CurrentShots[PlayerWindowToRender].fovEnd;\n'
           '    GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &CurrentShots[PlayerWindowToRender].pos, '
           's);\n'
           '    waveY = 40.0f + (CurrentWaterLevel + GetWaveHeightAt(CurrentShots[PlayerWindowToRender].pos.x, '
           'CurrentShots[PlayerWindowToRender].pos.z));\n'
           '    if (CurrentShots[PlayerWindowToRender].followWaves) {\n'
           '        CurrentShots[PlayerWindowToRender].pos.y += waveY - CurrentWaterLevel;\n'
           '    }\n'
           '    if (CurrentShots[PlayerWindowToRender].pos.y < waveY) {\n'
           '        CurrentShots[PlayerWindowToRender].pos.y = waveY;\n'
           '    }\n'
           '    if (t >= 1.0f) {\n'
           '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &prev, CosSmoothstep(t - 1.0f / '
           '(30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0)));\n'
           '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s);\n'
           '        CurrentShots[PlayerWindowToRender].lookAt.x = CurrentShots[PlayerWindowToRender].pos.x + (cur.x - '
           'prev.x);\n'
           '        CurrentShots[PlayerWindowToRender].lookAt.y = CurrentShots[PlayerWindowToRender].pos.y + (cur.y - '
           'prev.y);\n'
           '        CurrentShots[PlayerWindowToRender].lookAt.z = CurrentShots[PlayerWindowToRender].pos.z + (cur.z - '
           'prev.z);\n'
           '    } else {\n'
           '        next = t + 1.0f / (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0);\n'
           '        if (next > 1.0f) {\n'
           '            next = 1.0f;\n'
           '        }\n'
           '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
           '&CurrentShots[PlayerWindowToRender].lookAt, CosSmoothstep(next));\n'
           '    }\n'
           '    CurrentShots[PlayerWindowToRender].pitch = u * CurrentShots[PlayerWindowToRender].pitchStart + s * '
           'CurrentShots[PlayerWindowToRender].pitchEnd;\n'
           '    CurrentShots[PlayerWindowToRender].yaw = u * CurrentShots[PlayerWindowToRender].yawStart + s * '
           'CurrentShots[PlayerWindowToRender].yawEnd;\n'
           '    CurrentShots[PlayerWindowToRender].roll = u * CurrentShots[PlayerWindowToRender].rollStart + s * '
           'CurrentShots[PlayerWindowToRender].rollEnd;\n'
           '    C_MTXLookAt(CurViewMtx, &CurrentShots[PlayerWindowToRender].pos, &up, '
           '&CurrentShots[PlayerWindowToRender].lookAt);\n'
           "    MTXRotRad(rot, 'y', (f32)(M_PI / 180.0) * CurrentShots[PlayerWindowToRender].yaw);\n"
           '    PSMTXConcat(rot, CurViewMtx, CurViewMtx);\n'
           "    MTXRotRad(rot, 'x', (f32)(M_PI / 180.0) * CurrentShots[PlayerWindowToRender].pitch);\n"
           '    PSMTXConcat(rot, CurViewMtx, CurViewMtx);\n'
           "    MTXRotRad(rot, 'z', (f32)(M_PI / 180.0) * CurrentShots[PlayerWindowToRender].roll);\n"
           '    PSMTXConcat(rot, CurViewMtx, CurViewMtx);\n'
           '    CurrentShots[PlayerWindowToRender].forward.x = -CurViewMtx[2][0];\n'
           '    CurrentShots[PlayerWindowToRender].forward.y = -CurViewMtx[2][1];\n'
           '    CurrentShots[PlayerWindowToRender].forward.z = -CurViewMtx[2][2];\n'
           '    CurrentShots[PlayerWindowToRender].up.x = CurViewMtx[1][0];\n'
           '    CurrentShots[PlayerWindowToRender].up.y = CurViewMtx[1][1];\n'
           '    CurrentShots[PlayerWindowToRender].up.z = CurViewMtx[1][2];\n'
           '    CurrentShots[PlayerWindowToRender].lookAt.x = 1000.0f * -CurViewMtx[2][0] + '
           'CurrentShots[PlayerWindowToRender].pos.x;\n'
           '    CurrentShots[PlayerWindowToRender].lookAt.y = 1000.0f * -CurViewMtx[2][1] + '
           'CurrentShots[PlayerWindowToRender].pos.y;\n'
           '    CurrentShots[PlayerWindowToRender].lookAt.z = 1000.0f * -CurViewMtx[2][2] + '
           'CurrentShots[PlayerWindowToRender].pos.z;\n'
           '    if (IntroCameraActive && NextGameState == 5 && NumReplayCameraShots - 1 == '
           'CurrentShotIndex[PlayerWindowToRender]) {\n'
           '        CurrentShots[PlayerWindowToRender].lookAt.x = s * Cameras[PlayerWindowToRender].camLookAt.x + u * '
           'CurrentShots[PlayerWindowToRender].lookAt.x;\n'
           '        CurrentShots[PlayerWindowToRender].lookAt.y = s * Cameras[PlayerWindowToRender].camLookAt.y + u * '
           'CurrentShots[PlayerWindowToRender].lookAt.y;\n'
           '        CurrentShots[PlayerWindowToRender].lookAt.z = s * Cameras[PlayerWindowToRender].camLookAt.z + u * '
           'CurrentShots[PlayerWindowToRender].lookAt.z;\n'
           '        C_MTXLookAt(CurViewMtx, &CurrentShots[PlayerWindowToRender].pos, &up, '
           '&CurrentShots[PlayerWindowToRender].lookAt);\n'
           '        CurrentShots[PlayerWindowToRender].forward.x = -CurViewMtx[2][0];\n'
           '        CurrentShots[PlayerWindowToRender].forward.y = -CurViewMtx[2][1];\n'
           '        CurrentShots[PlayerWindowToRender].forward.z = -CurViewMtx[2][2];\n'
           '        CurrentShots[PlayerWindowToRender].up.x = CurViewMtx[1][0];\n'
           '        CurrentShots[PlayerWindowToRender].up.y = CurViewMtx[1][1];\n'
           '        CurrentShots[PlayerWindowToRender].up.z = CurViewMtx[1][2];\n'
           '    }\n'
           '    CurrentShots[PlayerWindowToRender].elapsedTimeFrames += 1.0f;\n'
           '}\n'
           '\n',
           'void UpdateCameraMode13(void) {\n'
           '    Vec up = { 0.0f, 1.0f, 0.0f };\n'
           '    Mtx rot;\n'
           '    Vec cur;\n'
           '    Vec prev;\n'
           '    f32 t;\n'
           '    f32 s;\n'
           '    f32 next;\n'
           '    f32 waveY;\n'
           '\n'
           '    if (CameraCutFlag[PlayerWindowToRender]) {\n'
           '        CurrentShots[PlayerWindowToRender].elapsedTimeFrames = 0.0f;\n'
           '    }\n'
           '    if (IntroCameraActive && NextGameState == 5) {\n'
           '        if (NumReplayCameraShots - 1 == CurrentShotIndex[PlayerWindowToRender]) {\n'
           '            CurrentShots[PlayerWindowToRender].ctrlPoints[3].x = Cameras[PlayerWindowToRender].camPos.x;\n'
           '            CurrentShots[PlayerWindowToRender].ctrlPoints[3].y = Cameras[PlayerWindowToRender].camPos.y;\n'
           '            CurrentShots[PlayerWindowToRender].ctrlPoints[3].z = Cameras[PlayerWindowToRender].camPos.z;\n'
           '            CurrentShots[PlayerWindowToRender].fovEnd = Cameras[PlayerWindowToRender].currentFov;\n'
           '        }\n'
           '    }\n'
           '    t = (CurrentShots[PlayerWindowToRender].elapsedTimeFrames - 30.0f * '
           'CurrentShots[PlayerWindowToRender].segDurationSecs1) /\n'
           '        (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0);\n'
           '    if (t < 0.0f) {\n'
           '        t = 0.0f;\n'
           '    } else if (t > 1.0f - 1.0f / (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0)) {\n'
           '        t = 1.0f - 1.0f / (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0);\n'
           '    }\n'
           '    s = CosSmoothstep(t);\n'
           '    if (IntroCameraActive && NextGameState == 5) {\n'
           '        if (NumReplayCameraShots - 1 == CurrentShotIndex[PlayerWindowToRender]) {\n'
           '            ((f32*)CurrentShots[PlayerWindowToRender].nextShots)[0] = s * '
           'Cameras[PlayerWindowToRender].field9_0x60;\n'
           '            ((f32*)CurrentShots[PlayerWindowToRender].nextShots)[1] = s * '
           'Cameras[PlayerWindowToRender].tiltMaybe;\n'
           '            IntroCamProjOffsetActive = 1;\n'
           '        }\n'
           '    }\n'
           '    CurrentShots[PlayerWindowToRender].fov = (1.0f - s) * CurrentShots[PlayerWindowToRender].fovStart + s '
           '* CurrentShots[PlayerWindowToRender].fovEnd;\n'
           '    GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &CurrentShots[PlayerWindowToRender].pos, '
           's);\n'
           '    waveY = 40.0f + (CurrentWaterLevel + GetWaveHeightAt(CurrentShots[PlayerWindowToRender].pos.x, '
           'CurrentShots[PlayerWindowToRender].pos.z));\n'
           '    if (CurrentShots[PlayerWindowToRender].followWaves) {\n'
           '        CurrentShots[PlayerWindowToRender].pos.y += waveY - CurrentWaterLevel;\n'
           '    }\n'
           '    if (CurrentShots[PlayerWindowToRender].pos.y < waveY) {\n'
           '        CurrentShots[PlayerWindowToRender].pos.y = waveY;\n'
           '    }\n'
           '    if (t >= 1.0f) {\n'
           '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &prev, CosSmoothstep(t - 1.0f / '
           '(30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0)));\n'
           '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s);\n'
           '        CurrentShots[PlayerWindowToRender].lookAt.x = CurrentShots[PlayerWindowToRender].pos.x + (cur.x - '
           'prev.x);\n'
           '        CurrentShots[PlayerWindowToRender].lookAt.y = CurrentShots[PlayerWindowToRender].pos.y + (cur.y - '
           'prev.y);\n'
           '        CurrentShots[PlayerWindowToRender].lookAt.z = CurrentShots[PlayerWindowToRender].pos.z + (cur.z - '
           'prev.z);\n'
           '    } else {\n'
           '        next = t + 1.0f / (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0);\n'
           '        if (next > 1.0f) {\n'
           '            next = 1.0f;\n'
           '        }\n'
           '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
           '&CurrentShots[PlayerWindowToRender].lookAt, CosSmoothstep(next));\n'
           '    }\n'
           '    CurrentShots[PlayerWindowToRender].pitch = (1.0f - s) * CurrentShots[PlayerWindowToRender].pitchStart '
           '+ s * CurrentShots[PlayerWindowToRender].pitchEnd;\n'
           '    CurrentShots[PlayerWindowToRender].yaw = (1.0f - s) * CurrentShots[PlayerWindowToRender].yawStart + s '
           '* CurrentShots[PlayerWindowToRender].yawEnd;\n'
           '    CurrentShots[PlayerWindowToRender].roll = (1.0f - s) * CurrentShots[PlayerWindowToRender].rollStart + '
           's * CurrentShots[PlayerWindowToRender].rollEnd;\n'
           '    C_MTXLookAt(CurViewMtx, &CurrentShots[PlayerWindowToRender].pos, &up, '
           '&CurrentShots[PlayerWindowToRender].lookAt);\n'
           "    MTXRotRad(rot, 'y', (f32)(M_PI / 180.0) * CurrentShots[PlayerWindowToRender].yaw);\n"
           '    PSMTXConcat(rot, CurViewMtx, CurViewMtx);\n'
           "    MTXRotRad(rot, 'x', (f32)(M_PI / 180.0) * CurrentShots[PlayerWindowToRender].pitch);\n"
           '    PSMTXConcat(rot, CurViewMtx, CurViewMtx);\n'
           "    MTXRotRad(rot, 'z', (f32)(M_PI / 180.0) * CurrentShots[PlayerWindowToRender].roll);\n"
           '    PSMTXConcat(rot, CurViewMtx, CurViewMtx);\n'
           '    CurrentShots[PlayerWindowToRender].forward.x = -CurViewMtx[2][0];\n'
           '    CurrentShots[PlayerWindowToRender].forward.y = -CurViewMtx[2][1];\n'
           '    CurrentShots[PlayerWindowToRender].forward.z = -CurViewMtx[2][2];\n'
           '    CurrentShots[PlayerWindowToRender].up.x = CurViewMtx[1][0];\n'
           '    CurrentShots[PlayerWindowToRender].up.y = CurViewMtx[1][1];\n'
           '    CurrentShots[PlayerWindowToRender].up.z = CurViewMtx[1][2];\n'
           '    CurrentShots[PlayerWindowToRender].lookAt.x = 1000.0f * -CurViewMtx[2][0] + '
           'CurrentShots[PlayerWindowToRender].pos.x;\n'
           '    CurrentShots[PlayerWindowToRender].lookAt.y = 1000.0f * -CurViewMtx[2][1] + '
           'CurrentShots[PlayerWindowToRender].pos.y;\n'
           '    CurrentShots[PlayerWindowToRender].lookAt.z = 1000.0f * -CurViewMtx[2][2] + '
           'CurrentShots[PlayerWindowToRender].pos.z;\n'
           '    if (IntroCameraActive && NextGameState == 5 && NumReplayCameraShots - 1 == '
           'CurrentShotIndex[PlayerWindowToRender]) {\n'
           '        CurrentShots[PlayerWindowToRender].lookAt.x = s * Cameras[PlayerWindowToRender].camLookAt.x + '
           '(1.0f - s) * CurrentShots[PlayerWindowToRender].lookAt.x;\n'
           '        CurrentShots[PlayerWindowToRender].lookAt.y = s * Cameras[PlayerWindowToRender].camLookAt.y + '
           '(1.0f - s) * CurrentShots[PlayerWindowToRender].lookAt.y;\n'
           '        CurrentShots[PlayerWindowToRender].lookAt.z = s * Cameras[PlayerWindowToRender].camLookAt.z + '
           '(1.0f - s) * CurrentShots[PlayerWindowToRender].lookAt.z;\n'
           '        C_MTXLookAt(CurViewMtx, &CurrentShots[PlayerWindowToRender].pos, &up, '
           '&CurrentShots[PlayerWindowToRender].lookAt);\n'
           '        CurrentShots[PlayerWindowToRender].forward.x = -CurViewMtx[2][0];\n'
           '        CurrentShots[PlayerWindowToRender].forward.y = -CurViewMtx[2][1];\n'
           '        CurrentShots[PlayerWindowToRender].forward.z = -CurViewMtx[2][2];\n'
           '        CurrentShots[PlayerWindowToRender].up.x = CurViewMtx[1][0];\n'
           '        CurrentShots[PlayerWindowToRender].up.y = CurViewMtx[1][1];\n'
           '        CurrentShots[PlayerWindowToRender].up.z = CurViewMtx[1][2];\n'
           '    }\n'
           '    CurrentShots[PlayerWindowToRender].elapsedTimeFrames += 1.0f;\n'
           '}\n'
           '\n')],
 'u before pitch': [('void UpdateCameraMode13(void) {\n'
                     '    Vec up = { 0.0f, 1.0f, 0.0f };\n'
                     '    Mtx rot;\n'
                     '    Vec cur;\n'
                     '    Vec prev;\n'
                     '    f32 t;\n'
                     '    f32 s;\n'
                     '    f32 u;\n'
                     '    f32 next;\n'
                     '    f32 waveY;\n'
                     '\n'
                     '    if (CameraCutFlag[PlayerWindowToRender]) {\n'
                     '        CurrentShots[PlayerWindowToRender].elapsedTimeFrames = 0.0f;\n'
                     '    }\n'
                     '    if (IntroCameraActive && NextGameState == 5) {\n'
                     '        if (NumReplayCameraShots - 1 == CurrentShotIndex[PlayerWindowToRender]) {\n'
                     '            CurrentShots[PlayerWindowToRender].ctrlPoints[3].x = '
                     'Cameras[PlayerWindowToRender].camPos.x;\n'
                     '            CurrentShots[PlayerWindowToRender].ctrlPoints[3].y = '
                     'Cameras[PlayerWindowToRender].camPos.y;\n'
                     '            CurrentShots[PlayerWindowToRender].ctrlPoints[3].z = '
                     'Cameras[PlayerWindowToRender].camPos.z;\n'
                     '            CurrentShots[PlayerWindowToRender].fovEnd = '
                     'Cameras[PlayerWindowToRender].currentFov;\n'
                     '        }\n'
                     '    }\n'
                     '    t = (CurrentShots[PlayerWindowToRender].elapsedTimeFrames - 30.0f * '
                     'CurrentShots[PlayerWindowToRender].segDurationSecs1) /\n'
                     '        (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0);\n'
                     '    if (t < 0.0f) {\n'
                     '        t = 0.0f;\n'
                     '    } else if (t > 1.0f - 1.0f / (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0)) '
                     '{\n'
                     '        t = 1.0f - 1.0f / (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0);\n'
                     '    }\n'
                     '    s = CosSmoothstep(t);\n'
                     '    if (IntroCameraActive && NextGameState == 5) {\n'
                     '        if (NumReplayCameraShots - 1 == CurrentShotIndex[PlayerWindowToRender]) {\n'
                     '            ((f32*)CurrentShots[PlayerWindowToRender].nextShots)[0] = s * '
                     'Cameras[PlayerWindowToRender].field9_0x60;\n'
                     '            ((f32*)CurrentShots[PlayerWindowToRender].nextShots)[1] = s * '
                     'Cameras[PlayerWindowToRender].tiltMaybe;\n'
                     '            IntroCamProjOffsetActive = 1;\n'
                     '        }\n'
                     '    }\n'
                     '    u = 1.0f - s;\n'
                     '    CurrentShots[PlayerWindowToRender].fov = u * CurrentShots[PlayerWindowToRender].fovStart + s '
                     '* CurrentShots[PlayerWindowToRender].fovEnd;\n'
                     '    GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                     '&CurrentShots[PlayerWindowToRender].pos, s);\n'
                     '    waveY = 40.0f + (CurrentWaterLevel + '
                     'GetWaveHeightAt(CurrentShots[PlayerWindowToRender].pos.x, '
                     'CurrentShots[PlayerWindowToRender].pos.z));\n'
                     '    if (CurrentShots[PlayerWindowToRender].followWaves) {\n'
                     '        CurrentShots[PlayerWindowToRender].pos.y += waveY - CurrentWaterLevel;\n'
                     '    }\n'
                     '    if (CurrentShots[PlayerWindowToRender].pos.y < waveY) {\n'
                     '        CurrentShots[PlayerWindowToRender].pos.y = waveY;\n'
                     '    }\n'
                     '    if (t >= 1.0f) {\n'
                     '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &prev, CosSmoothstep(t - '
                     '1.0f / (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0)));\n'
                     '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s);\n'
                     '        CurrentShots[PlayerWindowToRender].lookAt.x = CurrentShots[PlayerWindowToRender].pos.x + '
                     '(cur.x - prev.x);\n'
                     '        CurrentShots[PlayerWindowToRender].lookAt.y = CurrentShots[PlayerWindowToRender].pos.y + '
                     '(cur.y - prev.y);\n'
                     '        CurrentShots[PlayerWindowToRender].lookAt.z = CurrentShots[PlayerWindowToRender].pos.z + '
                     '(cur.z - prev.z);\n'
                     '    } else {\n'
                     '        next = t + 1.0f / (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0);\n'
                     '        if (next > 1.0f) {\n'
                     '            next = 1.0f;\n'
                     '        }\n'
                     '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                     '&CurrentShots[PlayerWindowToRender].lookAt, CosSmoothstep(next));\n'
                     '    }\n'
                     '    CurrentShots[PlayerWindowToRender].pitch = u * CurrentShots[PlayerWindowToRender].pitchStart '
                     '+ s * CurrentShots[PlayerWindowToRender].pitchEnd;\n'
                     '    CurrentShots[PlayerWindowToRender].yaw = u * CurrentShots[PlayerWindowToRender].yawStart + s '
                     '* CurrentShots[PlayerWindowToRender].yawEnd;\n'
                     '    CurrentShots[PlayerWindowToRender].roll = u * CurrentShots[PlayerWindowToRender].rollStart + '
                     's * CurrentShots[PlayerWindowToRender].rollEnd;\n'
                     '    C_MTXLookAt(CurViewMtx, &CurrentShots[PlayerWindowToRender].pos, &up, '
                     '&CurrentShots[PlayerWindowToRender].lookAt);\n'
                     "    MTXRotRad(rot, 'y', (f32)(M_PI / 180.0) * CurrentShots[PlayerWindowToRender].yaw);\n"
                     '    PSMTXConcat(rot, CurViewMtx, CurViewMtx);\n'
                     "    MTXRotRad(rot, 'x', (f32)(M_PI / 180.0) * CurrentShots[PlayerWindowToRender].pitch);\n"
                     '    PSMTXConcat(rot, CurViewMtx, CurViewMtx);\n'
                     "    MTXRotRad(rot, 'z', (f32)(M_PI / 180.0) * CurrentShots[PlayerWindowToRender].roll);\n"
                     '    PSMTXConcat(rot, CurViewMtx, CurViewMtx);\n'
                     '    CurrentShots[PlayerWindowToRender].forward.x = -CurViewMtx[2][0];\n'
                     '    CurrentShots[PlayerWindowToRender].forward.y = -CurViewMtx[2][1];\n'
                     '    CurrentShots[PlayerWindowToRender].forward.z = -CurViewMtx[2][2];\n'
                     '    CurrentShots[PlayerWindowToRender].up.x = CurViewMtx[1][0];\n'
                     '    CurrentShots[PlayerWindowToRender].up.y = CurViewMtx[1][1];\n'
                     '    CurrentShots[PlayerWindowToRender].up.z = CurViewMtx[1][2];\n'
                     '    CurrentShots[PlayerWindowToRender].lookAt.x = 1000.0f * -CurViewMtx[2][0] + '
                     'CurrentShots[PlayerWindowToRender].pos.x;\n'
                     '    CurrentShots[PlayerWindowToRender].lookAt.y = 1000.0f * -CurViewMtx[2][1] + '
                     'CurrentShots[PlayerWindowToRender].pos.y;\n'
                     '    CurrentShots[PlayerWindowToRender].lookAt.z = 1000.0f * -CurViewMtx[2][2] + '
                     'CurrentShots[PlayerWindowToRender].pos.z;\n'
                     '    if (IntroCameraActive && NextGameState == 5 && NumReplayCameraShots - 1 == '
                     'CurrentShotIndex[PlayerWindowToRender]) {\n'
                     '        CurrentShots[PlayerWindowToRender].lookAt.x = s * '
                     'Cameras[PlayerWindowToRender].camLookAt.x + u * CurrentShots[PlayerWindowToRender].lookAt.x;\n'
                     '        CurrentShots[PlayerWindowToRender].lookAt.y = s * '
                     'Cameras[PlayerWindowToRender].camLookAt.y + u * CurrentShots[PlayerWindowToRender].lookAt.y;\n'
                     '        CurrentShots[PlayerWindowToRender].lookAt.z = s * '
                     'Cameras[PlayerWindowToRender].camLookAt.z + u * CurrentShots[PlayerWindowToRender].lookAt.z;\n'
                     '        C_MTXLookAt(CurViewMtx, &CurrentShots[PlayerWindowToRender].pos, &up, '
                     '&CurrentShots[PlayerWindowToRender].lookAt);\n'
                     '        CurrentShots[PlayerWindowToRender].forward.x = -CurViewMtx[2][0];\n'
                     '        CurrentShots[PlayerWindowToRender].forward.y = -CurViewMtx[2][1];\n'
                     '        CurrentShots[PlayerWindowToRender].forward.z = -CurViewMtx[2][2];\n'
                     '        CurrentShots[PlayerWindowToRender].up.x = CurViewMtx[1][0];\n'
                     '        CurrentShots[PlayerWindowToRender].up.y = CurViewMtx[1][1];\n'
                     '        CurrentShots[PlayerWindowToRender].up.z = CurViewMtx[1][2];\n'
                     '    }\n'
                     '    CurrentShots[PlayerWindowToRender].elapsedTimeFrames += 1.0f;\n'
                     '}\n'
                     '\n',
                     'void UpdateCameraMode13(void) {\n'
                     '    Vec up = { 0.0f, 1.0f, 0.0f };\n'
                     '    Mtx rot;\n'
                     '    Vec cur;\n'
                     '    Vec prev;\n'
                     '    f32 t;\n'
                     '    f32 s;\n'
                     '    f32 next;\n'
                     '    f32 waveY;\n'
                     '    f32 u;\n'
                     '\n'
                     '    if (CameraCutFlag[PlayerWindowToRender]) {\n'
                     '        CurrentShots[PlayerWindowToRender].elapsedTimeFrames = 0.0f;\n'
                     '    }\n'
                     '    if (IntroCameraActive && NextGameState == 5) {\n'
                     '        if (NumReplayCameraShots - 1 == CurrentShotIndex[PlayerWindowToRender]) {\n'
                     '            CurrentShots[PlayerWindowToRender].ctrlPoints[3].x = '
                     'Cameras[PlayerWindowToRender].camPos.x;\n'
                     '            CurrentShots[PlayerWindowToRender].ctrlPoints[3].y = '
                     'Cameras[PlayerWindowToRender].camPos.y;\n'
                     '            CurrentShots[PlayerWindowToRender].ctrlPoints[3].z = '
                     'Cameras[PlayerWindowToRender].camPos.z;\n'
                     '            CurrentShots[PlayerWindowToRender].fovEnd = '
                     'Cameras[PlayerWindowToRender].currentFov;\n'
                     '        }\n'
                     '    }\n'
                     '    t = (CurrentShots[PlayerWindowToRender].elapsedTimeFrames - 30.0f * '
                     'CurrentShots[PlayerWindowToRender].segDurationSecs1) /\n'
                     '        (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0);\n'
                     '    if (t < 0.0f) {\n'
                     '        t = 0.0f;\n'
                     '    } else if (t > 1.0f - 1.0f / (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0)) '
                     '{\n'
                     '        t = 1.0f - 1.0f / (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0);\n'
                     '    }\n'
                     '    s = CosSmoothstep(t);\n'
                     '    if (IntroCameraActive && NextGameState == 5) {\n'
                     '        if (NumReplayCameraShots - 1 == CurrentShotIndex[PlayerWindowToRender]) {\n'
                     '            ((f32*)CurrentShots[PlayerWindowToRender].nextShots)[0] = s * '
                     'Cameras[PlayerWindowToRender].field9_0x60;\n'
                     '            ((f32*)CurrentShots[PlayerWindowToRender].nextShots)[1] = s * '
                     'Cameras[PlayerWindowToRender].tiltMaybe;\n'
                     '            IntroCamProjOffsetActive = 1;\n'
                     '        }\n'
                     '    }\n'
                     '    CurrentShots[PlayerWindowToRender].fov = (1.0f - s) * '
                     'CurrentShots[PlayerWindowToRender].fovStart + s * CurrentShots[PlayerWindowToRender].fovEnd;\n'
                     '    GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                     '&CurrentShots[PlayerWindowToRender].pos, s);\n'
                     '    waveY = 40.0f + (CurrentWaterLevel + '
                     'GetWaveHeightAt(CurrentShots[PlayerWindowToRender].pos.x, '
                     'CurrentShots[PlayerWindowToRender].pos.z));\n'
                     '    if (CurrentShots[PlayerWindowToRender].followWaves) {\n'
                     '        CurrentShots[PlayerWindowToRender].pos.y += waveY - CurrentWaterLevel;\n'
                     '    }\n'
                     '    if (CurrentShots[PlayerWindowToRender].pos.y < waveY) {\n'
                     '        CurrentShots[PlayerWindowToRender].pos.y = waveY;\n'
                     '    }\n'
                     '    if (t >= 1.0f) {\n'
                     '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &prev, CosSmoothstep(t - '
                     '1.0f / (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0)));\n'
                     '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s);\n'
                     '        CurrentShots[PlayerWindowToRender].lookAt.x = CurrentShots[PlayerWindowToRender].pos.x + '
                     '(cur.x - prev.x);\n'
                     '        CurrentShots[PlayerWindowToRender].lookAt.y = CurrentShots[PlayerWindowToRender].pos.y + '
                     '(cur.y - prev.y);\n'
                     '        CurrentShots[PlayerWindowToRender].lookAt.z = CurrentShots[PlayerWindowToRender].pos.z + '
                     '(cur.z - prev.z);\n'
                     '    } else {\n'
                     '        next = t + 1.0f / (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0);\n'
                     '        if (next > 1.0f) {\n'
                     '            next = 1.0f;\n'
                     '        }\n'
                     '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                     '&CurrentShots[PlayerWindowToRender].lookAt, CosSmoothstep(next));\n'
                     '    }\n'
                     '    u = 1.0f - s;\n'
                     '    CurrentShots[PlayerWindowToRender].pitch = u * CurrentShots[PlayerWindowToRender].pitchStart '
                     '+ s * CurrentShots[PlayerWindowToRender].pitchEnd;\n'
                     '    CurrentShots[PlayerWindowToRender].yaw = u * CurrentShots[PlayerWindowToRender].yawStart + s '
                     '* CurrentShots[PlayerWindowToRender].yawEnd;\n'
                     '    CurrentShots[PlayerWindowToRender].roll = u * CurrentShots[PlayerWindowToRender].rollStart + '
                     's * CurrentShots[PlayerWindowToRender].rollEnd;\n'
                     '    C_MTXLookAt(CurViewMtx, &CurrentShots[PlayerWindowToRender].pos, &up, '
                     '&CurrentShots[PlayerWindowToRender].lookAt);\n'
                     "    MTXRotRad(rot, 'y', (f32)(M_PI / 180.0) * CurrentShots[PlayerWindowToRender].yaw);\n"
                     '    PSMTXConcat(rot, CurViewMtx, CurViewMtx);\n'
                     "    MTXRotRad(rot, 'x', (f32)(M_PI / 180.0) * CurrentShots[PlayerWindowToRender].pitch);\n"
                     '    PSMTXConcat(rot, CurViewMtx, CurViewMtx);\n'
                     "    MTXRotRad(rot, 'z', (f32)(M_PI / 180.0) * CurrentShots[PlayerWindowToRender].roll);\n"
                     '    PSMTXConcat(rot, CurViewMtx, CurViewMtx);\n'
                     '    CurrentShots[PlayerWindowToRender].forward.x = -CurViewMtx[2][0];\n'
                     '    CurrentShots[PlayerWindowToRender].forward.y = -CurViewMtx[2][1];\n'
                     '    CurrentShots[PlayerWindowToRender].forward.z = -CurViewMtx[2][2];\n'
                     '    CurrentShots[PlayerWindowToRender].up.x = CurViewMtx[1][0];\n'
                     '    CurrentShots[PlayerWindowToRender].up.y = CurViewMtx[1][1];\n'
                     '    CurrentShots[PlayerWindowToRender].up.z = CurViewMtx[1][2];\n'
                     '    CurrentShots[PlayerWindowToRender].lookAt.x = 1000.0f * -CurViewMtx[2][0] + '
                     'CurrentShots[PlayerWindowToRender].pos.x;\n'
                     '    CurrentShots[PlayerWindowToRender].lookAt.y = 1000.0f * -CurViewMtx[2][1] + '
                     'CurrentShots[PlayerWindowToRender].pos.y;\n'
                     '    CurrentShots[PlayerWindowToRender].lookAt.z = 1000.0f * -CurViewMtx[2][2] + '
                     'CurrentShots[PlayerWindowToRender].pos.z;\n'
                     '    if (IntroCameraActive && NextGameState == 5 && NumReplayCameraShots - 1 == '
                     'CurrentShotIndex[PlayerWindowToRender]) {\n'
                     '        CurrentShots[PlayerWindowToRender].lookAt.x = s * '
                     'Cameras[PlayerWindowToRender].camLookAt.x + (1.0f - s) * '
                     'CurrentShots[PlayerWindowToRender].lookAt.x;\n'
                     '        CurrentShots[PlayerWindowToRender].lookAt.y = s * '
                     'Cameras[PlayerWindowToRender].camLookAt.y + (1.0f - s) * '
                     'CurrentShots[PlayerWindowToRender].lookAt.y;\n'
                     '        CurrentShots[PlayerWindowToRender].lookAt.z = s * '
                     'Cameras[PlayerWindowToRender].camLookAt.z + (1.0f - s) * '
                     'CurrentShots[PlayerWindowToRender].lookAt.z;\n'
                     '        C_MTXLookAt(CurViewMtx, &CurrentShots[PlayerWindowToRender].pos, &up, '
                     '&CurrentShots[PlayerWindowToRender].lookAt);\n'
                     '        CurrentShots[PlayerWindowToRender].forward.x = -CurViewMtx[2][0];\n'
                     '        CurrentShots[PlayerWindowToRender].forward.y = -CurViewMtx[2][1];\n'
                     '        CurrentShots[PlayerWindowToRender].forward.z = -CurViewMtx[2][2];\n'
                     '        CurrentShots[PlayerWindowToRender].up.x = CurViewMtx[1][0];\n'
                     '        CurrentShots[PlayerWindowToRender].up.y = CurViewMtx[1][1];\n'
                     '        CurrentShots[PlayerWindowToRender].up.z = CurViewMtx[1][2];\n'
                     '    }\n'
                     '    CurrentShots[PlayerWindowToRender].elapsedTimeFrames += 1.0f;\n'
                     '}\n'
                     '\n')],
 'cur ret 14': [('void UpdateCameraMode13(void) {\n',
                 'static f32 OneMinus(f32 t) {\n'
                 '    return 1.0f - t;\n'
                 '}\n'
                 '\n'
                 'static void Bez2(Vec* ctrl, Vec* out, f32 t) {\n'
                 '    f32 b0 = (1.0f - t) * (1.0f - t) * OneMinus(t);\n'
                 '    f32 b1 = 3.0f * t * OneMinus(t) * (1.0f - t);\n'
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
                 '        Bez2(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s);\n')],
 'global ret 14': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                    '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                    '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                    '    f32 b3 = t * t * t;\n',
                    '    f32 b0 = (1.0f - t) * (1.0f - t) * OneMinus(t);\n'
                    '    f32 b1 = 3.0f * t * OneMinus(t) * (1.0f - t);\n'
                    '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                    '    f32 b3 = t * t * t;\n'),
                   ('void GetCubicBezier(Vec* ctrl',
                    'static f32 OneMinus(f32 t) {\n    return 1.0f - t;\n}\n\nvoid GetCubicBezier(Vec* ctrl')],
 'cur ret 34': [('void UpdateCameraMode13(void) {\n',
                 'static f32 OneMinus(f32 t) {\n'
                 '    return 1.0f - t;\n'
                 '}\n'
                 '\n'
                 'static void Bez2(Vec* ctrl, Vec* out, f32 t) {\n'
                 '    f32 b0 = (1.0f - t) * (1.0f - t) * OneMinus(t);\n'
                 '    f32 b1 = 3.0f * t * OneMinus(t) * OneMinus(t);\n'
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
                 '        Bez2(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s);\n')],
 'global ret 34': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                    '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                    '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                    '    f32 b3 = t * t * t;\n',
                    '    f32 b0 = (1.0f - t) * (1.0f - t) * OneMinus(t);\n'
                    '    f32 b1 = 3.0f * t * OneMinus(t) * OneMinus(t);\n'
                    '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                    '    f32 b3 = t * t * t;\n'),
                   ('void GetCubicBezier(Vec* ctrl',
                    'static f32 OneMinus(f32 t) {\n    return 1.0f - t;\n}\n\nvoid GetCubicBezier(Vec* ctrl')],
 'cur ret 77': [('void UpdateCameraMode13(void) {\n',
                 'static f32 OneMinus(f32 t) {\n'
                 '    return 1.0f - t;\n'
                 '}\n'
                 '\n'
                 'static void Bez2(Vec* ctrl, Vec* out, f32 t) {\n'
                 '    f32 b0 = OneMinus(t) * OneMinus(t) * OneMinus(t);\n'
                 '    f32 b1 = 3.0f * t * OneMinus(t) * OneMinus(t);\n'
                 '    f32 b2 = 3.0f * t * t * OneMinus(t);\n'
                 '    f32 b3 = t * t * t;\n'
                 '\n'
                 '    out->x = b0 * ctrl[0].x + b1 * ctrl[1].x + b2 * ctrl[2].x + b3 * ctrl[3].x;\n'
                 '    out->y = b0 * ctrl[0].y + b1 * ctrl[1].y + b2 * ctrl[2].y + b3 * ctrl[3].y;\n'
                 '    out->z = b0 * ctrl[0].z + b1 * ctrl[1].z + b2 * ctrl[2].z + b3 * ctrl[3].z;\n'
                 '}\n'
                 '\n'
                 'void UpdateCameraMode13(void) {\n'),
                ('        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s);\n',
                 '        Bez2(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s);\n')],
 'global ret 77': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                    '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                    '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                    '    f32 b3 = t * t * t;\n',
                    '    f32 b0 = OneMinus(t) * OneMinus(t) * OneMinus(t);\n'
                    '    f32 b1 = 3.0f * t * OneMinus(t) * OneMinus(t);\n'
                    '    f32 b2 = 3.0f * t * t * OneMinus(t);\n'
                    '    f32 b3 = t * t * t;\n'),
                   ('void GetCubicBezier(Vec* ctrl',
                    'static f32 OneMinus(f32 t) {\n    return 1.0f - t;\n}\n\nvoid GetCubicBezier(Vec* ctrl')],
 'cur ret 04': [('void UpdateCameraMode13(void) {\n',
                 'static f32 OneMinus(f32 t) {\n'
                 '    return 1.0f - t;\n'
                 '}\n'
                 '\n'
                 'static void Bez2(Vec* ctrl, Vec* out, f32 t) {\n'
                 '    f32 b0 = (1.0f - t) * (1.0f - t) * OneMinus(t);\n'
                 '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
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
                 '        Bez2(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s);\n')],
 'global ret 04': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                    '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                    '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                    '    f32 b3 = t * t * t;\n',
                    '    f32 b0 = (1.0f - t) * (1.0f - t) * OneMinus(t);\n'
                    '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                    '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                    '    f32 b3 = t * t * t;\n'),
                   ('void GetCubicBezier(Vec* ctrl',
                    'static f32 OneMinus(f32 t) {\n    return 1.0f - t;\n}\n\nvoid GetCubicBezier(Vec* ctrl')],
 'cur ret 10': [('void UpdateCameraMode13(void) {\n',
                 'static f32 OneMinus(f32 t) {\n'
                 '    return 1.0f - t;\n'
                 '}\n'
                 '\n'
                 'static void Bez2(Vec* ctrl, Vec* out, f32 t) {\n'
                 '    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                 '    f32 b1 = 3.0f * t * OneMinus(t) * (1.0f - t);\n'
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
                 '        Bez2(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s);\n')],
 'global ret 10': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                    '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                    '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                    '    f32 b3 = t * t * t;\n',
                    '    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                    '    f32 b1 = 3.0f * t * OneMinus(t) * (1.0f - t);\n'
                    '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                    '    f32 b3 = t * t * t;\n'),
                   ('void GetCubicBezier(Vec* ctrl',
                    'static f32 OneMinus(f32 t) {\n    return 1.0f - t;\n}\n\nvoid GetCubicBezier(Vec* ctrl')],
 'helper local u, b0.3+b1.1, cur': [('void UpdateCameraMode13(void) {\n',
                                     'static void Bez2(Vec* ctrl, Vec* out, f32 t) {\n'
                                     '    f32 u = 1.0f - t;\n'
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
                                    ('        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, '
                                     's);\n',
                                     '        Bez2(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s);\n')],
 'helper local u, b0.3+b1.1, pos': [('void UpdateCameraMode13(void) {\n',
                                     'static void Bez2(Vec* ctrl, Vec* out, f32 t) {\n'
                                     '    f32 u = 1.0f - t;\n'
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
                                     '    Bez2(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                     '&CurrentShots[PlayerWindowToRender].pos, s);\n')],
 'fresh: hand-written cur with mixed weights': [('    Vec cur;\n',
                                                 '    Vec cur;\n'
                                                 '    f32 b0;\n'
                                                 '    f32 b1;\n'
                                                 '    f32 b2;\n'
                                                 '    f32 b3;\n'
                                                 '    Vec* ctrl;\n'),
                                                ('        '
                                                 'GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, '
                                                 's);\n',
                                                 '        ctrl = CurrentShots[PlayerWindowToRender].ctrlPoints;\n'
                                                 '        b0 = (1.0f - s) * (1.0f - s) * u;\n'
                                                 '        b1 = 3.0f * s * u * (1.0f - s);\n'
                                                 '        b2 = 3.0f * s * s * (1.0f - s);\n'
                                                 '        b3 = s * s * s;\n'
                                                 '        cur.x = b0 * ctrl[0].x + b1 * ctrl[1].x + b2 * ctrl[2].x + '
                                                 'b3 * ctrl[3].x;\n'
                                                 '        cur.y = b0 * ctrl[0].y + b1 * ctrl[1].y + b2 * ctrl[2].y + '
                                                 'b3 * ctrl[3].y;\n'
                                                 '        cur.z = b0 * ctrl[0].z + b1 * ctrl[1].z + b2 * ctrl[2].z + '
                                                 'b3 * ctrl[3].z;\n')],
 'fresh: next = t; next += step': [('        next = t + 1.0f / (30.0f * '
                                    'CurrentShots[PlayerWindowToRender].segDurationSecs0);\n'
                                    '        if (next > 1.0f) {\n',
                                    '        next = t;\n'
                                    '        next += 1.0f / (30.0f * '
                                    'CurrentShots[PlayerWindowToRender].segDurationSecs0);\n'
                                    '        if (next > 1.0f) {\n')],
 'fresh: next assigned in the test': [('        next = t + 1.0f / (30.0f * '
                                       'CurrentShots[PlayerWindowToRender].segDurationSecs0);\n'
                                       '        if (next > 1.0f) {\n',
                                       '        if ((next = t + 1.0f / (30.0f * '
                                       'CurrentShots[PlayerWindowToRender].segDurationSecs0)) > 1.0f) {\n')],
 'allu cur, fov expr, u after fov': [('void UpdateCameraMode13(void) {\n',
                                      'static void GetCubicBezierU(Vec* ctrl, Vec* out, f32 t, f32 u) {\n'
                                      '    f32 b0 = u * u * u;\n'
                                      '    f32 b1 = 3.0f * t * u * u;\n'
                                      '    f32 b2 = 3.0f * t * t * u;\n'
                                      '    f32 b3 = t * t * t;\n'
                                      '\n'
                                      '    out->x = b0 * ctrl[0].x + b1 * ctrl[1].x + b2 * ctrl[2].x + b3 * '
                                      'ctrl[3].x;\n'
                                      '    out->y = b0 * ctrl[0].y + b1 * ctrl[1].y + b2 * ctrl[2].y + b3 * '
                                      'ctrl[3].y;\n'
                                      '    out->z = b0 * ctrl[0].z + b1 * ctrl[1].z + b2 * ctrl[2].z + b3 * '
                                      'ctrl[3].z;\n'
                                      '}\n'
                                      '\n'
                                      'void UpdateCameraMode13(void) {\n'),
                                     ('        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, '
                                      's);\n',
                                      '        GetCubicBezierU(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s, '
                                      'u);\n'),
                                     ('    u = 1.0f - s;\n'
                                      '    CurrentShots[PlayerWindowToRender].fov = u * '
                                      'CurrentShots[PlayerWindowToRender].fovStart',
                                      '    CurrentShots[PlayerWindowToRender].fov = (1.0f - s) * '
                                      'CurrentShots[PlayerWindowToRender].fovStart'),
                                     ('+ s * CurrentShots[PlayerWindowToRender].fovEnd;\n',
                                      '+ s * CurrentShots[PlayerWindowToRender].fovEnd;\n    u = 1.0f - s;\n')],
 'allu pos, fov expr, u after fov': [('void UpdateCameraMode13(void) {\n',
                                      'static void GetCubicBezierU(Vec* ctrl, Vec* out, f32 t, f32 u) {\n'
                                      '    f32 b0 = u * u * u;\n'
                                      '    f32 b1 = 3.0f * t * u * u;\n'
                                      '    f32 b2 = 3.0f * t * t * u;\n'
                                      '    f32 b3 = t * t * t;\n'
                                      '\n'
                                      '    out->x = b0 * ctrl[0].x + b1 * ctrl[1].x + b2 * ctrl[2].x + b3 * '
                                      'ctrl[3].x;\n'
                                      '    out->y = b0 * ctrl[0].y + b1 * ctrl[1].y + b2 * ctrl[2].y + b3 * '
                                      'ctrl[3].y;\n'
                                      '    out->z = b0 * ctrl[0].z + b1 * ctrl[1].z + b2 * ctrl[2].z + b3 * '
                                      'ctrl[3].z;\n'
                                      '}\n'
                                      '\n'
                                      'void UpdateCameraMode13(void) {\n'),
                                     ('GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                      '&CurrentShots[PlayerWindowToRender].pos, s);',
                                      'GetCubicBezierU(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                      '&CurrentShots[PlayerWindowToRender].pos, s, u);'),
                                     ('    u = 1.0f - s;\n'
                                      '    CurrentShots[PlayerWindowToRender].fov = u * '
                                      'CurrentShots[PlayerWindowToRender].fovStart',
                                      '    CurrentShots[PlayerWindowToRender].fov = (1.0f - s) * '
                                      'CurrentShots[PlayerWindowToRender].fovStart'),
                                     ('+ s * CurrentShots[PlayerWindowToRender].fovEnd;\n',
                                      '+ s * CurrentShots[PlayerWindowToRender].fovEnd;\n    u = 1.0f - s;\n')],
 'allu both, fov expr, u after fov': [('void UpdateCameraMode13(void) {\n',
                                       'static void GetCubicBezierU(Vec* ctrl, Vec* out, f32 t, f32 u) {\n'
                                       '    f32 b0 = u * u * u;\n'
                                       '    f32 b1 = 3.0f * t * u * u;\n'
                                       '    f32 b2 = 3.0f * t * t * u;\n'
                                       '    f32 b3 = t * t * t;\n'
                                       '\n'
                                       '    out->x = b0 * ctrl[0].x + b1 * ctrl[1].x + b2 * ctrl[2].x + b3 * '
                                       'ctrl[3].x;\n'
                                       '    out->y = b0 * ctrl[0].y + b1 * ctrl[1].y + b2 * ctrl[2].y + b3 * '
                                       'ctrl[3].y;\n'
                                       '    out->z = b0 * ctrl[0].z + b1 * ctrl[1].z + b2 * ctrl[2].z + b3 * '
                                       'ctrl[3].z;\n'
                                       '}\n'
                                       '\n'
                                       'void UpdateCameraMode13(void) {\n'),
                                      ('GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                       '&CurrentShots[PlayerWindowToRender].pos, s);',
                                       'GetCubicBezierU(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                       '&CurrentShots[PlayerWindowToRender].pos, s, u);'),
                                      ('        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, '
                                       's);\n',
                                       '        GetCubicBezierU(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, '
                                       's, u);\n'),
                                      ('    u = 1.0f - s;\n'
                                       '    CurrentShots[PlayerWindowToRender].fov = u * '
                                       'CurrentShots[PlayerWindowToRender].fovStart',
                                       '    CurrentShots[PlayerWindowToRender].fov = (1.0f - s) * '
                                       'CurrentShots[PlayerWindowToRender].fovStart'),
                                      ('+ s * CurrentShots[PlayerWindowToRender].fovEnd;\n',
                                       '+ s * CurrentShots[PlayerWindowToRender].fovEnd;\n    u = 1.0f - s;\n')],
 'allu cur, fov expr, u after pos': [('void UpdateCameraMode13(void) {\n',
                                      'static void GetCubicBezierU(Vec* ctrl, Vec* out, f32 t, f32 u) {\n'
                                      '    f32 b0 = u * u * u;\n'
                                      '    f32 b1 = 3.0f * t * u * u;\n'
                                      '    f32 b2 = 3.0f * t * t * u;\n'
                                      '    f32 b3 = t * t * t;\n'
                                      '\n'
                                      '    out->x = b0 * ctrl[0].x + b1 * ctrl[1].x + b2 * ctrl[2].x + b3 * '
                                      'ctrl[3].x;\n'
                                      '    out->y = b0 * ctrl[0].y + b1 * ctrl[1].y + b2 * ctrl[2].y + b3 * '
                                      'ctrl[3].y;\n'
                                      '    out->z = b0 * ctrl[0].z + b1 * ctrl[1].z + b2 * ctrl[2].z + b3 * '
                                      'ctrl[3].z;\n'
                                      '}\n'
                                      '\n'
                                      'void UpdateCameraMode13(void) {\n'),
                                     ('        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, '
                                      's);\n',
                                      '        GetCubicBezierU(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s, '
                                      'u);\n'),
                                     ('    u = 1.0f - s;\n'
                                      '    CurrentShots[PlayerWindowToRender].fov = u * '
                                      'CurrentShots[PlayerWindowToRender].fovStart',
                                      '    CurrentShots[PlayerWindowToRender].fov = (1.0f - s) * '
                                      'CurrentShots[PlayerWindowToRender].fovStart'),
                                     ('    KeepShotOnWaves();\n    if (t >= 1.0f) {\n',
                                      '    u = 1.0f - s;\n    KeepShotOnWaves();\n    if (t >= 1.0f) {\n')],
 'allu cur, u again in branch': [('void UpdateCameraMode13(void) {\n',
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
                                  '        GetCubicBezierU(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s, '
                                  'u);\n'),
                                 ('    if (t >= 1.0f) {\n', '    if (t >= 1.0f) {\n        u = 1.0f - s;\n')],
 'allu cur, fov expr, u in branch': [('void UpdateCameraMode13(void) {\n',
                                      'static void GetCubicBezierU(Vec* ctrl, Vec* out, f32 t, f32 u) {\n'
                                      '    f32 b0 = u * u * u;\n'
                                      '    f32 b1 = 3.0f * t * u * u;\n'
                                      '    f32 b2 = 3.0f * t * t * u;\n'
                                      '    f32 b3 = t * t * t;\n'
                                      '\n'
                                      '    out->x = b0 * ctrl[0].x + b1 * ctrl[1].x + b2 * ctrl[2].x + b3 * '
                                      'ctrl[3].x;\n'
                                      '    out->y = b0 * ctrl[0].y + b1 * ctrl[1].y + b2 * ctrl[2].y + b3 * '
                                      'ctrl[3].y;\n'
                                      '    out->z = b0 * ctrl[0].z + b1 * ctrl[1].z + b2 * ctrl[2].z + b3 * '
                                      'ctrl[3].z;\n'
                                      '}\n'
                                      '\n'
                                      'void UpdateCameraMode13(void) {\n'),
                                     ('        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, '
                                      's);\n',
                                      '        GetCubicBezierU(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s, '
                                      'u);\n'),
                                     ('    u = 1.0f - s;\n'
                                      '    CurrentShots[PlayerWindowToRender].fov = u * '
                                      'CurrentShots[PlayerWindowToRender].fovStart',
                                      '    CurrentShots[PlayerWindowToRender].fov = (1.0f - s) * '
                                      'CurrentShots[PlayerWindowToRender].fovStart'),
                                     ('    if (t >= 1.0f) {\n', '    if (t >= 1.0f) {\n        u = 1.0f - s;\n')],
 'allu pos, fov expr, u after pos': [('void UpdateCameraMode13(void) {\n',
                                      'static void GetCubicBezierU(Vec* ctrl, Vec* out, f32 t, f32 u) {\n'
                                      '    f32 b0 = u * u * u;\n'
                                      '    f32 b1 = 3.0f * t * u * u;\n'
                                      '    f32 b2 = 3.0f * t * t * u;\n'
                                      '    f32 b3 = t * t * t;\n'
                                      '\n'
                                      '    out->x = b0 * ctrl[0].x + b1 * ctrl[1].x + b2 * ctrl[2].x + b3 * '
                                      'ctrl[3].x;\n'
                                      '    out->y = b0 * ctrl[0].y + b1 * ctrl[1].y + b2 * ctrl[2].y + b3 * '
                                      'ctrl[3].y;\n'
                                      '    out->z = b0 * ctrl[0].z + b1 * ctrl[1].z + b2 * ctrl[2].z + b3 * '
                                      'ctrl[3].z;\n'
                                      '}\n'
                                      '\n'
                                      'void UpdateCameraMode13(void) {\n'),
                                     ('GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                      '&CurrentShots[PlayerWindowToRender].pos, s);',
                                      'GetCubicBezierU(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                      '&CurrentShots[PlayerWindowToRender].pos, s, u);'),
                                     ('    u = 1.0f - s;\n'
                                      '    CurrentShots[PlayerWindowToRender].fov = u * '
                                      'CurrentShots[PlayerWindowToRender].fovStart',
                                      '    CurrentShots[PlayerWindowToRender].fov = (1.0f - s) * '
                                      'CurrentShots[PlayerWindowToRender].fovStart'),
                                     ('    KeepShotOnWaves();\n    if (t >= 1.0f) {\n',
                                      '    u = 1.0f - s;\n    KeepShotOnWaves();\n    if (t >= 1.0f) {\n')],
 'allu both': [('void UpdateCameraMode13(void) {\n',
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
               ('GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                '&CurrentShots[PlayerWindowToRender].pos, s);',
                'GetCubicBezierU(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                '&CurrentShots[PlayerWindowToRender].pos, s, u);'),
               ('        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s);\n',
                '        GetCubicBezierU(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s, u);\n')],
 'allu cur u': [('void UpdateCameraMode13(void) {\n',
                 'static void BezierU(Vec* ctrl, Vec* out, f32 t, f32 u) {\n'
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
                 '        BezierU(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s, u);\n')],
 'allu cur v=u before': [('void UpdateCameraMode13(void) {\n',
                          'static void BezierU(Vec* ctrl, Vec* out, f32 t, f32 u) {\n'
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
                         ('    f32 next;\n', '    f32 next;\n    f32 v;\n'),
                         ('    u = 1.0f - s;\n', '    u = 1.0f - s;\n    v = u;\n'),
                         ('        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s);\n',
                          '        BezierU(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s, v);\n')],
 'allu cur v=u in branch': [('void UpdateCameraMode13(void) {\n',
                             'static void BezierU(Vec* ctrl, Vec* out, f32 t, f32 u) {\n'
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
                            ('    f32 next;\n', '    f32 next;\n    f32 v;\n'),
                            ('    if (t >= 1.0f) {\n', '    if (t >= 1.0f) {\n        v = u;\n'),
                            ('        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s);\n',
                             '        BezierU(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s, v);\n')],
 'allu cur v=1-s in branch': [('void UpdateCameraMode13(void) {\n',
                               'static void BezierU(Vec* ctrl, Vec* out, f32 t, f32 u) {\n'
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
                              ('    f32 next;\n', '    f32 next;\n    f32 v;\n'),
                              ('    if (t >= 1.0f) {\n', '    if (t >= 1.0f) {\n        v = 1.0f - s;\n'),
                              ('        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s);\n',
                               '        BezierU(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s, v);\n')],
 'allu pos u': [('void UpdateCameraMode13(void) {\n',
                 'static void BezierU(Vec* ctrl, Vec* out, f32 t, f32 u) {\n'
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
                 '    BezierU(CurrentShots[PlayerWindowToRender].ctrlPoints, &CurrentShots[PlayerWindowToRender].pos, '
                 's, u);\n')],
 'allu pos v=u before': [('void UpdateCameraMode13(void) {\n',
                          'static void BezierU(Vec* ctrl, Vec* out, f32 t, f32 u) {\n'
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
                         ('    f32 next;\n', '    f32 next;\n    f32 v;\n'),
                         ('    u = 1.0f - s;\n', '    u = 1.0f - s;\n    v = u;\n'),
                         ('    GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                          '&CurrentShots[PlayerWindowToRender].pos, s);\n',
                          '    BezierU(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                          '&CurrentShots[PlayerWindowToRender].pos, s, v);\n')],
 'allu2 cur u': [('void UpdateCameraMode13(void) {\n',
                  'static void BezierU(Vec* ctrl, Vec* out, f32 t, f32 u) {\n'
                  '    f32 b0 = u * u * u;\n'
                  '    f32 b1 = 3.0f * u * u * t;\n'
                  '    f32 b2 = 3.0f * u * t * t;\n'
                  '    f32 b3 = t * t * t;\n'
                  '\n'
                  '    out->x = b0 * ctrl[0].x + b1 * ctrl[1].x + b2 * ctrl[2].x + b3 * ctrl[3].x;\n'
                  '    out->y = b0 * ctrl[0].y + b1 * ctrl[1].y + b2 * ctrl[2].y + b3 * ctrl[3].y;\n'
                  '    out->z = b0 * ctrl[0].z + b1 * ctrl[1].z + b2 * ctrl[2].z + b3 * ctrl[3].z;\n'
                  '}\n'
                  '\n'
                  'void UpdateCameraMode13(void) {\n'),
                 ('        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s);\n',
                  '        BezierU(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s, u);\n')],
 'allu2 cur v=u before': [('void UpdateCameraMode13(void) {\n',
                           'static void BezierU(Vec* ctrl, Vec* out, f32 t, f32 u) {\n'
                           '    f32 b0 = u * u * u;\n'
                           '    f32 b1 = 3.0f * u * u * t;\n'
                           '    f32 b2 = 3.0f * u * t * t;\n'
                           '    f32 b3 = t * t * t;\n'
                           '\n'
                           '    out->x = b0 * ctrl[0].x + b1 * ctrl[1].x + b2 * ctrl[2].x + b3 * ctrl[3].x;\n'
                           '    out->y = b0 * ctrl[0].y + b1 * ctrl[1].y + b2 * ctrl[2].y + b3 * ctrl[3].y;\n'
                           '    out->z = b0 * ctrl[0].z + b1 * ctrl[1].z + b2 * ctrl[2].z + b3 * ctrl[3].z;\n'
                           '}\n'
                           '\n'
                           'void UpdateCameraMode13(void) {\n'),
                          ('    f32 next;\n', '    f32 next;\n    f32 v;\n'),
                          ('    u = 1.0f - s;\n', '    u = 1.0f - s;\n    v = u;\n'),
                          ('        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s);\n',
                           '        BezierU(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s, v);\n')],
 'allu2 cur v=u in branch': [('void UpdateCameraMode13(void) {\n',
                              'static void BezierU(Vec* ctrl, Vec* out, f32 t, f32 u) {\n'
                              '    f32 b0 = u * u * u;\n'
                              '    f32 b1 = 3.0f * u * u * t;\n'
                              '    f32 b2 = 3.0f * u * t * t;\n'
                              '    f32 b3 = t * t * t;\n'
                              '\n'
                              '    out->x = b0 * ctrl[0].x + b1 * ctrl[1].x + b2 * ctrl[2].x + b3 * ctrl[3].x;\n'
                              '    out->y = b0 * ctrl[0].y + b1 * ctrl[1].y + b2 * ctrl[2].y + b3 * ctrl[3].y;\n'
                              '    out->z = b0 * ctrl[0].z + b1 * ctrl[1].z + b2 * ctrl[2].z + b3 * ctrl[3].z;\n'
                              '}\n'
                              '\n'
                              'void UpdateCameraMode13(void) {\n'),
                             ('    f32 next;\n', '    f32 next;\n    f32 v;\n'),
                             ('    if (t >= 1.0f) {\n', '    if (t >= 1.0f) {\n        v = u;\n'),
                             ('        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s);\n',
                              '        BezierU(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s, v);\n')],
 'allu2 cur v=1-s in branch': [('void UpdateCameraMode13(void) {\n',
                                'static void BezierU(Vec* ctrl, Vec* out, f32 t, f32 u) {\n'
                                '    f32 b0 = u * u * u;\n'
                                '    f32 b1 = 3.0f * u * u * t;\n'
                                '    f32 b2 = 3.0f * u * t * t;\n'
                                '    f32 b3 = t * t * t;\n'
                                '\n'
                                '    out->x = b0 * ctrl[0].x + b1 * ctrl[1].x + b2 * ctrl[2].x + b3 * ctrl[3].x;\n'
                                '    out->y = b0 * ctrl[0].y + b1 * ctrl[1].y + b2 * ctrl[2].y + b3 * ctrl[3].y;\n'
                                '    out->z = b0 * ctrl[0].z + b1 * ctrl[1].z + b2 * ctrl[2].z + b3 * ctrl[3].z;\n'
                                '}\n'
                                '\n'
                                'void UpdateCameraMode13(void) {\n'),
                               ('    f32 next;\n', '    f32 next;\n    f32 v;\n'),
                               ('    if (t >= 1.0f) {\n', '    if (t >= 1.0f) {\n        v = 1.0f - s;\n'),
                               ('        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s);\n',
                                '        BezierU(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s, v);\n')],
 'allu2 pos u': [('void UpdateCameraMode13(void) {\n',
                  'static void BezierU(Vec* ctrl, Vec* out, f32 t, f32 u) {\n'
                  '    f32 b0 = u * u * u;\n'
                  '    f32 b1 = 3.0f * u * u * t;\n'
                  '    f32 b2 = 3.0f * u * t * t;\n'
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
                  '    BezierU(CurrentShots[PlayerWindowToRender].ctrlPoints, &CurrentShots[PlayerWindowToRender].pos, '
                  's, u);\n')],
 'allu2 pos v=u before': [('void UpdateCameraMode13(void) {\n',
                           'static void BezierU(Vec* ctrl, Vec* out, f32 t, f32 u) {\n'
                           '    f32 b0 = u * u * u;\n'
                           '    f32 b1 = 3.0f * u * u * t;\n'
                           '    f32 b2 = 3.0f * u * t * t;\n'
                           '    f32 b3 = t * t * t;\n'
                           '\n'
                           '    out->x = b0 * ctrl[0].x + b1 * ctrl[1].x + b2 * ctrl[2].x + b3 * ctrl[3].x;\n'
                           '    out->y = b0 * ctrl[0].y + b1 * ctrl[1].y + b2 * ctrl[2].y + b3 * ctrl[3].y;\n'
                           '    out->z = b0 * ctrl[0].z + b1 * ctrl[1].z + b2 * ctrl[2].z + b3 * ctrl[3].z;\n'
                           '}\n'
                           '\n'
                           'void UpdateCameraMode13(void) {\n'),
                          ('    f32 next;\n', '    f32 next;\n    f32 v;\n'),
                          ('    u = 1.0f - s;\n', '    u = 1.0f - s;\n    v = u;\n'),
                          ('    GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                           '&CurrentShots[PlayerWindowToRender].pos, s);\n',
                           '    BezierU(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                           '&CurrentShots[PlayerWindowToRender].pos, s, v);\n')],
 'allu3 cur u': [('void UpdateCameraMode13(void) {\n',
                  'static void BezierU(Vec* ctrl, Vec* out, f32 t, f32 u) {\n'
                  '    f32 b0 = u * u * u;\n'
                  '    f32 b1 = 3.0f * t * (u * u);\n'
                  '    f32 b2 = 3.0f * (t * t) * u;\n'
                  '    f32 b3 = t * t * t;\n'
                  '\n'
                  '    out->x = b0 * ctrl[0].x + b1 * ctrl[1].x + b2 * ctrl[2].x + b3 * ctrl[3].x;\n'
                  '    out->y = b0 * ctrl[0].y + b1 * ctrl[1].y + b2 * ctrl[2].y + b3 * ctrl[3].y;\n'
                  '    out->z = b0 * ctrl[0].z + b1 * ctrl[1].z + b2 * ctrl[2].z + b3 * ctrl[3].z;\n'
                  '}\n'
                  '\n'
                  'void UpdateCameraMode13(void) {\n'),
                 ('        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s);\n',
                  '        BezierU(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s, u);\n')],
 'allu3 cur v=u before': [('void UpdateCameraMode13(void) {\n',
                           'static void BezierU(Vec* ctrl, Vec* out, f32 t, f32 u) {\n'
                           '    f32 b0 = u * u * u;\n'
                           '    f32 b1 = 3.0f * t * (u * u);\n'
                           '    f32 b2 = 3.0f * (t * t) * u;\n'
                           '    f32 b3 = t * t * t;\n'
                           '\n'
                           '    out->x = b0 * ctrl[0].x + b1 * ctrl[1].x + b2 * ctrl[2].x + b3 * ctrl[3].x;\n'
                           '    out->y = b0 * ctrl[0].y + b1 * ctrl[1].y + b2 * ctrl[2].y + b3 * ctrl[3].y;\n'
                           '    out->z = b0 * ctrl[0].z + b1 * ctrl[1].z + b2 * ctrl[2].z + b3 * ctrl[3].z;\n'
                           '}\n'
                           '\n'
                           'void UpdateCameraMode13(void) {\n'),
                          ('    f32 next;\n', '    f32 next;\n    f32 v;\n'),
                          ('    u = 1.0f - s;\n', '    u = 1.0f - s;\n    v = u;\n'),
                          ('        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s);\n',
                           '        BezierU(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s, v);\n')],
 'allu3 cur v=u in branch': [('void UpdateCameraMode13(void) {\n',
                              'static void BezierU(Vec* ctrl, Vec* out, f32 t, f32 u) {\n'
                              '    f32 b0 = u * u * u;\n'
                              '    f32 b1 = 3.0f * t * (u * u);\n'
                              '    f32 b2 = 3.0f * (t * t) * u;\n'
                              '    f32 b3 = t * t * t;\n'
                              '\n'
                              '    out->x = b0 * ctrl[0].x + b1 * ctrl[1].x + b2 * ctrl[2].x + b3 * ctrl[3].x;\n'
                              '    out->y = b0 * ctrl[0].y + b1 * ctrl[1].y + b2 * ctrl[2].y + b3 * ctrl[3].y;\n'
                              '    out->z = b0 * ctrl[0].z + b1 * ctrl[1].z + b2 * ctrl[2].z + b3 * ctrl[3].z;\n'
                              '}\n'
                              '\n'
                              'void UpdateCameraMode13(void) {\n'),
                             ('    f32 next;\n', '    f32 next;\n    f32 v;\n'),
                             ('    if (t >= 1.0f) {\n', '    if (t >= 1.0f) {\n        v = u;\n'),
                             ('        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s);\n',
                              '        BezierU(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s, v);\n')],
 'allu3 cur v=1-s in branch': [('void UpdateCameraMode13(void) {\n',
                                'static void BezierU(Vec* ctrl, Vec* out, f32 t, f32 u) {\n'
                                '    f32 b0 = u * u * u;\n'
                                '    f32 b1 = 3.0f * t * (u * u);\n'
                                '    f32 b2 = 3.0f * (t * t) * u;\n'
                                '    f32 b3 = t * t * t;\n'
                                '\n'
                                '    out->x = b0 * ctrl[0].x + b1 * ctrl[1].x + b2 * ctrl[2].x + b3 * ctrl[3].x;\n'
                                '    out->y = b0 * ctrl[0].y + b1 * ctrl[1].y + b2 * ctrl[2].y + b3 * ctrl[3].y;\n'
                                '    out->z = b0 * ctrl[0].z + b1 * ctrl[1].z + b2 * ctrl[2].z + b3 * ctrl[3].z;\n'
                                '}\n'
                                '\n'
                                'void UpdateCameraMode13(void) {\n'),
                               ('    f32 next;\n', '    f32 next;\n    f32 v;\n'),
                               ('    if (t >= 1.0f) {\n', '    if (t >= 1.0f) {\n        v = 1.0f - s;\n'),
                               ('        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s);\n',
                                '        BezierU(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, s, v);\n')],
 'allu3 pos u': [('void UpdateCameraMode13(void) {\n',
                  'static void BezierU(Vec* ctrl, Vec* out, f32 t, f32 u) {\n'
                  '    f32 b0 = u * u * u;\n'
                  '    f32 b1 = 3.0f * t * (u * u);\n'
                  '    f32 b2 = 3.0f * (t * t) * u;\n'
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
                  '    BezierU(CurrentShots[PlayerWindowToRender].ctrlPoints, &CurrentShots[PlayerWindowToRender].pos, '
                  's, u);\n')],
 'allu3 pos v=u before': [('void UpdateCameraMode13(void) {\n',
                           'static void BezierU(Vec* ctrl, Vec* out, f32 t, f32 u) {\n'
                           '    f32 b0 = u * u * u;\n'
                           '    f32 b1 = 3.0f * t * (u * u);\n'
                           '    f32 b2 = 3.0f * (t * t) * u;\n'
                           '    f32 b3 = t * t * t;\n'
                           '\n'
                           '    out->x = b0 * ctrl[0].x + b1 * ctrl[1].x + b2 * ctrl[2].x + b3 * ctrl[3].x;\n'
                           '    out->y = b0 * ctrl[0].y + b1 * ctrl[1].y + b2 * ctrl[2].y + b3 * ctrl[3].y;\n'
                           '    out->z = b0 * ctrl[0].z + b1 * ctrl[1].z + b2 * ctrl[2].z + b3 * ctrl[3].z;\n'
                           '}\n'
                           '\n'
                           'void UpdateCameraMode13(void) {\n'),
                          ('    f32 next;\n', '    f32 next;\n    f32 v;\n'),
                          ('    u = 1.0f - s;\n', '    u = 1.0f - s;\n    v = u;\n'),
                          ('    GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                           '&CurrentShots[PlayerWindowToRender].pos, s);\n',
                           '    BezierU(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                           '&CurrentShots[PlayerWindowToRender].pos, s, v);\n')],
 'gcb / pos, fov 1-s, u': [('    u = 1.0f - s;\n'
                            '    CurrentShots[PlayerWindowToRender].fov = u * '
                            'CurrentShots[PlayerWindowToRender].fovStart + s * '
                            'CurrentShots[PlayerWindowToRender].fovEnd;\n'
                            '    GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                            '&CurrentShots[PlayerWindowToRender].pos, s);\n',
                            '    GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                            '&CurrentShots[PlayerWindowToRender].pos, s);\n'
                            '    CurrentShots[PlayerWindowToRender].fov = (1.0f - s) * '
                            'CurrentShots[PlayerWindowToRender].fovStart + s * '
                            'CurrentShots[PlayerWindowToRender].fovEnd;\n'
                            '    u = 1.0f - s;\n')],
 'gcb / pos, u after waves': [('    u = 1.0f - s;\n'
                               '    CurrentShots[PlayerWindowToRender].fov = u * '
                               'CurrentShots[PlayerWindowToRender].fovStart + s * '
                               'CurrentShots[PlayerWindowToRender].fovEnd;\n'
                               '    GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                               '&CurrentShots[PlayerWindowToRender].pos, s);\n',
                               '    CurrentShots[PlayerWindowToRender].fov = (1.0f - s) * '
                               'CurrentShots[PlayerWindowToRender].fovStart + s * '
                               'CurrentShots[PlayerWindowToRender].fovEnd;\n'
                               '    GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                               '&CurrentShots[PlayerWindowToRender].pos, s);\n'),
                              ('    KeepShotOnWaves();\n    if (t >= 1.0f) {\n',
                               '    KeepShotOnWaves();\n    u = 1.0f - s;\n    if (t >= 1.0f) {\n')],
 'gcb local u all / pos, u, fov': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                                    '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                                    '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                                    '    f32 b3 = t * t * t;\n',
                                    '    f32 u = 1.0f - t;\n'
                                    '    f32 b0 = u * u * u;\n'
                                    '    f32 b1 = 3.0f * t * u * u;\n'
                                    '    f32 b2 = 3.0f * t * t * u;\n'
                                    '    f32 b3 = t * t * t;\n'),
                                   ('    u = 1.0f - s;\n'
                                    '    CurrentShots[PlayerWindowToRender].fov = u * '
                                    'CurrentShots[PlayerWindowToRender].fovStart + s * '
                                    'CurrentShots[PlayerWindowToRender].fovEnd;\n'
                                    '    GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                    '&CurrentShots[PlayerWindowToRender].pos, s);\n',
                                    '    GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                    '&CurrentShots[PlayerWindowToRender].pos, s);\n'
                                    '    u = 1.0f - s;\n'
                                    '    CurrentShots[PlayerWindowToRender].fov = u * '
                                    'CurrentShots[PlayerWindowToRender].fovStart + s * '
                                    'CurrentShots[PlayerWindowToRender].fovEnd;\n')],
 'gcb local u all / pos, fov 1-s, u': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                                        '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                                        '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                                        '    f32 b3 = t * t * t;\n',
                                        '    f32 u = 1.0f - t;\n'
                                        '    f32 b0 = u * u * u;\n'
                                        '    f32 b1 = 3.0f * t * u * u;\n'
                                        '    f32 b2 = 3.0f * t * t * u;\n'
                                        '    f32 b3 = t * t * t;\n'),
                                       ('    u = 1.0f - s;\n'
                                        '    CurrentShots[PlayerWindowToRender].fov = u * '
                                        'CurrentShots[PlayerWindowToRender].fovStart + s * '
                                        'CurrentShots[PlayerWindowToRender].fovEnd;\n'
                                        '    GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                        '&CurrentShots[PlayerWindowToRender].pos, s);\n',
                                        '    GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                        '&CurrentShots[PlayerWindowToRender].pos, s);\n'
                                        '    CurrentShots[PlayerWindowToRender].fov = (1.0f - s) * '
                                        'CurrentShots[PlayerWindowToRender].fovStart + s * '
                                        'CurrentShots[PlayerWindowToRender].fovEnd;\n'
                                        '    u = 1.0f - s;\n')],
 'gcb local u all / fov 1-s, pos, u': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                                        '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                                        '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                                        '    f32 b3 = t * t * t;\n',
                                        '    f32 u = 1.0f - t;\n'
                                        '    f32 b0 = u * u * u;\n'
                                        '    f32 b1 = 3.0f * t * u * u;\n'
                                        '    f32 b2 = 3.0f * t * t * u;\n'
                                        '    f32 b3 = t * t * t;\n'),
                                       ('    u = 1.0f - s;\n'
                                        '    CurrentShots[PlayerWindowToRender].fov = u * '
                                        'CurrentShots[PlayerWindowToRender].fovStart + s * '
                                        'CurrentShots[PlayerWindowToRender].fovEnd;\n'
                                        '    GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                        '&CurrentShots[PlayerWindowToRender].pos, s);\n',
                                        '    CurrentShots[PlayerWindowToRender].fov = (1.0f - s) * '
                                        'CurrentShots[PlayerWindowToRender].fovStart + s * '
                                        'CurrentShots[PlayerWindowToRender].fovEnd;\n'
                                        '    GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                        '&CurrentShots[PlayerWindowToRender].pos, s);\n'
                                        '    u = 1.0f - s;\n')],
 'gcb local u all / pos, u after waves': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                                           '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                                           '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                                           '    f32 b3 = t * t * t;\n',
                                           '    f32 u = 1.0f - t;\n'
                                           '    f32 b0 = u * u * u;\n'
                                           '    f32 b1 = 3.0f * t * u * u;\n'
                                           '    f32 b2 = 3.0f * t * t * u;\n'
                                           '    f32 b3 = t * t * t;\n'),
                                          ('    u = 1.0f - s;\n'
                                           '    CurrentShots[PlayerWindowToRender].fov = u * '
                                           'CurrentShots[PlayerWindowToRender].fovStart + s * '
                                           'CurrentShots[PlayerWindowToRender].fovEnd;\n'
                                           '    GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                           '&CurrentShots[PlayerWindowToRender].pos, s);\n',
                                           '    CurrentShots[PlayerWindowToRender].fov = (1.0f - s) * '
                                           'CurrentShots[PlayerWindowToRender].fovStart + s * '
                                           'CurrentShots[PlayerWindowToRender].fovEnd;\n'
                                           '    GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                           '&CurrentShots[PlayerWindowToRender].pos, s);\n'),
                                          ('    KeepShotOnWaves();\n    if (t >= 1.0f) {\n',
                                           '    KeepShotOnWaves();\n    u = 1.0f - s;\n    if (t >= 1.0f) {\n')],
 'gcb local u mixed / pos, u, fov': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                                      '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                                      '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                                      '    f32 b3 = t * t * t;\n',
                                      '    f32 u = 1.0f - t;\n'
                                      '    f32 b0 = (1.0f - t) * (1.0f - t) * u;\n'
                                      '    f32 b1 = 3.0f * t * u * (1.0f - t);\n'
                                      '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                                      '    f32 b3 = t * t * t;\n'),
                                     ('    u = 1.0f - s;\n'
                                      '    CurrentShots[PlayerWindowToRender].fov = u * '
                                      'CurrentShots[PlayerWindowToRender].fovStart + s * '
                                      'CurrentShots[PlayerWindowToRender].fovEnd;\n'
                                      '    GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                      '&CurrentShots[PlayerWindowToRender].pos, s);\n',
                                      '    GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                      '&CurrentShots[PlayerWindowToRender].pos, s);\n'
                                      '    u = 1.0f - s;\n'
                                      '    CurrentShots[PlayerWindowToRender].fov = u * '
                                      'CurrentShots[PlayerWindowToRender].fovStart + s * '
                                      'CurrentShots[PlayerWindowToRender].fovEnd;\n')],
 'gcb local u mixed / pos, fov 1-s, u': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                                          '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                                          '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                                          '    f32 b3 = t * t * t;\n',
                                          '    f32 u = 1.0f - t;\n'
                                          '    f32 b0 = (1.0f - t) * (1.0f - t) * u;\n'
                                          '    f32 b1 = 3.0f * t * u * (1.0f - t);\n'
                                          '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                                          '    f32 b3 = t * t * t;\n'),
                                         ('    u = 1.0f - s;\n'
                                          '    CurrentShots[PlayerWindowToRender].fov = u * '
                                          'CurrentShots[PlayerWindowToRender].fovStart + s * '
                                          'CurrentShots[PlayerWindowToRender].fovEnd;\n'
                                          '    GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                          '&CurrentShots[PlayerWindowToRender].pos, s);\n',
                                          '    GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                          '&CurrentShots[PlayerWindowToRender].pos, s);\n'
                                          '    CurrentShots[PlayerWindowToRender].fov = (1.0f - s) * '
                                          'CurrentShots[PlayerWindowToRender].fovStart + s * '
                                          'CurrentShots[PlayerWindowToRender].fovEnd;\n'
                                          '    u = 1.0f - s;\n')],
 'gcb local u mixed / fov 1-s, pos, u': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                                          '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                                          '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                                          '    f32 b3 = t * t * t;\n',
                                          '    f32 u = 1.0f - t;\n'
                                          '    f32 b0 = (1.0f - t) * (1.0f - t) * u;\n'
                                          '    f32 b1 = 3.0f * t * u * (1.0f - t);\n'
                                          '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                                          '    f32 b3 = t * t * t;\n'),
                                         ('    u = 1.0f - s;\n'
                                          '    CurrentShots[PlayerWindowToRender].fov = u * '
                                          'CurrentShots[PlayerWindowToRender].fovStart + s * '
                                          'CurrentShots[PlayerWindowToRender].fovEnd;\n'
                                          '    GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                          '&CurrentShots[PlayerWindowToRender].pos, s);\n',
                                          '    CurrentShots[PlayerWindowToRender].fov = (1.0f - s) * '
                                          'CurrentShots[PlayerWindowToRender].fovStart + s * '
                                          'CurrentShots[PlayerWindowToRender].fovEnd;\n'
                                          '    GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                          '&CurrentShots[PlayerWindowToRender].pos, s);\n'
                                          '    u = 1.0f - s;\n')],
 'gcb local u mixed / pos, u after waves': [('    f32 b0 = (1.0f - t) * (1.0f - t) * (1.0f - t);\n'
                                             '    f32 b1 = 3.0f * t * (1.0f - t) * (1.0f - t);\n'
                                             '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                                             '    f32 b3 = t * t * t;\n',
                                             '    f32 u = 1.0f - t;\n'
                                             '    f32 b0 = (1.0f - t) * (1.0f - t) * u;\n'
                                             '    f32 b1 = 3.0f * t * u * (1.0f - t);\n'
                                             '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                                             '    f32 b3 = t * t * t;\n'),
                                            ('    u = 1.0f - s;\n'
                                             '    CurrentShots[PlayerWindowToRender].fov = u * '
                                             'CurrentShots[PlayerWindowToRender].fovStart + s * '
                                             'CurrentShots[PlayerWindowToRender].fovEnd;\n'
                                             '    GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                             '&CurrentShots[PlayerWindowToRender].pos, s);\n',
                                             '    CurrentShots[PlayerWindowToRender].fov = (1.0f - s) * '
                                             'CurrentShots[PlayerWindowToRender].fovStart + s * '
                                             'CurrentShots[PlayerWindowToRender].fovEnd;\n'
                                             '    GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                             '&CurrentShots[PlayerWindowToRender].pos, s);\n'),
                                            ('    KeepShotOnWaves();\n    if (t >= 1.0f) {\n',
                                             '    KeepShotOnWaves();\n    u = 1.0f - s;\n    if (t >= 1.0f) {\n')],
 'clamp helper if, inline expr': [('void UpdateCameraMode13(void) {\n',
                                   'static f32 ClampToOne(f32 x) {\n'
                                   '    if (x > 1.0f) {\n'
                                   '        x = 1.0f;\n'
                                   '    }\n'
                                   '    return x;\n'
                                   '}\n'
                                   '\n'
                                   'void UpdateCameraMode13(void) {\n'),
                                  ('        next = t + 1.0f / (30.0f * '
                                   'CurrentShots[PlayerWindowToRender].segDurationSecs0);\n'
                                   '        if (next > 1.0f) {\n'
                                   '            next = 1.0f;\n'
                                   '        }\n'
                                   '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                   '&CurrentShots[PlayerWindowToRender].lookAt, CosSmoothstep(next));\n',
                                   '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                   '&CurrentShots[PlayerWindowToRender].lookAt, CosSmoothstep(ClampToOne(t + 1.0f / '
                                   '(30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0))));\n')],
 'clamp helper if-ret, inline expr': [('void UpdateCameraMode13(void) {\n',
                                       'static f32 ClampToOne(f32 x) {\n'
                                       '    if (x > 1.0f) {\n'
                                       '        return 1.0f;\n'
                                       '    }\n'
                                       '    return x;\n'
                                       '}\n'
                                       '\n'
                                       'void UpdateCameraMode13(void) {\n'),
                                      ('        next = t + 1.0f / (30.0f * '
                                       'CurrentShots[PlayerWindowToRender].segDurationSecs0);\n'
                                       '        if (next > 1.0f) {\n'
                                       '            next = 1.0f;\n'
                                       '        }\n'
                                       '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                       '&CurrentShots[PlayerWindowToRender].lookAt, CosSmoothstep(next));\n',
                                       '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                       '&CurrentShots[PlayerWindowToRender].lookAt, CosSmoothstep(ClampToOne(t + 1.0f '
                                       '/ (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0))));\n')],
 'clamp helper tern, inline expr': [('void UpdateCameraMode13(void) {\n',
                                     'static f32 ClampToOne(f32 x) {\n'
                                     '    return x > 1.0f ? 1.0f : x;\n'
                                     '}\n'
                                     '\n'
                                     'void UpdateCameraMode13(void) {\n'),
                                    ('        next = t + 1.0f / (30.0f * '
                                     'CurrentShots[PlayerWindowToRender].segDurationSecs0);\n'
                                     '        if (next > 1.0f) {\n'
                                     '            next = 1.0f;\n'
                                     '        }\n'
                                     '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                     '&CurrentShots[PlayerWindowToRender].lookAt, CosSmoothstep(next));\n',
                                     '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                     '&CurrentShots[PlayerWindowToRender].lookAt, CosSmoothstep(ClampToOne(t + 1.0f / '
                                     '(30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0))));\n')],
 'clamp helper if, next': [('void UpdateCameraMode13(void) {\n',
                            'static f32 ClampToOne(f32 x) {\n'
                            '    if (x > 1.0f) {\n'
                            '        x = 1.0f;\n'
                            '    }\n'
                            '    return x;\n'
                            '}\n'
                            '\n'
                            'void UpdateCameraMode13(void) {\n'),
                           ('        next = t + 1.0f / (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0);\n'
                            '        if (next > 1.0f) {\n'
                            '            next = 1.0f;\n'
                            '        }\n'
                            '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                            '&CurrentShots[PlayerWindowToRender].lookAt, CosSmoothstep(next));\n',
                            '        next = t + 1.0f / (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0);\n'
                            '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                            '&CurrentShots[PlayerWindowToRender].lookAt, CosSmoothstep(ClampToOne(next)));\n')],
 'smooth next helper': [('void UpdateCameraMode13(void) {\n',
                         'static f32 SmoothNext(f32 x) {\n'
                         '    if (x > 1.0f) {\n'
                         '        x = 1.0f;\n'
                         '    }\n'
                         '    return CosSmoothstep(x);\n'
                         '}\n'
                         '\n'
                         'void UpdateCameraMode13(void) {\n'),
                        ('        next = t + 1.0f / (30.0f * CurrentShots[PlayerWindowToRender].segDurationSecs0);\n'
                         '        if (next > 1.0f) {\n'
                         '            next = 1.0f;\n'
                         '        }\n'
                         '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                         '&CurrentShots[PlayerWindowToRender].lookAt, CosSmoothstep(next));\n',
                         '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                         '&CurrentShots[PlayerWindowToRender].lookAt, SmoothNext(t + 1.0f / (30.0f * '
                         'CurrentShots[PlayerWindowToRender].segDurationSecs0)));\n')],
 'next = CosSmoothstep(next)': [('        next = t + 1.0f / (30.0f * '
                                 'CurrentShots[PlayerWindowToRender].segDurationSecs0);\n'
                                 '        if (next > 1.0f) {\n'
                                 '            next = 1.0f;\n'
                                 '        }\n'
                                 '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                 '&CurrentShots[PlayerWindowToRender].lookAt, CosSmoothstep(next));\n',
                                 '        next = t + 1.0f / (30.0f * '
                                 'CurrentShots[PlayerWindowToRender].segDurationSecs0);\n'
                                 '        if (next > 1.0f) {\n'
                                 '            next = 1.0f;\n'
                                 '        }\n'
                                 '        next = CosSmoothstep(next);\n'
                                 '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                 '&CurrentShots[PlayerWindowToRender].lookAt, next);\n')],
 'local-u helper (melee style) for cur': [('void UpdateCameraMode13(void) {\n',
                                           'static void GetCubicBezierL(Vec* ctrl, Vec* out, f32 t) {\n'
                                           '    f32 u = 1.0f - t;\n'
                                           '    f32 b0 = u * u * u;\n'
                                           '    f32 b1 = 3.0f * t * u * u;\n'
                                           '    f32 b2 = 3.0f * t * t * u;\n'
                                           '    f32 b3 = t * t * t;\n'
                                           '\n'
                                           '    out->x = b0 * ctrl[0].x + b1 * ctrl[1].x + b2 * ctrl[2].x + b3 * '
                                           'ctrl[3].x;\n'
                                           '    out->y = b0 * ctrl[0].y + b1 * ctrl[1].y + b2 * ctrl[2].y + b3 * '
                                           'ctrl[3].y;\n'
                                           '    out->z = b0 * ctrl[0].z + b1 * ctrl[1].z + b2 * ctrl[2].z + b3 * '
                                           'ctrl[3].z;\n'
                                           '}\n'
                                           '\n'
                                           'void UpdateCameraMode13(void) {\n'),
                                          ('        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                           '&cur, s);\n',
                                           '        GetCubicBezierL(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                           '&cur, s);\n')],
 'local-u helper (melee style) for pos': [('void UpdateCameraMode13(void) {\n',
                                           'static void GetCubicBezierL(Vec* ctrl, Vec* out, f32 t) {\n'
                                           '    f32 u = 1.0f - t;\n'
                                           '    f32 b0 = u * u * u;\n'
                                           '    f32 b1 = 3.0f * t * u * u;\n'
                                           '    f32 b2 = 3.0f * t * t * u;\n'
                                           '    f32 b3 = t * t * t;\n'
                                           '\n'
                                           '    out->x = b0 * ctrl[0].x + b1 * ctrl[1].x + b2 * ctrl[2].x + b3 * '
                                           'ctrl[3].x;\n'
                                           '    out->y = b0 * ctrl[0].y + b1 * ctrl[1].y + b2 * ctrl[2].y + b3 * '
                                           'ctrl[3].y;\n'
                                           '    out->z = b0 * ctrl[0].z + b1 * ctrl[1].z + b2 * ctrl[2].z + b3 * '
                                           'ctrl[3].z;\n'
                                           '}\n'
                                           '\n'
                                           'void UpdateCameraMode13(void) {\n'),
                                          ('    GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                           '&CurrentShots[PlayerWindowToRender].pos, s);\n',
                                           '    GetCubicBezierL(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                           '&CurrentShots[PlayerWindowToRender].pos, s);\n')],
 'OneMinus inline at b0.3 and b1.1 for cur': [('void UpdateCameraMode13(void) {\n',
                                               'static inline f32 OneMinus(f32 x) {\n'
                                               '    return 1.0f - x;\n'
                                               '}\n'
                                               '\n'
                                               'static void GetCubicBezierW(Vec* ctrl, Vec* out, f32 t) {\n'
                                               '    f32 b0 = (1.0f - t) * (1.0f - t) * OneMinus(t);\n'
                                               '    f32 b1 = 3.0f * t * OneMinus(t) * (1.0f - t);\n'
                                               '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                                               '    f32 b3 = t * t * t;\n'
                                               '\n'
                                               '    out->x = b0 * ctrl[0].x + b1 * ctrl[1].x + b2 * ctrl[2].x + b3 * '
                                               'ctrl[3].x;\n'
                                               '    out->y = b0 * ctrl[0].y + b1 * ctrl[1].y + b2 * ctrl[2].y + b3 * '
                                               'ctrl[3].y;\n'
                                               '    out->z = b0 * ctrl[0].z + b1 * ctrl[1].z + b2 * ctrl[2].z + b3 * '
                                               'ctrl[3].z;\n'
                                               '}\n'
                                               '\n'
                                               'void UpdateCameraMode13(void) {\n'),
                                              ('        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                               '&cur, s);\n',
                                               '        GetCubicBezierW(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                               '&cur, s);\n')],
 'BezierU(t, u) for cur passed 1.0f - s, grouped products': [('void UpdateCameraMode13(void) {\n',
                                                              'static void BezierU(Vec* ctrl, Vec* out, f32 t, f32 u) '
                                                              '{\n'
                                                              '    f32 b0 = u * u * u;\n'
                                                              '    f32 b1 = 3.0f * t * (u * u);\n'
                                                              '    f32 b2 = 3.0f * t * (t * u);\n'
                                                              '    f32 b3 = t * t * t;\n'
                                                              '\n'
                                                              '    out->x = b0 * ctrl[0].x + b1 * ctrl[1].x + b2 * '
                                                              'ctrl[2].x + b3 * ctrl[3].x;\n'
                                                              '    out->y = b0 * ctrl[0].y + b1 * ctrl[1].y + b2 * '
                                                              'ctrl[2].y + b3 * ctrl[3].y;\n'
                                                              '    out->z = b0 * ctrl[0].z + b1 * ctrl[1].z + b2 * '
                                                              'ctrl[2].z + b3 * ctrl[3].z;\n'
                                                              '}\n'
                                                              '\n'
                                                              'void UpdateCameraMode13(void) {\n'),
                                                             ('        '
                                                              'GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                                              '&cur, s);\n',
                                                              '        '
                                                              'BezierU(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                                              '&cur, s, 1.0f - s);\n')],
 'BezierU(t, u) for cur passed 1.0f - s, plain products': [('void UpdateCameraMode13(void) {\n',
                                                            'static void BezierU(Vec* ctrl, Vec* out, f32 t, f32 u) {\n'
                                                            '    f32 b0 = u * u * u;\n'
                                                            '    f32 b1 = 3.0f * t * u * u;\n'
                                                            '    f32 b2 = 3.0f * t * t * u;\n'
                                                            '    f32 b3 = t * t * t;\n'
                                                            '\n'
                                                            '    out->x = b0 * ctrl[0].x + b1 * ctrl[1].x + b2 * '
                                                            'ctrl[2].x + b3 * ctrl[3].x;\n'
                                                            '    out->y = b0 * ctrl[0].y + b1 * ctrl[1].y + b2 * '
                                                            'ctrl[2].y + b3 * ctrl[3].y;\n'
                                                            '    out->z = b0 * ctrl[0].z + b1 * ctrl[1].z + b2 * '
                                                            'ctrl[2].z + b3 * ctrl[3].z;\n'
                                                            '}\n'
                                                            '\n'
                                                            'void UpdateCameraMode13(void) {\n'),
                                                           ('        '
                                                            'GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                                            '&cur, s);\n',
                                                            '        '
                                                            'BezierU(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                                            '&cur, s, 1.0f - s);\n')],
 'wt1: GetCubicBezier for cur (plain)': [('        Vec* ctrl;\n'
                                          '        f32 b0;\n'
                                          '        f32 b1;\n'
                                          '        f32 b2;\n'
                                          '        f32 b3;\n'
                                          '\n',
                                          ''),
                                         ('        ctrl = CurrentShots[PlayerWindowToRender].ctrlPoints;\n'
                                          '        b0 = (1.0f - s) * (1.0f - s) * u;\n'
                                          '        b1 = 3.0f * s * u * u;\n'
                                          '        b2 = 3.0f * s * s * (1.0f - s);\n'
                                          '        b3 = s * s * s;\n'
                                          '        cur.x = b0 * ctrl[0].x + b1 * ctrl[1].x + b2 * ctrl[2].x + b3 * '
                                          'ctrl[3].x;\n'
                                          '        cur.y = b0 * ctrl[0].y + b1 * ctrl[1].y + b2 * ctrl[2].y + b3 * '
                                          'ctrl[3].y;\n'
                                          '        cur.z = b0 * ctrl[0].z + b1 * ctrl[1].z + b2 * ctrl[2].z + b3 * '
                                          'ctrl[3].z;\n',
                                          '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, '
                                          's);\n')],
 'wt1: hand-written cur, weights at function scope': [('        Vec* ctrl;\n'
                                                       '        f32 b0;\n'
                                                       '        f32 b1;\n'
                                                       '        f32 b2;\n'
                                                       '        f32 b3;\n'
                                                       '\n',
                                                       ''),
                                                      ('    Vec cur;\n    Vec prev;\n',
                                                       '    Vec cur;\n'
                                                       '    f32 b0;\n'
                                                       '    f32 b1;\n'
                                                       '    f32 b2;\n'
                                                       '    f32 b3;\n'
                                                       '    Vec* ctrl;\n'
                                                       '    Vec prev;\n')],
 'wt1: hand-written cur, b1 3*s*u*(1-s)': [('        b1 = 3.0f * s * u * u;\n',
                                            '        b1 = 3.0f * s * u * (1.0f - s);\n')],
 'wt1: hand-written cur, b2 with u': [('        b2 = 3.0f * s * s * (1.0f - s);\n',
                                       '        b2 = 3.0f * s * s * u;\n')],
 'wt1: hand-written cur, b1 3*s*(1-s)*u': [('        b1 = 3.0f * s * u * u;\n',
                                            '        b1 = 3.0f * s * (1.0f - s) * u;\n')],
 'wt1: hand-written cur, copies cs, cu of s, u': [('        f32 b3;\n',
                                                   '        f32 b3;\n        f32 cs;\n        f32 cu;\n'),
                                                  ('        ctrl = CurrentShots[PlayerWindowToRender].ctrlPoints;\n',
                                                   '        ctrl = CurrentShots[PlayerWindowToRender].ctrlPoints;\n'
                                                   '        cs = s;\n'
                                                   '        cu = u;\n'),
                                                  ('        b0 = (1.0f - s) * (1.0f - s) * u;\n'
                                                   '        b1 = 3.0f * s * u * u;\n'
                                                   '        b2 = 3.0f * s * s * (1.0f - s);\n'
                                                   '        b3 = s * s * s;\n',
                                                   '        b0 = (1.0f - cs) * (1.0f - cs) * cu;\n'
                                                   '        b1 = 3.0f * cs * cu * cu;\n'
                                                   '        b2 = 3.0f * cs * cs * (1.0f - cs);\n'
                                                   '        b3 = cs * cs * cs;\n')],
 'wt1: hand-written cur, ctrl initialized before prev': [('        ctrl = '
                                                          'CurrentShots[PlayerWindowToRender].ctrlPoints;\n',
                                                          ''),
                                                         ('        f32 b3;\n\n',
                                                          '        f32 b3;\n'
                                                          '\n'
                                                          '        ctrl = '
                                                          'CurrentShots[PlayerWindowToRender].ctrlPoints;\n')],
 'wt1: hand-written cur, cur in the block': [('    Vec cur;\n    Vec prev;\n', '    Vec prev;\n'),
                                             ('        Vec* ctrl;\n'
                                              '        f32 b0;\n'
                                              '        f32 b1;\n'
                                              '        f32 b2;\n'
                                              '        f32 b3;\n'
                                              '\n',
                                              '        Vec cur;\n'
                                              '        Vec* ctrl;\n'
                                              '        f32 b0;\n'
                                              '        f32 b1;\n'
                                              '        f32 b2;\n'
                                              '        f32 b3;\n'
                                              '\n')],
 'wt1b: weights in an array b[4]': [('        Vec* ctrl;\n'
                                     '        f32 b0;\n'
                                     '        f32 b1;\n'
                                     '        f32 b2;\n'
                                     '        f32 b3;\n',
                                     '        Vec* ctrl;\n        f32 b[4];\n'),
                                    ('        b0 = (1.0f - s) * (1.0f - s) * u;\n'
                                     '        b1 = 3.0f * s * u * u;\n'
                                     '        b2 = 3.0f * s * s * (1.0f - s);\n'
                                     '        b3 = s * s * s;\n',
                                     '        b[0] = (1.0f - s) * (1.0f - s) * u;\n'
                                     '        b[1] = 3.0f * s * u * u;\n'
                                     '        b[2] = 3.0f * s * s * (1.0f - s);\n'
                                     '        b[3] = s * s * s;\n'),
                                    ('        cur.x = b0 * ctrl[0].x + b1 * ctrl[1].x + b2 * ctrl[2].x + b3 * '
                                     'ctrl[3].x;\n'
                                     '        cur.y = b0 * ctrl[0].y + b1 * ctrl[1].y + b2 * ctrl[2].y + b3 * '
                                     'ctrl[3].y;\n'
                                     '        cur.z = b0 * ctrl[0].z + b1 * ctrl[1].z + b2 * ctrl[2].z + b3 * '
                                     'ctrl[3].z;\n',
                                     '        cur.x = b[0] * ctrl[0].x + b[1] * ctrl[1].x + b[2] * ctrl[2].x + b[3] * '
                                     'ctrl[3].x;\n'
                                     '        cur.y = b[0] * ctrl[0].y + b[1] * ctrl[1].y + b[2] * ctrl[2].y + b[3] * '
                                     'ctrl[3].y;\n'
                                     '        cur.z = b[0] * ctrl[0].z + b[1] * ctrl[1].z + b[2] * ctrl[2].z + b[3] * '
                                     'ctrl[3].z;\n')],
 'wt1b: hand-written cur with the weights written in each sum': [('        Vec* ctrl;\n'
                                                                  '        f32 b0;\n'
                                                                  '        f32 b1;\n'
                                                                  '        f32 b2;\n'
                                                                  '        f32 b3;\n',
                                                                  '        Vec* ctrl;\n'),
                                                                 ('        b0 = (1.0f - s) * (1.0f - s) * u;\n'
                                                                  '        b1 = 3.0f * s * u * u;\n'
                                                                  '        b2 = 3.0f * s * s * (1.0f - s);\n'
                                                                  '        b3 = s * s * s;\n',
                                                                  ''),
                                                                 ('        cur.x = b0 * ctrl[0].x + b1 * ctrl[1].x + '
                                                                  'b2 * ctrl[2].x + b3 * ctrl[3].x;\n'
                                                                  '        cur.y = b0 * ctrl[0].y + b1 * ctrl[1].y + '
                                                                  'b2 * ctrl[2].y + b3 * ctrl[3].y;\n'
                                                                  '        cur.z = b0 * ctrl[0].z + b1 * ctrl[1].z + '
                                                                  'b2 * ctrl[2].z + b3 * ctrl[3].z;\n',
                                                                  '        cur.x = (1.0f - s) * (1.0f - s) * u * '
                                                                  'ctrl[0].x + 3.0f * s * u * u * ctrl[1].x + 3.0f * s '
                                                                  '* s * (1.0f - s) * ctrl[2].x + s * s * s * '
                                                                  'ctrl[3].x;\n'
                                                                  '        cur.y = (1.0f - s) * (1.0f - s) * u * '
                                                                  'ctrl[0].y + 3.0f * s * u * u * ctrl[1].y + 3.0f * s '
                                                                  '* s * (1.0f - s) * ctrl[2].y + s * s * s * '
                                                                  'ctrl[3].y;\n'
                                                                  '        cur.z = (1.0f - s) * (1.0f - s) * u * '
                                                                  'ctrl[0].z + 3.0f * s * u * u * ctrl[1].z + 3.0f * s '
                                                                  '* s * (1.0f - s) * ctrl[2].z + s * s * s * '
                                                                  'ctrl[3].z;\n')],
 'wt1b: BlendCtrlPoints(ctrl out b0..b3) passed the weights': [('void GetCubicBezier(Vec* ctrl, Vec* out, f32 t) {\n',
                                                                'static inline void BlendCtrlPoints(Vec* ctrl, Vec* '
                                                                'out, f32 b0, f32 b1, f32 b2, f32 b3) {\n'
                                                                '    out->x = b0 * ctrl[0].x + b1 * ctrl[1].x + b2 * '
                                                                'ctrl[2].x + b3 * ctrl[3].x;\n'
                                                                '    out->y = b0 * ctrl[0].y + b1 * ctrl[1].y + b2 * '
                                                                'ctrl[2].y + b3 * ctrl[3].y;\n'
                                                                '    out->z = b0 * ctrl[0].z + b1 * ctrl[1].z + b2 * '
                                                                'ctrl[2].z + b3 * ctrl[3].z;\n'
                                                                '}\n'
                                                                '\n'
                                                                'void GetCubicBezier(Vec* ctrl, Vec* out, f32 t) {\n'),
                                                               ('        Vec* ctrl;\n'
                                                                '        f32 b0;\n'
                                                                '        f32 b1;\n'
                                                                '        f32 b2;\n'
                                                                '        f32 b3;\n'
                                                                '\n'
                                                                '        '
                                                                'GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                                                '&prev, CosSmoothstep(t - 1.0f / (30.0f * '
                                                                'CurrentShots[PlayerWindowToRender].segDurationSecs0)));\n'
                                                                '        ctrl = '
                                                                'CurrentShots[PlayerWindowToRender].ctrlPoints;\n'
                                                                '        b0 = (1.0f - s) * (1.0f - s) * u;\n'
                                                                '        b1 = 3.0f * s * u * u;\n'
                                                                '        b2 = 3.0f * s * s * (1.0f - s);\n'
                                                                '        b3 = s * s * s;\n'
                                                                '        cur.x = b0 * ctrl[0].x + b1 * ctrl[1].x + b2 '
                                                                '* ctrl[2].x + b3 * ctrl[3].x;\n'
                                                                '        cur.y = b0 * ctrl[0].y + b1 * ctrl[1].y + b2 '
                                                                '* ctrl[2].y + b3 * ctrl[3].y;\n'
                                                                '        cur.z = b0 * ctrl[0].z + b1 * ctrl[1].z + b2 '
                                                                '* ctrl[2].z + b3 * ctrl[3].z;\n',
                                                                '        '
                                                                'GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                                                '&prev, CosSmoothstep(t - 1.0f / (30.0f * '
                                                                'CurrentShots[PlayerWindowToRender].segDurationSecs0)));\n'
                                                                '        '
                                                                'BlendCtrlPoints(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                                                '&cur, (1.0f - s) * (1.0f - s) * u, 3.0f * s * u * u, '
                                                                '3.0f * s * s * (1.0f - s), s * s * s);\n')],
 'wt1b: BlendCtrlPoints passed the weights and used by GetCubicBezier': [('void GetCubicBezier(Vec* ctrl, Vec* out, '
                                                                          'f32 t) {\n',
                                                                          'static inline void BlendCtrlPoints(Vec* '
                                                                          'ctrl, Vec* out, f32 b0, f32 b1, f32 b2, f32 '
                                                                          'b3) {\n'
                                                                          '    out->x = b0 * ctrl[0].x + b1 * '
                                                                          'ctrl[1].x + b2 * ctrl[2].x + b3 * '
                                                                          'ctrl[3].x;\n'
                                                                          '    out->y = b0 * ctrl[0].y + b1 * '
                                                                          'ctrl[1].y + b2 * ctrl[2].y + b3 * '
                                                                          'ctrl[3].y;\n'
                                                                          '    out->z = b0 * ctrl[0].z + b1 * '
                                                                          'ctrl[1].z + b2 * ctrl[2].z + b3 * '
                                                                          'ctrl[3].z;\n'
                                                                          '}\n'
                                                                          '\n'
                                                                          'void GetCubicBezier(Vec* ctrl, Vec* out, '
                                                                          'f32 t) {\n'),
                                                                         ('    out->x = b0 * ctrl[0].x + b1 * '
                                                                          'ctrl[1].x + b2 * ctrl[2].x + b3 * '
                                                                          'ctrl[3].x;\n'
                                                                          '    out->y = b0 * ctrl[0].y + b1 * '
                                                                          'ctrl[1].y + b2 * ctrl[2].y + b3 * '
                                                                          'ctrl[3].y;\n'
                                                                          '    out->z = b0 * ctrl[0].z + b1 * '
                                                                          'ctrl[1].z + b2 * ctrl[2].z + b3 * '
                                                                          'ctrl[3].z;\n'
                                                                          '}\n',
                                                                          '    BlendCtrlPoints(ctrl, out, b0, b1, b2, '
                                                                          'b3);\n'
                                                                          '}\n'),
                                                                         ('        Vec* ctrl;\n'
                                                                          '        f32 b0;\n'
                                                                          '        f32 b1;\n'
                                                                          '        f32 b2;\n'
                                                                          '        f32 b3;\n'
                                                                          '\n'
                                                                          '        '
                                                                          'GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                                                          '&prev, CosSmoothstep(t - 1.0f / (30.0f * '
                                                                          'CurrentShots[PlayerWindowToRender].segDurationSecs0)));\n'
                                                                          '        ctrl = '
                                                                          'CurrentShots[PlayerWindowToRender].ctrlPoints;\n'
                                                                          '        b0 = (1.0f - s) * (1.0f - s) * u;\n'
                                                                          '        b1 = 3.0f * s * u * u;\n'
                                                                          '        b2 = 3.0f * s * s * (1.0f - s);\n'
                                                                          '        b3 = s * s * s;\n'
                                                                          '        cur.x = b0 * ctrl[0].x + b1 * '
                                                                          'ctrl[1].x + b2 * ctrl[2].x + b3 * '
                                                                          'ctrl[3].x;\n'
                                                                          '        cur.y = b0 * ctrl[0].y + b1 * '
                                                                          'ctrl[1].y + b2 * ctrl[2].y + b3 * '
                                                                          'ctrl[3].y;\n'
                                                                          '        cur.z = b0 * ctrl[0].z + b1 * '
                                                                          'ctrl[1].z + b2 * ctrl[2].z + b3 * '
                                                                          'ctrl[3].z;\n',
                                                                          '        '
                                                                          'GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                                                          '&prev, CosSmoothstep(t - 1.0f / (30.0f * '
                                                                          'CurrentShots[PlayerWindowToRender].segDurationSecs0)));\n'
                                                                          '        '
                                                                          'BlendCtrlPoints(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                                                          '&cur, (1.0f - s) * (1.0f - s) * u, 3.0f * s '
                                                                          '* u * u, 3.0f * s * s * (1.0f - s), s * s * '
                                                                          's);\n')],
 'wt1b: BlendCtrlPoints passed named b0..b3': [('void GetCubicBezier(Vec* ctrl, Vec* out, f32 t) {\n',
                                                'static inline void BlendCtrlPoints(Vec* ctrl, Vec* out, f32 b0, f32 '
                                                'b1, f32 b2, f32 b3) {\n'
                                                '    out->x = b0 * ctrl[0].x + b1 * ctrl[1].x + b2 * ctrl[2].x + b3 * '
                                                'ctrl[3].x;\n'
                                                '    out->y = b0 * ctrl[0].y + b1 * ctrl[1].y + b2 * ctrl[2].y + b3 * '
                                                'ctrl[3].y;\n'
                                                '    out->z = b0 * ctrl[0].z + b1 * ctrl[1].z + b2 * ctrl[2].z + b3 * '
                                                'ctrl[3].z;\n'
                                                '}\n'
                                                '\n'
                                                'void GetCubicBezier(Vec* ctrl, Vec* out, f32 t) {\n'),
                                               ('        Vec* ctrl;\n'
                                                '        f32 b0;\n'
                                                '        f32 b1;\n'
                                                '        f32 b2;\n'
                                                '        f32 b3;\n'
                                                '\n'
                                                '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                                '&prev, CosSmoothstep(t - 1.0f / (30.0f * '
                                                'CurrentShots[PlayerWindowToRender].segDurationSecs0)));\n'
                                                '        ctrl = CurrentShots[PlayerWindowToRender].ctrlPoints;\n'
                                                '        b0 = (1.0f - s) * (1.0f - s) * u;\n'
                                                '        b1 = 3.0f * s * u * u;\n'
                                                '        b2 = 3.0f * s * s * (1.0f - s);\n'
                                                '        b3 = s * s * s;\n'
                                                '        cur.x = b0 * ctrl[0].x + b1 * ctrl[1].x + b2 * ctrl[2].x + b3 '
                                                '* ctrl[3].x;\n'
                                                '        cur.y = b0 * ctrl[0].y + b1 * ctrl[1].y + b2 * ctrl[2].y + b3 '
                                                '* ctrl[3].y;\n'
                                                '        cur.z = b0 * ctrl[0].z + b1 * ctrl[1].z + b2 * ctrl[2].z + b3 '
                                                '* ctrl[3].z;\n',
                                                '        Vec* ctrl;\n'
                                                '        f32 b0;\n'
                                                '        f32 b1;\n'
                                                '        f32 b2;\n'
                                                '        f32 b3;\n'
                                                '\n'
                                                '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                                '&prev, CosSmoothstep(t - 1.0f / (30.0f * '
                                                'CurrentShots[PlayerWindowToRender].segDurationSecs0)));\n'
                                                '        ctrl = CurrentShots[PlayerWindowToRender].ctrlPoints;\n'
                                                '        b0 = (1.0f - s) * (1.0f - s) * u;\n'
                                                '        b1 = 3.0f * s * u * u;\n'
                                                '        b2 = 3.0f * s * s * (1.0f - s);\n'
                                                '        b3 = s * s * s;\n'
                                                '        BlendCtrlPoints(ctrl, &cur, b0, b1, b2, b3);\n')],
 'wt1b: register b0 b1': [('        f32 b0;\n        f32 b1;\n',
                           '        register f32 b0;\n        register f32 b1;\n')],
 'fable: no print of next': [('        DEBUG_PRINT("next %f\\n", (f64)next);\n', '')],
 'fable: print of next without the cast': [('        DEBUG_PRINT("next %f\\n", (f64)next);\n',
                                            '        DEBUG_PRINT("next %f\\n", next);\n')],
 'fable: print of (f64)next after the clamp': [('        next = t + 1.0f / (30.0f * '
                                                'CurrentShots[PlayerWindowToRender].segDurationSecs0);\n'
                                                '        DEBUG_PRINT("next %f\\n", (f64)next);\n'
                                                '        if (next > 1.0f) {\n'
                                                '            next = 1.0f;\n'
                                                '        }\n',
                                                '        next = t + 1.0f / (30.0f * '
                                                'CurrentShots[PlayerWindowToRender].segDurationSecs0);\n'
                                                '        if (next > 1.0f) {\n'
                                                '            next = 1.0f;\n'
                                                '        }\n'
                                                '        DEBUG_PRINT("next %f\\n", (f64)next);\n')],
 'fable: print of (f32)next': [('        DEBUG_PRINT("next %f\\n", (f64)next);\n',
                                '        DEBUG_PRINT("next %f\\n", (f32)next);\n')],
 'fable: LookAlongCurve(t, s) inline holding the block, GetCubicBezier for cur': [('    if (t >= 1.0f) {\n'
                                                                                   '        Vec* ctrl;\n'
                                                                                   '        f32 b0;\n'
                                                                                   '        f32 b1;\n'
                                                                                   '        f32 b2;\n'
                                                                                   '        f32 b3;\n'
                                                                                   '\n'
                                                                                   '        '
                                                                                   'GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                                                                   '&prev, CosSmoothstep(t - 1.0f / '
                                                                                   '(30.0f * '
                                                                                   'CurrentShots[PlayerWindowToRender].segDurationSecs0)));\n'
                                                                                   '        ctrl = '
                                                                                   'CurrentShots[PlayerWindowToRender].ctrlPoints;\n'
                                                                                   '        b0 = (1.0f - s) * (1.0f - '
                                                                                   's) * u;\n'
                                                                                   '        b1 = 3.0f * s * u * u;\n'
                                                                                   '        b2 = 3.0f * s * s * (1.0f '
                                                                                   '- s);\n'
                                                                                   '        b3 = s * s * s;\n'
                                                                                   '        cur.x = b0 * ctrl[0].x + '
                                                                                   'b1 * ctrl[1].x + b2 * ctrl[2].x + '
                                                                                   'b3 * ctrl[3].x;\n'
                                                                                   '        cur.y = b0 * ctrl[0].y + '
                                                                                   'b1 * ctrl[1].y + b2 * ctrl[2].y + '
                                                                                   'b3 * ctrl[3].y;\n'
                                                                                   '        cur.z = b0 * ctrl[0].z + '
                                                                                   'b1 * ctrl[1].z + b2 * ctrl[2].z + '
                                                                                   'b3 * ctrl[3].z;\n'
                                                                                   '        '
                                                                                   'CurrentShots[PlayerWindowToRender].lookAt.x '
                                                                                   '= '
                                                                                   'CurrentShots[PlayerWindowToRender].pos.x '
                                                                                   '+ (cur.x - prev.x);\n'
                                                                                   '        '
                                                                                   'CurrentShots[PlayerWindowToRender].lookAt.y '
                                                                                   '= '
                                                                                   'CurrentShots[PlayerWindowToRender].pos.y '
                                                                                   '+ (cur.y - prev.y);\n'
                                                                                   '        '
                                                                                   'CurrentShots[PlayerWindowToRender].lookAt.z '
                                                                                   '= '
                                                                                   'CurrentShots[PlayerWindowToRender].pos.z '
                                                                                   '+ (cur.z - prev.z);\n'
                                                                                   '    } else {\n'
                                                                                   '        next = t + 1.0f / (30.0f * '
                                                                                   'CurrentShots[PlayerWindowToRender].segDurationSecs0);\n'
                                                                                   '        DEBUG_PRINT("next %f\\n", '
                                                                                   '(f64)next);\n'
                                                                                   '        if (next > 1.0f) {\n'
                                                                                   '            next = 1.0f;\n'
                                                                                   '        }\n'
                                                                                   '        '
                                                                                   'GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                                                                   '&CurrentShots[PlayerWindowToRender].lookAt, '
                                                                                   'CosSmoothstep(next));\n'
                                                                                   '    }\n',
                                                                                   '    LookAlongCurve(t, s);\n'),
                                                                                  ('void UpdateCameraMode13(void) {\n',
                                                                                   'static inline void '
                                                                                   'LookAlongCurve(f32 t, f32 s) {\n'
                                                                                   '    Vec cur;\n'
                                                                                   '    Vec prev;\n'
                                                                                   '    f32 next;\n'
                                                                                   '\n'
                                                                                   '    if (t >= 1.0f) {\n'
                                                                                   '        '
                                                                                   'GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                                                                   '&prev, CosSmoothstep(t - 1.0f / '
                                                                                   '(30.0f * '
                                                                                   'CurrentShots[PlayerWindowToRender].segDurationSecs0)));\n'
                                                                                   '        '
                                                                                   'GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                                                                   '&cur, s);\n'
                                                                                   '        '
                                                                                   'CurrentShots[PlayerWindowToRender].lookAt.x '
                                                                                   '= '
                                                                                   'CurrentShots[PlayerWindowToRender].pos.x '
                                                                                   '+ (cur.x - prev.x);\n'
                                                                                   '        '
                                                                                   'CurrentShots[PlayerWindowToRender].lookAt.y '
                                                                                   '= '
                                                                                   'CurrentShots[PlayerWindowToRender].pos.y '
                                                                                   '+ (cur.y - prev.y);\n'
                                                                                   '        '
                                                                                   'CurrentShots[PlayerWindowToRender].lookAt.z '
                                                                                   '= '
                                                                                   'CurrentShots[PlayerWindowToRender].pos.z '
                                                                                   '+ (cur.z - prev.z);\n'
                                                                                   '    } else {\n'
                                                                                   '        next = t + 1.0f / (30.0f * '
                                                                                   'CurrentShots[PlayerWindowToRender].segDurationSecs0);\n'
                                                                                   '        DEBUG_PRINT("next %f\\n", '
                                                                                   '(f64)next);\n'
                                                                                   '        if (next > 1.0f) {\n'
                                                                                   '            next = 1.0f;\n'
                                                                                   '        }\n'
                                                                                   '        '
                                                                                   'GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                                                                   '&CurrentShots[PlayerWindowToRender].lookAt, '
                                                                                   'CosSmoothstep(next));\n'
                                                                                   '    }\n'
                                                                                   '}\n'
                                                                                   '\n'
                                                                                   'void UpdateCameraMode13(void) '
                                                                                   '{\n')],
 'fable: LookAlongCurve(t, s, u) inline holding the block, hand-written cur': [('    if (t >= 1.0f) {\n'
                                                                                '        Vec* ctrl;\n'
                                                                                '        f32 b0;\n'
                                                                                '        f32 b1;\n'
                                                                                '        f32 b2;\n'
                                                                                '        f32 b3;\n'
                                                                                '\n'
                                                                                '        '
                                                                                'GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                                                                '&prev, CosSmoothstep(t - 1.0f / '
                                                                                '(30.0f * '
                                                                                'CurrentShots[PlayerWindowToRender].segDurationSecs0)));\n'
                                                                                '        ctrl = '
                                                                                'CurrentShots[PlayerWindowToRender].ctrlPoints;\n'
                                                                                '        b0 = (1.0f - s) * (1.0f - s) '
                                                                                '* u;\n'
                                                                                '        b1 = 3.0f * s * u * u;\n'
                                                                                '        b2 = 3.0f * s * s * (1.0f - '
                                                                                's);\n'
                                                                                '        b3 = s * s * s;\n'
                                                                                '        cur.x = b0 * ctrl[0].x + b1 * '
                                                                                'ctrl[1].x + b2 * ctrl[2].x + b3 * '
                                                                                'ctrl[3].x;\n'
                                                                                '        cur.y = b0 * ctrl[0].y + b1 * '
                                                                                'ctrl[1].y + b2 * ctrl[2].y + b3 * '
                                                                                'ctrl[3].y;\n'
                                                                                '        cur.z = b0 * ctrl[0].z + b1 * '
                                                                                'ctrl[1].z + b2 * ctrl[2].z + b3 * '
                                                                                'ctrl[3].z;\n'
                                                                                '        '
                                                                                'CurrentShots[PlayerWindowToRender].lookAt.x '
                                                                                '= '
                                                                                'CurrentShots[PlayerWindowToRender].pos.x '
                                                                                '+ (cur.x - prev.x);\n'
                                                                                '        '
                                                                                'CurrentShots[PlayerWindowToRender].lookAt.y '
                                                                                '= '
                                                                                'CurrentShots[PlayerWindowToRender].pos.y '
                                                                                '+ (cur.y - prev.y);\n'
                                                                                '        '
                                                                                'CurrentShots[PlayerWindowToRender].lookAt.z '
                                                                                '= '
                                                                                'CurrentShots[PlayerWindowToRender].pos.z '
                                                                                '+ (cur.z - prev.z);\n'
                                                                                '    } else {\n'
                                                                                '        next = t + 1.0f / (30.0f * '
                                                                                'CurrentShots[PlayerWindowToRender].segDurationSecs0);\n'
                                                                                '        DEBUG_PRINT("next %f\\n", '
                                                                                '(f64)next);\n'
                                                                                '        if (next > 1.0f) {\n'
                                                                                '            next = 1.0f;\n'
                                                                                '        }\n'
                                                                                '        '
                                                                                'GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                                                                '&CurrentShots[PlayerWindowToRender].lookAt, '
                                                                                'CosSmoothstep(next));\n'
                                                                                '    }\n',
                                                                                '    LookAlongCurve(t, s, u);\n'),
                                                                               ('void UpdateCameraMode13(void) {\n',
                                                                                'static inline void LookAlongCurve(f32 '
                                                                                't, f32 s, f32 u) {\n'
                                                                                '    Vec cur;\n'
                                                                                '    Vec prev;\n'
                                                                                '    f32 next;\n'
                                                                                '    Vec* ctrl;\n'
                                                                                '    f32 b0;\n'
                                                                                '    f32 b1;\n'
                                                                                '    f32 b2;\n'
                                                                                '    f32 b3;\n'
                                                                                '\n'
                                                                                '    if (t >= 1.0f) {\n'
                                                                                '        '
                                                                                'GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                                                                '&prev, CosSmoothstep(t - 1.0f / '
                                                                                '(30.0f * '
                                                                                'CurrentShots[PlayerWindowToRender].segDurationSecs0)));\n'
                                                                                '        ctrl = '
                                                                                'CurrentShots[PlayerWindowToRender].ctrlPoints;\n'
                                                                                '        b0 = (1.0f - s) * (1.0f - s) '
                                                                                '* u;\n'
                                                                                '        b1 = 3.0f * s * u * u;\n'
                                                                                '        b2 = 3.0f * s * s * (1.0f - '
                                                                                's);\n'
                                                                                '        b3 = s * s * s;\n'
                                                                                '        cur.x = b0 * ctrl[0].x + b1 * '
                                                                                'ctrl[1].x + b2 * ctrl[2].x + b3 * '
                                                                                'ctrl[3].x;\n'
                                                                                '        cur.y = b0 * ctrl[0].y + b1 * '
                                                                                'ctrl[1].y + b2 * ctrl[2].y + b3 * '
                                                                                'ctrl[3].y;\n'
                                                                                '        cur.z = b0 * ctrl[0].z + b1 * '
                                                                                'ctrl[1].z + b2 * ctrl[2].z + b3 * '
                                                                                'ctrl[3].z;\n'
                                                                                '        '
                                                                                'CurrentShots[PlayerWindowToRender].lookAt.x '
                                                                                '= '
                                                                                'CurrentShots[PlayerWindowToRender].pos.x '
                                                                                '+ (cur.x - prev.x);\n'
                                                                                '        '
                                                                                'CurrentShots[PlayerWindowToRender].lookAt.y '
                                                                                '= '
                                                                                'CurrentShots[PlayerWindowToRender].pos.y '
                                                                                '+ (cur.y - prev.y);\n'
                                                                                '        '
                                                                                'CurrentShots[PlayerWindowToRender].lookAt.z '
                                                                                '= '
                                                                                'CurrentShots[PlayerWindowToRender].pos.z '
                                                                                '+ (cur.z - prev.z);\n'
                                                                                '    } else {\n'
                                                                                '        next = t + 1.0f / (30.0f * '
                                                                                'CurrentShots[PlayerWindowToRender].segDurationSecs0);\n'
                                                                                '        DEBUG_PRINT("next %f\\n", '
                                                                                '(f64)next);\n'
                                                                                '        if (next > 1.0f) {\n'
                                                                                '            next = 1.0f;\n'
                                                                                '        }\n'
                                                                                '        '
                                                                                'GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                                                                '&CurrentShots[PlayerWindowToRender].lookAt, '
                                                                                'CosSmoothstep(next));\n'
                                                                                '    }\n'
                                                                                '}\n'
                                                                                '\n'
                                                                                'void UpdateCameraMode13(void) {\n')],
 'fable: SmoothNext helper for next': [('        next = t + 1.0f / (30.0f * '
                                        'CurrentShots[PlayerWindowToRender].segDurationSecs0);\n'
                                        '        DEBUG_PRINT("next %f\\n", (f64)next);\n'
                                        '        if (next > 1.0f) {\n'
                                        '            next = 1.0f;\n'
                                        '        }\n'
                                        '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                        '&CurrentShots[PlayerWindowToRender].lookAt, CosSmoothstep(next));\n',
                                        '        GetCubicBezier(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                        '&CurrentShots[PlayerWindowToRender].lookAt, SmoothNext(t + 1.0f / (30.0f * '
                                        'CurrentShots[PlayerWindowToRender].segDurationSecs0)));\n'),
                                       ('void UpdateCameraMode13(void) {\n',
                                        'static f32 SmoothNext(f32 x) {\n'
                                        '    if (x > 1.0f) {\n'
                                        '        x = 1.0f;\n'
                                        '    }\n'
                                        '    return CosSmoothstep(x);\n'
                                        '}\n'
                                        '\n'
                                        'void UpdateCameraMode13(void) {\n')],
 'fable: weights in a struct': [('        Vec* ctrl;\n'
                                 '        f32 b0;\n'
                                 '        f32 b1;\n'
                                 '        f32 b2;\n'
                                 '        f32 b3;\n'
                                 '\n',
                                 '        Vec* ctrl;\n        struct { f32 b0, b1, b2, b3; } w;\n\n'),
                                ('        ctrl = CurrentShots[PlayerWindowToRender].ctrlPoints;\n'
                                 '        b0 = (1.0f - s) * (1.0f - s) * u;\n'
                                 '        b1 = 3.0f * s * u * u;\n'
                                 '        b2 = 3.0f * s * s * (1.0f - s);\n'
                                 '        b3 = s * s * s;\n'
                                 '        cur.x = b0 * ctrl[0].x + b1 * ctrl[1].x + b2 * ctrl[2].x + b3 * ctrl[3].x;\n'
                                 '        cur.y = b0 * ctrl[0].y + b1 * ctrl[1].y + b2 * ctrl[2].y + b3 * ctrl[3].y;\n'
                                 '        cur.z = b0 * ctrl[0].z + b1 * ctrl[1].z + b2 * ctrl[2].z + b3 * ctrl[3].z;\n',
                                 '        ctrl = CurrentShots[PlayerWindowToRender].ctrlPoints;\n'
                                 '        w.b0 = (1.0f - s) * (1.0f - s) * u;\n'
                                 '        w.b1 = 3.0f * s * u * u;\n'
                                 '        w.b2 = 3.0f * s * s * (1.0f - s);\n'
                                 '        w.b3 = s * s * s;\n'
                                 '        cur.x = w.b0 * ctrl[0].x + w.b1 * ctrl[1].x + w.b2 * ctrl[2].x + w.b3 * '
                                 'ctrl[3].x;\n'
                                 '        cur.y = w.b0 * ctrl[0].y + w.b1 * ctrl[1].y + w.b2 * ctrl[2].y + w.b3 * '
                                 'ctrl[3].y;\n'
                                 '        cur.z = w.b0 * ctrl[0].z + w.b1 * ctrl[1].z + w.b2 * ctrl[2].z + w.b3 * '
                                 'ctrl[3].z;\n')],
 'fable: (t, u) helper with u in every weight for cur, passed u': [('        Vec* ctrl;\n'
                                                                    '        f32 b0;\n'
                                                                    '        f32 b1;\n'
                                                                    '        f32 b2;\n'
                                                                    '        f32 b3;\n'
                                                                    '\n',
                                                                    ''),
                                                                   ('        ctrl = '
                                                                    'CurrentShots[PlayerWindowToRender].ctrlPoints;\n'
                                                                    '        b0 = (1.0f - s) * (1.0f - s) * u;\n'
                                                                    '        b1 = 3.0f * s * u * u;\n'
                                                                    '        b2 = 3.0f * s * s * (1.0f - s);\n'
                                                                    '        b3 = s * s * s;\n'
                                                                    '        cur.x = b0 * ctrl[0].x + b1 * ctrl[1].x + '
                                                                    'b2 * ctrl[2].x + b3 * ctrl[3].x;\n'
                                                                    '        cur.y = b0 * ctrl[0].y + b1 * ctrl[1].y + '
                                                                    'b2 * ctrl[2].y + b3 * ctrl[3].y;\n'
                                                                    '        cur.z = b0 * ctrl[0].z + b1 * ctrl[1].z + '
                                                                    'b2 * ctrl[2].z + b3 * ctrl[3].z;\n',
                                                                    '        '
                                                                    'BezX(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                                                    '&cur, s, u);\n'),
                                                                   ('void UpdateCameraMode13(void) {\n',
                                                                    'static void BezX(Vec* ctrl, Vec* out, f32 t, f32 '
                                                                    'u) {\n'
                                                                    '    f32 b0 = u * u * u;\n'
                                                                    '    f32 b1 = 3.0f * t * u * u;\n'
                                                                    '    f32 b2 = 3.0f * t * t * u;\n'
                                                                    '    f32 b3 = t * t * t;\n'
                                                                    '\n'
                                                                    '    out->x = b0 * ctrl[0].x + b1 * ctrl[1].x + b2 '
                                                                    '* ctrl[2].x + b3 * ctrl[3].x;\n'
                                                                    '    out->y = b0 * ctrl[0].y + b1 * ctrl[1].y + b2 '
                                                                    '* ctrl[2].y + b3 * ctrl[3].y;\n'
                                                                    '    out->z = b0 * ctrl[0].z + b1 * ctrl[1].z + b2 '
                                                                    '* ctrl[2].z + b3 * ctrl[3].z;\n'
                                                                    '}\n'
                                                                    '\n'
                                                                    'void UpdateCameraMode13(void) {\n')],
 'fable: (t, u) helper with u in every weight for cur, passed 1.0f - s': [('        Vec* ctrl;\n'
                                                                           '        f32 b0;\n'
                                                                           '        f32 b1;\n'
                                                                           '        f32 b2;\n'
                                                                           '        f32 b3;\n'
                                                                           '\n',
                                                                           ''),
                                                                          ('        ctrl = '
                                                                           'CurrentShots[PlayerWindowToRender].ctrlPoints;\n'
                                                                           '        b0 = (1.0f - s) * (1.0f - s) * u;\n'
                                                                           '        b1 = 3.0f * s * u * u;\n'
                                                                           '        b2 = 3.0f * s * s * (1.0f - s);\n'
                                                                           '        b3 = s * s * s;\n'
                                                                           '        cur.x = b0 * ctrl[0].x + b1 * '
                                                                           'ctrl[1].x + b2 * ctrl[2].x + b3 * '
                                                                           'ctrl[3].x;\n'
                                                                           '        cur.y = b0 * ctrl[0].y + b1 * '
                                                                           'ctrl[1].y + b2 * ctrl[2].y + b3 * '
                                                                           'ctrl[3].y;\n'
                                                                           '        cur.z = b0 * ctrl[0].z + b1 * '
                                                                           'ctrl[1].z + b2 * ctrl[2].z + b3 * '
                                                                           'ctrl[3].z;\n',
                                                                           '        '
                                                                           'BezX(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                                                           '&cur, s, 1.0f - s);\n'),
                                                                          ('void UpdateCameraMode13(void) {\n',
                                                                           'static void BezX(Vec* ctrl, Vec* out, f32 '
                                                                           't, f32 u) {\n'
                                                                           '    f32 b0 = u * u * u;\n'
                                                                           '    f32 b1 = 3.0f * t * u * u;\n'
                                                                           '    f32 b2 = 3.0f * t * t * u;\n'
                                                                           '    f32 b3 = t * t * t;\n'
                                                                           '\n'
                                                                           '    out->x = b0 * ctrl[0].x + b1 * '
                                                                           'ctrl[1].x + b2 * ctrl[2].x + b3 * '
                                                                           'ctrl[3].x;\n'
                                                                           '    out->y = b0 * ctrl[0].y + b1 * '
                                                                           'ctrl[1].y + b2 * ctrl[2].y + b3 * '
                                                                           'ctrl[3].y;\n'
                                                                           '    out->z = b0 * ctrl[0].z + b1 * '
                                                                           'ctrl[1].z + b2 * ctrl[2].z + b3 * '
                                                                           'ctrl[3].z;\n'
                                                                           '}\n'
                                                                           '\n'
                                                                           'void UpdateCameraMode13(void) {\n')],
 'fable: helper with a local u in every weight for cur': [('        Vec* ctrl;\n'
                                                           '        f32 b0;\n'
                                                           '        f32 b1;\n'
                                                           '        f32 b2;\n'
                                                           '        f32 b3;\n'
                                                           '\n',
                                                           ''),
                                                          ('        ctrl = '
                                                           'CurrentShots[PlayerWindowToRender].ctrlPoints;\n'
                                                           '        b0 = (1.0f - s) * (1.0f - s) * u;\n'
                                                           '        b1 = 3.0f * s * u * u;\n'
                                                           '        b2 = 3.0f * s * s * (1.0f - s);\n'
                                                           '        b3 = s * s * s;\n'
                                                           '        cur.x = b0 * ctrl[0].x + b1 * ctrl[1].x + b2 * '
                                                           'ctrl[2].x + b3 * ctrl[3].x;\n'
                                                           '        cur.y = b0 * ctrl[0].y + b1 * ctrl[1].y + b2 * '
                                                           'ctrl[2].y + b3 * ctrl[3].y;\n'
                                                           '        cur.z = b0 * ctrl[0].z + b1 * ctrl[1].z + b2 * '
                                                           'ctrl[2].z + b3 * ctrl[3].z;\n',
                                                           '        '
                                                           'BezX(CurrentShots[PlayerWindowToRender].ctrlPoints, &cur, '
                                                           's);\n'),
                                                          ('void UpdateCameraMode13(void) {\n',
                                                           'static void BezX(Vec* ctrl, Vec* out, f32 t) {\n'
                                                           '    f32 u = 1.0f - t;\n'
                                                           '    f32 b0 = u * u * u;\n'
                                                           '    f32 b1 = 3.0f * t * u * u;\n'
                                                           '    f32 b2 = 3.0f * t * t * u;\n'
                                                           '    f32 b3 = t * t * t;\n'
                                                           '\n'
                                                           '    out->x = b0 * ctrl[0].x + b1 * ctrl[1].x + b2 * '
                                                           'ctrl[2].x + b3 * ctrl[3].x;\n'
                                                           '    out->y = b0 * ctrl[0].y + b1 * ctrl[1].y + b2 * '
                                                           'ctrl[2].y + b3 * ctrl[3].y;\n'
                                                           '    out->z = b0 * ctrl[0].z + b1 * ctrl[1].z + b2 * '
                                                           'ctrl[2].z + b3 * ctrl[3].z;\n'
                                                           '}\n'
                                                           '\n'
                                                           'void UpdateCameraMode13(void) {\n')],
 'fable: helper with mixed weights and a u parameter for cur (rejected 2026-12-08)': [('        Vec* ctrl;\n'
                                                                                       '        f32 b0;\n'
                                                                                       '        f32 b1;\n'
                                                                                       '        f32 b2;\n'
                                                                                       '        f32 b3;\n'
                                                                                       '\n',
                                                                                       ''),
                                                                                      ('        ctrl = '
                                                                                       'CurrentShots[PlayerWindowToRender].ctrlPoints;\n'
                                                                                       '        b0 = (1.0f - s) * '
                                                                                       '(1.0f - s) * u;\n'
                                                                                       '        b1 = 3.0f * s * u * '
                                                                                       'u;\n'
                                                                                       '        b2 = 3.0f * s * s * '
                                                                                       '(1.0f - s);\n'
                                                                                       '        b3 = s * s * s;\n'
                                                                                       '        cur.x = b0 * ctrl[0].x '
                                                                                       '+ b1 * ctrl[1].x + b2 * '
                                                                                       'ctrl[2].x + b3 * ctrl[3].x;\n'
                                                                                       '        cur.y = b0 * ctrl[0].y '
                                                                                       '+ b1 * ctrl[1].y + b2 * '
                                                                                       'ctrl[2].y + b3 * ctrl[3].y;\n'
                                                                                       '        cur.z = b0 * ctrl[0].z '
                                                                                       '+ b1 * ctrl[1].z + b2 * '
                                                                                       'ctrl[2].z + b3 * ctrl[3].z;\n',
                                                                                       '        '
                                                                                       'BezX(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                                                                       '&cur, s, u);\n'),
                                                                                      ('void UpdateCameraMode13(void) '
                                                                                       '{\n',
                                                                                       'static void BezX(Vec* ctrl, '
                                                                                       'Vec* out, f32 t, f32 u) {\n'
                                                                                       '    f32 b0 = (1.0f - t) * '
                                                                                       '(1.0f - t) * u;\n'
                                                                                       '    f32 b1 = 3.0f * t * u * '
                                                                                       '(1.0f - t);\n'
                                                                                       '    f32 b2 = 3.0f * t * t * '
                                                                                       '(1.0f - t);\n'
                                                                                       '    f32 b3 = t * t * t;\n'
                                                                                       '\n'
                                                                                       '    out->x = b0 * ctrl[0].x + '
                                                                                       'b1 * ctrl[1].x + b2 * '
                                                                                       'ctrl[2].x + b3 * ctrl[3].x;\n'
                                                                                       '    out->y = b0 * ctrl[0].y + '
                                                                                       'b1 * ctrl[1].y + b2 * '
                                                                                       'ctrl[2].y + b3 * ctrl[3].y;\n'
                                                                                       '    out->z = b0 * ctrl[0].z + '
                                                                                       'b1 * ctrl[1].z + b2 * '
                                                                                       'ctrl[2].z + b3 * ctrl[3].z;\n'
                                                                                       '}\n'
                                                                                       '\n'
                                                                                       'void UpdateCameraMode13(void) '
                                                                                       '{\n')],
 'fable: helper with mixed weights and its own local u for cur': [('        Vec* ctrl;\n'
                                                                   '        f32 b0;\n'
                                                                   '        f32 b1;\n'
                                                                   '        f32 b2;\n'
                                                                   '        f32 b3;\n'
                                                                   '\n',
                                                                   ''),
                                                                  ('        ctrl = '
                                                                   'CurrentShots[PlayerWindowToRender].ctrlPoints;\n'
                                                                   '        b0 = (1.0f - s) * (1.0f - s) * u;\n'
                                                                   '        b1 = 3.0f * s * u * u;\n'
                                                                   '        b2 = 3.0f * s * s * (1.0f - s);\n'
                                                                   '        b3 = s * s * s;\n'
                                                                   '        cur.x = b0 * ctrl[0].x + b1 * ctrl[1].x + '
                                                                   'b2 * ctrl[2].x + b3 * ctrl[3].x;\n'
                                                                   '        cur.y = b0 * ctrl[0].y + b1 * ctrl[1].y + '
                                                                   'b2 * ctrl[2].y + b3 * ctrl[3].y;\n'
                                                                   '        cur.z = b0 * ctrl[0].z + b1 * ctrl[1].z + '
                                                                   'b2 * ctrl[2].z + b3 * ctrl[3].z;\n',
                                                                   '        '
                                                                   'BezX(CurrentShots[PlayerWindowToRender].ctrlPoints, '
                                                                   '&cur, s);\n'),
                                                                  ('void UpdateCameraMode13(void) {\n',
                                                                   'static void BezX(Vec* ctrl, Vec* out, f32 t) {\n'
                                                                   '    f32 u = 1.0f - t;\n'
                                                                   '    f32 b0 = (1.0f - t) * (1.0f - t) * u;\n'
                                                                   '    f32 b1 = 3.0f * t * u * (1.0f - t);\n'
                                                                   '    f32 b2 = 3.0f * t * t * (1.0f - t);\n'
                                                                   '    f32 b3 = t * t * t;\n'
                                                                   '\n'
                                                                   '    out->x = b0 * ctrl[0].x + b1 * ctrl[1].x + b2 '
                                                                   '* ctrl[2].x + b3 * ctrl[3].x;\n'
                                                                   '    out->y = b0 * ctrl[0].y + b1 * ctrl[1].y + b2 '
                                                                   '* ctrl[2].y + b3 * ctrl[3].y;\n'
                                                                   '    out->z = b0 * ctrl[0].z + b1 * ctrl[1].z + b2 '
                                                                   '* ctrl[2].z + b3 * ctrl[3].z;\n'
                                                                   '}\n'
                                                                   '\n'
                                                                   'void UpdateCameraMode13(void) {\n')]}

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
 'u after pos': "2026-12-10: 183/49 against the source's 183/44",
 'u, fov after pos': "2026-12-10: 227/85 against the source's 183/44",
 'u after cur branch': "2026-12-05: 183/49 against the source's 183/44",
 'u before pos, fov first': "2026-12-05: 183/49 against the source's 183/44",
 'next in t': "2026-12-05: 184/44 against the source's 183/44",
 'next in t +=': "2026-12-05: 184/44 against the source's 183/44",
 'local u all': "2026-12-10: 125/45 against the source's 183/44; GetCubicBezier bodies with locals u, t3 = 3t, uu, tt, "
                'declared then assigned: best 125 (u local), none better',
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
 'cse off pair around cur': "2026-12-07: 183/44 against the source's 183/44; fakematch",
 'u0 t30 uu0 tt0 df1': "2026-12-08: 183/44 against the source's 183/44; GetCubicBezier bodies with locals u, t3 = 3t, "
                       'uu, tt, declared then assigned: best 125 (u local), none better',
 'u0 t30 uu0 tt1 df0': "2026-12-08: 184/53 against the source's 183/44; GetCubicBezier bodies with locals u, t3 = 3t, "
                       'uu, tt, declared then assigned: best 125 (u local), none better',
 'u0 t30 uu0 tt1 df1': "2026-12-08: 184/53 against the source's 183/44; GetCubicBezier bodies with locals u, t3 = 3t, "
                       'uu, tt, declared then assigned: best 125 (u local), none better',
 'u0 t30 uu1 tt0 df0': "2026-12-08: 184/53 against the source's 183/44; GetCubicBezier bodies with locals u, t3 = 3t, "
                       'uu, tt, declared then assigned: best 125 (u local), none better',
 'u0 t30 uu1 tt0 df1': "2026-12-08: 184/53 against the source's 183/44; GetCubicBezier bodies with locals u, t3 = 3t, "
                       'uu, tt, declared then assigned: best 125 (u local), none better',
 'u0 t30 uu1 tt1 df0': "2026-12-08: 185/61 against the source's 183/44; GetCubicBezier bodies with locals u, t3 = 3t, "
                       'uu, tt, declared then assigned: best 125 (u local), none better',
 'u0 t30 uu1 tt1 df1': "2026-12-08: 185/61 against the source's 183/44; GetCubicBezier bodies with locals u, t3 = 3t, "
                       'uu, tt, declared then assigned: best 125 (u local), none better',
 'u0 t31 uu0 tt0 df0': "2026-12-08: 183/76 against the source's 183/44; GetCubicBezier bodies with locals u, t3 = 3t, "
                       'uu, tt, declared then assigned: best 125 (u local), none better',
 'u0 t31 uu0 tt0 df1': "2026-12-08: 183/76 against the source's 183/44; GetCubicBezier bodies with locals u, t3 = 3t, "
                       'uu, tt, declared then assigned: best 125 (u local), none better',
 'u0 t31 uu0 tt1 df0': "2026-12-08: 185/85 against the source's 183/44; GetCubicBezier bodies with locals u, t3 = 3t, "
                       'uu, tt, declared then assigned: best 125 (u local), none better',
 'u0 t31 uu0 tt1 df1': "2026-12-08: 185/85 against the source's 183/44; GetCubicBezier bodies with locals u, t3 = 3t, "
                       'uu, tt, declared then assigned: best 125 (u local), none better',
 'u0 t31 uu1 tt0 df0': "2026-12-08: 184/85 against the source's 183/44; GetCubicBezier bodies with locals u, t3 = 3t, "
                       'uu, tt, declared then assigned: best 125 (u local), none better',
 'u0 t31 uu1 tt0 df1': "2026-12-08: 184/85 against the source's 183/44; GetCubicBezier bodies with locals u, t3 = 3t, "
                       'uu, tt, declared then assigned: best 125 (u local), none better',
 'u0 t31 uu1 tt1 df0': "2026-12-08: 186/93 against the source's 183/44; GetCubicBezier bodies with locals u, t3 = 3t, "
                       'uu, tt, declared then assigned: best 125 (u local), none better',
 'u0 t31 uu1 tt1 df1': "2026-12-08: 186/93 against the source's 183/44; GetCubicBezier bodies with locals u, t3 = 3t, "
                       'uu, tt, declared then assigned: best 125 (u local), none better',
 'u1 t30 uu0 tt0 df1': "2026-12-08: 125/45 against the source's 183/44; GetCubicBezier bodies with locals u, t3 = 3t, "
                       'uu, tt, declared then assigned: best 125 (u local), none better',
 'u1 t30 uu0 tt1 df0': "2026-12-08: 126/54 against the source's 183/44; GetCubicBezier bodies with locals u, t3 = 3t, "
                       'uu, tt, declared then assigned: best 125 (u local), none better',
 'u1 t30 uu0 tt1 df1': "2026-12-08: 126/54 against the source's 183/44; GetCubicBezier bodies with locals u, t3 = 3t, "
                       'uu, tt, declared then assigned: best 125 (u local), none better',
 'u1 t30 uu1 tt0 df0': "2026-12-08: 126/54 against the source's 183/44; GetCubicBezier bodies with locals u, t3 = 3t, "
                       'uu, tt, declared then assigned: best 125 (u local), none better',
 'u1 t30 uu1 tt0 df1': "2026-12-08: 126/54 against the source's 183/44; GetCubicBezier bodies with locals u, t3 = 3t, "
                       'uu, tt, declared then assigned: best 125 (u local), none better',
 'u1 t30 uu1 tt1 df0': "2026-12-08: 127/62 against the source's 183/44; GetCubicBezier bodies with locals u, t3 = 3t, "
                       'uu, tt, declared then assigned: best 125 (u local), none better',
 'u1 t30 uu1 tt1 df1': "2026-12-08: 127/62 against the source's 183/44; GetCubicBezier bodies with locals u, t3 = 3t, "
                       'uu, tt, declared then assigned: best 125 (u local), none better',
 'u1 t31 uu0 tt0 df0': "2026-12-08: 171/65 against the source's 183/44; GetCubicBezier bodies with locals u, t3 = 3t, "
                       'uu, tt, declared then assigned: best 125 (u local), none better',
 'u1 t31 uu0 tt0 df1': "2026-12-08: 171/65 against the source's 183/44; GetCubicBezier bodies with locals u, t3 = 3t, "
                       'uu, tt, declared then assigned: best 125 (u local), none better',
 'u1 t31 uu0 tt1 df0': "2026-12-08: 172/73 against the source's 183/44; GetCubicBezier bodies with locals u, t3 = 3t, "
                       'uu, tt, declared then assigned: best 125 (u local), none better',
 'u1 t31 uu0 tt1 df1': "2026-12-08: 172/73 against the source's 183/44; GetCubicBezier bodies with locals u, t3 = 3t, "
                       'uu, tt, declared then assigned: best 125 (u local), none better',
 'u1 t31 uu1 tt0 df0': "2026-12-08: 172/73 against the source's 183/44; GetCubicBezier bodies with locals u, t3 = 3t, "
                       'uu, tt, declared then assigned: best 125 (u local), none better',
 'u1 t31 uu1 tt0 df1': "2026-12-08: 172/73 against the source's 183/44; GetCubicBezier bodies with locals u, t3 = 3t, "
                       'uu, tt, declared then assigned: best 125 (u local), none better',
 'u1 t31 uu1 tt1 df0': "2026-12-08: 173/81 against the source's 183/44; GetCubicBezier bodies with locals u, t3 = 3t, "
                       'uu, tt, declared then assigned: best 125 (u local), none better',
 'u1 t31 uu1 tt1 df1': "2026-12-08: 173/81 against the source's 183/44; GetCubicBezier bodies with locals u, t3 = 3t, "
                       'uu, tt, declared then assigned: best 125 (u local), none better',
 'no u': "2026-12-08: 183/44 against the source's 183/44; no u in Mode13 (1.0f - s written out): same code",
 'u before pitch': "2026-12-08: 183/49 against the source's 183/44; no u in Mode13 (1.0f - s written out): same code",
 'cur ret 14': "2026-12-08: 54/30 against the source's 183/44; OneMinus(t) inline returning 1-t at some weight "
               'positions: 54 at best; the propagated return value is not the leaf the original had; fakematch',
 'global ret 14': "2026-12-08: 184/61 against the source's 183/44; OneMinus(t) inline returning 1-t at some weight "
                  'positions: 54 at best; the propagated return value is not the leaf the original had; fakematch',
 'cur ret 34': "2026-12-08: 55/35 against the source's 183/44; OneMinus(t) inline returning 1-t at some weight "
               'positions: 54 at best; the propagated return value is not the leaf the original had; fakematch',
 'global ret 34': "2026-12-08: 185/69 against the source's 183/44; OneMinus(t) inline returning 1-t at some weight "
                  'positions: 54 at best; the propagated return value is not the leaf the original had; fakematch',
 'cur ret 77': "2026-12-08: 185/61 against the source's 183/44; OneMinus(t) inline returning 1-t at some weight "
               'positions: 54 at best; the propagated return value is not the leaf the original had; fakematch',
 'global ret 77': "2026-12-08: 185/65 against the source's 183/44; OneMinus(t) inline returning 1-t at some weight "
                  'positions: 54 at best; the propagated return value is not the leaf the original had; fakematch',
 'cur ret 04': "2026-12-08: 233/82 against the source's 183/44; OneMinus(t) inline returning 1-t at some weight "
               'positions: 54 at best; the propagated return value is not the leaf the original had; fakematch',
 'global ret 04': "2026-12-08: 184/53 against the source's 183/44; OneMinus(t) inline returning 1-t at some weight "
                  'positions: 54 at best; the propagated return value is not the leaf the original had; fakematch',
 'cur ret 10': "2026-12-08: 193/45 against the source's 183/44; OneMinus(t) inline returning 1-t at some weight "
               'positions: 54 at best; the propagated return value is not the leaf the original had; fakematch',
 'global ret 10': "2026-12-08: 183/53 against the source's 183/44; OneMinus(t) inline returning 1-t at some weight "
                  'positions: 54 at best; the propagated return value is not the leaf the original had; fakematch',
 'helper local u, b0.3+b1.1, cur': "2026-12-08: 53/30 against the source's 183/44; helper's own local u at b0.3 and "
                                   'b1.1 (the trees of the param-u helper): 53; of the 63 masks of u positions x '
                                   "local/param x cur/pos/global, only a u parameter bound to Mode13's u at b0.3+b1.1 "
                                   '(+b1.2) gives 3; fakematch',
 'helper local u, b0.3+b1.1, pos': "2026-12-08: 53/30 against the source's 183/44; helper's own local u at b0.3 and "
                                   'b1.1 (the trees of the param-u helper): 53; of the 63 masks of u positions x '
                                   "local/param x cur/pos/global, only a u parameter bound to Mode13's u at b0.3+b1.1 "
                                   '(+b1.2) gives 3; fakematch',
 'fresh: hand-written cur with mixed weights': "2026-12-08: 17/5 against the source's 183/44; fresh rewrite from the "
                                               'asm (2026-12-08)',
 'fresh: next = t; next += step': "2026-12-08: 180/43 against the source's 183/44; fresh rewrite from the asm "
                                  '(2026-12-08); rejected by the user (2026-12-08); fakematch',
 'fresh: next assigned in the test': "2026-12-08: 180/43 against the source's 183/44; fresh rewrite from the asm "
                                     '(2026-12-08); rejected by the user (2026-12-08); fakematch',
 'allu cur, fov expr, u after fov': "2026-12-10: 135/23 against the source's 183/44",
 'allu pos, fov expr, u after fov': "2026-12-10: 135/23 against the source's 183/44",
 'allu both, fov expr, u after fov': "2026-12-10: 183/49 against the source's 183/44",
 'allu cur, fov expr, u after pos': "2026-12-10: 135/23 against the source's 183/44",
 'allu cur, u again in branch': "2026-12-10: 141/36 against the source's 183/44",
 'allu cur, fov expr, u in branch': "2026-12-10: 140/35 against the source's 183/44",
 'allu pos, fov expr, u after pos': "2026-12-10: 173/48 against the source's 183/44",
 'allu both': "2026-12-10: 190/44 against the source's 183/44",
 'allu cur u': "2026-12-10: 148/35 against the source's 183/44",
 'allu cur v=u before': "2026-12-10: 135/23 against the source's 183/44",
 'allu cur v=u in branch': "2026-12-10: 135/23 against the source's 183/44",
 'allu cur v=1-s in branch': "2026-12-10: 135/23 against the source's 183/44",
 'allu pos u': "2026-12-10: 148/35 against the source's 183/44",
 'allu pos v=u before': "2026-12-10: 135/23 against the source's 183/44",
 'allu2 cur u': "2026-12-10: 207/35 against the source's 183/44",
 'allu2 cur v=u before': "2026-12-10: 194/23 against the source's 183/44",
 'allu2 cur v=u in branch': "2026-12-10: 194/23 against the source's 183/44",
 'allu2 cur v=1-s in branch': "2026-12-10: 194/23 against the source's 183/44",
 'allu2 pos u': "2026-12-10: 206/35 against the source's 183/44",
 'allu2 pos v=u before': "2026-12-10: 193/23 against the source's 183/44",
 'allu3 cur u': "2026-12-10: 151/37 against the source's 183/44",
 'allu3 cur v=u before': "2026-12-10: 138/25 against the source's 183/44",
 'allu3 cur v=u in branch': "2026-12-10: 138/25 against the source's 183/44",
 'allu3 cur v=1-s in branch': "2026-12-10: 138/25 against the source's 183/44",
 'allu3 pos u': "2026-12-10: 211/61 against the source's 183/44",
 'allu3 pos v=u before': "2026-12-10: 198/49 against the source's 183/44",
 'gcb / pos, fov 1-s, u': "2026-12-10: 227/85 against the source's 183/44",
 'gcb / pos, u after waves': "2026-12-10: 183/49 against the source's 183/44",
 'gcb local u all / pos, u, fov': "2026-12-10: 222/92 against the source's 183/44",
 'gcb local u all / pos, fov 1-s, u': "2026-12-10: 222/92 against the source's 183/44",
 'gcb local u all / fov 1-s, pos, u': "2026-12-10: 125/50 against the source's 183/44",
 'gcb local u all / pos, u after waves': "2026-12-10: 125/50 against the source's 183/44",
 'gcb local u mixed / pos, u, fov': "2026-12-10: 117/72 against the source's 183/44",
 'gcb local u mixed / pos, fov 1-s, u': "2026-12-10: 117/72 against the source's 183/44",
 'gcb local u mixed / fov 1-s, pos, u': "2026-12-10: 53/35 against the source's 183/44",
 'gcb local u mixed / pos, u after waves': "2026-12-10: 53/35 against the source's 183/44",
 'clamp helper if, inline expr': "2026-12-10: 187/48 against the source's 183/44",
 'clamp helper if-ret, inline expr': "2026-12-10: 204/55 against the source's 183/44",
 'clamp helper tern, inline expr': "2026-12-10: 204/55 against the source's 183/44",
 'clamp helper if, next': "2026-12-10: 183/44 against the source's 183/44",
 'smooth next helper': "2026-12-10: 180/48 against the source's 183/44",
 'next = CosSmoothstep(next)': "2026-12-10: 183/44 against the source's 183/44",
 'local-u helper (melee style) for cur': "2026-12-17: 135/23 against the source's 183/44; 2026-12-17: melee-style "
                                         'GetCubicBezier body (local u) for one call: pass 0 shares only the s terms; '
                                         "pass 1 merges nothing although cur's trees then equal pos's",
 'local-u helper (melee style) for pos': "2026-12-17: 135/23 against the source's 183/44; 2026-12-17: melee-style "
                                         'GetCubicBezier body (local u) for one call: pass 0 shares only the s terms; '
                                         "pass 1 merges nothing although cur's trees then equal pos's",
 'OneMinus inline at b0.3 and b1.1 for cur': "2026-12-17: 54/30 against the source's 183/44; 2026-12-17: single-use "
                                             "inline return at the two positions: the original's CSE, but frame +8 and "
                                             "b0's operands swapped (the ETYPCON wrapper costs more than u); fakematch",
 'BezierU(t, u) for cur passed 1.0f - s, grouped products': "2026-12-17: 72/24 against the source's 183/44",
 'BezierU(t, u) for cur passed 1.0f - s, plain products': "2026-12-17: 183/44 against the source's 183/44",
 'wt1: GetCubicBezier for cur (plain)': "2026-12-17: 180/43 against the source's 20/0; 2026-12-17 wt1 (Fable): on the "
                                        'hand-written cur with the print of next (20/0)',
 'wt1: hand-written cur, weights at function scope': "2026-12-17: 17/5 against the source's 23/1; 2026-12-17 wt1: on "
                                                     'the hand-written cur (23/1)',
 'wt1: hand-written cur, b1 3*s*u*(1-s)': "2026-12-17: 23/1 against the source's 23/1; 2026-12-17 wt1: on the "
                                          'hand-written cur (23/1)',
 'wt1: hand-written cur, b2 with u': "2026-12-17: 140/36 against the source's 23/1; 2026-12-17 wt1: on the "
                                     'hand-written cur (23/1)',
 'wt1: hand-written cur, b1 3*s*(1-s)*u': "2026-12-17: 52/16 against the source's 23/1; 2026-12-17 wt1: on the "
                                          'hand-written cur (23/1)',
 'wt1: hand-written cur, copies cs, cu of s, u': "2026-12-17: 73/30 against the source's 23/1; 2026-12-17 wt1: on the "
                                                 'hand-written cur (23/1)',
 'wt1: hand-written cur, ctrl initialized before prev': "2026-12-17: 186/117 against the source's 23/1; 2026-12-17 "
                                                        'wt1: on the hand-written cur (23/1)',
 'wt1: hand-written cur, cur in the block': "2026-12-17: 23/1 against the source's 23/1; 2026-12-17 wt1: on the "
                                            'hand-written cur (23/1)',
 'wt1b: weights in an array b[4]': "2026-12-17: 68/39 against the source's 23/1; 2026-12-17 wt1b: cur's b0 and b1 must "
                                   "be numbered above the IR temps (as an inline's locals or params that survive): "
                                   "named locals of Mode13 can't; the weights passed to an inline are propagated into "
                                   'CSE temps',
 'wt1b: hand-written cur with the weights written in each sum': "2026-12-17: 73/33 against the source's 23/1; "
                                                                "2026-12-17 wt1b: cur's b0 and b1 must be numbered "
                                                                "above the IR temps (as an inline's locals or params "
                                                                "that survive): named locals of Mode13 can't; the "
                                                                'weights passed to an inline are propagated into CSE '
                                                                'temps',
 'wt1b: BlendCtrlPoints(ctrl out b0..b3) passed the weights': "2026-12-17: 67/33 against the source's 23/1; 2026-12-17 "
                                                              "wt1b: cur's b0 and b1 must be numbered above the IR "
                                                              "temps (as an inline's locals or params that survive): "
                                                              "named locals of Mode13 can't; the weights passed to an "
                                                              'inline are propagated into CSE temps',
 'wt1b: BlendCtrlPoints passed the weights and used by GetCubicBezier': "2026-12-17: 186/97 against the source's 23/1; "
                                                                        "2026-12-17 wt1b: cur's b0 and b1 must be "
                                                                        "numbered above the IR temps (as an inline's "
                                                                        'locals or params that survive): named locals '
                                                                        "of Mode13 can't; the weights passed to an "
                                                                        'inline are propagated into CSE temps',
 'wt1b: BlendCtrlPoints passed named b0..b3': "2026-12-17: 23/1 against the source's 23/1; 2026-12-17 wt1b: cur's b0 "
                                              "and b1 must be numbered above the IR temps (as an inline's locals or "
                                              "params that survive): named locals of Mode13 can't; the weights passed "
                                              'to an inline are propagated into CSE temps',
 'wt1b: register b0 b1': "2026-12-17: 23/1 against the source's 23/1; 2026-12-17 wt1b: cur's b0 and b1 must be "
                         "numbered above the IR temps (as an inline's locals or params that survive): named locals of "
                         "Mode13 can't; the weights passed to an inline are propagated into CSE temps",
 'fable: no print of next': "2026-12-17: 23/1 against the source's 20/0; 2026-12-17 wt1 (Fable): on the hand-written "
                            'cur with the print of next (20/0)',
 'fable: print of next without the cast': "2026-12-17: 23/1 against the source's 20/0; 2026-12-17 wt1 (Fable): on the "
                                          'hand-written cur with the print of next (20/0)',
 'fable: print of (f64)next after the clamp': "2026-12-17: 23/1 against the source's 20/0; 2026-12-17 wt1 (Fable): on "
                                              'the hand-written cur with the print of next (20/0)',
 'fable: print of (f32)next': "2026-12-17: 20/0 against the source's 20/0; 2026-12-17 wt1 (Fable): on the hand-written "
                              'cur with the print of next (20/0)',
 'fable: LookAlongCurve(t, s) inline holding the block, GetCubicBezier for cur': '2026-12-17: 180/60 against the '
                                                                                 "source's 20/0; 2026-12-17 wt1 "
                                                                                 '(Fable): on the hand-written cur '
                                                                                 'with the print of next (20/0)',
 'fable: LookAlongCurve(t, s, u) inline holding the block, hand-written cur': "2026-12-17: 91/60 against the source's "
                                                                              '20/0; 2026-12-17 wt1 (Fable): on the '
                                                                              'hand-written cur with the print of next '
                                                                              '(20/0)',
 'fable: SmoothNext helper for next': "2026-12-17: 70/29 against the source's 20/0; 2026-12-17 wt1 (Fable): on the "
                                      'hand-written cur with the print of next (20/0)',
 'fable: weights in a struct': "2026-12-17: 65/38 against the source's 20/0; 2026-12-17 wt1 (Fable): on the "
                               'hand-written cur with the print of next (20/0)',
 'fable: (t, u) helper with u in every weight for cur, passed u': "2026-12-17: 146/34 against the source's 20/0; "
                                                                  '2026-12-17 wt1 (Fable): on the hand-written cur '
                                                                  'with the print of next (20/0)',
 'fable: (t, u) helper with u in every weight for cur, passed 1.0f - s': "2026-12-17: 180/43 against the source's "
                                                                         '20/0; 2026-12-17 wt1 (Fable): on the '
                                                                         'hand-written cur with the print of next '
                                                                         '(20/0)',
 'fable: helper with a local u in every weight for cur': "2026-12-17: 133/22 against the source's 20/0; 2026-12-17 wt1 "
                                                         '(Fable): on the hand-written cur with the print of next '
                                                         '(20/0)',
 'fable: helper with mixed weights and a u parameter for cur (rejected 2026-12-08)': '2026-12-17: 0/0 against the '
                                                                                     "source's 20/0; 2026-12-17 wt1 "
                                                                                     '(Fable): mixed weights, no '
                                                                                     'developer writes them; with the '
                                                                                     'print of next the u parameter '
                                                                                     'gives 0; fakematch',
 'fable: helper with mixed weights and its own local u for cur': "2026-12-17: 50/29 against the source's 20/0; "
                                                                 '2026-12-17 wt1 (Fable): mixed weights, no developer '
                                                                 'writes them; with the print of next the u parameter '
                                                                 'gives 0; fakematch'}
