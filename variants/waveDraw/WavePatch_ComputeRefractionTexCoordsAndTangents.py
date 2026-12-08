# Spellings tried on waveDraw:WavePatch_ComputeRefractionTexCoordsAndTangents, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'Vec view': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n    PAD_STACK(0xC);\n', '    Vec view;\n'),
              ('                dx = v->x - camX;\n'
               '                dy = v->y - camY;\n'
               '                dz = v->z - camZ;\n'
               '                depth = -(dx * WavePatchViewMtx[2][0] + dy * WavePatchViewMtx[2][1] + dz * '
               'WavePatchViewMtx[2][2]);\n',
               '                view.x = v->x - camX;\n'
               '                view.y = v->y - camY;\n'
               '                view.z = v->z - camZ;\n'
               '                depth = -(view.x * WavePatchViewMtx[2][0] + view.y * WavePatchViewMtx[2][1] + view.z * '
               'WavePatchViewMtx[2][2]);\n')],
 'P after nearTop': [('        p00 = WavePatchProjMtx[0][0];\n'
                      '        p02 = WavePatchProjMtx[0][2];\n'
                      '        p11 = WavePatchProjMtx[1][1];\n'
                      '        p12 = WavePatchProjMtx[1][2];\n',
                      ''),
                     ('        nearTop = nearH + Cameras[PlayerWindowToRender].tiltMaybe;\n',
                      '        nearTop = nearH + Cameras[PlayerWindowToRender].tiltMaybe;\n'
                      '        p00 = WavePatchProjMtx[0][0];\n'
                      '        p02 = WavePatchProjMtx[0][2];\n'
                      '        p11 = WavePatchProjMtx[1][1];\n'
                      '        p12 = WavePatchProjMtx[1][2];\n')],
 'P after SY': [('        p00 = WavePatchProjMtx[0][0];\n'
                 '        p02 = WavePatchProjMtx[0][2];\n'
                 '        p11 = WavePatchProjMtx[1][1];\n'
                 '        p12 = WavePatchProjMtx[1][2];\n',
                 ''),
                ('        scaleY = (1.0f / -(2.0f * nearH)) * (CurWindowViewports[PlayerWindowToRender].height / '
                 'pRenderMode->efbHeight);\n'
                 '        offsetY = -nearTop * scaleY + top / pRenderMode->efbHeight;\n',
                 '        scaleY = (1.0f / -(2.0f * nearH)) * (CurWindowViewports[PlayerWindowToRender].height / '
                 'pRenderMode->efbHeight);\n'
                 '        offsetY = -nearTop * scaleY + top / pRenderMode->efbHeight;\n'
                 '        p00 = WavePatchProjMtx[0][0];\n'
                 '        p02 = WavePatchProjMtx[0][2];\n'
                 '        p11 = WavePatchProjMtx[1][1];\n'
                 '        p12 = WavePatchProjMtx[1][2];\n')],
 'P after fov': [('        p00 = WavePatchProjMtx[0][0];\n'
                  '        p02 = WavePatchProjMtx[0][2];\n'
                  '        p11 = WavePatchProjMtx[1][1];\n'
                  '        p12 = WavePatchProjMtx[1][2];\n',
                  ''),
                 ('        fovScale = (NumHumanPlayers > 1 ? 0.0f : 1.0f) * Cameras[PlayerWindowToRender].currentFov / '
                  '80.0f;\n',
                  '        fovScale = (NumHumanPlayers > 1 ? 0.0f : 1.0f) * Cameras[PlayerWindowToRender].currentFov / '
                  '80.0f;\n'
                  '        p00 = WavePatchProjMtx[0][0];\n'
                  '        p02 = WavePatchProjMtx[0][2];\n'
                  '        p11 = WavePatchProjMtx[1][1];\n'
                  '        p12 = WavePatchProjMtx[1][2];\n')],
 'P before nearH': [('        p00 = WavePatchProjMtx[0][0];\n'
                     '        p02 = WavePatchProjMtx[0][2];\n'
                     '        p11 = WavePatchProjMtx[1][1];\n'
                     '        p12 = WavePatchProjMtx[1][2];\n',
                     ''),
                    ('        nearH = nearZ * (sinf(halfFov) / cosf(halfFov));\n',
                     '        p00 = WavePatchProjMtx[0][0];\n'
                     '        p02 = WavePatchProjMtx[0][2];\n'
                     '        p11 = WavePatchProjMtx[1][1];\n'
                     '        p12 = WavePatchProjMtx[1][2];\n'
                     '        nearH = nearZ * (sinf(halfFov) / cosf(halfFov));\n')],
 'fov first': [('        fovScale = (NumHumanPlayers > 1 ? 0.0f : 1.0f) * Cameras[PlayerWindowToRender].currentFov / '
                '80.0f;\n',
                ''),
               ('        p00 = WavePatchProjMtx[0][0];\n'
                '        p02 = WavePatchProjMtx[0][2];\n'
                '        p11 = WavePatchProjMtx[1][1];\n'
                '        p12 = WavePatchProjMtx[1][2];\n',
                '        fovScale = (NumHumanPlayers > 1 ? 0.0f : 1.0f) * Cameras[PlayerWindowToRender].currentFov / '
                '80.0f;\n'
                '        p00 = WavePatchProjMtx[0][0];\n'
                '        p02 = WavePatchProjMtx[0][2];\n'
                '        p11 = WavePatchProjMtx[1][1];\n'
                '        p12 = WavePatchProjMtx[1][2];\n')],
 'DZ before DX': [('        distortX = 4.0f * (WavePatchViewMtx[2][0] * distortion);\n'
                   '        distortZ = 4.0f * (WavePatchViewMtx[2][2] * distortion);\n',
                   '        distortZ = 4.0f * (WavePatchViewMtx[2][2] * distortion);\n'
                   '        distortX = 4.0f * (WavePatchViewMtx[2][0] * distortion);\n')],
 'centerX after halfH': [('        centerX = halfW + CurWindowViewports[PlayerWindowToRender].left / '
                          'pRenderMode->fbWidth;\n',
                          ''),
                         ('pRenderMode->efbHeight;\n        if (NumHumanPlayers',
                          'pRenderMode->efbHeight;\n'
                          '        centerX = halfW + CurWindowViewports[PlayerWindowToRender].left / '
                          'pRenderMode->fbWidth;\n'
                          '        if (NumHumanPlayers')],
 'halfH first': [('        halfH = 0.5f * CurWindowViewports[PlayerWindowToRender].height / pRenderMode->efbHeight;\n',
                  ''),
                 ('        halfW = 0.5f',
                  '        halfH = 0.5f * CurWindowViewports[PlayerWindowToRender].height / pRenderMode->efbHeight;\n'
                  '        halfW = 0.5f')],
 'cam first, pad': [('    f32 camX;\n    f32 camY;\n    f32 camZ;\n', ''),
                    ('    f32 halfW;\n    f32 offsetX;\n', '    Vec cam;\n    f32 halfW;\n    f32 offsetX;\n'),
                    ('        camX = Cameras[PlayerWindowToRender].camPos.x;\n'
                     '        camY = Cameras[PlayerWindowToRender].camPos.y;\n'
                     '        camZ = Cameras[PlayerWindowToRender].camPos.z;\n',
                     '        cam.x = Cameras[PlayerWindowToRender].camPos.x;\n'
                     '        cam.y = Cameras[PlayerWindowToRender].camPos.y;\n'
                     '        cam.z = Cameras[PlayerWindowToRender].camPos.z;\n'),
                    ('                dx = v->x - camX;\n'
                     '                dy = v->y - camY;\n'
                     '                dz = v->z - camZ;\n',
                     '                dx = v->x - cam.x;\n'
                     '                dy = v->y - cam.y;\n'
                     '                dz = v->z - cam.z;\n')],
 'cam first, nopad': [('    f32 camX;\n    f32 camY;\n    f32 camZ;\n', ''),
                      ('    f32 halfW;\n    f32 offsetX;\n', '    Vec cam;\n    f32 halfW;\n    f32 offsetX;\n'),
                      ('        camX = Cameras[PlayerWindowToRender].camPos.x;\n'
                       '        camY = Cameras[PlayerWindowToRender].camPos.y;\n'
                       '        camZ = Cameras[PlayerWindowToRender].camPos.z;\n',
                       '        cam.x = Cameras[PlayerWindowToRender].camPos.x;\n'
                       '        cam.y = Cameras[PlayerWindowToRender].camPos.y;\n'
                       '        cam.z = Cameras[PlayerWindowToRender].camPos.z;\n'),
                      ('                dx = v->x - camX;\n'
                       '                dy = v->y - camY;\n'
                       '                dz = v->z - camZ;\n',
                       '                dx = v->x - cam.x;\n'
                       '                dy = v->y - cam.y;\n'
                       '                dz = v->z - cam.z;\n'),
                      ('    PAD_STACK(0xC);\n', '')],
 'cam in place, pad': [('    f32 camX;\n    f32 camY;\n    f32 camZ;\n', '    Vec cam;\n'),
                       ('        camX = Cameras[PlayerWindowToRender].camPos.x;\n'
                        '        camY = Cameras[PlayerWindowToRender].camPos.y;\n'
                        '        camZ = Cameras[PlayerWindowToRender].camPos.z;\n',
                        '        cam.x = Cameras[PlayerWindowToRender].camPos.x;\n'
                        '        cam.y = Cameras[PlayerWindowToRender].camPos.y;\n'
                        '        cam.z = Cameras[PlayerWindowToRender].camPos.z;\n'),
                       ('                dx = v->x - camX;\n'
                        '                dy = v->y - camY;\n'
                        '                dz = v->z - camZ;\n',
                        '                dx = v->x - cam.x;\n'
                        '                dy = v->y - cam.y;\n'
                        '                dz = v->z - cam.z;\n')],
 'cam in place, nopad': [('    f32 camX;\n    f32 camY;\n    f32 camZ;\n', '    Vec cam;\n'),
                         ('        camX = Cameras[PlayerWindowToRender].camPos.x;\n'
                          '        camY = Cameras[PlayerWindowToRender].camPos.y;\n'
                          '        camZ = Cameras[PlayerWindowToRender].camPos.z;\n',
                          '        cam.x = Cameras[PlayerWindowToRender].camPos.x;\n'
                          '        cam.y = Cameras[PlayerWindowToRender].camPos.y;\n'
                          '        cam.z = Cameras[PlayerWindowToRender].camPos.z;\n'),
                         ('                dx = v->x - camX;\n'
                          '                dy = v->y - camY;\n'
                          '                dz = v->z - camZ;\n',
                          '                dx = v->x - cam.x;\n'
                          '                dy = v->y - cam.y;\n'
                          '                dz = v->z - cam.z;\n'),
                         ('    PAD_STACK(0xC);\n', '')],
 'no w, px first': [('                    w = -vz;\n'
                     '                    px = (p00 * vx + p02 * vz) / w;\n'
                     '                    py = (p11 * vy + p12 * vz) / w;\n',
                     '                    px = (p00 * vx + p02 * vz) / -vz;\n'
                     '                    py = (p11 * vy + p12 * vz) / -vz;\n')],
 'no w, py first': [('                    w = -vz;\n'
                     '                    px = (p00 * vx + p02 * vz) / w;\n'
                     '                    py = (p11 * vy + p12 * vz) / w;\n',
                     '                    py = (p11 * vy + p12 * vz) / -vz;\n'
                     '                    px = (p00 * vx + p02 * vz) / -vz;\n')],
 'w, py first': [('                    w = -vz;\n'
                  '                    px = (p00 * vx + p02 * vz) / w;\n'
                  '                    py = (p11 * vy + p12 * vz) / w;\n',
                  '                    w = -vz;\n'
                  '                    py = (p11 * vy + p12 * vz) / w;\n'
                  '                    px = (p00 * vx + p02 * vz) / w;\n')],
 'sums then w': [('                    w = -vz;\n'
                  '                    px = (p00 * vx + p02 * vz) / w;\n'
                  '                    py = (p11 * vy + p12 * vz) / w;\n',
                  '                    px = p00 * vx + p02 * vz;\n'
                  '                    py = p11 * vy + p12 * vz;\n'
                  '                    w = -vz;\n'
                  '                    px /= w;\n'
                  '                    py /= w;\n')],
 'py sum, w, px': [('                    w = -vz;\n'
                    '                    px = (p00 * vx + p02 * vz) / w;\n'
                    '                    py = (p11 * vy + p12 * vz) / w;\n',
                    '                    py = p11 * vy + p12 * vz;\n'
                    '                    w = -vz;\n'
                    '                    px = (p00 * vx + p02 * vz) / w;\n'
                    '                    py /= w;\n')],
 'sy': [('        scaleY = (1.0f / -(2.0f * nearH)) * (CurWindowViewports[PlayerWindowToRender].height / '
         'pRenderMode->efbHeight);\n',
         '        scaleY = (CurWindowViewports[PlayerWindowToRender].height / pRenderMode->efbHeight) * (1.0f / -(2.0f '
         '* nearH));\n')],
 'sx': [('        scaleX = (1.0f / (2.0f * nearW)) * (CurWindowViewports[PlayerWindowToRender].width / '
         'pRenderMode->fbWidth);\n',
         '        scaleX = (CurWindowViewports[PlayerWindowToRender].width / pRenderMode->fbWidth) * (1.0f / (2.0f * '
         'nearW));\n')],
 'sy_sx': [('        scaleY = (1.0f / -(2.0f * nearH)) * (CurWindowViewports[PlayerWindowToRender].height / '
            'pRenderMode->efbHeight);\n',
            '        scaleY = (CurWindowViewports[PlayerWindowToRender].height / pRenderMode->efbHeight) * (1.0f / '
            '-(2.0f * nearH));\n'),
           ('        scaleX = (1.0f / (2.0f * nearW)) * (CurWindowViewports[PlayerWindowToRender].width / '
            'pRenderMode->fbWidth);\n',
            '        scaleX = (CurWindowViewports[PlayerWindowToRender].width / pRenderMode->fbWidth) * (1.0f / (2.0f '
            '* nearW));\n')],
 'oy': [('        offsetY = -nearTop * scaleY + top / pRenderMode->efbHeight;\n',
         '        offsetY = top / pRenderMode->efbHeight + -nearTop * scaleY;\n')],
 'ox': [('        offsetX = -nearLeft * scaleX + CurWindowViewports[PlayerWindowToRender].left / '
         'pRenderMode->fbWidth;\n',
         '        offsetX = CurWindowViewports[PlayerWindowToRender].left / pRenderMode->fbWidth + -nearLeft * '
         'scaleX;\n')],
 'distortZ back before halfW': [('        distortZ = 4.0f * (WavePatchViewMtx[2][2] * distortion);\n', ''),
                                ('        halfW = 0.5f',
                                 '        distortZ = 4.0f * (WavePatchViewMtx[2][2] * distortion);\n'
                                 '        halfW = 0.5f')],
 'nearW back after offsetY': [('        nearW = nearH * WINDOW_ASPECT(PlayerWindowToRender);\n', ''),
                              ('        nearLeft = Cameras[PlayerWindowToRender].field9_0x60 - nearW;\n',
                               '        nearW = nearH * WINDOW_ASPECT(PlayerWindowToRender);\n'
                               '        nearLeft = Cameras[PlayerWindowToRender].field9_0x60 - nearW;\n')],
 'aspect first': [('        nearW = nearH * WINDOW_ASPECT(PlayerWindowToRender);\n',
                   '        nearW = WINDOW_ASPECT(PlayerWindowToRender) * nearH;\n')],
 'nearLeft after nearW': [('        nearLeft = Cameras[PlayerWindowToRender].field9_0x60 - nearW;\n', ''),
                          ('        nearW = nearH * WINDOW_ASPECT(PlayerWindowToRender);\n',
                           '        nearW = nearH * WINDOW_ASPECT(PlayerWindowToRender);\n'
                           '        nearLeft = Cameras[PlayerWindowToRender].field9_0x60 - nearW;\n')],
 'nearW in ratio': [('        nearW = nearH * WINDOW_ASPECT(PlayerWindowToRender);\n',
                     '        nearW = nearH * CurWindowViewports[PlayerWindowToRender].width / '
                     'CurWindowViewports[PlayerWindowToRender].height;\n')],
 'tan unparenthesized': [('        nearH = nearZ * (sinf(halfFov) / cosf(halfFov));\n',
                          '        nearH = nearZ * sinf(halfFov) / cosf(halfFov);\n')],
 'aspect no int cast': [('nearW = nearH * WINDOW_ASPECT(PlayerWindowToRender);',
                         'nearW = nearH * (CurWindowViewports[PlayerWindowToRender].width / '
                         'CurWindowViewports[PlayerWindowToRender].height);')],
 'vp pointer': [('    PAD_STACK(0xC);\n', '    WindowViewport* vp;\n    PAD_STACK(0xC);\n'),
                ('        halfW = 0.5f * CurWindowViewports[PlayerWindowToRender].width',
                 '        vp = &CurWindowViewports[PlayerWindowToRender];\n        halfW = 0.5f * vp->width'),
                ('centerX = halfW + CurWindowViewports[PlayerWindowToRender].left', 'centerX = halfW + vp->left'),
                ('halfH = 0.5f * CurWindowViewports[PlayerWindowToRender].height', 'halfH = 0.5f * vp->height'),
                ('top = CurWindowViewports[PlayerWindowToRender].top;', 'top = vp->top;'),
                ('nearW = nearH * WINDOW_ASPECT(PlayerWindowToRender);', 'nearW = nearH * (vp->width / vp->height);'),
                ('(CurWindowViewports[PlayerWindowToRender].height / pRenderMode->efbHeight);',
                 '(vp->height / pRenderMode->efbHeight);'),
                ('(CurWindowViewports[PlayerWindowToRender].width / pRenderMode->fbWidth);',
                 '(vp->width / pRenderMode->fbWidth);'),
                ('scaleX + CurWindowViewports[PlayerWindowToRender].left', 'scaleX + vp->left')],
 'cam pointer': [('    PAD_STACK(0xC);\n', '    Camera* cam;\n    PAD_STACK(0xC);\n'),
                 ('        camX = Cameras[PlayerWindowToRender].camPos.x;',
                  '        cam = &Cameras[PlayerWindowToRender];\n        camX = cam->camPos.x;'),
                 ('camY = Cameras[PlayerWindowToRender].camPos.y;', 'camY = cam->camPos.y;'),
                 ('camZ = Cameras[PlayerWindowToRender].camPos.z;', 'camZ = cam->camPos.z;'),
                 ('nearZ = Cameras[PlayerWindowToRender].nearZ;', 'nearZ = cam->nearZ;'),
                 ('(0.5f * Cameras[PlayerWindowToRender].currentFov)', '(0.5f * cam->currentFov)'),
                 ('nearH + Cameras[PlayerWindowToRender].tiltMaybe;', 'nearH + cam->tiltMaybe;'),
                 ('nearLeft = Cameras[PlayerWindowToRender].field9_0x60', 'nearLeft = cam->field9_0x60'),
                 ('1.0f) * Cameras[PlayerWindowToRender].currentFov', '1.0f) * cam->currentFov')],
 'tan local': [('    PAD_STACK(0xC);\n', '    f32 tanHalf;\n    PAD_STACK(0xC);\n'),
               ('nearH = nearZ * (sinf(halfFov) / cosf(halfFov));',
                'tanHalf = sinf(halfFov) / cosf(halfFov);\n        nearH = nearZ * tanHalf;')],
 'vx /= w': [('    f32 px;\n    f32 py;\n', ''),
             ('                    w = -vz;\n'
              '                    px = (p00 * vx + p02 * vz) / w;\n'
              '                    py = (p11 * vy + p12 * vz) / w;\n'
              '                    uv[0] = centerX + px * halfW;\n'
              '                    uv[1] = centerY + -py * halfH;\n',
              '                    vx = p00 * vx + p02 * vz;\n'
              '                    vy = p11 * vy + p12 * vz;\n'
              '                    w = -vz;\n'
              '                    vx /= w;\n'
              '                    vy /= w;\n'
              '                    uv[0] = centerX + vx * halfW;\n'
              '                    uv[1] = centerY + -vy * halfH;\n')],
 'w first, vx /= w': [('    f32 px;\n    f32 py;\n', ''),
                      ('                    w = -vz;\n'
                       '                    px = (p00 * vx + p02 * vz) / w;\n'
                       '                    py = (p11 * vy + p12 * vz) / w;\n'
                       '                    uv[0] = centerX + px * halfW;\n'
                       '                    uv[1] = centerY + -py * halfH;\n',
                       '                    w = -vz;\n'
                       '                    vx = p00 * vx + p02 * vz;\n'
                       '                    vy = p11 * vy + p12 * vz;\n'
                       '                    vx /= w;\n'
                       '                    vy /= w;\n'
                       '                    uv[0] = centerX + vx * halfW;\n'
                       '                    uv[1] = centerY + -vy * halfH;\n')],
 'px py then /= -vz': [('                    w = -vz;\n'
                        '                    px = (p00 * vx + p02 * vz) / w;\n'
                        '                    py = (p11 * vy + p12 * vz) / w;\n'
                        '                    uv[0] = centerX + px * halfW;\n'
                        '                    uv[1] = centerY + -py * halfH;\n',
                        '                    px = p00 * vx + p02 * vz;\n'
                        '                    py = p11 * vy + p12 * vz;\n'
                        '                    px /= -vz;\n'
                        '                    py /= -vz;\n'
                        '                    uv[0] = centerX + px * halfW;\n'
                        '                    uv[1] = centerY + -py * halfH;\n')],
 'vx /= -vz': [('    f32 px;\n    f32 py;\n', ''),
               ('                    w = -vz;\n'
                '                    px = (p00 * vx + p02 * vz) / w;\n'
                '                    py = (p11 * vy + p12 * vz) / w;\n'
                '                    uv[0] = centerX + px * halfW;\n'
                '                    uv[1] = centerY + -py * halfH;\n',
                '                    vx = p00 * vx + p02 * vz;\n'
                '                    vy = p11 * vy + p12 * vz;\n'
                '                    vx /= -vz;\n'
                '                    vy /= -vz;\n'
                '                    uv[0] = centerX + vx * halfW;\n'
                '                    uv[1] = centerY + -vy * halfH;\n')],
 'no w': [('    f32 w;\n', ''),
          ('                    w = -vz;\n'
           '                    px = (p00 * vx + p02 * vz) / w;\n'
           '                    py = (p11 * vy + p12 * vz) / w;\n',
           '                    px = (p00 * vx + p02 * vz) / -vz;\n'
           '                    py = (p11 * vy + p12 * vz) / -vz;\n')],
 'no w, py first (2)': [('    f32 w;\n', ''),
                        ('                    w = -vz;\n'
                         '                    px = (p00 * vx + p02 * vz) / w;\n'
                         '                    py = (p11 * vy + p12 * vz) / w;\n',
                         '                    py = (p11 * vy + p12 * vz) / -vz;\n'
                         '                    px = (p00 * vx + p02 * vz) / -vz;\n')],
 'w last decl': [('    f32 w;\n', ''), ('    f32 dz;\n', '    f32 dz;\n    f32 w;\n')],
 'w first decl': [('    f32 w;\n', ''), ('    f32 halfW;\n', '    f32 w;\n    f32 halfW;\n')],
 'sx int cast': [('        scaleX = (1.0f / (2.0f * nearW)) * (CurWindowViewports[PlayerWindowToRender].width / '
                  'pRenderMode->fbWidth);\n',
                  '        scaleX = (1.0f / (2.0f * nearW)) * (CurWindowViewports[(int)PlayerWindowToRender].width / '
                  'pRenderMode->fbWidth);\n')],
 'sy int cast': [('        scaleY = (1.0f / -(2.0f * nearH)) * (CurWindowViewports[PlayerWindowToRender].height / '
                  'pRenderMode->efbHeight);\n',
                  '        scaleY = (1.0f / -(2.0f * nearH)) * (CurWindowViewports[(int)PlayerWindowToRender].height / '
                  'pRenderMode->efbHeight);\n')],
 'sx s32 cast': [('        scaleX = (1.0f / (2.0f * nearW)) * (CurWindowViewports[PlayerWindowToRender].width / '
                  'pRenderMode->fbWidth);\n',
                  '        scaleX = (1.0f / (2.0f * nearW)) * (CurWindowViewports[(s32)PlayerWindowToRender].width / '
                  'pRenderMode->fbWidth);\n')],
 'sx u16 idx': [('        scaleX = (1.0f / (2.0f * nearW)) * (CurWindowViewports[PlayerWindowToRender].width / '
                 'pRenderMode->fbWidth);\n',
                 '        scaleX = (1.0f / (2.0f * nearW)) * (CurWindowViewports[(u16)PlayerWindowToRender].width / '
                 'pRenderMode->fbWidth);\n')],
 'sx ox int cast': [('        scaleX = (1.0f / (2.0f * nearW)) * (CurWindowViewports[PlayerWindowToRender].width / '
                     'pRenderMode->fbWidth);\n',
                     '        scaleX = (1.0f / (2.0f * nearW)) * (CurWindowViewports[(int)PlayerWindowToRender].width '
                     '/ pRenderMode->fbWidth);\n'),
                    ('        offsetX = -nearLeft * scaleX + CurWindowViewports[PlayerWindowToRender].left / '
                     'pRenderMode->fbWidth;\n',
                     '        offsetX = -nearLeft * scaleX + CurWindowViewports[(int)PlayerWindowToRender].left / '
                     'pRenderMode->fbWidth;\n')],
 'sx aspect width': [('        scaleX = (1.0f / (2.0f * nearW)) * (CurWindowViewports[PlayerWindowToRender].width / '
                      'pRenderMode->fbWidth);\n',
                      '        scaleX = (1.0f / (2.0f * nearW)) * '
                      '(CurWindowViewports[(int)(PlayerWindowToRender)].width / pRenderMode->fbWidth);\n')],
 'all vp int cast': [('        scaleX = (1.0f / (2.0f * nearW)) * (CurWindowViewports[PlayerWindowToRender].width / '
                      'pRenderMode->fbWidth);\n',
                      '        scaleX = (1.0f / (2.0f * nearW)) * (CurWindowViewports[(int)PlayerWindowToRender].width '
                      '/ pRenderMode->fbWidth);\n'),
                     ('        offsetX = -nearLeft * scaleX + CurWindowViewports[PlayerWindowToRender].left / '
                      'pRenderMode->fbWidth;\n',
                      '        offsetX = -nearLeft * scaleX + CurWindowViewports[(int)PlayerWindowToRender].left / '
                      'pRenderMode->fbWidth;\n'),
                     ('        scaleY = (1.0f / -(2.0f * nearH)) * (CurWindowViewports[PlayerWindowToRender].height / '
                      'pRenderMode->efbHeight);\n',
                      '        scaleY = (1.0f / -(2.0f * nearH)) * '
                      '(CurWindowViewports[(int)PlayerWindowToRender].height / pRenderMode->efbHeight);\n')],
 'sx int cast and aspect no cast': [('        scaleX = (1.0f / (2.0f * nearW)) * '
                                     '(CurWindowViewports[PlayerWindowToRender].width / pRenderMode->fbWidth);\n',
                                     '        scaleX = (1.0f / (2.0f * nearW)) * '
                                     '(CurWindowViewports[(int)PlayerWindowToRender].width / pRenderMode->fbWidth);\n'),
                                    ('        nearW *= WINDOW_ASPECT(PlayerWindowToRender);\n',
                                     '        nearW *= CurWindowViewports[PlayerWindowToRender].width / '
                                     'CurWindowViewports[PlayerWindowToRender].height;\n')],
 'sy int cast and aspect no cast': [('        scaleY = (1.0f / -(2.0f * nearH)) * '
                                     '(CurWindowViewports[PlayerWindowToRender].height / pRenderMode->efbHeight);\n',
                                     '        scaleY = (1.0f / -(2.0f * nearH)) * '
                                     '(CurWindowViewports[(int)PlayerWindowToRender].height / '
                                     'pRenderMode->efbHeight);\n'),
                                    ('        nearW *= WINDOW_ASPECT(PlayerWindowToRender);\n',
                                     '        nearW *= CurWindowViewports[PlayerWindowToRender].width / '
                                     'CurWindowViewports[PlayerWindowToRender].height;\n')],
 'uv1 store first': [('                    uv[0] = centerX + px * halfW;\n'
                      '                    uv[1] = centerY + -py * halfH;\n',
                      '                    uv[1] = centerY + -py * halfH;\n'
                      '                    uv[0] = centerX + px * halfW;\n')],
 'py first, uv1 first': [('                    px = (p00 * vx + p02 * vz) / w;\n'
                          '                    py = (p11 * vy + p12 * vz) / w;\n'
                          '                    uv[0] = centerX + px * halfW;\n'
                          '                    uv[1] = centerY + -py * halfH;\n',
                          '                    py = (p11 * vy + p12 * vz) / w;\n'
                          '                    px = (p00 * vx + p02 * vz) / w;\n'
                          '                    uv[1] = centerY + -py * halfH;\n'
                          '                    uv[0] = centerX + px * halfW;\n')],
 'no w, uv1 first': [('                    w = -vz;\n'
                      '                    px = (p00 * vx + p02 * vz) / w;\n'
                      '                    py = (p11 * vy + p12 * vz) / w;\n'
                      '                    uv[0] = centerX + px * halfW;\n'
                      '                    uv[1] = centerY + -py * halfH;\n',
                      '                    px = (p00 * vx + p02 * vz) / -vz;\n'
                      '                    py = (p11 * vy + p12 * vz) / -vz;\n'
                      '                    uv[1] = centerY + -py * halfH;\n'
                      '                    uv[0] = centerX + px * halfW;\n')],
 'inline px py': [('                    px = (p00 * vx + p02 * vz) / w;\n'
                   '                    py = (p11 * vy + p12 * vz) / w;\n'
                   '                    uv[0] = centerX + px * halfW;\n'
                   '                    uv[1] = centerY + -py * halfH;\n',
                   '                    uv[0] = centerX + (p00 * vx + p02 * vz) / w * halfW;\n'
                   '                    uv[1] = centerY + -((p11 * vy + p12 * vz) / w) * halfH;\n')],
 'uv0 halfW first': [('                    uv[0] = centerX + px * halfW;\n',
                      '                    uv[0] = px * halfW + centerX;\n')],
 'vz neg cond': [('                if (vz < -nearZ) {\n                    w = -vz;\n',
                  '                w = -vz;\n                if (w > nearZ) {\n')],
 'lerp inline twice': [('        distortion = LERP(CurWeatherParams->refractionDistortion[0], '
                        'CurWeatherParams->refractionDistortion[1],\n'
                        '                          RaceProgress);\n'
                        '        distortX = 4.0f * (WavePatchViewMtx[2][0] * distortion);\n',
                        '        distortX = 4.0f * (WavePatchViewMtx[2][0] * '
                        'LERP(CurWeatherParams->refractionDistortion[0], CurWeatherParams->refractionDistortion[1], '
                        'RaceProgress));\n'),
                       ('        distortZ = 4.0f * (WavePatchViewMtx[2][2] * distortion);\n',
                        '        distortZ = 4.0f * (WavePatchViewMtx[2][2] * '
                        'LERP(CurWeatherParams->refractionDistortion[0], CurWeatherParams->refractionDistortion[1], '
                        'RaceProgress));\n')],
 'width*0.5': [('        halfW = 0.5f * CurWindowViewports[PlayerWindowToRender].width / pRenderMode->fbWidth;\n',
                '        halfW = CurWindowViewports[PlayerWindowToRender].width * 0.5f / pRenderMode->fbWidth;\n')],
 'height*0.5': [('        halfH = 0.5f * CurWindowViewports[PlayerWindowToRender].height / pRenderMode->efbHeight;\n',
                 '        halfH = CurWindowViewports[PlayerWindowToRender].height * 0.5f / pRenderMode->efbHeight;\n')],
 'dist mul order': [('        distortX = 4.0f * (WavePatchViewMtx[2][0] * distortion);\n',
                     '        distortX = 4.0f * (distortion * WavePatchViewMtx[2][0]);\n'),
                    ('        distortZ = 4.0f * (WavePatchViewMtx[2][2] * distortion);\n',
                     '        distortZ = 4.0f * (distortion * WavePatchViewMtx[2][2]);\n')],
 'lerp t first': [('        distortion = LERP(CurWeatherParams->refractionDistortion[0], '
                   'CurWeatherParams->refractionDistortion[1],\n'
                   '                          RaceProgress);\n',
                   '        distortion = CurWeatherParams->refractionDistortion[0] + '
                   '(CurWeatherParams->refractionDistortion[1] - CurWeatherParams->refractionDistortion[0]) * '
                   'RaceProgress;\n')],
 'halfW f32 fb': [('        halfW = 0.5f * CurWindowViewports[PlayerWindowToRender].width / pRenderMode->fbWidth;\n',
                   '        halfW = 0.5f * CurWindowViewports[PlayerWindowToRender].width / '
                   '(f32)pRenderMode->fbWidth;\n')],
 'distortion last decl': [('    f32 distortion;\n', ''), ('    f32 dz;\n', '    f32 dz;\n    f32 distortion;\n')],
 'centerX left first': [('        centerX = halfW + CurWindowViewports[PlayerWindowToRender].left / '
                         'pRenderMode->fbWidth;\n',
                         '        centerX = CurWindowViewports[PlayerWindowToRender].left / pRenderMode->fbWidth + '
                         'halfW;\n')],
 'uv0 halfW*px': [('                    uv[0] = centerX + px * halfW;\n',
                   '                    uv[0] = centerX + halfW * px;\n')],
 'uv1 halfH*-py': [('                    uv[1] = centerY + -py * halfH;\n',
                    '                    uv[1] = centerY + halfH * -py;\n')],
 'py negated': [('                    py = (p11 * vy + p12 * vz) / w;\n',
                 '                    py = -((p11 * vy + p12 * vz) / w);\n'),
                ('                    uv[1] = centerY + -py * halfH;\n',
                 '                    uv[1] = centerY + py * halfH;\n')],
 'uv1 minus': [('                    uv[1] = centerY + -py * halfH;\n',
                '                    uv[1] = centerY - py * halfH;\n')],
 'after_nearW': [('        p00 = WavePatchProjMtx[0][0];\n'
                  '        p02 = WavePatchProjMtx[0][2];\n'
                  '        p11 = WavePatchProjMtx[1][1];\n'
                  '        p12 = WavePatchProjMtx[1][2];\n',
                  ''),
                 ('        nearW *= CurWindowViewports[window].width / CurWindowViewports[window].height;\n',
                  '        nearW *= CurWindowViewports[window].width / CurWindowViewports[window].height;\n'
                  '        p00 = WavePatchProjMtx[0][0];\n'
                  '        p02 = WavePatchProjMtx[0][2];\n'
                  '        p11 = WavePatchProjMtx[1][1];\n'
                  '        p12 = WavePatchProjMtx[1][2];\n')],
 'after_nearLeft': [('        p00 = WavePatchProjMtx[0][0];\n'
                     '        p02 = WavePatchProjMtx[0][2];\n'
                     '        p11 = WavePatchProjMtx[1][1];\n'
                     '        p12 = WavePatchProjMtx[1][2];\n',
                     ''),
                    ('        nearLeft = Cameras[window].field9_0x60 - nearW;\n',
                     '        nearLeft = Cameras[window].field9_0x60 - nearW;\n'
                     '        p00 = WavePatchProjMtx[0][0];\n'
                     '        p02 = WavePatchProjMtx[0][2];\n'
                     '        p11 = WavePatchProjMtx[1][1];\n'
                     '        p12 = WavePatchProjMtx[1][2];\n')],
 'after_scaleX': [('        p00 = WavePatchProjMtx[0][0];\n'
                   '        p02 = WavePatchProjMtx[0][2];\n'
                   '        p11 = WavePatchProjMtx[1][1];\n'
                   '        p12 = WavePatchProjMtx[1][2];\n',
                   ''),
                  ('        scaleX = (1.0f / (2.0f * nearW)) * (CurWindowViewports[window].width / '
                   'pRenderMode->fbWidth);\n',
                   '        scaleX = (1.0f / (2.0f * nearW)) * (CurWindowViewports[window].width / '
                   'pRenderMode->fbWidth);\n'
                   '        p00 = WavePatchProjMtx[0][0];\n'
                   '        p02 = WavePatchProjMtx[0][2];\n'
                   '        p11 = WavePatchProjMtx[1][1];\n'
                   '        p12 = WavePatchProjMtx[1][2];\n')],
 'after_offsetX': [('        p00 = WavePatchProjMtx[0][0];\n'
                    '        p02 = WavePatchProjMtx[0][2];\n'
                    '        p11 = WavePatchProjMtx[1][1];\n'
                    '        p12 = WavePatchProjMtx[1][2];\n',
                    ''),
                   ('        offsetX = -nearLeft * scaleX + CurWindowViewports[PlayerWindowToRender].left / '
                    'pRenderMode->fbWidth;\n',
                    '        offsetX = -nearLeft * scaleX + CurWindowViewports[PlayerWindowToRender].left / '
                    'pRenderMode->fbWidth;\n'
                    '        p00 = WavePatchProjMtx[0][0];\n'
                    '        p02 = WavePatchProjMtx[0][2];\n'
                    '        p11 = WavePatchProjMtx[1][1];\n'
                    '        p12 = WavePatchProjMtx[1][2];\n')],
 'nt_w': [('        nearTop = nearH + Cameras[PlayerWindowToRender].tiltMaybe;\n',
           '        nearTop = nearH + Cameras[window].tiltMaybe;\n')],
 'sy_w': [('        scaleY = (1.0f / -(2.0f * nearH)) * (CurWindowViewports[PlayerWindowToRender].height / '
           'pRenderMode->efbHeight);\n',
           '        scaleY = (1.0f / -(2.0f * nearH)) * (CurWindowViewports[window].height / '
           'pRenderMode->efbHeight);\n')],
 'nt_sy_w': [('        nearTop = nearH + Cameras[PlayerWindowToRender].tiltMaybe;\n',
              '        nearTop = nearH + Cameras[window].tiltMaybe;\n'),
             ('        scaleY = (1.0f / -(2.0f * nearH)) * (CurWindowViewports[PlayerWindowToRender].height / '
              'pRenderMode->efbHeight);\n',
              '        scaleY = (1.0f / -(2.0f * nearH)) * (CurWindowViewports[window].height / '
              'pRenderMode->efbHeight);\n')],
 'ox_w': [('        offsetX = -nearLeft * scaleX + CurWindowViewports[PlayerWindowToRender].left / '
           'pRenderMode->fbWidth;\n',
           '        offsetX = -nearLeft * scaleX + CurWindowViewports[window].left / pRenderMode->fbWidth;\n')],
 'fs_w': [('        fovScale = (NumHumanPlayers > 1 ? 0.0f : 1.0f) * Cameras[PlayerWindowToRender].currentFov / '
           '80.0f;\n',
           '        fovScale = (NumHumanPlayers > 1 ? 0.0f : 1.0f) * Cameras[window].currentFov / 80.0f;\n')],
 'nt_after_sy': [('        nearTop = nearH + Cameras[PlayerWindowToRender].tiltMaybe;\n', ''),
                 ('        scaleY = (1.0f / -(2.0f * nearH)) * (CurWindowViewports[PlayerWindowToRender].height / '
                  'pRenderMode->efbHeight);\n',
                  '        scaleY = (1.0f / -(2.0f * nearH)) * (CurWindowViewports[PlayerWindowToRender].height / '
                  'pRenderMode->efbHeight);\n'
                  '        nearTop = nearH + Cameras[PlayerWindowToRender].tiltMaybe;\n')],
 'nt_after_sy_w': [('        nearTop = nearH + Cameras[PlayerWindowToRender].tiltMaybe;\n', ''),
                   ('        scaleY = (1.0f / -(2.0f * nearH)) * (CurWindowViewports[PlayerWindowToRender].height / '
                    'pRenderMode->efbHeight);\n',
                    '        scaleY = (1.0f / -(2.0f * nearH)) * (CurWindowViewports[PlayerWindowToRender].height / '
                    'pRenderMode->efbHeight);\n'
                    '        nearTop = nearH + Cameras[window].tiltMaybe;\n')],
 'oy_after_x': [('        offsetY = -nearTop * scaleY + top / pRenderMode->efbHeight;\n', ''),
                ('        offsetX = -nearLeft * scaleX + CurWindowViewports[PlayerWindowToRender].left / '
                 'pRenderMode->fbWidth;\n',
                 '        offsetX = -nearLeft * scaleX + CurWindowViewports[PlayerWindowToRender].left / '
                 'pRenderMode->fbWidth;\n'
                 '        offsetY = -nearTop * scaleY + top / pRenderMode->efbHeight;\n')],
 'nt_oy_after_x': [('        nearTop = nearH + Cameras[PlayerWindowToRender].tiltMaybe;\n', ''),
                   ('        offsetY = -nearTop * scaleY + top / pRenderMode->efbHeight;\n', ''),
                   ('        offsetX = -nearLeft * scaleX + CurWindowViewports[PlayerWindowToRender].left / '
                    'pRenderMode->fbWidth;\n',
                    '        offsetX = -nearLeft * scaleX + CurWindowViewports[PlayerWindowToRender].left / '
                    'pRenderMode->fbWidth;\n'
                    '        nearTop = nearH + Cameras[PlayerWindowToRender].tiltMaybe;\n'
                    '        offsetY = -nearTop * scaleY + top / pRenderMode->efbHeight;\n')],
 'fov_dlast_beforeHF': [('    f32 wobble;\n', '    f32 wobble;\n    f32 fov;\n'),
                        ('        halfFov = 3.14159f * (0.5f * Cameras[PlayerWindowToRender].currentFov) / 180.0f;\n',
                         '        fov = Cameras[PlayerWindowToRender].currentFov;\n'
                         '        halfFov = 3.14159f * (0.5f * fov) / 180.0f;\n'),
                        ('        fovScale = (NumHumanPlayers > 1 ? 0.0f : 1.0f) * '
                         'Cameras[PlayerWindowToRender].currentFov / 80.0f;\n',
                         '        fovScale = (NumHumanPlayers > 1 ? 0.0f : 1.0f) * fov / 80.0f;\n')],
 'fov_dlast_beforeCX': [('    f32 wobble;\n', '    f32 wobble;\n    f32 fov;\n'),
                        ('        camX = Cameras[PlayerWindowToRender].camPos.x;\n',
                         '        fov = Cameras[PlayerWindowToRender].currentFov;\n'
                         '        camX = Cameras[PlayerWindowToRender].camPos.x;\n'),
                        ('        halfFov = 3.14159f * (0.5f * Cameras[PlayerWindowToRender].currentFov) / 180.0f;\n',
                         '        halfFov = 3.14159f * (0.5f * fov) / 180.0f;\n'),
                        ('        fovScale = (NumHumanPlayers > 1 ? 0.0f : 1.0f) * '
                         'Cameras[PlayerWindowToRender].currentFov / 80.0f;\n',
                         '        fovScale = (NumHumanPlayers > 1 ? 0.0f : 1.0f) * fov / 80.0f;\n')],
 'fov_dfirst_beforeHF': [('    f32 halfW;\n', '    f32 fov;\n    f32 halfW;\n'),
                         ('        halfFov = 3.14159f * (0.5f * Cameras[PlayerWindowToRender].currentFov) / 180.0f;\n',
                          '        fov = Cameras[PlayerWindowToRender].currentFov;\n'
                          '        halfFov = 3.14159f * (0.5f * fov) / 180.0f;\n'),
                         ('        fovScale = (NumHumanPlayers > 1 ? 0.0f : 1.0f) * '
                          'Cameras[PlayerWindowToRender].currentFov / 80.0f;\n',
                          '        fovScale = (NumHumanPlayers > 1 ? 0.0f : 1.0f) * fov / 80.0f;\n')],
 'fov_dfirst_beforeCX': [('    f32 halfW;\n', '    f32 fov;\n    f32 halfW;\n'),
                         ('        camX = Cameras[PlayerWindowToRender].camPos.x;\n',
                          '        fov = Cameras[PlayerWindowToRender].currentFov;\n'
                          '        camX = Cameras[PlayerWindowToRender].camPos.x;\n'),
                         ('        halfFov = 3.14159f * (0.5f * Cameras[PlayerWindowToRender].currentFov) / 180.0f;\n',
                          '        halfFov = 3.14159f * (0.5f * fov) / 180.0f;\n'),
                         ('        fovScale = (NumHumanPlayers > 1 ? 0.0f : 1.0f) * '
                          'Cameras[PlayerWindowToRender].currentFov / 80.0f;\n',
                          '        fovScale = (NumHumanPlayers > 1 ? 0.0f : 1.0f) * fov / 80.0f;\n')],
 'fov_print': [('#include <stdlib.h>\n', '#include <stdlib.h>\n#include "wr/debugprint.h"\n'),
               ('        scaleX = (1.0f / (2.0f * nearW)) * (CurWindowViewports[window].width / '
                'pRenderMode->fbWidth);\n',
                '        scaleX = (1.0f / (2.0f * nearW)) * (CurWindowViewports[window].width / '
                'pRenderMode->fbWidth);\n'
                '        DEBUG_PRINT("fov %f", Cameras[PlayerWindowToRender].currentFov);\n')],
 'win in nt+fs': [('nearTop = nearH + Cameras[PlayerWindowToRender].tiltMaybe;',
                   'nearTop = nearH + Cameras[window].tiltMaybe;'),
                  ('1.0f) * Cameras[PlayerWindowToRender].currentFov / 80.0f;',
                   '1.0f) * Cameras[window].currentFov / 80.0f;')],
 'proj before f32 p00 pad16': [('    f32 p00;\n', '    Mtx44Ptr proj;\n    f32 p00;\n'),
                               ('        p00 = WavePatchProjMtx[0][0];\n'
                                '        p02 = WavePatchProjMtx[0][2];\n'
                                '        p11 = WavePatchProjMtx[1][1];\n'
                                '        p12 = WavePatchProjMtx[1][2];\n',
                                '        proj = WavePatchProjMtx;\n'
                                '        p00 = proj[0][0];\n'
                                '        p02 = proj[0][2];\n'
                                '        p11 = proj[1][1];\n'
                                '        p12 = proj[1][2];\n'),
                               ('    PAD_STACK(20);\n', '    PAD_STACK(16);\n')],
 'proj after f32 p00 pad16': [('    f32 p00;\n', '    f32 p00;\n    Mtx44Ptr proj;\n'),
                              ('        p00 = WavePatchProjMtx[0][0];\n'
                               '        p02 = WavePatchProjMtx[0][2];\n'
                               '        p11 = WavePatchProjMtx[1][1];\n'
                               '        p12 = WavePatchProjMtx[1][2];\n',
                               '        proj = WavePatchProjMtx;\n'
                               '        p00 = proj[0][0];\n'
                               '        p02 = proj[0][2];\n'
                               '        p11 = proj[1][1];\n'
                               '        p12 = proj[1][2];\n'),
                              ('    PAD_STACK(20);\n', '    PAD_STACK(16);\n')],
 'proj before s32 i pad16': [('    s32 i;\n', '    Mtx44Ptr proj;\n    s32 i;\n'),
                             ('        p00 = WavePatchProjMtx[0][0];\n'
                              '        p02 = WavePatchProjMtx[0][2];\n'
                              '        p11 = WavePatchProjMtx[1][1];\n'
                              '        p12 = WavePatchProjMtx[1][2];\n',
                              '        proj = WavePatchProjMtx;\n'
                              '        p00 = proj[0][0];\n'
                              '        p02 = proj[0][2];\n'
                              '        p11 = proj[1][1];\n'
                              '        p12 = proj[1][2];\n'),
                             ('    PAD_STACK(20);\n', '    PAD_STACK(16);\n')],
 'proj after s32 i pad16': [('    s32 i;\n', '    s32 i;\n    Mtx44Ptr proj;\n'),
                            ('        p00 = WavePatchProjMtx[0][0];\n'
                             '        p02 = WavePatchProjMtx[0][2];\n'
                             '        p11 = WavePatchProjMtx[1][1];\n'
                             '        p12 = WavePatchProjMtx[1][2];\n',
                             '        proj = WavePatchProjMtx;\n'
                             '        p00 = proj[0][0];\n'
                             '        p02 = proj[0][2];\n'
                             '        p11 = proj[1][1];\n'
                             '        p12 = proj[1][2];\n'),
                            ('    PAD_STACK(20);\n', '    PAD_STACK(16);\n')],
 'proj after s32 n pad16': [('    s32 n;\n', '    s32 n;\n    Mtx44Ptr proj;\n'),
                            ('        p00 = WavePatchProjMtx[0][0];\n'
                             '        p02 = WavePatchProjMtx[0][2];\n'
                             '        p11 = WavePatchProjMtx[1][1];\n'
                             '        p12 = WavePatchProjMtx[1][2];\n',
                             '        proj = WavePatchProjMtx;\n'
                             '        p00 = proj[0][0];\n'
                             '        p02 = proj[0][2];\n'
                             '        p11 = proj[1][1];\n'
                             '        p12 = proj[1][2];\n'),
                            ('    PAD_STACK(20);\n', '    PAD_STACK(16);\n')],
 'proj after s32 j pad16': [('    s32 j;\n', '    s32 j;\n    Mtx44Ptr proj;\n'),
                            ('        p00 = WavePatchProjMtx[0][0];\n'
                             '        p02 = WavePatchProjMtx[0][2];\n'
                             '        p11 = WavePatchProjMtx[1][1];\n'
                             '        p12 = WavePatchProjMtx[1][2];\n',
                             '        proj = WavePatchProjMtx;\n'
                             '        p00 = proj[0][0];\n'
                             '        p02 = proj[0][2];\n'
                             '        p11 = proj[1][1];\n'
                             '        p12 = proj[1][2];\n'),
                            ('    PAD_STACK(20);\n', '    PAD_STACK(16);\n')],
 'proj after Vec* v pad16': [('    Vec* v;\n', '    Vec* v;\n    Mtx44Ptr proj;\n'),
                             ('        p00 = WavePatchProjMtx[0][0];\n'
                              '        p02 = WavePatchProjMtx[0][2];\n'
                              '        p11 = WavePatchProjMtx[1][1];\n'
                              '        p12 = WavePatchProjMtx[1][2];\n',
                              '        proj = WavePatchProjMtx;\n'
                              '        p00 = proj[0][0];\n'
                              '        p02 = proj[0][2];\n'
                              '        p11 = proj[1][1];\n'
                              '        p12 = proj[1][2];\n'),
                             ('    PAD_STACK(20);\n', '    PAD_STACK(16);\n')],
 'proj after Vec* nbt pad16': [('    Vec* nbt;\n', '    Vec* nbt;\n    Mtx44Ptr proj;\n'),
                               ('        p00 = WavePatchProjMtx[0][0];\n'
                                '        p02 = WavePatchProjMtx[0][2];\n'
                                '        p11 = WavePatchProjMtx[1][1];\n'
                                '        p12 = WavePatchProjMtx[1][2];\n',
                                '        proj = WavePatchProjMtx;\n'
                                '        p00 = proj[0][0];\n'
                                '        p02 = proj[0][2];\n'
                                '        p11 = proj[1][1];\n'
                                '        p12 = proj[1][2];\n'),
                               ('    PAD_STACK(20);\n', '    PAD_STACK(16);\n')],
 'proj after f32* uv pad16': [('    f32* uv;\n', '    f32* uv;\n    Mtx44Ptr proj;\n'),
                              ('        p00 = WavePatchProjMtx[0][0];\n'
                               '        p02 = WavePatchProjMtx[0][2];\n'
                               '        p11 = WavePatchProjMtx[1][1];\n'
                               '        p12 = WavePatchProjMtx[1][2];\n',
                               '        proj = WavePatchProjMtx;\n'
                               '        p00 = proj[0][0];\n'
                               '        p02 = proj[0][2];\n'
                               '        p11 = proj[1][1];\n'
                               '        p12 = proj[1][2];\n'),
                              ('    PAD_STACK(20);\n', '    PAD_STACK(16);\n')],
 'proj before int window pad16': [('    int window;\n', '    Mtx44Ptr proj;\n    int window;\n'),
                                  ('        p00 = WavePatchProjMtx[0][0];\n'
                                   '        p02 = WavePatchProjMtx[0][2];\n'
                                   '        p11 = WavePatchProjMtx[1][1];\n'
                                   '        p12 = WavePatchProjMtx[1][2];\n',
                                   '        proj = WavePatchProjMtx;\n'
                                   '        p00 = proj[0][0];\n'
                                   '        p02 = proj[0][2];\n'
                                   '        p11 = proj[1][1];\n'
                                   '        p12 = proj[1][2];\n'),
                                  ('    PAD_STACK(20);\n', '    PAD_STACK(16);\n')],
 'proj after int window pad16': [('    int window;\n', '    int window;\n    Mtx44Ptr proj;\n'),
                                 ('        p00 = WavePatchProjMtx[0][0];\n'
                                  '        p02 = WavePatchProjMtx[0][2];\n'
                                  '        p11 = WavePatchProjMtx[1][1];\n'
                                  '        p12 = WavePatchProjMtx[1][2];\n',
                                  '        proj = WavePatchProjMtx;\n'
                                  '        p00 = proj[0][0];\n'
                                  '        p02 = proj[0][2];\n'
                                  '        p11 = proj[1][1];\n'
                                  '        p12 = proj[1][2];\n'),
                                 ('    PAD_STACK(20);\n', '    PAD_STACK(16);\n')],
 'vp1 cam0 pad12': [('    int window;\n', '    int window;\n    WindowViewport* vp;\n'),
                    ('        window = PlayerWindowToRender;\n',
                     '        window = PlayerWindowToRender;\n        vp = &CurWindowViewports[window];\n'),
                    ('    PAD_STACK(20);\n', '    PAD_STACK(12);\n'),
                    ('CurWindowViewports[window].height / pRenderMode->efbHeight',
                     'vp->height / pRenderMode->efbHeight'),
                    ('nearW *= CurWindowViewports[window].width / CurWindowViewports[window].height;',
                     'nearW *= vp->width / vp->height;'),
                    ('(CurWindowViewports[window].width / pRenderMode->fbWidth)', '(vp->width / pRenderMode->fbWidth)'),
                    ('CurWindowViewports[window].left / pRenderMode->fbWidth;\n        fovScale',
                     'vp->left / pRenderMode->fbWidth;\n        fovScale')],
 'vp0 cam1 pad12': [('    int window;\n', '    int window;\n    Camera* cam;\n'),
                    ('        window = PlayerWindowToRender;\n',
                     '        window = PlayerWindowToRender;\n        cam = &Cameras[window];\n'),
                    ('    PAD_STACK(20);\n', '    PAD_STACK(12);\n'),
                    ('Cameras[window].field9_0x60', 'cam->field9_0x60')],
 'vp1 cam1 pad12': [('    int window;\n', '    int window;\n    WindowViewport* vp;\n    Camera* cam;\n'),
                    ('        window = PlayerWindowToRender;\n',
                     '        window = PlayerWindowToRender;\n'
                     '        cam = &Cameras[window];\n'
                     '        vp = &CurWindowViewports[window];\n'),
                    ('    PAD_STACK(20);\n', '    PAD_STACK(12);\n'),
                    ('CurWindowViewports[window].height / pRenderMode->efbHeight',
                     'vp->height / pRenderMode->efbHeight'),
                    ('nearW *= CurWindowViewports[window].width / CurWindowViewports[window].height;',
                     'nearW *= vp->width / vp->height;'),
                    ('(CurWindowViewports[window].width / pRenderMode->fbWidth)', '(vp->width / pRenderMode->fbWidth)'),
                    ('CurWindowViewports[window].left / pRenderMode->fbWidth;\n        fovScale',
                     'vp->left / pRenderMode->fbWidth;\n        fovScale'),
                    ('Cameras[window].field9_0x60', 'cam->field9_0x60')],
 'vp1 cam0 pad16': [('    int window;\n', '    int window;\n    WindowViewport* vp;\n'),
                    ('        window = PlayerWindowToRender;\n',
                     '        window = PlayerWindowToRender;\n        vp = &CurWindowViewports[window];\n'),
                    ('    PAD_STACK(20);\n', '    PAD_STACK(16);\n'),
                    ('CurWindowViewports[window].height / pRenderMode->efbHeight',
                     'vp->height / pRenderMode->efbHeight'),
                    ('nearW *= CurWindowViewports[window].width / CurWindowViewports[window].height;',
                     'nearW *= vp->width / vp->height;'),
                    ('(CurWindowViewports[window].width / pRenderMode->fbWidth)', '(vp->width / pRenderMode->fbWidth)'),
                    ('CurWindowViewports[window].left / pRenderMode->fbWidth;\n        fovScale',
                     'vp->left / pRenderMode->fbWidth;\n        fovScale')],
 'vp0 cam1 pad16': [('    int window;\n', '    int window;\n    Camera* cam;\n'),
                    ('        window = PlayerWindowToRender;\n',
                     '        window = PlayerWindowToRender;\n        cam = &Cameras[window];\n'),
                    ('    PAD_STACK(20);\n', '    PAD_STACK(16);\n'),
                    ('Cameras[window].field9_0x60', 'cam->field9_0x60')],
 'vp1 cam1 pad16': [('    int window;\n', '    int window;\n    WindowViewport* vp;\n    Camera* cam;\n'),
                    ('        window = PlayerWindowToRender;\n',
                     '        window = PlayerWindowToRender;\n'
                     '        cam = &Cameras[window];\n'
                     '        vp = &CurWindowViewports[window];\n'),
                    ('    PAD_STACK(20);\n', '    PAD_STACK(16);\n'),
                    ('CurWindowViewports[window].height / pRenderMode->efbHeight',
                     'vp->height / pRenderMode->efbHeight'),
                    ('nearW *= CurWindowViewports[window].width / CurWindowViewports[window].height;',
                     'nearW *= vp->width / vp->height;'),
                    ('(CurWindowViewports[window].width / pRenderMode->fbWidth)', '(vp->width / pRenderMode->fbWidth)'),
                    ('CurWindowViewports[window].left / pRenderMode->fbWidth;\n        fovScale',
                     'vp->left / pRenderMode->fbWidth;\n        fovScale'),
                    ('Cameras[window].field9_0x60', 'cam->field9_0x60')],
 'vp1 cam0 pad20': [('    int window;\n', '    int window;\n    WindowViewport* vp;\n'),
                    ('        window = PlayerWindowToRender;\n',
                     '        window = PlayerWindowToRender;\n        vp = &CurWindowViewports[window];\n'),
                    ('    PAD_STACK(20);\n', '    PAD_STACK(20);\n'),
                    ('CurWindowViewports[window].height / pRenderMode->efbHeight',
                     'vp->height / pRenderMode->efbHeight'),
                    ('nearW *= CurWindowViewports[window].width / CurWindowViewports[window].height;',
                     'nearW *= vp->width / vp->height;'),
                    ('(CurWindowViewports[window].width / pRenderMode->fbWidth)', '(vp->width / pRenderMode->fbWidth)'),
                    ('CurWindowViewports[window].left / pRenderMode->fbWidth;\n        fovScale',
                     'vp->left / pRenderMode->fbWidth;\n        fovScale')],
 'vp0 cam1 pad20': [('    int window;\n', '    int window;\n    Camera* cam;\n'),
                    ('        window = PlayerWindowToRender;\n',
                     '        window = PlayerWindowToRender;\n        cam = &Cameras[window];\n'),
                    ('    PAD_STACK(20);\n', '    PAD_STACK(20);\n'),
                    ('Cameras[window].field9_0x60', 'cam->field9_0x60')],
 'vp1 cam1 pad20': [('    int window;\n', '    int window;\n    WindowViewport* vp;\n    Camera* cam;\n'),
                    ('        window = PlayerWindowToRender;\n',
                     '        window = PlayerWindowToRender;\n'
                     '        cam = &Cameras[window];\n'
                     '        vp = &CurWindowViewports[window];\n'),
                    ('    PAD_STACK(20);\n', '    PAD_STACK(20);\n'),
                    ('CurWindowViewports[window].height / pRenderMode->efbHeight',
                     'vp->height / pRenderMode->efbHeight'),
                    ('nearW *= CurWindowViewports[window].width / CurWindowViewports[window].height;',
                     'nearW *= vp->width / vp->height;'),
                    ('(CurWindowViewports[window].width / pRenderMode->fbWidth)', '(vp->width / pRenderMode->fbWidth)'),
                    ('CurWindowViewports[window].left / pRenderMode->fbWidth;\n        fovScale',
                     'vp->left / pRenderMode->fbWidth;\n        fovScale'),
                    ('Cameras[window].field9_0x60', 'cam->field9_0x60')],
 'a + (b-a)*t': [('    return a + t * (b - a);\n', '    return a + (b - a) * t;\n')],
 't*(b-a) + a': [('    return a + t * (b - a);\n', '    return t * (b - a) + a;\n')],
 '(b-a)*t + a': [('    return a + t * (b - a);\n', '    return (b - a) * t + a;\n')],
 'a*(1-t) + b*t': [('    return a + t * (b - a);\n', '    return a * (1.0f - t) + b * t;\n')],
 'a - t*(a-b)': [('    return a + t * (b - a);\n', '    return a - t * (a - b);\n')],
 'tab pad0': [('static inline f32 Lerp(f32 a, f32 b, f32 t) {\n    return a + t * (b - a);\n}\n',
               'static inline f32 Lerp(f32 t, f32 a, f32 b) {\n    return a + t * (b - a);\n}\n'),
              ('distortion = Lerp(CurWeatherParams->refractionDistortion[0], '
               'CurWeatherParams->refractionDistortion[1],\n'
               '                          RaceProgress);',
               'distortion = Lerp(RaceProgress, CurWeatherParams->refractionDistortion[0], '
               'CurWeatherParams->refractionDistortion[1]);')],
 'pair pad12': [('static inline f32 Lerp(f32 a, f32 b, f32 t) {\n    return a + t * (b - a);\n}\n',
                 'static inline f32 WeatherLerp(f32* v) {\n    return v[0] + RaceProgress * (v[1] - v[0]);\n}\n'),
                ('distortion = Lerp(CurWeatherParams->refractionDistortion[0], '
                 'CurWeatherParams->refractionDistortion[1],\n'
                 '                          RaceProgress);',
                 'distortion = WeatherLerp(CurWeatherParams->refractionDistortion);'),
                ('    int window;\n', '    int window;\n    PAD_STACK(12);\n')],
 'pair_t pad8': [('static inline f32 Lerp(f32 a, f32 b, f32 t) {\n    return a + t * (b - a);\n}\n',
                  'static inline f32 WeatherLerp(f32* v, f32 t) {\n    return v[0] + t * (v[1] - v[0]);\n}\n'),
                 ('distortion = Lerp(CurWeatherParams->refractionDistortion[0], '
                  'CurWeatherParams->refractionDistortion[1],\n'
                  '                          RaceProgress);',
                  'distortion = WeatherLerp(CurWeatherParams->refractionDistortion, RaceProgress);'),
                 ('    int window;\n', '    int window;\n    PAD_STACK(8);\n')],
 'pair_local pad12': [('static inline f32 Lerp(f32 a, f32 b, f32 t) {\n    return a + t * (b - a);\n}\n',
                       'static inline f32 WeatherLerp(f32* v) {\n'
                       '    f32 a = v[0];\n'
                       '    return a + RaceProgress * (v[1] - a);\n'
                       '}\n'),
                      ('distortion = Lerp(CurWeatherParams->refractionDistortion[0], '
                       'CurWeatherParams->refractionDistortion[1],\n'
                       '                          RaceProgress);',
                       'distortion = WeatherLerp(CurWeatherParams->refractionDistortion);'),
                      ('    int window;\n', '    int window;\n    PAD_STACK(12);\n')],
 'abt_d pad16': [('static inline f32 Lerp(f32 a, f32 b, f32 t) {\n    return a + t * (b - a);\n}\n',
                  'static inline f32 Lerp(f32 a, f32 b, f32 t) {\n    f32 d = b - a;\n    return a + t * d;\n}\n'),
                 ('    int window;\n', '    int window;\n    PAD_STACK(16);\n')],
 'abt_res pad16': [('static inline f32 Lerp(f32 a, f32 b, f32 t) {\n    return a + t * (b - a);\n}\n',
                    'static inline f32 Lerp(f32 a, f32 b, f32 t) {\n    f32 r = a + t * (b - a);\n    return r;\n}\n'),
                   ('    int window;\n', '    int window;\n    PAD_STACK(16);\n')],
 'lerp twice': [('        distortion = Lerp(CurWeatherParams->refractionDistortion[0], '
                 'CurWeatherParams->refractionDistortion[1],\n'
                 '                          RaceProgress);\n',
                 ''),
                ('        distortX = 4.0f * (WavePatchViewMtx[2][0] * distortion);\n',
                 '        distortX = 4.0f * (WavePatchViewMtx[2][0] * Lerp(CurWeatherParams->refractionDistortion[0], '
                 'CurWeatherParams->refractionDistortion[1], RaceProgress));\n'),
                ('        distortZ = 4.0f * (WavePatchViewMtx[2][2] * distortion);\n',
                 '        distortZ = 4.0f * (WavePatchViewMtx[2][2] * Lerp(CurWeatherParams->refractionDistortion[0], '
                 'CurWeatherParams->refractionDistortion[1], RaceProgress));\n')],
 'nested assign': [('        distortion = Lerp(CurWeatherParams->refractionDistortion[0], '
                    'CurWeatherParams->refractionDistortion[1],\n'
                    '                          RaceProgress);\n',
                    ''),
                   ('        distortX = 4.0f * (WavePatchViewMtx[2][0] * distortion);\n',
                    '        distortX = 4.0f * (WavePatchViewMtx[2][0] * (distortion = '
                    'Lerp(CurWeatherParams->refractionDistortion[0], CurWeatherParams->refractionDistortion[1], '
                    'RaceProgress)));\n')]}

