# Spellings tried on wave:BuildWavePatchGrid, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'col_after_vz': [('        v->z = patch->projCenterZ + vz * scale;\n        vx = v->x;',
                   '        v->z = patch->projCenterZ + vz * scale;\n        col++;\n        vx = v->x;'),
                  ('        for (col++, x += 64; col < end; col++, x += 64) {',
                   '        for (x += 64; col < end; col++, x += 64) {')],
 'colx_after_vz': [('        v->z = patch->projCenterZ + vz * scale;\n        vx = v->x;',
                    '        v->z = patch->projCenterZ + vz * scale;\n'
                    '        col++;\n'
                    '        x += 64;\n'
                    '        vx = v->x;'),
                   ('        for (col++, x += 64; col < end; col++, x += 64) {',
                    '        for (; col < end; col++, x += 64) {')],
 'no_verts_local_v': [('        v = &verts[col];\n'
                       '        v->y = 0.0f;\n'
                       '        vx = x - patch->projCenterX;\n'
                       '        vz = z - patch->projCenterZ;\n'
                       '        scale',
                       '        v = &patch->vertsCur[row * patch->gridDim + col];\n'
                       '        v->y = 0.0f;\n'
                       '        vx = x - patch->projCenterX;\n'
                       '        vz = z - patch->projCenterZ;\n'
                       '        scale')],
 'x_mul': [('        x = startX + (col << 6);', '        x = startX + col * 64;')],
 'pad only': [('        Vec up = { 0.0f, 1.0f, 0.0f };\n',
               '        Vec up = { 0.0f, 1.0f, 0.0f };\n\n        PAD_STACK(8);\n')],
 'dist after blend': [('    f32 dist;\n', ''), ('    f32 blend;\n', '    f32 blend;\n    f32 dist;\n')],
 'dist after tan': [('    f32 dist;\n', ''), ('    f32 tanHalfFov;\n', '    f32 tanHalfFov;\n    f32 dist;\n')],
 'dist last f': [('    f32 dist;\n', ''), ('    f32 scale;\n', '    f32 dist;\n    f32 scale;\n')],
 'z first': [('row++, z += 64)', 'z += 64, row++)')],
 'x first inner': [('for (col++, x += 64; col < end; col++, x += 64)',
                    'for (col++, x += 64; col < end; x += 64, col++)')],
 'x first init': [('for (col++, x += 64; col < end; col++, x += 64)',
                   'for (x += 64, col++; col < end; col++, x += 64)')],
 'x first both': [('for (col++, x += 64; col < end; col++, x += 64)',
                   'for (x += 64, col++; col < end; x += 64, col++)')],
 'h0 before blend': [('            blend = 0.0f;\n            t = h / -dir.y;\n',
                      '            t = h / -dir.y;\n            blend = 0.0f;\n')],
 'blend0 first': [('            h = CurWavePatchCamera->camPos.y - CurrentWaterLevel;\n            blend = 0.0f;\n',
                   '            blend = 0.0f;\n            h = CurWavePatchCamera->camPos.y - CurrentWaterLevel;\n')],
 'vx from verts[col]': [('        v = &verts[col];\n'
                         '        v->y = 0.0f;\n'
                         '        vx = x - patch->projCenterX;\n'
                         '        vz = z - patch->projCenterZ;\n'
                         '        scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
                         '        v->x = patch->projCenterX + vx * scale;\n'
                         '        v->z = patch->projCenterZ + vz * scale;\n'
                         '        vx = v->x;\n'
                         '        vz = v->z;\n'
                         '        patch->minX = GROW_MIN(patch->minX, vx);\n',
                         '        v = &verts[col];\n'
                         '        v->y = 0.0f;\n'
                         '        vx = x - patch->projCenterX;\n'
                         '        vz = z - patch->projCenterZ;\n'
                         '        scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
                         '        v->x = patch->projCenterX + vx * scale;\n'
                         '        v->z = patch->projCenterZ + vz * scale;\n'
                         '        vx = verts[col].x;\n'
                         '        vz = verts[col].z;\n'
                         '        patch->minX = GROW_MIN(patch->minX, vx);\n')],
 'no v in first': [('        v = &verts[col];\n'
                    '        v->y = 0.0f;\n'
                    '        vx = x - patch->projCenterX;\n'
                    '        vz = z - patch->projCenterZ;\n'
                    '        scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
                    '        v->x = patch->projCenterX + vx * scale;\n'
                    '        v->z = patch->projCenterZ + vz * scale;\n'
                    '        vx = v->x;\n'
                    '        vz = v->z;\n'
                    '        patch->minX = GROW_MIN(patch->minX, vx);\n',
                    '        verts[col].y = 0.0f;\n'
                    '        vx = x - patch->projCenterX;\n'
                    '        vz = z - patch->projCenterZ;\n'
                    '        scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
                    '        verts[col].x = patch->projCenterX + vx * scale;\n'
                    '        verts[col].z = patch->projCenterZ + vz * scale;\n'
                    '        vx = verts[col].x;\n'
                    '        vz = verts[col].z;\n'
                    '        patch->minX = GROW_MIN(patch->minX, vx);\n')],
 'verts plus': [('        verts = &patch->vertsCur[row * patch->gridDim];\n',
                 '        verts = patch->vertsCur + row * patch->gridDim;\n')],
 'v plus': [('        v = &verts[col];\n'
             '        v->y = 0.0f;\n'
             '        vx = x - patch->projCenterX;\n'
             '        vz = z - patch->projCenterZ;\n'
             '        scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
             '        v->x = patch->projCenterX + vx * scale;\n'
             '        v->z = patch->projCenterZ + vz * scale;\n'
             '        vx = v->x;\n'
             '        vz = v->z;\n'
             '        patch->minX = GROW_MIN(patch->minX, vx);\n',
             '        v = verts + col;\n'
             '        v->y = 0.0f;\n'
             '        vx = x - patch->projCenterX;\n'
             '        vz = z - patch->projCenterZ;\n'
             '        scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
             '        v->x = patch->projCenterX + vx * scale;\n'
             '        v->z = patch->projCenterZ + vz * scale;\n'
             '        vx = v->x;\n'
             '        vz = v->z;\n'
             '        patch->minX = GROW_MIN(patch->minX, vx);\n')],
 'x after verts': [('        x = startX + (col << 6);\n        verts = &patch->vertsCur[row * patch->gridDim];\n',
                    '        verts = &patch->vertsCur[row * patch->gridDim];\n        x = startX + (col << 6);\n')],
 'verts first': [('        col = WavePatchRowSpans[row].start;\n',
                  '        verts = &patch->vertsCur[row * patch->gridDim];\n'
                  '        col = WavePatchRowSpans[row].start;\n'),
                 ('        verts = &patch->vertsCur[row * patch->gridDim];\n        v =', '        v =')],
 'y after': [('        v = &verts[col];\n'
              '        v->y = 0.0f;\n'
              '        vx = x - patch->projCenterX;\n'
              '        vz = z - patch->projCenterZ;\n'
              '        scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
              '        v->x = patch->projCenterX + vx * scale;\n'
              '        v->z = patch->projCenterZ + vz * scale;\n'
              '        vx = v->x;\n'
              '        vz = v->z;\n'
              '        patch->minX = GROW_MIN(patch->minX, vx);\n',
              '        v = &verts[col];\n'
              '        vx = x - patch->projCenterX;\n'
              '        vz = z - patch->projCenterZ;\n'
              '        scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
              '        v->x = patch->projCenterX + vx * scale;\n'
              '        v->z = patch->projCenterZ + vz * scale;\n'
              '        v->y = 0.0f;\n'
              '        vx = v->x;\n'
              '        vz = v->z;\n'
              '        patch->minX = GROW_MIN(patch->minX, vx);\n')],
 'y between': [('        v = &verts[col];\n'
                '        v->y = 0.0f;\n'
                '        vx = x - patch->projCenterX;\n'
                '        vz = z - patch->projCenterZ;\n'
                '        scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
                '        v->x = patch->projCenterX + vx * scale;\n'
                '        v->z = patch->projCenterZ + vz * scale;\n'
                '        vx = v->x;\n'
                '        vz = v->z;\n'
                '        patch->minX = GROW_MIN(patch->minX, vx);\n',
                '        v = &verts[col];\n'
                '        vx = x - patch->projCenterX;\n'
                '        vz = z - patch->projCenterZ;\n'
                '        scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
                '        v->y = 0.0f;\n'
                '        v->x = patch->projCenterX + vx * scale;\n'
                '        v->z = patch->projCenterZ + vz * scale;\n'
                '        vx = v->x;\n'
                '        vz = v->z;\n'
                '        patch->minX = GROW_MIN(patch->minX, vx);\n')],
 'chain assign': [('        col = WavePatchRowSpans[row].start;\n'
                   '        end = WavePatchRowSpans[row].start + WavePatchRowSpans[row].width;\n',
                   '        end = (col = WavePatchRowSpans[row].start) + WavePatchRowSpans[row].width;\n')],
 'end width first': [('        col = WavePatchRowSpans[row].start;\n'
                      '        end = WavePatchRowSpans[row].start + WavePatchRowSpans[row].width;\n',
                      '        col = WavePatchRowSpans[row].start;\n'
                      '        end = WavePatchRowSpans[row].width + WavePatchRowSpans[row].start;\n')],
 'end before col': [('        col = WavePatchRowSpans[row].start;\n'
                     '        end = WavePatchRowSpans[row].start + WavePatchRowSpans[row].width;\n',
                     '        end = WavePatchRowSpans[row].start + WavePatchRowSpans[row].width;\n'
                     '        col = WavePatchRowSpans[row].start;\n')],
 'x from span': [('        col = WavePatchRowSpans[row].start;\n'
                  '        end = WavePatchRowSpans[row].start + WavePatchRowSpans[row].width;\n',
                  '        col = WavePatchRowSpans[row].start;\n'
                  '        end = WavePatchRowSpans[row].start + WavePatchRowSpans[row].width;\n'),
                 ('        x = startX + (col << 6);\n', '        x = startX + (WavePatchRowSpans[row].start << 6);\n')],
 'v from span': [('        v = &verts[col];\n        v->y = 0.0f;\n        vx = x',
                  '        v = &verts[WavePatchRowSpans[row].start];\n        v->y = 0.0f;\n        vx = x')],
 'col++ separate': [('        for (col++, x += 64; col < end; col++, x += 64) {\n',
                     '        col++;\n        x += 64;\n        for (; col < end; col++, x += 64) {\n')],
 'while loop': [('        for (col++, x += 64; col < end; col++, x += 64) {\n',
                 '        col++;\n        x += 64;\n        while (col < end) {\n'),
                ('            v->z = patch->projCenterZ + vz * scale;\n        }\n',
                 '            v->z = patch->projCenterZ + vz * scale;\n'
                 '            col++;\n'
                 '            x += 64;\n'
                 '        }\n')],
 'end-1 last': [('        v = &verts[col - 1];\n', '        v = &verts[end - 1];\n')],
 'start var': [('    s32 end;\n', '    s32 end;\n    s32 start;\n'),
               ('        col = WavePatchRowSpans[row].start;\n'
                '        end = WavePatchRowSpans[row].start + WavePatchRowSpans[row].width;\n',
                '        start = WavePatchRowSpans[row].start;\n'
                '        end = start + WavePatchRowSpans[row].width;\n'
                '        col = start;\n')],
 'start var2': [('    s32 end;\n', '    s32 end;\n    s32 start;\n'),
                ('        col = WavePatchRowSpans[row].start;\n'
                 '        end = WavePatchRowSpans[row].start + WavePatchRowSpans[row].width;\n',
                 '        start = col = WavePatchRowSpans[row].start;\n'
                 '        end = start + WavePatchRowSpans[row].width;\n')],
 'dy before dz': [('            dz = CurWavePatchCamera->camPos.z - centerZ;\n'
                   '            dy = CurWavePatchCamera->camPos.y - CurrentWaterLevel;\n',
                   '            dy = CurWavePatchCamera->camPos.y - CurrentWaterLevel;\n'
                   '            dz = CurWavePatchCamera->camPos.z - centerZ;\n')],
 'z before sx': [('    startX = patch->gridCenterX - half;\n    z = patch->gridCenterZ - half;\n',
                  '    z = patch->gridCenterZ - half;\n    startX = patch->gridCenterX - half;\n')],
 'both': [('            dz = CurWavePatchCamera->camPos.z - centerZ;\n'
           '            dy = CurWavePatchCamera->camPos.y - CurrentWaterLevel;\n',
           '            dy = CurWavePatchCamera->camPos.y - CurrentWaterLevel;\n'
           '            dz = CurWavePatchCamera->camPos.z - centerZ;\n'),
          ('    startX = patch->gridCenterX - half;\n    z = patch->gridCenterZ - half;\n',
           '    z = patch->gridCenterZ - half;\n    startX = patch->gridCenterX - half;\n')],
 'pad4': [('PAD_STACK(8);', 'PAD_STACK(4);')],
 'pad16': [('PAD_STACK(8);', 'PAD_STACK(16);')],
 'nopad': [('        PAD_STACK(8);\n\n', '')],
 'x from start': [('        x = startX + (col << 6);\n', '        x = startX + (start << 6);\n')],
 'x before col': [('        col = start;\n        x = startX + (col << 6);\n',
                   '        x = startX + (start << 6);\n        col = start;\n')],
 'verts first in row': [('        start = WavePatchRowSpans[row].start;\n',
                         '        verts = &patch->vertsCur[row * patch->gridDim];\n'
                         '        start = WavePatchRowSpans[row].start;\n'),
                        ('        x = startX + (col << 6);\n        verts = &patch->vertsCur[row * patch->gridDim];\n',
                         '        x = startX + (col << 6);\n')],
 'y store after x': [('        verts[col].y = 0.0f;\n        vx = x', '        vx = x'),
                     ('        verts[col].z = patch->projCenterZ + vz * scale;\n        vx = verts',
                      '        verts[col].z = patch->projCenterZ + vz * scale;\n'
                      '        verts[col].y = 0.0f;\n'
                      '        vx = verts')],
 'col start in loop init': [('        col = start;\n        x = startX + (col << 6);\n',
                             '        x = startX + (start << 6);\n'),
                            ('        verts[col].y = 0.0f;\n', '        verts[start].y = 0.0f;\n'),
                            ('        verts[col].x = patch->projCenterX + vx * scale;\n'
                             '        verts[col].z = patch->projCenterZ + vz * scale;\n'
                             '        vx = verts[col].x;\n'
                             '        vz = verts[col].z;\n',
                             '        verts[start].x = patch->projCenterX + vx * scale;\n'
                             '        verts[start].z = patch->projCenterZ + vz * scale;\n'
                             '        vx = verts[start].x;\n'
                             '        vz = verts[start].z;\n'),
                            ('for (col++, x += 64; col < end; col++, x += 64) {',
                             'for (col = start + 1, x += 64; col < end; col++, x += 64) {')],
 'minmax first': [('    startX = patch->gridCenterX - half;\n'
                   '    z = patch->gridCenterZ - half;\n'
                   '    patch->minX = patch->maxX = patch->projCenterX;\n'
                   '    patch->minZ = patch->maxZ = patch->projCenterZ;\n',
                   '    patch->minX = patch->maxX = patch->projCenterX;\n'
                   '    patch->minZ = patch->maxZ = patch->projCenterZ;\n'
                   '    startX = patch->gridCenterX - half;\n'
                   '    z = patch->gridCenterZ - half;\n')],
 'minmax before half': [('    half = (patch->gridDim / 2) << 6;\n'
                         '    startX = patch->gridCenterX - half;\n'
                         '    z = patch->gridCenterZ - half;\n'
                         '    patch->minX = patch->maxX = patch->projCenterX;\n'
                         '    patch->minZ = patch->maxZ = patch->projCenterZ;\n',
                         '    patch->minX = patch->maxX = patch->projCenterX;\n'
                         '    patch->minZ = patch->maxZ = patch->projCenterZ;\n'
                         '    half = (patch->gridDim / 2) << 6;\n'
                         '    startX = patch->gridCenterX - half;\n'
                         '    z = patch->gridCenterZ - half;\n')],
 'x interleaved': [('    startX = patch->gridCenterX - half;\n'
                    '    z = patch->gridCenterZ - half;\n'
                    '    patch->minX = patch->maxX = patch->projCenterX;\n'
                    '    patch->minZ = patch->maxZ = patch->projCenterZ;\n',
                    '    startX = patch->gridCenterX - half;\n'
                    '    patch->minX = patch->maxX = patch->projCenterX;\n'
                    '    z = patch->gridCenterZ - half;\n'
                    '    patch->minZ = patch->maxZ = patch->projCenterZ;\n')],
 'z in for init': [('    startX = patch->gridCenterX - half;\n'
                    '    z = patch->gridCenterZ - half;\n'
                    '    patch->minX = patch->maxX = patch->projCenterX;\n'
                    '    patch->minZ = patch->maxZ = patch->projCenterZ;\n'
                    '    for (row = 0; row < patch->gridDim; row++, z += 64) {\n',
                    '    startX = patch->gridCenterX - half;\n'
                    '    patch->minX = patch->maxX = patch->projCenterX;\n'
                    '    patch->minZ = patch->maxZ = patch->projCenterZ;\n'
                    '    for (row = 0, z = patch->gridCenterZ - half; row < patch->gridDim; row++, z += 64) {\n')],
 'z_step_in_body': [('    for (row = 0; row < patch->gridDim; row++, z += 64) {',
                     '    for (row = 0; row < patch->gridDim; row++) {'),
                    ('        patch->maxZ = GROW_MAX(patch->maxZ, vz);\n    }\n}',
                     '        patch->maxZ = GROW_MAX(patch->maxZ, vz);\n        z += 64;\n    }\n}')],
 'z_init_in_for_step_body': [('    z = patch->gridCenterZ - half;\n', ''),
                             ('    for (row = 0; row < patch->gridDim; row++, z += 64) {',
                              '    for (z = patch->gridCenterZ - half, row = 0; row < patch->gridDim; row++) {'),
                             ('        patch->maxZ = GROW_MAX(patch->maxZ, vz);\n    }\n}',
                              '        patch->maxZ = GROW_MAX(patch->maxZ, vz);\n        z += 64;\n    }\n}')],
 'z_init_first_in_for': [('    z = patch->gridCenterZ - half;\n', ''),
                         ('    for (row = 0; row < patch->gridDim; row++, z += 64) {',
                          '    for (z = patch->gridCenterZ - half, row = 0; row < patch->gridDim; row++, z += 64) {')],
 'while_row': [('    for (row = 0; row < patch->gridDim; row++, z += 64) {',
                '    row = 0;\n    while (row < patch->gridDim) {'),
               ('        patch->maxZ = GROW_MAX(patch->maxZ, vz);\n    }\n}',
                '        patch->maxZ = GROW_MAX(patch->maxZ, vz);\n        z += 64;\n        row++;\n    }\n}')],
 'half_paren': [('    startX = patch->gridCenterX - half;\n    z = patch->gridCenterZ - half;',
                 '    startX = patch->gridCenterX - (f32)half;\n    z = patch->gridCenterZ - (f32)half;')],
 'startX_s32cast': [('    startX = patch->gridCenterX - half;\n    z = patch->gridCenterZ - half;',
                     '    startX = (s32)(patch->gridCenterX - half);\n    z = (s32)(patch->gridCenterZ - half);')],
 'dy_h': [('            dy = CurWavePatchCamera->camPos.y - CurrentWaterLevel;\n'
           '            dz = CurWavePatchCamera->camPos.z - centerZ;',
           '            dy = h;\n            dz = CurWavePatchCamera->camPos.z - centerZ;')],
 'dist_h': [('d = sqrtf(dx * dx + dy * dy + dz * dz);', 'd = sqrtf(dx * dx + h * h + dz * dz);'),
            ('            dy = CurWavePatchCamera->camPos.y - CurrentWaterLevel;\n'
             '            dz = CurWavePatchCamera->camPos.z - centerZ;',
             '            dz = CurWavePatchCamera->camPos.z - centerZ;')],
 't_neg': [('            t = h / -dir.y;', '            t = -h / dir.y;')],
 't before blend': [('                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown - '
                     'blendStart);\n'
                     '                blend = blend * blend;\n'
                     '                t = h / -fwd.y;\n',
                     '                t = h / -fwd.y;\n'
                     '                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown - '
                     'blendStart);\n'
                     '                blend = blend * blend;\n')],
 'blend *=': [('                blend = blend * blend;\n', '                blend *= blend;\n')],
 'neg cond': [('if (CurWavePatchCamera->camForward.y < -blendStart) {',
               'if (-CurWavePatchCamera->camForward.y > blendStart) {')],
 'center explicit': [('                centerX += blend * ((CurWavePatchCamera->camPos.x + t * fwd.x) - centerX);\n'
                      '                centerZ += blend * ((CurWavePatchCamera->camPos.z + t * fwd.z) - centerZ);\n',
                      '                centerX = centerX + blend * ((CurWavePatchCamera->camPos.x + t * fwd.x) - '
                      'centerX);\n'
                      '                centerZ = centerZ + blend * ((CurWavePatchCamera->camPos.z + t * fwd.z) - '
                      'centerZ);\n')],
 'blend0 after center': [('            blend = 0.0f;\n'
                          '            t = h / -dir.y;\n'
                          '            centerX = CurWavePatchCamera->camPos.x + t * dir.x;\n'
                          '            centerZ = CurWavePatchCamera->camPos.z + t * dir.z;\n',
                          '            t = h / -dir.y;\n'
                          '            centerX = CurWavePatchCamera->camPos.x + t * dir.x;\n'
                          '            centerZ = CurWavePatchCamera->camPos.z + t * dir.z;\n'
                          '            blend = 0.0f;\n')],
 'fy': [('    f32 tanHalfFov;\n    f32 blend;\n', '    f32 tanHalfFov;\n    f32 fwdY;\n    f32 blend;\n'),
        ('            if (CurWavePatchCamera->camForward.y < -blendStart) {\n'
         '                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown - blendStart);\n'
         '                blend = blend * blend;\n'
         '                t = h / -fwd.y;\n',
         '            fwdY = CurWavePatchCamera->camForward.y;\n'
         '            if (fwdY < -blendStart) {\n'
         '                blend = (-fwdY - blendStart) / (straightDown - blendStart);\n'
         '                blend = blend * blend;\n'
         '                t = h / -fwd.y;\n')],
 'fy t first': [('    f32 tanHalfFov;\n    f32 blend;\n', '    f32 tanHalfFov;\n    f32 fwdY;\n    f32 blend;\n'),
                ('            if (CurWavePatchCamera->camForward.y < -blendStart) {\n'
                 '                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown - '
                 'blendStart);\n'
                 '                blend = blend * blend;\n'
                 '                t = h / -fwd.y;\n',
                 '            fwdY = CurWavePatchCamera->camForward.y;\n'
                 '            if (fwdY < -blendStart) {\n'
                 '                t = h / -fwd.y;\n'
                 '                blend = (-fwdY - blendStart) / (straightDown - blendStart);\n'
                 '                blend = blend * blend;\n')],
 'fy top': [('    f32 tanHalfFov;\n    f32 blend;\n', '    f32 tanHalfFov;\n    f32 fwdY;\n    f32 blend;\n'),
            ('            h = CurWavePatchCamera->camPos.y - CurrentWaterLevel;\n',
             '            fwdY = CurWavePatchCamera->camForward.y;\n'
             '            h = CurWavePatchCamera->camPos.y - CurrentWaterLevel;\n'),
            ('            if (CurWavePatchCamera->camForward.y < -blendStart) {\n'
             '                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown - blendStart);\n'
             '                blend = blend * blend;\n'
             '                t = h / -fwd.y;\n',
             '            if (fwdY < -blendStart) {\n'
             '                blend = (-fwdY - blendStart) / (straightDown - blendStart);\n'
             '                blend = blend * blend;\n'
             '                t = h / -fwd.y;\n')],
 'fy top t first': [('    f32 tanHalfFov;\n    f32 blend;\n', '    f32 tanHalfFov;\n    f32 fwdY;\n    f32 blend;\n'),
                    ('            h = CurWavePatchCamera->camPos.y - CurrentWaterLevel;\n',
                     '            fwdY = CurWavePatchCamera->camForward.y;\n'
                     '            h = CurWavePatchCamera->camPos.y - CurrentWaterLevel;\n'),
                    ('            if (CurWavePatchCamera->camForward.y < -blendStart) {\n'
                     '                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown - '
                     'blendStart);\n'
                     '                blend = blend * blend;\n'
                     '                t = h / -fwd.y;\n',
                     '            if (fwdY < -blendStart) {\n'
                     '                t = h / -fwd.y;\n'
                     '                blend = (-fwdY - blendStart) / (straightDown - blendStart);\n'
                     '                blend = blend * blend;\n')],
 'dxdz': [('                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown - blendStart);\n'
           '                blend = blend * blend;\n'
           '                t = h / -fwd.y;\n'
           '                centerX += blend * ((CurWavePatchCamera->camPos.x + t * fwd.x) - centerX);\n'
           '                centerZ += blend * ((CurWavePatchCamera->camPos.z + t * fwd.z) - centerZ);\n',
           '                t = h / -fwd.y;\n'
           '                dx = CurWavePatchCamera->camPos.x + t * fwd.x;\n'
           '                dz = CurWavePatchCamera->camPos.z + t * fwd.z;\n'
           '                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown - blendStart);\n'
           '                blend = blend * blend;\n'
           '                centerX += blend * (dx - centerX);\n'
           '                centerZ += blend * (dz - centerZ);\n')],
 'no print': [('        DEBUG_PRINT("first vertex x %f\\n", verts[col].x);\n', '')],
 'no print v': [('        DEBUG_PRINT("first vertex x %f\\n", verts[col].x);\n', ''),
                ('        verts[col].y = 0.0f;\n'
                 '        vx = x - patch->projCenterX;\n'
                 '        vz = z - patch->projCenterZ;\n'
                 '        scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
                 '        verts[col].x = patch->projCenterX + vx * scale;\n'
                 '        verts[col].z = patch->projCenterZ + vz * scale;\n',
                 '        v = &verts[col];\n'
                 '        v->y = 0.0f;\n'
                 '        vx = x - patch->projCenterX;\n'
                 '        vz = z - patch->projCenterZ;\n'
                 '        scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
                 '        v->x = patch->projCenterX + vx * scale;\n'
                 '        v->z = patch->projCenterZ + vz * scale;\n'),
                ('        vx = verts[col].x;\n        vz = verts[col].z;\n',
                 '        vx = v->x;\n        vz = v->z;\n')],
 'print v': [('        verts[col].y = 0.0f;\n'
              '        vx = x - patch->projCenterX;\n'
              '        vz = z - patch->projCenterZ;\n'
              '        scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
              '        verts[col].x = patch->projCenterX + vx * scale;\n'
              '        verts[col].z = patch->projCenterZ + vz * scale;\n',
              '        v = &verts[col];\n'
              '        v->y = 0.0f;\n'
              '        vx = x - patch->projCenterX;\n'
              '        vz = z - patch->projCenterZ;\n'
              '        scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
              '        v->x = patch->projCenterX + vx * scale;\n'
              '        v->z = patch->projCenterZ + vz * scale;\n'),
             ('        vx = verts[col].x;\n        vz = verts[col].z;\n', '        vx = v->x;\n        vz = v->z;\n'),
             ('        DEBUG_PRINT("first vertex x %f\\n", verts[col].x);\n',
              '        DEBUG_PRINT("first vertex x %f\\n", v->x);\n')],
 'no print z first': [('        DEBUG_PRINT("first vertex x %f\\n", verts[col].x);\n', ''),
                      ('        vx = verts[col].x;\n        vz = verts[col].z;\n',
                       '        vz = verts[col].z;\n        vx = verts[col].x;\n')],
 'no print verts before x': [('        DEBUG_PRINT("first vertex x %f\\n", verts[col].x);\n', ''),
                             ('        x = startX + (col << 6);\n'
                              '        z = startZ + (row << 6);\n'
                              '        verts = &patch->vertsCur[row * patch->gridDim];\n',
                              '        verts = &patch->vertsCur[row * patch->gridDim];\n'
                              '        x = startX + (col << 6);\n'
                              '        z = startZ + (row << 6);\n')],
 'verts before x': [('        x = startX + (col << 6);\n'
                     '        z = startZ + (row << 6);\n'
                     '        verts = &patch->vertsCur[row * patch->gridDim];\n',
                     '        verts = &patch->vertsCur[row * patch->gridDim];\n'
                     '        x = startX + (col << 6);\n'
                     '        z = startZ + (row << 6);\n')],
 'z before x': [('        x = startX + (col << 6);\n        z = startZ + (row << 6);\n',
                 '        z = startZ + (row << 6);\n        x = startX + (col << 6);\n')],
 'z top': [('        x = startX + (col << 6);\n        z = startZ + (row << 6);\n',
            '        x = startX + (col << 6);\n'),
           ('        start = WavePatchRowSpans[row].start;\n',
            '        z = startZ + (row << 6);\n        start = WavePatchRowSpans[row].start;\n')],
 'z after verts': [('        x = startX + (col << 6);\n'
                    '        z = startZ + (row << 6);\n'
                    '        verts = &patch->vertsCur[row * patch->gridDim];\n',
                    '        x = startX + (col << 6);\n'
                    '        verts = &patch->vertsCur[row * patch->gridDim];\n'
                    '        z = startZ + (row << 6);\n')],
 'no start var': [('    s32 start;\n', ''),
                  ('        start = WavePatchRowSpans[row].start;\n'
                   '        end = start + WavePatchRowSpans[row].width;\n'
                   '        col = start;\n'
                   '        x = startX + (col << 6);\n',
                   '        col = WavePatchRowSpans[row].start;\n'
                   '        end = WavePatchRowSpans[row].start + WavePatchRowSpans[row].width;\n'
                   '        x = startX + (col << 6);\n')],
 'no start var b': [('    s32 start;\n', ''),
                    ('        start = WavePatchRowSpans[row].start;\n'
                     '        end = start + WavePatchRowSpans[row].width;\n'
                     '        col = start;\n'
                     '        x = startX + (col << 6);\n',
                     '        col = WavePatchRowSpans[row].start;\n'
                     '        end = col + WavePatchRowSpans[row].width;\n'
                     '        x = startX + (col << 6);\n')],
 'end width first (2)': [('        start = WavePatchRowSpans[row].start;\n'
                          '        end = start + WavePatchRowSpans[row].width;\n'
                          '        col = start;\n'
                          '        x = startX + (col << 6);\n',
                          '        start = WavePatchRowSpans[row].start;\n'
                          '        end = WavePatchRowSpans[row].width + start;\n'
                          '        col = start;\n'
                          '        x = startX + (col << 6);\n')],
 'col before end': [('        start = WavePatchRowSpans[row].start;\n'
                     '        end = start + WavePatchRowSpans[row].width;\n'
                     '        col = start;\n'
                     '        x = startX + (col << 6);\n',
                     '        start = WavePatchRowSpans[row].start;\n'
                     '        col = start;\n'
                     '        end = start + WavePatchRowSpans[row].width;\n'
                     '        x = startX + (col << 6);\n')],
 'start+1 init': [('for (col++, x += 64; col < end; col++, x += 64) {',
                   'for (col = start + 1, x += 64; col < end; col++, x += 64) {')],
 'verts first in row (2)': [('        start = WavePatchRowSpans[row].start;\n'
                             '        end = start + WavePatchRowSpans[row].width;\n'
                             '        col = start;\n'
                             '        x = startX + (col << 6);\n',
                             '        verts = &patch->vertsCur[row * patch->gridDim];\n'
                             '        start = WavePatchRowSpans[row].start;\n'
                             '        end = start + WavePatchRowSpans[row].width;\n'
                             '        col = start;\n'
                             '        x = startX + (col << 6);\n'),
                            ('        z = startZ + (row << 6);\n'
                             '        verts = &patch->vertsCur[row * patch->gridDim];\n',
                             '        z = startZ + (row << 6);\n')],
 'width var': [('    s32 start;\n', '    s32 start;\n    s32 width;\n'),
               ('        start = WavePatchRowSpans[row].start;\n'
                '        end = start + WavePatchRowSpans[row].width;\n'
                '        col = start;\n'
                '        x = startX + (col << 6);\n',
                '        start = WavePatchRowSpans[row].start;\n'
                '        width = WavePatchRowSpans[row].width;\n'
                '        end = start + width;\n'
                '        col = start;\n'
                '        x = startX + (col << 6);\n')],
 'span ptr': [('    s32 start;\n', '    s32 start;\n    WavePatchRowSpan* span;\n'),
              ('        start = WavePatchRowSpans[row].start;\n'
               '        end = start + WavePatchRowSpans[row].width;\n'
               '        col = start;\n'
               '        x = startX + (col << 6);\n',
               '        span = &WavePatchRowSpans[row];\n'
               '        start = span->start;\n'
               '        end = start + span->width;\n'
               '        col = start;\n'
               '        x = startX + (col << 6);\n')],
 'x+= top of body': [('        for (col++, x += 64; col < end; col++, x += 64) {\n            v = &verts[col];\n',
                      '        for (col++; col < end; col++) {\n            x += 64;\n            v = &verts[col];\n')],
 'x+= after v': [('        for (col++, x += 64; col < end; col++, x += 64) {\n            v = &verts[col];\n',
                  '        for (col++; col < end; col++) {\n            v = &verts[col];\n            x += 64;\n')],
 'x2 separate': [('    s32 x;\n', '    s32 x;\n    s32 x2;\n'),
                 ('for (col++, x += 64; col < end; col++, x += 64) {',
                  'for (col++, x2 = x + 64; col < end; col++, x2 += 64) {'),
                 ('            vx = x - patch->projCenterX;\n', '            vx = x2 - patch->projCenterX;\n')],
 'v++': [('        for (col++, x += 64; col < end; col++, x += 64) {\n            v = &verts[col];\n',
          '        v = &verts[col + 1];\n        for (col++, x += 64; col < end; col++, x += 64, v++) {\n')],
 'v++ b': [('        for (col++, x += 64; col < end; col++, x += 64) {\n            v = &verts[col];\n',
            '        col++;\n        x += 64;\n        for (v = &verts[col]; col < end; col++, x += 64, v++) {\n')],
 'v++ c': [('        for (col++, x += 64; col < end; col++, x += 64) {\n            v = &verts[col];\n',
            '        col++;\n'
            '        x += 64;\n'
            '        v = &verts[col];\n'
            '        for (; col < end; col++, x += 64, v++) {\n')],
 'v++ d': [('        for (col++, x += 64; col < end; col++, x += 64) {\n            v = &verts[col];\n',
            '        v = &verts[col];\n        for (col++, x += 64; col < end; col++, x += 64) {\n            v++;\n')],
 'div farStart': [('    WavePatchScaleNear = dist * tanHalfFov / 0.75f;\n'
                   '    WavePatchScaleFar = 2.0f * dist * tanHalfFov / 0.75f;\n',
                   '    WavePatchScaleNear = dist * tanHalfFov / farStart;\n'
                   '    WavePatchScaleFar = 2.0f * dist * tanHalfFov / farStart;\n')],
 'div farStart near': [('    WavePatchScaleNear = dist * tanHalfFov / 0.75f;\n',
                        '    WavePatchScaleNear = dist * tanHalfFov / farStart;\n')],
 'div farStart far': [('    WavePatchScaleFar = 2.0f * dist * tanHalfFov / 0.75f;\n',
                       '    WavePatchScaleFar = 2.0f * dist * tanHalfFov / farStart;\n')],
 'lbl order': [('    lbl_80691030 = 0.0f;\n    lbl_80690680 = 1000.0f;\n',
                '    lbl_80690680 = 1000.0f;\n    lbl_80691030 = 0.0f;\n')],
 'dir-fwd xz before': [('    u8 _[24]; // TODO: unexplained frame space, like PAD_STACK\n',
                        '    f32 downX;\n    f32 downZ;\n    u8 _[16];\n'),
                       ('                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown - '
                        'blendStart);\n'
                        '                blend = blend * blend;\n'
                        '                t = h / -fwd.y;\n'
                        '                centerX += blend * ((CurWavePatchCamera->camPos.x + t * fwd.x) - centerX);\n'
                        '                centerZ += blend * ((CurWavePatchCamera->camPos.z + t * fwd.z) - centerZ);\n',
                        '                t = h / -fwd.y;\n'
                        '                downX = CurWavePatchCamera->camPos.x + t * fwd.x;\n'
                        '                downZ = CurWavePatchCamera->camPos.z + t * fwd.z;\n'
                        '                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown - '
                        'blendStart);\n'
                        '                blend = blend * blend;\n'
                        '                centerX += blend * (downX - centerX);\n'
                        '                centerZ += blend * (downZ - centerZ);\n')],
 'dir-fwd zx after': [('    u8 _[24]; // TODO: unexplained frame space, like PAD_STACK\n',
                       '    u8 _[16];\n    f32 downZ;\n    f32 downX;\n'),
                      ('                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown - '
                       'blendStart);\n'
                       '                blend = blend * blend;\n'
                       '                t = h / -fwd.y;\n'
                       '                centerX += blend * ((CurWavePatchCamera->camPos.x + t * fwd.x) - centerX);\n'
                       '                centerZ += blend * ((CurWavePatchCamera->camPos.z + t * fwd.z) - centerZ);\n',
                       '                t = h / -fwd.y;\n'
                       '                downX = CurWavePatchCamera->camPos.x + t * fwd.x;\n'
                       '                downZ = CurWavePatchCamera->camPos.z + t * fwd.z;\n'
                       '                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown - '
                       'blendStart);\n'
                       '                blend = blend * blend;\n'
                       '                centerX += blend * (downX - centerX);\n'
                       '                centerZ += blend * (downZ - centerZ);\n')],
 'h after': [('            h = CurWavePatchCamera->camPos.y - CurrentWaterLevel;\n'
              '            blend = 0.0f;\n'
              '            t = h / -dir.y;\n',
              '            blend = 0.0f;\n'
              '            t = (h = CurWavePatchCamera->camPos.y - CurrentWaterLevel) / -dir.y;\n')],
 'x only (old)': [('        verts[col].z = patch->projCenterZ + vz * scale;\n',
                   '        verts[col].z = patch->projCenterZ + vz * scale;\n'
                   '        DEBUG_PRINT("first vertex x %f\\n", verts[col].x);\n')],
 'xyz': [('        verts[col].z = patch->projCenterZ + vz * scale;\n',
          '        verts[col].z = patch->projCenterZ + vz * scale;\n'
          '        DEBUG_PRINT("first vertex %f %f %f\\n", verts[col].x, verts[col].y, verts[col].z);\n')],
 'xz': [('        verts[col].z = patch->projCenterZ + vz * scale;\n',
         '        verts[col].z = patch->projCenterZ + vz * scale;\n'
         '        DEBUG_PRINT("first vertex %f %f\\n", verts[col].x, verts[col].z);\n')],
 'row xz': [('        verts[col].z = patch->projCenterZ + vz * scale;\n',
             '        verts[col].z = patch->projCenterZ + vz * scale;\n'
             '        DEBUG_PRINT("row %d: %f %f\\n", row, verts[col].x, verts[col].z);\n')],
 'row span xz': [('        verts[col].z = patch->projCenterZ + vz * scale;\n',
                  '        verts[col].z = patch->projCenterZ + vz * scale;\n'
                  '        DEBUG_PRINT("row %d (%d-%d): %f %f\\n", row, start, end, verts[col].x, verts[col].z);\n')],
 'row span': [('        verts[col].z = patch->projCenterZ + vz * scale;\n',
               '        verts[col].z = patch->projCenterZ + vz * scale;\n'
               '        DEBUG_PRINT("row %d: %d-%d\\n", row, start, end);\n')],
 'scale': [('        verts[col].z = patch->projCenterZ + vz * scale;\n',
            '        verts[col].z = patch->projCenterZ + vz * scale;\n        DEBUG_PRINT("scale %f\\n", scale);\n')],
 'bounds after first': [('        patch->maxZ = GROW_MAX(patch->maxZ, vz);\n        for (col++',
                         '        patch->maxZ = GROW_MAX(patch->maxZ, vz);\n'
                         '        DEBUG_PRINT("%f %f %f %f\\n", patch->minX, patch->maxX, patch->minZ, patch->maxZ);\n'
                         '        for (col++')],
 'bounds per row': [('        patch->maxZ = GROW_MAX(patch->maxZ, vz);\n    }\n}\n',
                     '        patch->maxZ = GROW_MAX(patch->maxZ, vz);\n'
                     '        DEBUG_PRINT("row %d: %f %f %f %f\\n", row, patch->minX, patch->maxX, patch->minZ, '
                     'patch->maxZ);\n'
                     '    }\n'
                     '}\n')],
 'bounds at end': [('        patch->maxZ = GROW_MAX(patch->maxZ, vz);\n    }\n}\n',
                    '        patch->maxZ = GROW_MAX(patch->maxZ, vz);\n'
                    '    }\n'
                    '    DEBUG_PRINT("patch bounds %f %f %f %f\\n", patch->minX, patch->maxX, patch->minZ, '
                    'patch->maxZ);\n'
                    '}\n')],
 'x init from expr': [('        for (col++, x += 64; col < end; col++, x += 64) {',
                       '        for (x = startX + (col << 6) + 64, col++; col < end; col++, x += 64) {')],
 'x init from expr, col first': [('        for (col++, x += 64; col < end; col++, x += 64) {',
                                  '        for (col++, x = startX + ((col - 1) << 6) + 64; col < end; col++, x += 64) '
                                  '{')],
 'x init from start': [('        for (col++, x += 64; col < end; col++, x += 64) {',
                        '        for (col++, x = startX + (start << 6) + 64; col < end; col++, x += 64) {')],
 'x init start+1': [('        for (col++, x += 64; col < end; col++, x += 64) {',
                     '        for (col = start + 1, x = startX + (start << 6) + 64; col < end; col++, x += 64) {')],
 'no first x, init from expr': [('        x = startX + (col << 6);\n', ''),
                                ('        vx = x - patch->projCenterX;\n'
                                 '        vz = z - patch->projCenterZ;\n'
                                 '        scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
                                 '        verts[col].x',
                                 '        vx = startX + (col << 6) - patch->projCenterX;\n'
                                 '        vz = z - patch->projCenterZ;\n'
                                 '        scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
                                 '        verts[col].x'),
                                ('        for (col++, x += 64; col < end; col++, x += 64) {',
                                 '        for (x = startX + (col << 6) + 64, col++; col < end; col++, x += 64) {')],
 'no first x, init from start': [('        x = startX + (col << 6);\n', ''),
                                 ('        vx = x - patch->projCenterX;\n'
                                  '        vz = z - patch->projCenterZ;\n'
                                  '        scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
                                  '        verts[col].x',
                                  '        vx = startX + (start << 6) - patch->projCenterX;\n'
                                  '        vz = z - patch->projCenterZ;\n'
                                  '        scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
                                  '        verts[col].x'),
                                 ('        for (col++, x += 64; col < end; col++, x += 64) {',
                                  '        for (col++, x = startX + (start << 6) + 64; col < end; col++, x += 64) {')],
 'x+64 col+1 in for': [('        for (col++, x += 64; col < end; col++, x += 64) {',
                        '        for (col = col + 1, x = x + 64; col < end; col++, x += 64) {')]}

