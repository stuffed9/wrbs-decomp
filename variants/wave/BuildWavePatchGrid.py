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
                        '        for (col = col + 1, x = x + 64; col < end; col++, x += 64) {')],
 'down point before blend': [('                blend = (-CurWavePatchCamera->camForward.y - blendStart) / '
                              '(straightDown - blendStart);\n'
                              '                blend = blend * blend;\n'
                              '                t = h / -fwd.y;\n'
                              '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                              '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
                              '                t = h / -fwd.y;\n'
                              '                dx = camX + t * fwd.x;\n'
                              '                dz = camZ + t * fwd.z;\n'
                              '                blend = (-CurWavePatchCamera->camForward.y - blendStart) / '
                              '(straightDown - blendStart);\n'
                              '                blend = blend * blend;\n'
                              '                centerX += blend * (dx - centerX);\n'
                              '                centerZ += blend * (dz - centerZ);\n')],
 'fwd reads before blend': [('                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown '
                             '- blendStart);\n'
                             '                blend = blend * blend;\n'
                             '                t = h / -fwd.y;\n'
                             '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                             '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
                             '                t = h / -fwd.y;\n'
                             '                dx = t * fwd.x;\n'
                             '                dz = t * fwd.z;\n'
                             '                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown '
                             '- blendStart);\n'
                             '                blend = blend * blend;\n'
                             '                centerX += blend * ((camX + dx) - centerX);\n'
                             '                centerZ += blend * ((camZ + dz) - centerZ);\n')],
 'cam locals after normalize': [('            dx = CurWavePatchCamera->camPos.x - centerX;\n',
                                 '            dx = camX - centerX;\n'),
                                ('            dz = CurWavePatchCamera->camPos.z - centerZ;\n',
                                 '            dz = camZ - centerZ;\n')],
 'pos copy=0 h=0 targetfirst=0': [('    u8 _[24]; // TODO: unexplained frame space, like PAD_STACK\n',
                                   '    Vec pos;\n    Vec target;\n'),
                                  ('            f32 camX = CurWavePatchCamera->camPos.x;\n'
                                   '            f32 camZ = CurWavePatchCamera->camPos.z;\n'
                                   '\n',
                                   '            pos.x = CurWavePatchCamera->camPos.x;\n'
                                   '            pos.z = CurWavePatchCamera->camPos.z;\n'),
                                  ('            centerX = camX + t * dir.x;\n',
                                   '            centerX = pos.x + t * dir.x;\n'),
                                  ('            centerZ = camZ + t * dir.z;\n',
                                   '            centerZ = pos.z + t * dir.z;\n'),
                                  ('                blend = (-CurWavePatchCamera->camForward.y - blendStart) / '
                                   '(straightDown - blendStart);\n'
                                   '                blend = blend * blend;\n'
                                   '                t = h / -fwd.y;\n'
                                   '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                                   '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
                                   '                blend = (-CurWavePatchCamera->camForward.y - blendStart) / '
                                   '(straightDown - blendStart);\n'
                                   '                blend = blend * blend;\n'
                                   '                t = h / -fwd.y;\n'
                                   '                target.x = pos.x + t * fwd.x;\n'
                                   '                target.z = pos.z + t * fwd.z;\n'
                                   '                centerX += blend * (target.x - centerX);\n'
                                   '                centerZ += blend * (target.z - centerZ);\n')],
 'pos copy=0 h=0 targetfirst=1': [('    u8 _[24]; // TODO: unexplained frame space, like PAD_STACK\n',
                                   '    Vec pos;\n    Vec target;\n'),
                                  ('            f32 camX = CurWavePatchCamera->camPos.x;\n'
                                   '            f32 camZ = CurWavePatchCamera->camPos.z;\n'
                                   '\n',
                                   '            pos.x = CurWavePatchCamera->camPos.x;\n'
                                   '            pos.z = CurWavePatchCamera->camPos.z;\n'),
                                  ('            centerX = camX + t * dir.x;\n',
                                   '            centerX = pos.x + t * dir.x;\n'),
                                  ('            centerZ = camZ + t * dir.z;\n',
                                   '            centerZ = pos.z + t * dir.z;\n'),
                                  ('                blend = (-CurWavePatchCamera->camForward.y - blendStart) / '
                                   '(straightDown - blendStart);\n'
                                   '                blend = blend * blend;\n'
                                   '                t = h / -fwd.y;\n'
                                   '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                                   '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
                                   '                t = h / -fwd.y;\n'
                                   '                target.x = pos.x + t * fwd.x;\n'
                                   '                target.z = pos.z + t * fwd.z;\n'
                                   '                blend = (-CurWavePatchCamera->camForward.y - blendStart) / '
                                   '(straightDown - blendStart);\n'
                                   '                blend = blend * blend;\n'
                                   '                centerX += blend * (target.x - centerX);\n'
                                   '                centerZ += blend * (target.z - centerZ);\n')],
 'pos copy=1 h=0 targetfirst=0': [('    u8 _[24]; // TODO: unexplained frame space, like PAD_STACK\n',
                                   '    Vec pos;\n    Vec target;\n'),
                                  ('            f32 camX = CurWavePatchCamera->camPos.x;\n'
                                   '            f32 camZ = CurWavePatchCamera->camPos.z;\n'
                                   '\n',
                                   '            pos = CurWavePatchCamera->camPos;\n'),
                                  ('            centerX = camX + t * dir.x;\n',
                                   '            centerX = pos.x + t * dir.x;\n'),
                                  ('            centerZ = camZ + t * dir.z;\n',
                                   '            centerZ = pos.z + t * dir.z;\n'),
                                  ('                blend = (-CurWavePatchCamera->camForward.y - blendStart) / '
                                   '(straightDown - blendStart);\n'
                                   '                blend = blend * blend;\n'
                                   '                t = h / -fwd.y;\n'
                                   '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                                   '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
                                   '                blend = (-CurWavePatchCamera->camForward.y - blendStart) / '
                                   '(straightDown - blendStart);\n'
                                   '                blend = blend * blend;\n'
                                   '                t = h / -fwd.y;\n'
                                   '                target.x = pos.x + t * fwd.x;\n'
                                   '                target.z = pos.z + t * fwd.z;\n'
                                   '                centerX += blend * (target.x - centerX);\n'
                                   '                centerZ += blend * (target.z - centerZ);\n')],
 'pos copy=1 h=0 targetfirst=1': [('    u8 _[24]; // TODO: unexplained frame space, like PAD_STACK\n',
                                   '    Vec pos;\n    Vec target;\n'),
                                  ('            f32 camX = CurWavePatchCamera->camPos.x;\n'
                                   '            f32 camZ = CurWavePatchCamera->camPos.z;\n'
                                   '\n',
                                   '            pos = CurWavePatchCamera->camPos;\n'),
                                  ('            centerX = camX + t * dir.x;\n',
                                   '            centerX = pos.x + t * dir.x;\n'),
                                  ('            centerZ = camZ + t * dir.z;\n',
                                   '            centerZ = pos.z + t * dir.z;\n'),
                                  ('                blend = (-CurWavePatchCamera->camForward.y - blendStart) / '
                                   '(straightDown - blendStart);\n'
                                   '                blend = blend * blend;\n'
                                   '                t = h / -fwd.y;\n'
                                   '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                                   '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
                                   '                t = h / -fwd.y;\n'
                                   '                target.x = pos.x + t * fwd.x;\n'
                                   '                target.z = pos.z + t * fwd.z;\n'
                                   '                blend = (-CurWavePatchCamera->camForward.y - blendStart) / '
                                   '(straightDown - blendStart);\n'
                                   '                blend = blend * blend;\n'
                                   '                centerX += blend * (target.x - centerX);\n'
                                   '                centerZ += blend * (target.z - centerZ);\n')],
 'pos copy=1 h=1 targetfirst=0': [('    u8 _[24]; // TODO: unexplained frame space, like PAD_STACK\n',
                                   '    Vec pos;\n    Vec target;\n'),
                                  ('            f32 camX = CurWavePatchCamera->camPos.x;\n'
                                   '            f32 camZ = CurWavePatchCamera->camPos.z;\n'
                                   '\n',
                                   '            pos = CurWavePatchCamera->camPos;\n'),
                                  ('            h = CurWavePatchCamera->camPos.y - CurrentWaterLevel;\n',
                                   '            h = pos.y - CurrentWaterLevel;\n'),
                                  ('            centerX = camX + t * dir.x;\n',
                                   '            centerX = pos.x + t * dir.x;\n'),
                                  ('            centerZ = camZ + t * dir.z;\n',
                                   '            centerZ = pos.z + t * dir.z;\n'),
                                  ('                blend = (-CurWavePatchCamera->camForward.y - blendStart) / '
                                   '(straightDown - blendStart);\n'
                                   '                blend = blend * blend;\n'
                                   '                t = h / -fwd.y;\n'
                                   '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                                   '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
                                   '                blend = (-CurWavePatchCamera->camForward.y - blendStart) / '
                                   '(straightDown - blendStart);\n'
                                   '                blend = blend * blend;\n'
                                   '                t = h / -fwd.y;\n'
                                   '                target.x = pos.x + t * fwd.x;\n'
                                   '                target.z = pos.z + t * fwd.z;\n'
                                   '                centerX += blend * (target.x - centerX);\n'
                                   '                centerZ += blend * (target.z - centerZ);\n')],
 'pos copy=1 h=1 targetfirst=1': [('    u8 _[24]; // TODO: unexplained frame space, like PAD_STACK\n',
                                   '    Vec pos;\n    Vec target;\n'),
                                  ('            f32 camX = CurWavePatchCamera->camPos.x;\n'
                                   '            f32 camZ = CurWavePatchCamera->camPos.z;\n'
                                   '\n',
                                   '            pos = CurWavePatchCamera->camPos;\n'),
                                  ('            h = CurWavePatchCamera->camPos.y - CurrentWaterLevel;\n',
                                   '            h = pos.y - CurrentWaterLevel;\n'),
                                  ('            centerX = camX + t * dir.x;\n',
                                   '            centerX = pos.x + t * dir.x;\n'),
                                  ('            centerZ = camZ + t * dir.z;\n',
                                   '            centerZ = pos.z + t * dir.z;\n'),
                                  ('                blend = (-CurWavePatchCamera->camForward.y - blendStart) / '
                                   '(straightDown - blendStart);\n'
                                   '                blend = blend * blend;\n'
                                   '                t = h / -fwd.y;\n'
                                   '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                                   '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
                                   '                t = h / -fwd.y;\n'
                                   '                target.x = pos.x + t * fwd.x;\n'
                                   '                target.z = pos.z + t * fwd.z;\n'
                                   '                blend = (-CurWavePatchCamera->camForward.y - blendStart) / '
                                   '(straightDown - blendStart);\n'
                                   '                blend = blend * blend;\n'
                                   '                centerX += blend * (target.x - centerX);\n'
                                   '                centerZ += blend * (target.z - centerZ);\n')],
 'pos copy target y': [('    u8 _[24]; // TODO: unexplained frame space, like PAD_STACK\n',
                        '    Vec pos;\n    Vec target;\n'),
                       ('            f32 camX = CurWavePatchCamera->camPos.x;\n'
                        '            f32 camZ = CurWavePatchCamera->camPos.z;\n'
                        '\n',
                        '            pos = CurWavePatchCamera->camPos;\n'),
                       ('            h = CurWavePatchCamera->camPos.y - CurrentWaterLevel;\n',
                        '            h = pos.y - CurrentWaterLevel;\n'),
                       ('            centerX = camX + t * dir.x;\n', '            centerX = pos.x + t * dir.x;\n'),
                       ('            centerZ = camZ + t * dir.z;\n', '            centerZ = pos.z + t * dir.z;\n'),
                       ('                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown - '
                        'blendStart);\n'
                        '                blend = blend * blend;\n'
                        '                t = h / -fwd.y;\n'
                        '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                        '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
                        '                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown - '
                        'blendStart);\n'
                        '                blend = blend * blend;\n'
                        '                t = h / -fwd.y;\n'
                        '                target.x = pos.x + t * fwd.x;\n'
                        '                target.y = CurrentWaterLevel;\n'
                        '                target.z = pos.z + t * fwd.z;\n'
                        '                centerX += blend * (target.x - centerX);\n'
                        '                centerZ += blend * (target.z - centerZ);\n')],
 'target only, cam locals': [('    u8 _[24]; // TODO: unexplained frame space, like PAD_STACK\n',
                              '    Vec target;\n    u8 _[12];\n'),
                             ('                blend = (-CurWavePatchCamera->camForward.y - blendStart) / '
                              '(straightDown - blendStart);\n'
                              '                blend = blend * blend;\n'
                              '                t = h / -fwd.y;\n'
                              '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                              '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
                              '                blend = (-CurWavePatchCamera->camForward.y - blendStart) / '
                              '(straightDown - blendStart);\n'
                              '                blend = blend * blend;\n'
                              '                t = h / -fwd.y;\n'
                              '                target.x = camX + t * fwd.x;\n'
                              '                target.z = camZ + t * fwd.z;\n'
                              '                centerX += blend * (target.x - centerX);\n'
                              '                centerZ += blend * (target.z - centerZ);\n')],
 'target first only, cam locals': [('    u8 _[24]; // TODO: unexplained frame space, like PAD_STACK\n',
                                    '    Vec target;\n    u8 _[12];\n'),
                                   ('                blend = (-CurWavePatchCamera->camForward.y - blendStart) / '
                                    '(straightDown - blendStart);\n'
                                    '                blend = blend * blend;\n'
                                    '                t = h / -fwd.y;\n'
                                    '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                                    '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
                                    '                t = h / -fwd.y;\n'
                                    '                target.x = camX + t * fwd.x;\n'
                                    '                target.z = camZ + t * fwd.z;\n'
                                    '                blend = (-CurWavePatchCamera->camForward.y - blendStart) / '
                                    '(straightDown - blendStart);\n'
                                    '                blend = blend * blend;\n'
                                    '                centerX += blend * (target.x - centerX);\n'
                                    '                centerZ += blend * (target.z - centerZ);\n')],
 'camY too': [('            f32 camX = CurWavePatchCamera->camPos.x;\n'
               '            f32 camZ = CurWavePatchCamera->camPos.z;\n'
               '\n',
               '            f32 camX = CurWavePatchCamera->camPos.x;\n'
               '            f32 camY = CurWavePatchCamera->camPos.y;\n'
               '            f32 camZ = CurWavePatchCamera->camPos.z;\n'
               '\n'),
              ('            h = CurWavePatchCamera->camPos.y - CurrentWaterLevel;\n',
               '            h = camY - CurrentWaterLevel;\n')],
 'z then x': [('            f32 camX = CurWavePatchCamera->camPos.x;\n'
               '            f32 camZ = CurWavePatchCamera->camPos.z;\n'
               '\n',
               '            f32 camZ = CurWavePatchCamera->camPos.z;\n'
               '            f32 camX = CurWavePatchCamera->camPos.x;\n'
               '\n')],
 'place': [('// Centers the wave patch on the sea in front of the camera',
            '// fabricated\n'
            'static inline void PlaceWavePatchVertex(WavePatch* patch, Vec* v, s32 x, s32 z) {\n'
            '    s32 vx;\n'
            '    s32 vz;\n'
            '    f32 scale;\n'
            '\n'
            '    v->y = 0.0f;\n'
            '    vx = x - patch->projCenterX;\n'
            '    vz = z - patch->projCenterZ;\n'
            '    scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
            '    v->x = patch->projCenterX + vx * scale;\n'
            '    v->z = patch->projCenterZ + vz * scale;\n'
            '}\n'
            '\n'
            '// Centers the wave patch on the sea in front of the camera'),
           ('        verts[col].y = 0.0f;\n'
            '        vx = x - patch->projCenterX;\n'
            '        vz = z - patch->projCenterZ;\n'
            '        scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
            '        verts[col].x = patch->projCenterX + vx * scale;\n'
            '        verts[col].z = patch->projCenterZ + vz * scale;\n',
            '        PlaceWavePatchVertex(patch, &verts[col], x, z);\n'),
           ('            v = &verts[col];\n'
            '            v->y = 0.0f;\n'
            '            vx = x - patch->projCenterX;\n'
            '            vz = z - patch->projCenterZ;\n'
            '            scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
            '            v->x = patch->projCenterX + vx * scale;\n'
            '            v->z = patch->projCenterZ + vz * scale;\n',
            '            PlaceWavePatchVertex(patch, &verts[col], x, z);\n')],
 'place+bounds': [('// Centers the wave patch on the sea in front of the camera',
                   '// fabricated\n'
                   'static inline void PlaceWavePatchVertex(WavePatch* patch, Vec* v, s32 x, s32 z) {\n'
                   '    s32 vx;\n'
                   '    s32 vz;\n'
                   '    f32 scale;\n'
                   '\n'
                   '    v->y = 0.0f;\n'
                   '    vx = x - patch->projCenterX;\n'
                   '    vz = z - patch->projCenterZ;\n'
                   '    scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
                   '    v->x = patch->projCenterX + vx * scale;\n'
                   '    v->z = patch->projCenterZ + vz * scale;\n'
                   '}\n'
                   '\n'
                   '// Centers the wave patch on the sea in front of the camera'),
                  ('        verts[col].y = 0.0f;\n'
                   '        vx = x - patch->projCenterX;\n'
                   '        vz = z - patch->projCenterZ;\n'
                   '        scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
                   '        verts[col].x = patch->projCenterX + vx * scale;\n'
                   '        verts[col].z = patch->projCenterZ + vz * scale;\n',
                   '        PlaceWavePatchVertex(patch, &verts[col], x, z);\n'),
                  ('            v = &verts[col];\n'
                   '            v->y = 0.0f;\n'
                   '            vx = x - patch->projCenterX;\n'
                   '            vz = z - patch->projCenterZ;\n'
                   '            scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
                   '            v->x = patch->projCenterX + vx * scale;\n'
                   '            v->z = patch->projCenterZ + vz * scale;\n',
                   '            PlaceWavePatchVertex(patch, &verts[col], x, z);\n'),
                  ('// Centers the wave patch on the sea in front of the camera',
                   '// fabricated\n'
                   'static inline void GrowWavePatchBounds(WavePatch* patch, Vec* v) {\n'
                   '    s32 vx = v->x;\n'
                   '    s32 vz = v->z;\n'
                   '\n'
                   '    patch->minX = GROW_MIN(patch->minX, vx);\n'
                   '    patch->maxX = GROW_MAX(patch->maxX, vx);\n'
                   '    patch->minZ = GROW_MIN(patch->minZ, vz);\n'
                   '    patch->maxZ = GROW_MAX(patch->maxZ, vz);\n'
                   '}\n'
                   '\n'
                   '// Centers the wave patch on the sea in front of the camera'),
                  ('        vx = verts[col].x;\n'
                   '        vz = verts[col].z;\n'
                   '        patch->minX = GROW_MIN(patch->minX, vx);\n'
                   '        patch->maxX = GROW_MAX(patch->maxX, vx);\n'
                   '        patch->minZ = GROW_MIN(patch->minZ, vz);\n'
                   '        patch->maxZ = GROW_MAX(patch->maxZ, vz);\n',
                   '        GrowWavePatchBounds(patch, &verts[col]);\n'),
                  ('        v = &verts[col - 1];\n'
                   '        vx = v->x;\n'
                   '        vz = v->z;\n'
                   '        patch->minX = GROW_MIN(patch->minX, vx);\n'
                   '        patch->maxX = GROW_MAX(patch->maxX, vx);\n'
                   '        patch->minZ = GROW_MIN(patch->minZ, vz);\n'
                   '        patch->maxZ = GROW_MAX(patch->maxZ, vz);\n',
                   '        GrowWavePatchBounds(patch, &verts[col - 1]);\n')],
 'place no8': [('// Centers the wave patch on the sea in front of the camera',
                '// fabricated\n'
                'static inline void PlaceWavePatchVertex(WavePatch* patch, Vec* v, s32 x, s32 z) {\n'
                '    s32 vx;\n'
                '    s32 vz;\n'
                '    f32 scale;\n'
                '\n'
                '    v->y = 0.0f;\n'
                '    vx = x - patch->projCenterX;\n'
                '    vz = z - patch->projCenterZ;\n'
                '    scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
                '    v->x = patch->projCenterX + vx * scale;\n'
                '    v->z = patch->projCenterZ + vz * scale;\n'
                '}\n'
                '\n'
                '// Centers the wave patch on the sea in front of the camera'),
               ('        verts[col].y = 0.0f;\n'
                '        vx = x - patch->projCenterX;\n'
                '        vz = z - patch->projCenterZ;\n'
                '        scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
                '        verts[col].x = patch->projCenterX + vx * scale;\n'
                '        verts[col].z = patch->projCenterZ + vz * scale;\n',
                '        PlaceWavePatchVertex(patch, &verts[col], x, z);\n'),
               ('            v = &verts[col];\n'
                '            v->y = 0.0f;\n'
                '            vx = x - patch->projCenterX;\n'
                '            vz = z - patch->projCenterZ;\n'
                '            scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
                '            v->x = patch->projCenterX + vx * scale;\n'
                '            v->z = patch->projCenterZ + vz * scale;\n',
                '            PlaceWavePatchVertex(patch, &verts[col], x, z);\n'),
               ('        PAD_STACK(8);\n\n', '')],
 'place+bounds no8': [('// Centers the wave patch on the sea in front of the camera',
                       '// fabricated\n'
                       'static inline void PlaceWavePatchVertex(WavePatch* patch, Vec* v, s32 x, s32 z) {\n'
                       '    s32 vx;\n'
                       '    s32 vz;\n'
                       '    f32 scale;\n'
                       '\n'
                       '    v->y = 0.0f;\n'
                       '    vx = x - patch->projCenterX;\n'
                       '    vz = z - patch->projCenterZ;\n'
                       '    scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
                       '    v->x = patch->projCenterX + vx * scale;\n'
                       '    v->z = patch->projCenterZ + vz * scale;\n'
                       '}\n'
                       '\n'
                       '// Centers the wave patch on the sea in front of the camera'),
                      ('        verts[col].y = 0.0f;\n'
                       '        vx = x - patch->projCenterX;\n'
                       '        vz = z - patch->projCenterZ;\n'
                       '        scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
                       '        verts[col].x = patch->projCenterX + vx * scale;\n'
                       '        verts[col].z = patch->projCenterZ + vz * scale;\n',
                       '        PlaceWavePatchVertex(patch, &verts[col], x, z);\n'),
                      ('            v = &verts[col];\n'
                       '            v->y = 0.0f;\n'
                       '            vx = x - patch->projCenterX;\n'
                       '            vz = z - patch->projCenterZ;\n'
                       '            scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
                       '            v->x = patch->projCenterX + vx * scale;\n'
                       '            v->z = patch->projCenterZ + vz * scale;\n',
                       '            PlaceWavePatchVertex(patch, &verts[col], x, z);\n'),
                      ('// Centers the wave patch on the sea in front of the camera',
                       '// fabricated\n'
                       'static inline void GrowWavePatchBounds(WavePatch* patch, Vec* v) {\n'
                       '    s32 vx = v->x;\n'
                       '    s32 vz = v->z;\n'
                       '\n'
                       '    patch->minX = GROW_MIN(patch->minX, vx);\n'
                       '    patch->maxX = GROW_MAX(patch->maxX, vx);\n'
                       '    patch->minZ = GROW_MIN(patch->minZ, vz);\n'
                       '    patch->maxZ = GROW_MAX(patch->maxZ, vz);\n'
                       '}\n'
                       '\n'
                       '// Centers the wave patch on the sea in front of the camera'),
                      ('        vx = verts[col].x;\n'
                       '        vz = verts[col].z;\n'
                       '        patch->minX = GROW_MIN(patch->minX, vx);\n'
                       '        patch->maxX = GROW_MAX(patch->maxX, vx);\n'
                       '        patch->minZ = GROW_MIN(patch->minZ, vz);\n'
                       '        patch->maxZ = GROW_MAX(patch->maxZ, vz);\n',
                       '        GrowWavePatchBounds(patch, &verts[col]);\n'),
                      ('        v = &verts[col - 1];\n'
                       '        vx = v->x;\n'
                       '        vz = v->z;\n'
                       '        patch->minX = GROW_MIN(patch->minX, vx);\n'
                       '        patch->maxX = GROW_MAX(patch->maxX, vx);\n'
                       '        patch->minZ = GROW_MIN(patch->minZ, vz);\n'
                       '        patch->maxZ = GROW_MAX(patch->maxZ, vz);\n',
                       '        GrowWavePatchBounds(patch, &verts[col - 1]);\n'),
                      ('        PAD_STACK(8);\n\n', '')],
 'place no24': [('// Centers the wave patch on the sea in front of the camera',
                 '// fabricated\n'
                 'static inline void PlaceWavePatchVertex(WavePatch* patch, Vec* v, s32 x, s32 z) {\n'
                 '    s32 vx;\n'
                 '    s32 vz;\n'
                 '    f32 scale;\n'
                 '\n'
                 '    v->y = 0.0f;\n'
                 '    vx = x - patch->projCenterX;\n'
                 '    vz = z - patch->projCenterZ;\n'
                 '    scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
                 '    v->x = patch->projCenterX + vx * scale;\n'
                 '    v->z = patch->projCenterZ + vz * scale;\n'
                 '}\n'
                 '\n'
                 '// Centers the wave patch on the sea in front of the camera'),
                ('        verts[col].y = 0.0f;\n'
                 '        vx = x - patch->projCenterX;\n'
                 '        vz = z - patch->projCenterZ;\n'
                 '        scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
                 '        verts[col].x = patch->projCenterX + vx * scale;\n'
                 '        verts[col].z = patch->projCenterZ + vz * scale;\n',
                 '        PlaceWavePatchVertex(patch, &verts[col], x, z);\n'),
                ('            v = &verts[col];\n'
                 '            v->y = 0.0f;\n'
                 '            vx = x - patch->projCenterX;\n'
                 '            vz = z - patch->projCenterZ;\n'
                 '            scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
                 '            v->x = patch->projCenterX + vx * scale;\n'
                 '            v->z = patch->projCenterZ + vz * scale;\n',
                 '            PlaceWavePatchVertex(patch, &verts[col], x, z);\n'),
                ('    u8 _[24]; // TODO: unexplained frame space, like PAD_STACK\n', '')],
 'place+bounds no24': [('// Centers the wave patch on the sea in front of the camera',
                        '// fabricated\n'
                        'static inline void PlaceWavePatchVertex(WavePatch* patch, Vec* v, s32 x, s32 z) {\n'
                        '    s32 vx;\n'
                        '    s32 vz;\n'
                        '    f32 scale;\n'
                        '\n'
                        '    v->y = 0.0f;\n'
                        '    vx = x - patch->projCenterX;\n'
                        '    vz = z - patch->projCenterZ;\n'
                        '    scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
                        '    v->x = patch->projCenterX + vx * scale;\n'
                        '    v->z = patch->projCenterZ + vz * scale;\n'
                        '}\n'
                        '\n'
                        '// Centers the wave patch on the sea in front of the camera'),
                       ('        verts[col].y = 0.0f;\n'
                        '        vx = x - patch->projCenterX;\n'
                        '        vz = z - patch->projCenterZ;\n'
                        '        scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
                        '        verts[col].x = patch->projCenterX + vx * scale;\n'
                        '        verts[col].z = patch->projCenterZ + vz * scale;\n',
                        '        PlaceWavePatchVertex(patch, &verts[col], x, z);\n'),
                       ('            v = &verts[col];\n'
                        '            v->y = 0.0f;\n'
                        '            vx = x - patch->projCenterX;\n'
                        '            vz = z - patch->projCenterZ;\n'
                        '            scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
                        '            v->x = patch->projCenterX + vx * scale;\n'
                        '            v->z = patch->projCenterZ + vz * scale;\n',
                        '            PlaceWavePatchVertex(patch, &verts[col], x, z);\n'),
                       ('// Centers the wave patch on the sea in front of the camera',
                        '// fabricated\n'
                        'static inline void GrowWavePatchBounds(WavePatch* patch, Vec* v) {\n'
                        '    s32 vx = v->x;\n'
                        '    s32 vz = v->z;\n'
                        '\n'
                        '    patch->minX = GROW_MIN(patch->minX, vx);\n'
                        '    patch->maxX = GROW_MAX(patch->maxX, vx);\n'
                        '    patch->minZ = GROW_MIN(patch->minZ, vz);\n'
                        '    patch->maxZ = GROW_MAX(patch->maxZ, vz);\n'
                        '}\n'
                        '\n'
                        '// Centers the wave patch on the sea in front of the camera'),
                       ('        vx = verts[col].x;\n'
                        '        vz = verts[col].z;\n'
                        '        patch->minX = GROW_MIN(patch->minX, vx);\n'
                        '        patch->maxX = GROW_MAX(patch->maxX, vx);\n'
                        '        patch->minZ = GROW_MIN(patch->minZ, vz);\n'
                        '        patch->maxZ = GROW_MAX(patch->maxZ, vz);\n',
                        '        GrowWavePatchBounds(patch, &verts[col]);\n'),
                       ('        v = &verts[col - 1];\n'
                        '        vx = v->x;\n'
                        '        vz = v->z;\n'
                        '        patch->minX = GROW_MIN(patch->minX, vx);\n'
                        '        patch->maxX = GROW_MAX(patch->maxX, vx);\n'
                        '        patch->minZ = GROW_MIN(patch->minZ, vz);\n'
                        '        patch->maxZ = GROW_MAX(patch->maxZ, vz);\n',
                        '        GrowWavePatchBounds(patch, &verts[col - 1]);\n'),
                       ('    u8 _[24]; // TODO: unexplained frame space, like PAD_STACK\n', '')],
 'place nopads': [('// Centers the wave patch on the sea in front of the camera',
                   '// fabricated\n'
                   'static inline void PlaceWavePatchVertex(WavePatch* patch, Vec* v, s32 x, s32 z) {\n'
                   '    s32 vx;\n'
                   '    s32 vz;\n'
                   '    f32 scale;\n'
                   '\n'
                   '    v->y = 0.0f;\n'
                   '    vx = x - patch->projCenterX;\n'
                   '    vz = z - patch->projCenterZ;\n'
                   '    scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
                   '    v->x = patch->projCenterX + vx * scale;\n'
                   '    v->z = patch->projCenterZ + vz * scale;\n'
                   '}\n'
                   '\n'
                   '// Centers the wave patch on the sea in front of the camera'),
                  ('        verts[col].y = 0.0f;\n'
                   '        vx = x - patch->projCenterX;\n'
                   '        vz = z - patch->projCenterZ;\n'
                   '        scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
                   '        verts[col].x = patch->projCenterX + vx * scale;\n'
                   '        verts[col].z = patch->projCenterZ + vz * scale;\n',
                   '        PlaceWavePatchVertex(patch, &verts[col], x, z);\n'),
                  ('            v = &verts[col];\n'
                   '            v->y = 0.0f;\n'
                   '            vx = x - patch->projCenterX;\n'
                   '            vz = z - patch->projCenterZ;\n'
                   '            scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
                   '            v->x = patch->projCenterX + vx * scale;\n'
                   '            v->z = patch->projCenterZ + vz * scale;\n',
                   '            PlaceWavePatchVertex(patch, &verts[col], x, z);\n'),
                  ('        PAD_STACK(8);\n\n', ''),
                  ('    u8 _[24]; // TODO: unexplained frame space, like PAD_STACK\n', '')],
 'place+bounds nopads': [('// Centers the wave patch on the sea in front of the camera',
                          '// fabricated\n'
                          'static inline void PlaceWavePatchVertex(WavePatch* patch, Vec* v, s32 x, s32 z) {\n'
                          '    s32 vx;\n'
                          '    s32 vz;\n'
                          '    f32 scale;\n'
                          '\n'
                          '    v->y = 0.0f;\n'
                          '    vx = x - patch->projCenterX;\n'
                          '    vz = z - patch->projCenterZ;\n'
                          '    scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
                          '    v->x = patch->projCenterX + vx * scale;\n'
                          '    v->z = patch->projCenterZ + vz * scale;\n'
                          '}\n'
                          '\n'
                          '// Centers the wave patch on the sea in front of the camera'),
                         ('        verts[col].y = 0.0f;\n'
                          '        vx = x - patch->projCenterX;\n'
                          '        vz = z - patch->projCenterZ;\n'
                          '        scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
                          '        verts[col].x = patch->projCenterX + vx * scale;\n'
                          '        verts[col].z = patch->projCenterZ + vz * scale;\n',
                          '        PlaceWavePatchVertex(patch, &verts[col], x, z);\n'),
                         ('            v = &verts[col];\n'
                          '            v->y = 0.0f;\n'
                          '            vx = x - patch->projCenterX;\n'
                          '            vz = z - patch->projCenterZ;\n'
                          '            scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
                          '            v->x = patch->projCenterX + vx * scale;\n'
                          '            v->z = patch->projCenterZ + vz * scale;\n',
                          '            PlaceWavePatchVertex(patch, &verts[col], x, z);\n'),
                         ('// Centers the wave patch on the sea in front of the camera',
                          '// fabricated\n'
                          'static inline void GrowWavePatchBounds(WavePatch* patch, Vec* v) {\n'
                          '    s32 vx = v->x;\n'
                          '    s32 vz = v->z;\n'
                          '\n'
                          '    patch->minX = GROW_MIN(patch->minX, vx);\n'
                          '    patch->maxX = GROW_MAX(patch->maxX, vx);\n'
                          '    patch->minZ = GROW_MIN(patch->minZ, vz);\n'
                          '    patch->maxZ = GROW_MAX(patch->maxZ, vz);\n'
                          '}\n'
                          '\n'
                          '// Centers the wave patch on the sea in front of the camera'),
                         ('        vx = verts[col].x;\n'
                          '        vz = verts[col].z;\n'
                          '        patch->minX = GROW_MIN(patch->minX, vx);\n'
                          '        patch->maxX = GROW_MAX(patch->maxX, vx);\n'
                          '        patch->minZ = GROW_MIN(patch->minZ, vz);\n'
                          '        patch->maxZ = GROW_MAX(patch->maxZ, vz);\n',
                          '        GrowWavePatchBounds(patch, &verts[col]);\n'),
                         ('        v = &verts[col - 1];\n'
                          '        vx = v->x;\n'
                          '        vz = v->z;\n'
                          '        patch->minX = GROW_MIN(patch->minX, vx);\n'
                          '        patch->maxX = GROW_MAX(patch->maxX, vx);\n'
                          '        patch->minZ = GROW_MIN(patch->minZ, vz);\n'
                          '        patch->maxZ = GROW_MAX(patch->maxZ, vz);\n',
                          '        GrowWavePatchBounds(patch, &verts[col - 1]);\n'),
                         ('        PAD_STACK(8);\n\n', ''),
                         ('    u8 _[24]; // TODO: unexplained frame space, like PAD_STACK\n', '')],
 'place pad12': [('// Centers the wave patch on the sea in front of the camera',
                  '// fabricated\n'
                  'static inline void PlaceWavePatchVertex(WavePatch* patch, Vec* v, s32 x, s32 z) {\n'
                  '    s32 vx;\n'
                  '    s32 vz;\n'
                  '    f32 scale;\n'
                  '\n'
                  '    v->y = 0.0f;\n'
                  '    vx = x - patch->projCenterX;\n'
                  '    vz = z - patch->projCenterZ;\n'
                  '    scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
                  '    v->x = patch->projCenterX + vx * scale;\n'
                  '    v->z = patch->projCenterZ + vz * scale;\n'
                  '}\n'
                  '\n'
                  '// Centers the wave patch on the sea in front of the camera'),
                 ('        verts[col].y = 0.0f;\n'
                  '        vx = x - patch->projCenterX;\n'
                  '        vz = z - patch->projCenterZ;\n'
                  '        scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
                  '        verts[col].x = patch->projCenterX + vx * scale;\n'
                  '        verts[col].z = patch->projCenterZ + vz * scale;\n',
                  '        PlaceWavePatchVertex(patch, &verts[col], x, z);\n'),
                 ('            v = &verts[col];\n'
                  '            v->y = 0.0f;\n'
                  '            vx = x - patch->projCenterX;\n'
                  '            vz = z - patch->projCenterZ;\n'
                  '            scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
                  '            v->x = patch->projCenterX + vx * scale;\n'
                  '            v->z = patch->projCenterZ + vz * scale;\n',
                  '            PlaceWavePatchVertex(patch, &verts[col], x, z);\n'),
                 ('    u8 _[24]; // TODO: unexplained frame space, like PAD_STACK\n', '    u8 _[12];\n')],
 'place+bounds pad12': [('// Centers the wave patch on the sea in front of the camera',
                         '// fabricated\n'
                         'static inline void PlaceWavePatchVertex(WavePatch* patch, Vec* v, s32 x, s32 z) {\n'
                         '    s32 vx;\n'
                         '    s32 vz;\n'
                         '    f32 scale;\n'
                         '\n'
                         '    v->y = 0.0f;\n'
                         '    vx = x - patch->projCenterX;\n'
                         '    vz = z - patch->projCenterZ;\n'
                         '    scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
                         '    v->x = patch->projCenterX + vx * scale;\n'
                         '    v->z = patch->projCenterZ + vz * scale;\n'
                         '}\n'
                         '\n'
                         '// Centers the wave patch on the sea in front of the camera'),
                        ('        verts[col].y = 0.0f;\n'
                         '        vx = x - patch->projCenterX;\n'
                         '        vz = z - patch->projCenterZ;\n'
                         '        scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
                         '        verts[col].x = patch->projCenterX + vx * scale;\n'
                         '        verts[col].z = patch->projCenterZ + vz * scale;\n',
                         '        PlaceWavePatchVertex(patch, &verts[col], x, z);\n'),
                        ('            v = &verts[col];\n'
                         '            v->y = 0.0f;\n'
                         '            vx = x - patch->projCenterX;\n'
                         '            vz = z - patch->projCenterZ;\n'
                         '            scale = WavePatchScaleNear + WavePatchScaleSlope * (vx * vx + vz * vz);\n'
                         '            v->x = patch->projCenterX + vx * scale;\n'
                         '            v->z = patch->projCenterZ + vz * scale;\n',
                         '            PlaceWavePatchVertex(patch, &verts[col], x, z);\n'),
                        ('// Centers the wave patch on the sea in front of the camera',
                         '// fabricated\n'
                         'static inline void GrowWavePatchBounds(WavePatch* patch, Vec* v) {\n'
                         '    s32 vx = v->x;\n'
                         '    s32 vz = v->z;\n'
                         '\n'
                         '    patch->minX = GROW_MIN(patch->minX, vx);\n'
                         '    patch->maxX = GROW_MAX(patch->maxX, vx);\n'
                         '    patch->minZ = GROW_MIN(patch->minZ, vz);\n'
                         '    patch->maxZ = GROW_MAX(patch->maxZ, vz);\n'
                         '}\n'
                         '\n'
                         '// Centers the wave patch on the sea in front of the camera'),
                        ('        vx = verts[col].x;\n'
                         '        vz = verts[col].z;\n'
                         '        patch->minX = GROW_MIN(patch->minX, vx);\n'
                         '        patch->maxX = GROW_MAX(patch->maxX, vx);\n'
                         '        patch->minZ = GROW_MIN(patch->minZ, vz);\n'
                         '        patch->maxZ = GROW_MAX(patch->maxZ, vz);\n',
                         '        GrowWavePatchBounds(patch, &verts[col]);\n'),
                        ('        v = &verts[col - 1];\n'
                         '        vx = v->x;\n'
                         '        vz = v->z;\n'
                         '        patch->minX = GROW_MIN(patch->minX, vx);\n'
                         '        patch->maxX = GROW_MAX(patch->maxX, vx);\n'
                         '        patch->minZ = GROW_MIN(patch->minZ, vz);\n'
                         '        patch->maxZ = GROW_MAX(patch->maxZ, vz);\n',
                         '        GrowWavePatchBounds(patch, &verts[col - 1]);\n'),
                        ('    u8 _[24]; // TODO: unexplained frame space, like PAD_STACK\n', '    u8 _[12];\n')],
 'blend inline t': [('                t = h / -fwd.y;\n'
                     '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                     '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
                     '                centerX += blend * ((camX + h / -fwd.y * fwd.x) - centerX);\n'
                     '                centerZ += blend * ((camZ + h / -fwd.y * fwd.z) - centerZ);\n')],
 'blend t after square': [('                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown - '
                           'blendStart);\n'
                           '                blend = blend * blend;\n'
                           '                t = h / -fwd.y;\n'
                           '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                           '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
                           '                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown - '
                           'blendStart);\n'
                           '                t = h / -fwd.y;\n'
                           '                blend = blend * blend;\n'
                           '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                           '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n')],
 'blend dx dz first': [('                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown - '
                        'blendStart);\n'
                        '                blend = blend * blend;\n'
                        '                t = h / -fwd.y;\n'
                        '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                        '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
                        '                t = h / -fwd.y;\n'
                        '                dx = (camX + t * fwd.x) - centerX;\n'
                        '                dz = (camZ + t * fwd.z) - centerZ;\n'
                        '                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown - '
                        'blendStart);\n'
                        '                blend = blend * blend;\n'
                        '                centerX += blend * dx;\n'
                        '                centerZ += blend * dz;\n')],
 'blend sq in use': [('                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown - '
                      'blendStart);\n'
                      '                blend = blend * blend;\n'
                      '                t = h / -fwd.y;\n'
                      '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                      '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
                      '                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown - '
                      'blendStart);\n'
                      '                t = h / -fwd.y;\n'
                      '                centerX += blend * blend * ((camX + t * fwd.x) - centerX);\n'
                      '                centerZ += blend * blend * ((camZ + t * fwd.z) - centerZ);\n'
                      '                blend = blend * blend;\n')],
 'blend fwd from cam': [('                t = h / -fwd.y;\n'
                         '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                         '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
                         '                t = h / -CurWavePatchCamera->camForward.y;\n'
                         '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                         '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n')],
 'blend lerp form': [('                t = h / -fwd.y;\n'
                      '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                      '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
                      '                t = h / -fwd.y;\n'
                      '                centerX = centerX + blend * ((camX + t * fwd.x) - centerX);\n'
                      '                centerZ = centerZ + blend * ((camZ + t * fwd.z) - centerZ);\n')],
 'blend mul right': [('                t = h / -fwd.y;\n'
                      '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                      '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
                      '                t = h / -fwd.y;\n'
                      '                centerX += ((camX + t * fwd.x) - centerX) * blend;\n'
                      '                centerZ += ((camZ + t * fwd.z) - centerZ) * blend;\n')],
 'blend t fwd first': [('                t = h / -fwd.y;\n'
                        '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                        '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
                        '                t = h / -fwd.y;\n'
                        '                centerX += blend * ((t * fwd.x + camX) - centerX);\n'
                        '                centerZ += blend * ((t * fwd.z + camZ) - centerZ);\n')],
 'blend dir reuse': [('                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown - '
                      'blendStart);\n'
                      '                blend = blend * blend;\n'
                      '                t = h / -fwd.y;\n'
                      '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                      '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
                      '                t = h / -fwd.y;\n'
                      '                dir.x = camX + t * fwd.x;\n'
                      '                dir.z = camZ + t * fwd.z;\n'
                      '                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown - '
                      'blendStart);\n'
                      '                blend = blend * blend;\n'
                      '                centerX += blend * (dir.x - centerX);\n'
                      '                centerZ += blend * (dir.z - centerZ);\n')],
 'blend dir reuse after': [('                t = h / -fwd.y;\n'
                            '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                            '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
                            '                t = h / -fwd.y;\n'
                            '                dir.x = camX + t * fwd.x;\n'
                            '                dir.z = camZ + t * fwd.z;\n'
                            '                centerX += blend * (dir.x - centerX);\n'
                            '                centerZ += blend * (dir.z - centerZ);\n')],
 'blend down vec': [('    u8 _[24];', '    Vec down;\n    u8 _[12];'),
                    ('                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown - '
                     'blendStart);\n'
                     '                blend = blend * blend;\n'
                     '                t = h / -fwd.y;\n'
                     '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                     '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
                     '                t = h / -fwd.y;\n'
                     '                down.x = camX + t * fwd.x;\n'
                     '                down.z = camZ + t * fwd.z;\n'
                     '                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown - '
                     'blendStart);\n'
                     '                blend = blend * blend;\n'
                     '                centerX += blend * (down.x - centerX);\n'
                     '                centerZ += blend * (down.z - centerZ);\n')],
 'target in fwd first': [('                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown - '
                          'blendStart);\n'
                          '                blend = blend * blend;\n'
                          '                t = h / -fwd.y;\n'
                          '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                          '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
                          '                t = h / -fwd.y;\n'
                          '                fwd.x = camX + t * fwd.x;\n'
                          '                fwd.z = camZ + t * fwd.z;\n'
                          '                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown - '
                          'blendStart);\n'
                          '                blend = blend * blend;\n'
                          '                centerX += blend * (fwd.x - centerX);\n'
                          '                centerZ += blend * (fwd.z - centerZ);\n')],
 'target in dir y too': [('                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown - '
                          'blendStart);\n'
                          '                blend = blend * blend;\n'
                          '                t = h / -fwd.y;\n'
                          '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                          '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
                          '                t = h / -fwd.y;\n'
                          '                dir.x = camX + t * fwd.x;\n'
                          '                dir.y = CurrentWaterLevel;\n'
                          '                dir.z = camZ + t * fwd.z;\n'
                          '                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown - '
                          'blendStart);\n'
                          '                blend = blend * blend;\n'
                          '                centerX += blend * (dir.x - centerX);\n'
                          '                centerZ += blend * (dir.z - centerZ);\n')],
 'd for t': [('                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown - '
              'blendStart);\n'
              '                blend = blend * blend;\n'
              '                t = h / -fwd.y;\n'
              '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
              '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
              '                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown - '
              'blendStart);\n'
              '                blend = blend * blend;\n'
              '                d = h / -fwd.y;\n'
              '                centerX += blend * ((camX + d * fwd.x) - centerX);\n'
              '                centerZ += blend * ((camZ + d * fwd.z) - centerZ);\n')],
 'd for t first': [('                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown - '
                    'blendStart);\n'
                    '                blend = blend * blend;\n'
                    '                t = h / -fwd.y;\n'
                    '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                    '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
                    '                d = h / -fwd.y;\n'
                    '                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown - '
                    'blendStart);\n'
                    '                blend = blend * blend;\n'
                    '                centerX += blend * ((camX + d * fwd.x) - centerX);\n'
                    '                centerZ += blend * ((camZ + d * fwd.z) - centerZ);\n')],
 'lerp 1-blend': [('                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown - '
                   'blendStart);\n'
                   '                blend = blend * blend;\n'
                   '                t = h / -fwd.y;\n'
                   '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                   '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
                   '                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown - '
                   'blendStart);\n'
                   '                blend = blend * blend;\n'
                   '                t = h / -fwd.y;\n'
                   '                centerX = (1.0f - blend) * centerX + blend * (camX + t * fwd.x);\n'
                   '                centerZ = (1.0f - blend) * centerZ + blend * (camZ + t * fwd.z);\n')],
 'blend from fwd.y': [('                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown - '
                       'blendStart);\n'
                       '                blend = blend * blend;\n'
                       '                t = h / -fwd.y;\n'
                       '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                       '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
                       '                blend = (-fwd.y - blendStart) / (straightDown - blendStart);\n'
                       '                blend = blend * blend;\n'
                       '                t = h / -fwd.y;\n'
                       '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                       '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n')],
 'no camX camZ': [('            f32 camX = CurWavePatchCamera->camPos.x;\n'
                   '            f32 camZ = CurWavePatchCamera->camPos.z;\n'
                   '\n',
                   ''),
                  ('centerX = camX + t * dir.x;', 'centerX = CurWavePatchCamera->camPos.x + t * dir.x;'),
                  ('centerZ = camZ + t * dir.z;', 'centerZ = CurWavePatchCamera->camPos.z + t * dir.z;'),
                  ('((camX + t * fwd.x) - centerX)', '((CurWavePatchCamera->camPos.x + t * fwd.x) - centerX)'),
                  ('((camZ + t * fwd.z) - centerZ)', '((CurWavePatchCamera->camPos.z + t * fwd.z) - centerZ)')],
 'cam pointer': [('            f32 camX = CurWavePatchCamera->camPos.x;\n'
                  '            f32 camZ = CurWavePatchCamera->camPos.z;\n'
                  '\n',
                  '            Camera* cam = CurWavePatchCamera;\n\n'),
                 ('centerX = camX + t * dir.x;', 'centerX = cam->camPos.x + t * dir.x;'),
                 ('centerZ = camZ + t * dir.z;', 'centerZ = cam->camPos.z + t * dir.z;'),
                 ('((camX + t * fwd.x) - centerX)', '((cam->camPos.x + t * fwd.x) - centerX)'),
                 ('((camZ + t * fwd.z) - centerZ)', '((cam->camPos.z + t * fwd.z) - centerZ)')],
 'nocam + t first': [('            f32 camX = CurWavePatchCamera->camPos.x;\n'
                      '            f32 camZ = CurWavePatchCamera->camPos.z;\n'
                      '\n',
                      ''),
                     ('centerX = camX + t * dir.x;', 'centerX = CurWavePatchCamera->camPos.x + t * dir.x;'),
                     ('centerZ = camZ + t * dir.z;', 'centerZ = CurWavePatchCamera->camPos.z + t * dir.z;'),
                     ('                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown - '
                      'blendStart);\n'
                      '                blend = blend * blend;\n'
                      '                t = h / -fwd.y;\n'
                      '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                      '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
                      '                t = h / -fwd.y;\n'
                      '                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown - '
                      'blendStart);\n'
                      '                blend = blend * blend;\n'
                      '                centerX += blend * ((CurWavePatchCamera->camPos.x + t * fwd.x) - centerX);\n'
                      '                centerZ += blend * ((CurWavePatchCamera->camPos.z + t * fwd.z) - centerZ);\n')],
 'nocam + target in dir first': [('            f32 camX = CurWavePatchCamera->camPos.x;\n'
                                  '            f32 camZ = CurWavePatchCamera->camPos.z;\n'
                                  '\n',
                                  ''),
                                 ('centerX = camX + t * dir.x;', 'centerX = CurWavePatchCamera->camPos.x + t * dir.x;'),
                                 ('centerZ = camZ + t * dir.z;', 'centerZ = CurWavePatchCamera->camPos.z + t * dir.z;'),
                                 ('                blend = (-CurWavePatchCamera->camForward.y - blendStart) / '
                                  '(straightDown - blendStart);\n'
                                  '                blend = blend * blend;\n'
                                  '                t = h / -fwd.y;\n'
                                  '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                                  '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
                                  '                t = h / -fwd.y;\n'
                                  '                dir.x = CurWavePatchCamera->camPos.x + t * fwd.x;\n'
                                  '                dir.z = CurWavePatchCamera->camPos.z + t * fwd.z;\n'
                                  '                blend = (-CurWavePatchCamera->camForward.y - blendStart) / '
                                  '(straightDown - blendStart);\n'
                                  '                blend = blend * blend;\n'
                                  '                centerX += blend * (dir.x - centerX);\n'
                                  '                centerZ += blend * (dir.z - centerZ);\n')],
 'nocam + target in dx dz first': [('            f32 camX = CurWavePatchCamera->camPos.x;\n'
                                    '            f32 camZ = CurWavePatchCamera->camPos.z;\n'
                                    '\n',
                                    ''),
                                   ('centerX = camX + t * dir.x;',
                                    'centerX = CurWavePatchCamera->camPos.x + t * dir.x;'),
                                   ('centerZ = camZ + t * dir.z;',
                                    'centerZ = CurWavePatchCamera->camPos.z + t * dir.z;'),
                                   ('                blend = (-CurWavePatchCamera->camForward.y - blendStart) / '
                                    '(straightDown - blendStart);\n'
                                    '                blend = blend * blend;\n'
                                    '                t = h / -fwd.y;\n'
                                    '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                                    '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
                                    '                t = h / -fwd.y;\n'
                                    '                dx = CurWavePatchCamera->camPos.x + t * fwd.x;\n'
                                    '                dz = CurWavePatchCamera->camPos.z + t * fwd.z;\n'
                                    '                blend = (-CurWavePatchCamera->camForward.y - blendStart) / '
                                    '(straightDown - blendStart);\n'
                                    '                blend = blend * blend;\n'
                                    '                centerX += blend * (dx - centerX);\n'
                                    '                centerZ += blend * (dz - centerZ);\n')],
 'nocam + target in fwd first': [('            f32 camX = CurWavePatchCamera->camPos.x;\n'
                                  '            f32 camZ = CurWavePatchCamera->camPos.z;\n'
                                  '\n',
                                  ''),
                                 ('centerX = camX + t * dir.x;', 'centerX = CurWavePatchCamera->camPos.x + t * dir.x;'),
                                 ('centerZ = camZ + t * dir.z;', 'centerZ = CurWavePatchCamera->camPos.z + t * dir.z;'),
                                 ('                blend = (-CurWavePatchCamera->camForward.y - blendStart) / '
                                  '(straightDown - blendStart);\n'
                                  '                blend = blend * blend;\n'
                                  '                t = h / -fwd.y;\n'
                                  '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                                  '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
                                  '                t = h / -fwd.y;\n'
                                  '                fwd.x = CurWavePatchCamera->camPos.x + t * fwd.x;\n'
                                  '                fwd.z = CurWavePatchCamera->camPos.z + t * fwd.z;\n'
                                  '                blend = (-CurWavePatchCamera->camForward.y - blendStart) / '
                                  '(straightDown - blendStart);\n'
                                  '                blend = blend * blend;\n'
                                  '                centerX += blend * (fwd.x - centerX);\n'
                                  '                centerZ += blend * (fwd.z - centerZ);\n')],
 'nocam + target in dir y too': [('            f32 camX = CurWavePatchCamera->camPos.x;\n'
                                  '            f32 camZ = CurWavePatchCamera->camPos.z;\n'
                                  '\n',
                                  ''),
                                 ('centerX = camX + t * dir.x;', 'centerX = CurWavePatchCamera->camPos.x + t * dir.x;'),
                                 ('centerZ = camZ + t * dir.z;', 'centerZ = CurWavePatchCamera->camPos.z + t * dir.z;'),
                                 ('                blend = (-CurWavePatchCamera->camForward.y - blendStart) / '
                                  '(straightDown - blendStart);\n'
                                  '                blend = blend * blend;\n'
                                  '                t = h / -fwd.y;\n'
                                  '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                                  '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
                                  '                t = h / -fwd.y;\n'
                                  '                dir.x = CurWavePatchCamera->camPos.x + t * fwd.x;\n'
                                  '                dir.y = CurrentWaterLevel;\n'
                                  '                dir.z = CurWavePatchCamera->camPos.z + t * fwd.z;\n'
                                  '                blend = (-CurWavePatchCamera->camForward.y - blendStart) / '
                                  '(straightDown - blendStart);\n'
                                  '                blend = blend * blend;\n'
                                  '                centerX += blend * (dir.x - centerX);\n'
                                  '                centerZ += blend * (dir.z - centerZ);\n')],
 'nocam + d for t': [('            f32 camX = CurWavePatchCamera->camPos.x;\n'
                      '            f32 camZ = CurWavePatchCamera->camPos.z;\n'
                      '\n',
                      ''),
                     ('centerX = camX + t * dir.x;', 'centerX = CurWavePatchCamera->camPos.x + t * dir.x;'),
                     ('centerZ = camZ + t * dir.z;', 'centerZ = CurWavePatchCamera->camPos.z + t * dir.z;'),
                     ('                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown - '
                      'blendStart);\n'
                      '                blend = blend * blend;\n'
                      '                t = h / -fwd.y;\n'
                      '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                      '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
                      '                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown - '
                      'blendStart);\n'
                      '                blend = blend * blend;\n'
                      '                d = h / -fwd.y;\n'
                      '                centerX += blend * ((CurWavePatchCamera->camPos.x + d * fwd.x) - centerX);\n'
                      '                centerZ += blend * ((CurWavePatchCamera->camPos.z + d * fwd.z) - centerZ);\n')],
 'nocam + d for t first': [('            f32 camX = CurWavePatchCamera->camPos.x;\n'
                            '            f32 camZ = CurWavePatchCamera->camPos.z;\n'
                            '\n',
                            ''),
                           ('centerX = camX + t * dir.x;', 'centerX = CurWavePatchCamera->camPos.x + t * dir.x;'),
                           ('centerZ = camZ + t * dir.z;', 'centerZ = CurWavePatchCamera->camPos.z + t * dir.z;'),
                           ('                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown '
                            '- blendStart);\n'
                            '                blend = blend * blend;\n'
                            '                t = h / -fwd.y;\n'
                            '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                            '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
                            '                d = h / -fwd.y;\n'
                            '                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown '
                            '- blendStart);\n'
                            '                blend = blend * blend;\n'
                            '                centerX += blend * ((CurWavePatchCamera->camPos.x + d * fwd.x) - '
                            'centerX);\n'
                            '                centerZ += blend * ((CurWavePatchCamera->camPos.z + d * fwd.z) - '
                            'centerZ);\n')],
 'nocam + lerp 1-blend': [('            f32 camX = CurWavePatchCamera->camPos.x;\n'
                           '            f32 camZ = CurWavePatchCamera->camPos.z;\n'
                           '\n',
                           ''),
                          ('centerX = camX + t * dir.x;', 'centerX = CurWavePatchCamera->camPos.x + t * dir.x;'),
                          ('centerZ = camZ + t * dir.z;', 'centerZ = CurWavePatchCamera->camPos.z + t * dir.z;'),
                          ('                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown - '
                           'blendStart);\n'
                           '                blend = blend * blend;\n'
                           '                t = h / -fwd.y;\n'
                           '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                           '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
                           '                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown - '
                           'blendStart);\n'
                           '                blend = blend * blend;\n'
                           '                t = h / -fwd.y;\n'
                           '                centerX = (1.0f - blend) * centerX + blend * (CurWavePatchCamera->camPos.x '
                           '+ t * fwd.x);\n'
                           '                centerZ = (1.0f - blend) * centerZ + blend * (CurWavePatchCamera->camPos.z '
                           '+ t * fwd.z);\n')],
 'nocam + blend from fwd.y': [('            f32 camX = CurWavePatchCamera->camPos.x;\n'
                               '            f32 camZ = CurWavePatchCamera->camPos.z;\n'
                               '\n',
                               ''),
                              ('centerX = camX + t * dir.x;', 'centerX = CurWavePatchCamera->camPos.x + t * dir.x;'),
                              ('centerZ = camZ + t * dir.z;', 'centerZ = CurWavePatchCamera->camPos.z + t * dir.z;'),
                              ('                blend = (-CurWavePatchCamera->camForward.y - blendStart) / '
                               '(straightDown - blendStart);\n'
                               '                blend = blend * blend;\n'
                               '                t = h / -fwd.y;\n'
                               '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                               '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
                               '                blend = (-fwd.y - blendStart) / (straightDown - blendStart);\n'
                               '                blend = blend * blend;\n'
                               '                t = h / -fwd.y;\n'
                               '                centerX += blend * ((CurWavePatchCamera->camPos.x + t * fwd.x) - '
                               'centerX);\n'
                               '                centerZ += blend * ((CurWavePatchCamera->camPos.z + t * fwd.z) - '
                               'centerZ);\n')],
 'nocam + t uses camForward': [('            f32 camX = CurWavePatchCamera->camPos.x;\n'
                                '            f32 camZ = CurWavePatchCamera->camPos.z;\n'
                                '\n',
                                ''),
                               ('centerX = camX + t * dir.x;', 'centerX = CurWavePatchCamera->camPos.x + t * dir.x;'),
                               ('centerZ = camZ + t * dir.z;', 'centerZ = CurWavePatchCamera->camPos.z + t * dir.z;'),
                               ('                blend = (-CurWavePatchCamera->camForward.y - blendStart) / '
                                '(straightDown - blendStart);\n'
                                '                blend = blend * blend;\n'
                                '                t = h / -fwd.y;\n'
                                '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                                '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
                                '                blend = (-CurWavePatchCamera->camForward.y - blendStart) / '
                                '(straightDown - blendStart);\n'
                                '                blend = blend * blend;\n'
                                '                t = h / -CurWavePatchCamera->camForward.y;\n'
                                '                centerX += blend * ((CurWavePatchCamera->camPos.x + t * fwd.x) - '
                                'centerX);\n'
                                '                centerZ += blend * ((CurWavePatchCamera->camPos.z + t * fwd.z) - '
                                'centerZ);\n')],
 'camptr + t first': [('            f32 camX = CurWavePatchCamera->camPos.x;\n'
                       '            f32 camZ = CurWavePatchCamera->camPos.z;\n'
                       '\n',
                       '            Camera* cam = CurWavePatchCamera;\n\n'),
                      ('centerX = camX + t * dir.x;', 'centerX = cam->camPos.x + t * dir.x;'),
                      ('centerZ = camZ + t * dir.z;', 'centerZ = cam->camPos.z + t * dir.z;'),
                      ('                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown - '
                       'blendStart);\n'
                       '                blend = blend * blend;\n'
                       '                t = h / -fwd.y;\n'
                       '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                       '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
                       '                t = h / -fwd.y;\n'
                       '                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown - '
                       'blendStart);\n'
                       '                blend = blend * blend;\n'
                       '                centerX += blend * ((cam->camPos.x + t * fwd.x) - centerX);\n'
                       '                centerZ += blend * ((cam->camPos.z + t * fwd.z) - centerZ);\n')],
 'camptr + target in dir first': [('            f32 camX = CurWavePatchCamera->camPos.x;\n'
                                   '            f32 camZ = CurWavePatchCamera->camPos.z;\n'
                                   '\n',
                                   '            Camera* cam = CurWavePatchCamera;\n\n'),
                                  ('centerX = camX + t * dir.x;', 'centerX = cam->camPos.x + t * dir.x;'),
                                  ('centerZ = camZ + t * dir.z;', 'centerZ = cam->camPos.z + t * dir.z;'),
                                  ('                blend = (-CurWavePatchCamera->camForward.y - blendStart) / '
                                   '(straightDown - blendStart);\n'
                                   '                blend = blend * blend;\n'
                                   '                t = h / -fwd.y;\n'
                                   '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                                   '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
                                   '                t = h / -fwd.y;\n'
                                   '                dir.x = cam->camPos.x + t * fwd.x;\n'
                                   '                dir.z = cam->camPos.z + t * fwd.z;\n'
                                   '                blend = (-CurWavePatchCamera->camForward.y - blendStart) / '
                                   '(straightDown - blendStart);\n'
                                   '                blend = blend * blend;\n'
                                   '                centerX += blend * (dir.x - centerX);\n'
                                   '                centerZ += blend * (dir.z - centerZ);\n')],
 'camptr + target in dx dz first': [('            f32 camX = CurWavePatchCamera->camPos.x;\n'
                                     '            f32 camZ = CurWavePatchCamera->camPos.z;\n'
                                     '\n',
                                     '            Camera* cam = CurWavePatchCamera;\n\n'),
                                    ('centerX = camX + t * dir.x;', 'centerX = cam->camPos.x + t * dir.x;'),
                                    ('centerZ = camZ + t * dir.z;', 'centerZ = cam->camPos.z + t * dir.z;'),
                                    ('                blend = (-CurWavePatchCamera->camForward.y - blendStart) / '
                                     '(straightDown - blendStart);\n'
                                     '                blend = blend * blend;\n'
                                     '                t = h / -fwd.y;\n'
                                     '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                                     '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
                                     '                t = h / -fwd.y;\n'
                                     '                dx = cam->camPos.x + t * fwd.x;\n'
                                     '                dz = cam->camPos.z + t * fwd.z;\n'
                                     '                blend = (-CurWavePatchCamera->camForward.y - blendStart) / '
                                     '(straightDown - blendStart);\n'
                                     '                blend = blend * blend;\n'
                                     '                centerX += blend * (dx - centerX);\n'
                                     '                centerZ += blend * (dz - centerZ);\n')],
 'camptr + target in fwd first': [('            f32 camX = CurWavePatchCamera->camPos.x;\n'
                                   '            f32 camZ = CurWavePatchCamera->camPos.z;\n'
                                   '\n',
                                   '            Camera* cam = CurWavePatchCamera;\n\n'),
                                  ('centerX = camX + t * dir.x;', 'centerX = cam->camPos.x + t * dir.x;'),
                                  ('centerZ = camZ + t * dir.z;', 'centerZ = cam->camPos.z + t * dir.z;'),
                                  ('                blend = (-CurWavePatchCamera->camForward.y - blendStart) / '
                                   '(straightDown - blendStart);\n'
                                   '                blend = blend * blend;\n'
                                   '                t = h / -fwd.y;\n'
                                   '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                                   '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
                                   '                t = h / -fwd.y;\n'
                                   '                fwd.x = cam->camPos.x + t * fwd.x;\n'
                                   '                fwd.z = cam->camPos.z + t * fwd.z;\n'
                                   '                blend = (-CurWavePatchCamera->camForward.y - blendStart) / '
                                   '(straightDown - blendStart);\n'
                                   '                blend = blend * blend;\n'
                                   '                centerX += blend * (fwd.x - centerX);\n'
                                   '                centerZ += blend * (fwd.z - centerZ);\n')],
 'camptr + target in dir y too': [('            f32 camX = CurWavePatchCamera->camPos.x;\n'
                                   '            f32 camZ = CurWavePatchCamera->camPos.z;\n'
                                   '\n',
                                   '            Camera* cam = CurWavePatchCamera;\n\n'),
                                  ('centerX = camX + t * dir.x;', 'centerX = cam->camPos.x + t * dir.x;'),
                                  ('centerZ = camZ + t * dir.z;', 'centerZ = cam->camPos.z + t * dir.z;'),
                                  ('                blend = (-CurWavePatchCamera->camForward.y - blendStart) / '
                                   '(straightDown - blendStart);\n'
                                   '                blend = blend * blend;\n'
                                   '                t = h / -fwd.y;\n'
                                   '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                                   '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
                                   '                t = h / -fwd.y;\n'
                                   '                dir.x = cam->camPos.x + t * fwd.x;\n'
                                   '                dir.y = CurrentWaterLevel;\n'
                                   '                dir.z = cam->camPos.z + t * fwd.z;\n'
                                   '                blend = (-CurWavePatchCamera->camForward.y - blendStart) / '
                                   '(straightDown - blendStart);\n'
                                   '                blend = blend * blend;\n'
                                   '                centerX += blend * (dir.x - centerX);\n'
                                   '                centerZ += blend * (dir.z - centerZ);\n')],
 'camptr + d for t': [('            f32 camX = CurWavePatchCamera->camPos.x;\n'
                       '            f32 camZ = CurWavePatchCamera->camPos.z;\n'
                       '\n',
                       '            Camera* cam = CurWavePatchCamera;\n\n'),
                      ('centerX = camX + t * dir.x;', 'centerX = cam->camPos.x + t * dir.x;'),
                      ('centerZ = camZ + t * dir.z;', 'centerZ = cam->camPos.z + t * dir.z;'),
                      ('                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown - '
                       'blendStart);\n'
                       '                blend = blend * blend;\n'
                       '                t = h / -fwd.y;\n'
                       '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                       '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
                       '                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown - '
                       'blendStart);\n'
                       '                blend = blend * blend;\n'
                       '                d = h / -fwd.y;\n'
                       '                centerX += blend * ((cam->camPos.x + d * fwd.x) - centerX);\n'
                       '                centerZ += blend * ((cam->camPos.z + d * fwd.z) - centerZ);\n')],
 'camptr + d for t first': [('            f32 camX = CurWavePatchCamera->camPos.x;\n'
                             '            f32 camZ = CurWavePatchCamera->camPos.z;\n'
                             '\n',
                             '            Camera* cam = CurWavePatchCamera;\n\n'),
                            ('centerX = camX + t * dir.x;', 'centerX = cam->camPos.x + t * dir.x;'),
                            ('centerZ = camZ + t * dir.z;', 'centerZ = cam->camPos.z + t * dir.z;'),
                            ('                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown '
                             '- blendStart);\n'
                             '                blend = blend * blend;\n'
                             '                t = h / -fwd.y;\n'
                             '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                             '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
                             '                d = h / -fwd.y;\n'
                             '                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown '
                             '- blendStart);\n'
                             '                blend = blend * blend;\n'
                             '                centerX += blend * ((cam->camPos.x + d * fwd.x) - centerX);\n'
                             '                centerZ += blend * ((cam->camPos.z + d * fwd.z) - centerZ);\n')],
 'camptr + lerp 1-blend': [('            f32 camX = CurWavePatchCamera->camPos.x;\n'
                            '            f32 camZ = CurWavePatchCamera->camPos.z;\n'
                            '\n',
                            '            Camera* cam = CurWavePatchCamera;\n\n'),
                           ('centerX = camX + t * dir.x;', 'centerX = cam->camPos.x + t * dir.x;'),
                           ('centerZ = camZ + t * dir.z;', 'centerZ = cam->camPos.z + t * dir.z;'),
                           ('                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown '
                            '- blendStart);\n'
                            '                blend = blend * blend;\n'
                            '                t = h / -fwd.y;\n'
                            '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                            '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
                            '                blend = (-CurWavePatchCamera->camForward.y - blendStart) / (straightDown '
                            '- blendStart);\n'
                            '                blend = blend * blend;\n'
                            '                t = h / -fwd.y;\n'
                            '                centerX = (1.0f - blend) * centerX + blend * (cam->camPos.x + t * '
                            'fwd.x);\n'
                            '                centerZ = (1.0f - blend) * centerZ + blend * (cam->camPos.z + t * '
                            'fwd.z);\n')],
 'camptr + blend from fwd.y': [('            f32 camX = CurWavePatchCamera->camPos.x;\n'
                                '            f32 camZ = CurWavePatchCamera->camPos.z;\n'
                                '\n',
                                '            Camera* cam = CurWavePatchCamera;\n\n'),
                               ('centerX = camX + t * dir.x;', 'centerX = cam->camPos.x + t * dir.x;'),
                               ('centerZ = camZ + t * dir.z;', 'centerZ = cam->camPos.z + t * dir.z;'),
                               ('                blend = (-CurWavePatchCamera->camForward.y - blendStart) / '
                                '(straightDown - blendStart);\n'
                                '                blend = blend * blend;\n'
                                '                t = h / -fwd.y;\n'
                                '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                                '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
                                '                blend = (-fwd.y - blendStart) / (straightDown - blendStart);\n'
                                '                blend = blend * blend;\n'
                                '                t = h / -fwd.y;\n'
                                '                centerX += blend * ((cam->camPos.x + t * fwd.x) - centerX);\n'
                                '                centerZ += blend * ((cam->camPos.z + t * fwd.z) - centerZ);\n')],
 'camptr + t uses camForward': [('            f32 camX = CurWavePatchCamera->camPos.x;\n'
                                 '            f32 camZ = CurWavePatchCamera->camPos.z;\n'
                                 '\n',
                                 '            Camera* cam = CurWavePatchCamera;\n\n'),
                                ('centerX = camX + t * dir.x;', 'centerX = cam->camPos.x + t * dir.x;'),
                                ('centerZ = camZ + t * dir.z;', 'centerZ = cam->camPos.z + t * dir.z;'),
                                ('                blend = (-CurWavePatchCamera->camForward.y - blendStart) / '
                                 '(straightDown - blendStart);\n'
                                 '                blend = blend * blend;\n'
                                 '                t = h / -fwd.y;\n'
                                 '                centerX += blend * ((camX + t * fwd.x) - centerX);\n'
                                 '                centerZ += blend * ((camZ + t * fwd.z) - centerZ);\n',
                                 '                blend = (-CurWavePatchCamera->camForward.y - blendStart) / '
                                 '(straightDown - blendStart);\n'
                                 '                blend = blend * blend;\n'
                                 '                t = h / -CurWavePatchCamera->camForward.y;\n'
                                 '                centerX += blend * ((cam->camPos.x + t * fwd.x) - centerX);\n'
                                 '                centerZ += blend * ((cam->camPos.z + t * fwd.z) - centerZ);\n')]}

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
 't before blend': "2026-12-07: 84/15 against the source's 76/15",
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
 'x+64 col+1 in for': "2026-12-07: 84/15 against the source's 84/15",
 'down point before blend': "2026-12-08: 19/0 against the source's 11/0",
 'fwd reads before blend': "2026-12-07: 84/15 against the source's 76/15",
 'cam locals after normalize': "2026-12-07: 154/44 against the source's 76/15",
 'pos copy=0 h=0 targetfirst=0': "2026-12-07: 210/159 against the source's 76/15",
 'pos copy=0 h=0 targetfirst=1': "2026-12-07: 218/159 against the source's 76/15",
 'pos copy=1 h=0 targetfirst=0': "2026-12-07: 235/177 against the source's 76/15",
 'pos copy=1 h=0 targetfirst=1': "2026-12-07: 248/177 against the source's 76/15",
 'pos copy=1 h=1 targetfirst=0': "2026-12-07: 235/177 against the source's 76/15",
 'pos copy=1 h=1 targetfirst=1': "2026-12-07: 248/177 against the source's 76/15",
 'pos copy target y': "2026-12-07: 255/178 against the source's 76/15",
 'target only, cam locals': "2026-12-07: 210/159 against the source's 76/15",
 'target first only, cam locals': "2026-12-07: 218/159 against the source's 76/15",
 'camY too': "2026-12-07: 113/54 against the source's 76/15",
 'z then x': "2026-12-07: 78/17 against the source's 76/15",
 'place': "2026-12-07: 134/35 against the source's 76/15",
 'place+bounds': "2026-12-07: 258/133 against the source's 76/15",
 'place no8': "2026-12-07: 244/162 against the source's 76/15",
 'place+bounds no8': "2026-12-07: 285/167 against the source's 76/15",
 'place no24': "2026-12-07: 213/134 against the source's 76/15",
 'place+bounds no24': "2026-12-07: 268/140 against the source's 76/15",
 'place nopads': "2026-12-07: 232/154 against the source's 76/15",
 'place+bounds nopads': "2026-12-07: 287/169 against the source's 76/15",
 'place pad12': "2026-12-07: 225/140 against the source's 76/15",
 'place+bounds pad12': "2026-12-07: 183/39 against the source's 76/15",
 'blend inline t': "2026-12-08: 76/15 against the source's 76/15",
 'blend t after square': "2026-12-08: 76/15 against the source's 76/15",
 'blend dx dz first': "2026-12-08: 84/15 against the source's 76/15",
 'blend sq in use': "2026-12-08: 80/16 against the source's 76/15",
 'blend fwd from cam': "2026-12-08: 94/21 against the source's 76/15",
 'blend lerp form': "2026-12-08: 76/15 against the source's 76/15",
 'blend mul right': "2026-12-08: 76/15 against the source's 76/15",
 'blend t fwd first': "2026-12-08: 76/15 against the source's 76/15",
 'blend dir reuse': "2026-12-08: 19/0 against the source's 11/0",
 'blend dir reuse after': "2026-12-08: 76/15 against the source's 76/15",
 'blend down vec': "2026-12-08: 218/159 against the source's 76/15",
 'target in fwd first': "2026-12-08: 40/20 against the source's 11/0",
 'target in dir y too': "2026-12-08: 19/0 against the source's 11/0",
 'd for t': "2026-12-08: 11/0 against the source's 11/0",
 'd for t first': "2026-12-08: 19/0 against the source's 11/0",
 'lerp 1-blend': "2026-12-08: 19/6 against the source's 11/0",
 'blend from fwd.y': "2026-12-08: 30/5 against the source's 11/0",
 'no camX camZ': "2026-12-08: 19/0 against the source's 11/0",
 'cam pointer': "2026-12-08: 22/0 against the source's 11/0",
 'nocam + t first': "2026-12-08: 27/0 against the source's 11/0",
 'nocam + target in dir first': "2026-12-08: 27/0 against the source's 11/0",
 'nocam + target in dx dz first': "2026-12-08: 27/0 against the source's 11/0",
 'nocam + target in fwd first': "2026-12-08: 42/22 against the source's 11/0",
 'nocam + target in dir y too': "2026-12-08: 27/0 against the source's 11/0",
 'nocam + d for t': "2026-12-08: 19/0 against the source's 11/0",
 'nocam + d for t first': "2026-12-08: 27/0 against the source's 11/0",
 'nocam + lerp 1-blend': "2026-12-08: 27/6 against the source's 11/0",
 'nocam + blend from fwd.y': "2026-12-08: 30/5 against the source's 11/0",
 'nocam + t uses camForward': "2026-12-08: 25/6 against the source's 11/0",
 'camptr + t first': "2026-12-08: 30/0 against the source's 11/0",
 'camptr + target in dir first': "2026-12-08: 30/0 against the source's 11/0",
 'camptr + target in dx dz first': "2026-12-08: 30/0 against the source's 11/0",
 'camptr + target in fwd first': "2026-12-08: 42/21 against the source's 11/0",
 'camptr + target in dir y too': "2026-12-08: 30/0 against the source's 11/0",
 'camptr + d for t': "2026-12-08: 22/0 against the source's 11/0",
 'camptr + d for t first': "2026-12-08: 30/0 against the source's 11/0",
 'camptr + lerp 1-blend': "2026-12-08: 30/6 against the source's 11/0",
 'camptr + blend from fwd.y': "2026-12-08: 35/5 against the source's 11/0",
 'camptr + t uses camForward': "2026-12-08: 32/6 against the source's 11/0"}