TRIED = {'Vec view': "2026-12-04: 88/58 against the source's 88/58; seeded from an earlier agent's scratch file",
 'P after nearTop': "2026-12-04: 88/58 against the source's 88/58; seeded from an earlier agent's scratch file",
 'P after SY': "2026-12-04: 92/58 against the source's 88/58; seeded from an earlier agent's scratch file",
 'P after fov': "2026-12-08: 121/56 against the source's 42/11",
 'P before nearH': "2026-12-04: 204/137 against the source's 88/58; seeded from an earlier agent's scratch file",
 'fov first': "2026-12-04: 416/225 against the source's 88/58; seeded from an earlier agent's scratch file",
 'DZ before DX': "2026-12-04: 90/62 against the source's 88/58; seeded from an earlier agent's scratch file",
 'centerX after halfH': "2026-12-04: 99/74 against the source's 88/58; seeded from an earlier agent's scratch file",
 'halfH first': "2026-12-04: 106/75 against the source's 88/58; seeded from an earlier agent's scratch file",
 'cam first, pad': "2026-12-04: 186/124 against the source's 88/58; seeded from an earlier agent's scratch file",
 'cam first, nopad': "2026-12-04: 100/71 against the source's 88/58; seeded from an earlier agent's scratch file",
 'cam in place, pad': "2026-12-04: 186/124 against the source's 88/58; seeded from an earlier agent's scratch file",
 'cam in place, nopad': "2026-12-04: 100/71 against the source's 88/58; seeded from an earlier agent's scratch file",
 'no w, px first': "2026-12-04: 200/138 against the source's 88/58; seeded from an earlier agent's scratch file",
 'no w, py first': "2026-12-04: 200/138 against the source's 88/58; seeded from an earlier agent's scratch file",
 'w, py first': "2026-12-07: 77/24 against the source's 77/24",
 'sums then w': "2026-12-07: 144/84 against the source's 45/11",
 'py sum, w, px': "2026-12-07: 70/38 against the source's 45/11",
 'sy': "2026-12-04: 88/58 against the source's 88/58; seeded from an earlier agent's scratch file",
 'sx': "2026-12-04: 88/58 against the source's 88/58; seeded from an earlier agent's scratch file",
 'sy_sx': "2026-12-04: 88/58 against the source's 88/58; seeded from an earlier agent's scratch file",
 'oy': "2026-12-04: 89/58 against the source's 88/58; seeded from an earlier agent's scratch file",
 'ox': "2026-12-04: 89/58 against the source's 88/58; seeded from an earlier agent's scratch file",
 'distortZ back before halfW': "2026-12-05: 86/68 against the source's 79/57",
 'nearW back after offsetY': "2026-12-05: 89/58 against the source's 79/57",
 'aspect first': "2026-12-05: 79/57 against the source's 79/57",
 'nearLeft after nearW': "2026-12-05: 79/57 against the source's 79/57",
 'nearW in ratio': "2026-12-05: 103/68 against the source's 79/57",
 'tan unparenthesized': "2026-12-05: 105/63 against the source's 79/57",
 'aspect no int cast': "2026-12-06: 79/57 against the source's 79/57",
 'vp pointer': "2026-12-06: 188/127 against the source's 79/57",
 'cam pointer': "2026-12-06: 102/64 against the source's 79/57",
 'tan local': "2026-12-06: 79/57 against the source's 79/57",
 'vx /= w': "2026-12-07: 171/96 against the source's 77/24",
 'w first, vx /= w': "2026-12-07: 175/97 against the source's 77/24",
 'px py then /= -vz': "2026-12-07: 101/50 against the source's 77/24",
 'vx /= -vz': "2026-12-07: 101/50 against the source's 77/24",
 'no w': "2026-12-07: 77/24 against the source's 77/24",
 'no w, py first (2)': "2026-12-07: 77/24 against the source's 77/24",
 'w last decl': "2026-12-07: 77/24 against the source's 77/24",
 'w first decl': "2026-12-07: 77/24 against the source's 77/24",
 'sx int cast': "2026-12-07: 45/11 against the source's 77/24; fakematch",
 'sy int cast': "2026-12-07: 79/24 against the source's 77/24; fakematch",
 'sx s32 cast': "2026-12-07: 77/24 against the source's 77/24",
 'sx u16 idx': "2026-12-07: 131/82 against the source's 77/24",
 'sx ox int cast': "2026-12-07: 51/11 against the source's 77/24; fakematch",
 'sx aspect width': "2026-12-07: 45/11 against the source's 77/24; fakematch",
 'all vp int cast': "2026-12-07: 51/11 against the source's 77/24; fakematch",
 'sx int cast and aspect no cast': "2026-12-07: 79/24 against the source's 77/24; fakematch",
 'sy int cast and aspect no cast': "2026-12-07: 51/11 against the source's 77/24; fakematch",
 'uv1 store first': "2026-12-07: 56/22 against the source's 45/11",
 'py first, uv1 first': "2026-12-07: 56/22 against the source's 45/11",
 'no w, uv1 first': "2026-12-07: 169/99 against the source's 45/11",
 'inline px py': "2026-12-07: 47/11 against the source's 45/11",
 'uv0 halfW first': "2026-12-07: 45/11 against the source's 45/11",
 'vz neg cond': "2026-12-07: 453/191 against the source's 45/11",
 'lerp inline twice': "2026-12-07: 168/107 against the source's 45/11",
 'width*0.5': "2026-12-07: 45/11 against the source's 45/11",
 'height*0.5': "2026-12-07: 45/11 against the source's 45/11",
 'dist mul order': "2026-12-07: 45/11 against the source's 45/11",
 'lerp t first': "2026-12-07: 45/11 against the source's 45/11",
 'halfW f32 fb': "2026-12-07: 45/11 against the source's 45/11",
 'distortion last decl': "2026-12-07: 45/11 against the source's 45/11",
 'centerX left first': "2026-12-07: 45/11 against the source's 45/11",
 'uv0 halfW*px': "2026-12-07: 46/11 against the source's 45/11",
 'uv1 halfH*-py': "2026-12-07: 46/11 against the source's 45/11",
 'py negated': "2026-12-07: 45/11 against the source's 45/11",
 'uv1 minus': "2026-12-07: 52/13 against the source's 45/11",
 'after_nearW': "2026-12-08: 43/11 against the source's 42/11",
 'after_nearLeft': "2026-12-08: 43/11 against the source's 42/11",
 'after_scaleX': "2026-12-08: 49/11 against the source's 42/11",
 'after_offsetX': "2026-12-08: 49/11 against the source's 42/11",
 'nt_w': "2026-12-08: 104/35 against the source's 42/11",
 'sy_w': "2026-12-08: 49/11 against the source's 42/11",
 'nt_sy_w': "2026-12-08: 102/35 against the source's 42/11",
 'ox_w': "2026-12-08: 51/11 against the source's 42/11",
 'fs_w': "2026-12-08: 96/52 against the source's 42/11",
 'nt_after_sy': "2026-12-08: 42/11 against the source's 42/11",
 'nt_after_sy_w': "2026-12-08: 104/35 against the source's 42/11",
 'oy_after_x': "2026-12-08: 108/54 against the source's 42/11",
 'nt_oy_after_x': "2026-12-08: 108/54 against the source's 42/11",
 'fov_dlast_beforeHF': "2026-12-08: 99/43 against the source's 42/11",
 'fov_dlast_beforeCX': "2026-12-08: 99/43 against the source's 42/11",
 'fov_dfirst_beforeHF': "2026-12-08: 99/43 against the source's 42/11",
 'fov_dfirst_beforeCX': "2026-12-08: 99/43 against the source's 42/11",
 'fov_print': "2026-12-08: 39/11 against the source's 42/11; fakematch",
 'win in nt+fs': "2026-12-08: 158/121 against the source's 34/9",
 'proj before f32 p00 pad16': "2026-12-08: 34/9 against the source's 34/9",
 'proj after f32 p00 pad16': "2026-12-08: 34/9 against the source's 34/9",
 'proj before s32 i pad16': "2026-12-08: 34/9 against the source's 34/9",
 'proj after s32 i pad16': "2026-12-08: 34/9 against the source's 34/9",
 'proj after s32 n pad16': "2026-12-08: 34/9 against the source's 34/9",
 'proj after s32 j pad16': "2026-12-08: 34/9 against the source's 34/9",
 'proj after Vec* v pad16': "2026-12-08: 34/9 against the source's 34/9",
 'proj after Vec* nbt pad16': "2026-12-08: 34/9 against the source's 34/9",
 'proj after f32* uv pad16': "2026-12-08: 34/9 against the source's 34/9",
 'proj before int window pad16': "2026-12-08: 34/9 against the source's 34/9",
 'proj after int window pad16': "2026-12-08: 34/9 against the source's 34/9",
 'vp1 cam0 pad12': "2026-12-08: 150/85 against the source's 34/9",
 'vp0 cam1 pad12': "2026-12-08: 64/38 against the source's 34/9",
 'vp1 cam1 pad12': "2026-12-08: 78/39 against the source's 34/9",
 'vp1 cam0 pad16': "2026-12-08: 78/39 against the source's 34/9",
 'vp0 cam1 pad16': "2026-12-08: 34/9 against the source's 34/9",
 'vp1 cam1 pad16': "2026-12-08: 48/10 against the source's 34/9",
 'vp1 cam0 pad20': "2026-12-08: 48/10 against the source's 34/9",
 'vp0 cam1 pad20': "2026-12-08: 151/94 against the source's 34/9",
 'vp1 cam1 pad20': "2026-12-08: 161/95 against the source's 34/9",
 'a + (b-a)*t': "2026-12-08: 26/9 against the source's 26/9",
 't*(b-a) + a': "2026-12-08: 26/9 against the source's 26/9",
 '(b-a)*t + a': "2026-12-08: 26/9 against the source's 26/9",
 'a*(1-t) + b*t': "2026-12-08: 39/17 against the source's 26/9",
 'a - t*(a-b)': "2026-12-08: 26/10 against the source's 26/9",
 'tab pad0': "2026-12-08: 26/9 against the source's 26/9",
 'pair pad12': "2026-12-08: 57/29 against the source's 26/9",
 'pair_t pad8': "2026-12-08: 57/29 against the source's 26/9",
 'pair_local pad12': "2026-12-08: 57/29 against the source's 26/9",
 'abt_d pad16': "2026-12-08: 128/92 against the source's 26/9",
 'abt_res pad16': "2026-12-08: 128/92 against the source's 26/9",
 'lerp twice': "2026-12-08: 132/94 against the source's 26/9",
 'nested assign': "2026-12-08: 56/38 against the source's 26/9; fakematch"}