TRIED = {'col_after_vz': "2026-12-04: 182/48 against the source's 180/46; seeded from an earlier agent's scratch file",
 'colx_after_vz': "2026-12-04: 180/51 against the source's 180/46; seeded from an earlier agent's scratch file",
 'no_verts_local_v': "2026-12-04: 191/51 against the source's 180/46; seeded from an earlier agent's scratch file",
 'x_mul': "2026-12-04: 180/46 against the source's 180/46; seeded from an earlier agent's scratch file",
 'pad only': "2026-12-04: 307/166 against the source's 180/46; seeded from an earlier agent's scratch file",
 'dist after blend': "2026-12-04: 180/46 against the source's 180/46; seeded from an earlier agent's scratch file",
 'dist after tan': "2026-12-04: 197/46 against the source's 180/46; seeded from an earlier agent's scratch file",
 'dist last f': "2026-12-04: 180/46 against the source's 180/46; seeded from an earlier agent's scratch file",
 'z first': "2026-12-04: 182/48 against the source's 180/46; seeded from an earlier agent's scratch file",
 'x first inner': "2026-12-04: 180/50 against the source's 180/46; seeded from an earlier agent's scratch file",
 'x first init': "2026-12-04: 180/46 against the source's 180/46; seeded from an earlier agent's scratch file",
 'x first both': "2026-12-04: 180/50 against the source's 180/46; seeded from an earlier agent's scratch file",
 'h0 before blend': "2026-12-04: 180/46 against the source's 180/46; seeded from an earlier agent's scratch file",
 'blend0 first': "2026-12-04: 180/46 against the source's 180/46; seeded from an earlier agent's scratch file",
 'vx from verts[col]': "2026-12-04: 181/46 against the source's 180/46; seeded from an earlier agent's scratch file",
 'no v in first': "2026-12-04: 170/36 against the source's 180/46; seeded from an earlier agent's scratch file",
 'verts plus': "2026-12-04: 180/46 against the source's 180/46; seeded from an earlier agent's scratch file",
 'v plus': "2026-12-04: 180/46 against the source's 180/46; seeded from an earlier agent's scratch file",
 'x after verts': "2026-12-05: 158/36 against the source's 158/36",
 'verts first': "2026-12-04: 180/46 against the source's 180/46; seeded from an earlier agent's scratch file",
 'y after': "2026-12-04: 226/79 against the source's 180/46; seeded from an earlier agent's scratch file",
 'y between': "2026-12-04: 227/91 against the source's 180/46; seeded from an earlier agent's scratch file",
 'chain assign': "2026-12-04: 194/55 against the source's 180/46; seeded from an earlier agent's scratch file",
 'end width first': "2026-12-04: 180/46 against the source's 180/46; seeded from an earlier agent's scratch file",
 'end before col': "2026-12-04: 180/46 against the source's 180/46; seeded from an earlier agent's scratch file",
 'x from span': "2026-12-04: 180/46 against the source's 180/46; seeded from an earlier agent's scratch file",
 'v from span': "2026-12-04: 180/46 against the source's 180/46; seeded from an earlier agent's scratch file",
 'col++ separate': "2026-12-04: 180/46 against the source's 180/46; seeded from an earlier agent's scratch file",
 'while loop': "2026-12-04: 180/46 against the source's 180/46; seeded from an earlier agent's scratch file",
 'end-1 last': "2026-12-07: 107/2 against the source's 74/0; 2026-12-07 session after z from row",
 'start var': "2026-12-04: 181/46 against the source's 180/46; seeded from an earlier agent's scratch file",
 'start var2': "2026-12-04: 181/46 against the source's 180/46; seeded from an earlier agent's scratch file",
 'dy before dz': "2026-12-04: 175/46 against the source's 180/46; seeded from an earlier agent's scratch file",
 'z before sx': "2026-12-04: 182/50 against the source's 180/46; seeded from an earlier agent's scratch file",
 'both': "2026-12-04: 177/50 against the source's 180/46; seeded from an earlier agent's scratch file",
 'pad4': "2026-12-04: 293/166 against the source's 180/46; seeded from an earlier agent's scratch file",
 'pad16': "2026-12-04: 307/166 against the source's 180/46; seeded from an earlier agent's scratch file",
 'nopad': "2026-12-04: 290/180 against the source's 180/46; seeded from an earlier agent's scratch file",
 'x from start': "2026-12-05: 158/36 against the source's 158/36",
 'x before col': "2026-12-05: 158/36 against the source's 158/36",
 'verts first in row': "2026-12-05: 160/35 against the source's 158/36",
 'y store after x': "2026-12-05: 213/101 against the source's 158/36",
 'col start in loop init': "2026-12-05: 179/47 against the source's 158/36",
 'minmax first': "2026-12-06: 197/49 against the source's 150/21",
 'minmax before half': "2026-12-06: 197/37 against the source's 150/21",
 'x interleaved': "2026-12-06: 182/19 against the source's 150/21",
 'z in for init': "2026-12-06: 164/30 against the source's 150/21",
 'z_step_in_body': "2026-12-06: 151/23 against the source's 150/21",
 'z_init_in_for_step_body': "2026-12-06: 165/32 against the source's 150/21",
 'z_init_first_in_for': "2026-12-06: 164/30 against the source's 150/21",
 'while_row': "2026-12-06: 151/23 against the source's 150/21",
 'half_paren': "2026-12-06: 150/21 against the source's 150/21",
 'startX_s32cast': "2026-12-06: 150/21 against the source's 150/21",
 'dy_h': "2026-12-06: 201/34 against the source's 150/21",
 'dist_h': "2026-12-06: 201/34 against the source's 150/21",
 't_neg': "2026-12-06: 168/32 against the source's 150/21",
 't before blend': "2026-12-07: 82/0 against the source's 74/0; 2026-12-07 session after z from row",
 'blend *=': "2026-12-07: 74/0 against the source's 74/0; 2026-12-07 session after z from row",
 'neg cond': "2026-12-07: 81/6 against the source's 74/0; 2026-12-07 session after z from row",
 'center explicit': "2026-12-07: 74/0 against the source's 74/0; 2026-12-07 session after z from row",
 'blend0 after center': "2026-12-07: 74/0 against the source's 74/0; 2026-12-07 session after z from row",
 'fy': "2026-12-07: 74/0 against the source's 74/0; 2026-12-07 session after z from row",
 'fy t first': "2026-12-07: 82/0 against the source's 74/0; 2026-12-07 session after z from row",
 'fy top': "2026-12-07: 74/0 against the source's 74/0; 2026-12-07 session after z from row",
 'fy top t first': "2026-12-07: 82/0 against the source's 74/0; 2026-12-07 session after z from row",
 'dxdz': "2026-12-07: 82/0 against the source's 74/0; 2026-12-07 session after z from row",
 'no print': "2026-12-07: 84/15 against the source's 74/0; 2026-12-07 session after z from row",
 'no print v': "2026-12-07: 113/25 against the source's 74/0; 2026-12-07 session after z from row",
 'print v': "2026-12-07: 113/25 against the source's 74/0; 2026-12-07 session after z from row",
 'no print z first': "2026-12-07: 92/20 against the source's 74/0; 2026-12-07 session after z from row",
 'no print verts before x': "2026-12-07: 84/15 against the source's 74/0; 2026-12-07 session after z from row",
 'verts before x': "2026-12-07: 74/0 against the source's 74/0; 2026-12-07 session after z from row",
 'z before x': "2026-12-07: 74/0 against the source's 74/0; 2026-12-07 session after z from row",
 'z top': "2026-12-07: 83/4 against the source's 74/0; 2026-12-07 session after z from row",
 'z after verts': "2026-12-07: 74/0 against the source's 74/0; 2026-12-07 session after z from row",
 'no start var': "2026-12-07: 92/0 against the source's 74/0; 2026-12-07 session after z from row",
 'no start var b': "2026-12-07: 74/0 against the source's 74/0; 2026-12-07 session after z from row",
 'end width first (2)': "2026-12-07: 74/0 against the source's 74/0; 2026-12-07 session after z from row",
 'col before end': "2026-12-07: 74/0 against the source's 74/0; 2026-12-07 session after z from row",
 'start+1 init': "2026-12-07: 74/0 against the source's 74/0; 2026-12-07 session after z from row",
 'verts first in row (2)': "2026-12-07: 86/13 against the source's 74/0; 2026-12-07 session after z from row",
 'width var': "2026-12-07: 91/22 against the source's 74/0; 2026-12-07 session after z from row",
 'span ptr': "2026-12-07: 91/22 against the source's 74/0; 2026-12-07 session after z from row",
 'x+= top of body': "2026-12-07: 112/14 against the source's 74/0; 2026-12-07 session after z from row",
 'x+= after v': "2026-12-07: 112/14 against the source's 74/0; 2026-12-07 session after z from row",
 'x2 separate': "2026-12-07: 88/0 against the source's 74/0; 2026-12-07 session after z from row",
 'v++': "2026-12-07: 78/4 against the source's 74/0; 2026-12-07 session after z from row",
 'v++ b': "2026-12-07: 74/0 against the source's 74/0; 2026-12-07 session after z from row",
 'v++ c': "2026-12-07: 74/0 against the source's 74/0; 2026-12-07 session after z from row",
 'v++ d': "2026-12-07: 132/25 against the source's 74/0; 2026-12-07 session after z from row",
 'div farStart': "2026-12-07: 74/0 against the source's 74/0; 2026-12-07 session after z from row",
 'div farStart near': "2026-12-07: 74/0 against the source's 74/0; 2026-12-07 session after z from row",
 'div farStart far': "2026-12-07: 74/0 against the source's 74/0; 2026-12-07 session after z from row",
 'lbl order': "2026-12-07: 74/0 against the source's 74/0; 2026-12-07 session after z from row",
 'dir-fwd xz before': "2026-12-07: 82/0 against the source's 74/0",
 'dir-fwd zx after': "2026-12-07: 82/0 against the source's 74/0",
 'h after': "2026-12-07: 70/0 against the source's 74/0; fakematch",
 'x only (old)': "2026-12-07: 74/0 against the source's 84/15; fakematch",
 'xyz': "2026-12-07: 74/0 against the source's 84/15; fakematch",
 'xz': "2026-12-07: 74/0 against the source's 84/15; fakematch",
 'row xz': "2026-12-07: 74/0 against the source's 84/15; fakematch",
 'row span xz': "2026-12-07: 74/0 against the source's 84/15; fakematch",
 'row span': "2026-12-07: 84/15 against the source's 84/15; fakematch",
 'scale': "2026-12-07: 84/15 against the source's 84/15; fakematch",
 'bounds after first': "2026-12-07: 84/15 against the source's 84/15; fakematch",
 'bounds per row': "2026-12-07: 84/15 against the source's 84/15; fakematch",
 'bounds at end': "2026-12-07: 84/15 against the source's 84/15; fakematch",
 'x init from expr': "2026-12-07: 84/15 against the source's 84/15",
 'x init from expr, col first': "2026-12-07: 128/25 against the source's 84/15",
 'x init from start': "2026-12-07: 84/15 against the source's 84/15",
 'x init start+1': "2026-12-07: 96/26 against the source's 84/15",
 'no first x, init from expr': "2026-12-07: 84/15 against the source's 84/15",
 'no first x, init from start': "2026-12-07: 84/15 against the source's 84/15",
 'x+64 col+1 in for': "2026-12-07: 84/15 against the source's 84/15"}
