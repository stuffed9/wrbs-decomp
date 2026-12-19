# Spellings tried on wrCollision:CheckCollisionWithBreakables, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'def2': [('    BreakableDefinition* def;\n', ''),
          ('    Breakable* breakable;\n', '    Breakable* breakable;\n    BreakableDefinition* def;\n')],
 'dxfirst': [('    f32 dx;\n    f32 dy;\n    f32 dz;\n', ''),
             ('    f32 x;\n', '    f32 dx;\n    f32 dy;\n    f32 dz;\n    f32 x;\n')],
 'pxfirst': [('            dist = -dx * apex->vel.x - dy * apex->vel.y - dz * apex->vel.z;\n'
              '            px = pen * dx;\n'
              '            py = pen * dy;\n'
              '            pz = pen * dz;\n',
              '            px = pen * dx;\n'
              '            py = pen * dy;\n'
              '            pz = pen * dz;\n'
              '            dist = -dx * apex->vel.x - dy * apex->vel.y - dz * apex->vel.z;\n')],
 'rr2step': [('            rr = (JETSKI_SPHERE_RADIUS + breakable->sphereRadius) * (JETSKI_SPHERE_RADIUS + '
              'breakable->sphereRadius);\n',
              '            rr = JETSKI_SPHERE_RADIUS + breakable->sphereRadius;\n            rr *= rr;\n')],
 'xyz_last': [('    f32 x;\n    f32 y;\n    f32 z;\n', ''),
              ('    Vec2 end1;\n', '    Vec2 end1;\n    f32 x;\n    f32 y;\n    f32 z;\n')],
 'k3 dist->dy': [('                    dist = dx * breakable->quat.x',
                  '                    dy = dx * breakable->quat.x'),
                 ('                    if (ABS(dist) > half)', '                    if (ABS(dy) > half)'),
                 ('                    front = dist > 0.0f', '                    front = dy > 0.0f')],
 'k3 impact->dist': [('                    if ((impact = -p->vel.x * ex - p->vel.z * ez) < 0.0f)',
                      '                    if ((dist = -p->vel.x * ex - p->vel.z * ez) < 0.0f)'),
                     ('                            impact *= def->unkC;',
                      '                            dist *= def->unkC;'),
                     ('                    jetSki->impactMagWithBreakables = impact;',
                      '                    jetSki->impactMagWithBreakables = dist;'),
                     ('                    p->vel.x += impact * ex;', '                    p->vel.x += dist * ex;'),
                     ('                    p->vel.z += impact * ez;', '                    p->vel.z += dist * ez;')],
 'k3 along->dist': [('                    along = dx * ex + dz * ez;', '                    dist = dx * ex + dz * ez;'),
                    ('                    if (along < 0.0f || along > half)',
                     '                    if (dist < 0.0f || dist > half)'),
                    ('                    px = along * ex;', '                    px = dist * ex;'),
                    ('                    pz = along * ez;', '                    pz = dist * ez;')],
 'k3 px->dx': [('                    px = along * ex;\n                    pz = along * ez;\n',
                '                    dx = along * ex;\n                    dz = along * ez;\n'),
               ('                        q->pos.x += px;\n                        q->pos.z += pz;\n',
                '                        q->pos.x += dx;\n                        q->pos.z += dz;\n')],
 'k3 half->rr': [('                    half = def->unk8;', '                    rr = def->unk8;'),
                 ('                    if (ABS(dist) > half)', '                    if (ABS(dist) > rr)'),
                 ('                    x = breakable->position.x + ex * half;',
                  '                    x = breakable->position.x + ex * rr;'),
                 ('                    z = breakable->position.z + ez * half;',
                  '                    z = breakable->position.z + ez * rr;'),
                 ('                    if (along < 0.0f || along > half)',
                  '                    if (along < 0.0f || along > rr)')],
 'k3 xz via px': [('                    x = breakable->position.x + ex * half;\n'
                   '                    z = breakable->position.z + ez * half;\n'
                   '                    dx = x - p->pos.x;\n'
                   '                    dz = z - p->pos.z;\n',
                   '                    px = breakable->position.x + ex * half;\n'
                   '                    pz = breakable->position.z + ez * half;\n'
                   '                    dx = px - p->pos.x;\n'
                   '                    dz = pz - p->pos.z;\n'
                   '                    x = px;\n'
                   '                    z = pz;\n')],
 'k2 dist->impact sqrt': [('            dist = sqrtf(dist);\n            inv = 1.0f / dist;\n',
                           '            impact = sqrtf(dist);\n            inv = 1.0f / impact;\n'),
                          ('            pen = (JETSKI_SPHERE_RADIUS + breakable->sphereRadius) - dist;',
                           '            pen = (JETSKI_SPHERE_RADIUS + breakable->sphereRadius) - impact;')],
 'k2 inv->rr': [('            inv = 1.0f / dist;\n'
                 '            dx *= inv;\n'
                 '            dy *= inv;\n'
                 '            dz *= inv;\n',
                 '            rr = 1.0f / dist;\n'
                 '            dx *= rr;\n'
                 '            dy *= rr;\n'
                 '            dz *= rr;\n')],
 'k2 pen->rr': [('            pen = (JETSKI_SPHERE_RADIUS', '            rr = (JETSKI_SPHERE_RADIUS'),
                ('            px = pen * dx;\n            py = pen * dy;\n            pz = pen * dz;\n',
                 '            px = rr * dx;\n            py = rr * dy;\n            pz = rr * dz;\n')],
 'cpu dxdz': [('                ex = probe->pos.x - breakable->position.x;\n'
               '                ez = probe->pos.z - breakable->position.z;\n'
               '                if (ex * ex + ez * ez >',
               '                dx = probe->pos.x - breakable->position.x;\n'
               '                dz = probe->pos.z - breakable->position.z;\n'
               '                if (dx * dx + dz * dz >')],
 'k3 if front': [('                    front = dist > 0.0f ? 1 : 0;\n                    if (front) {',
                  '                    if (dist > 0.0f) {')],
 'absf only': [('void CheckCollisionWithBreakables(JetSki* jetSki, JetSkiCollisionProbes* probe) {',
                'static inline f32 AbsF(f32 x) {\n'
                '    if (x >= 0.0f) {\n'
                '        return x;\n'
                '    }\n'
                '    return -x;\n'
                '}\n'
                '\n'
                'void CheckCollisionWithBreakables(JetSki* jetSki, JetSkiCollisionProbes* probe) {'),
               ('if (ABS(breakable->position.y - probe->pos.y) >', 'if (AbsF(breakable->position.y - probe->pos.y) >'),
               ('if (ABS(dist) > half)', 'if (AbsF(dist) > half)'),
               ('if (ABS(dx * breakable->quat.z + dz * breakable->quat.w) >',
                'if (AbsF(dx * breakable->quat.z + dz * breakable->quat.w) >'),
               ('if (ABS(breakable->position.y - p->pos.y) >', 'if (AbsF(breakable->position.y - p->pos.y) >'),
               ('    f32 dx;\n    f32 dy;\n    f32 dz;\n', ''),
               ('    f32 x;\n', '    f32 dx;\n    f32 dy;\n    f32 dz;\n    f32 x;\n')],
 'def = NULL init': [('void CheckCollisionWithBreakables(JetSki* jetSki, JetSkiCollisionProbes* probe) {',
                      'static inline f32 AbsF(f32 x) {\n'
                      '    if (x >= 0.0f) {\n'
                      '        return x;\n'
                      '    }\n'
                      '    return -x;\n'
                      '}\n'
                      '\n'
                      'void CheckCollisionWithBreakables(JetSki* jetSki, JetSkiCollisionProbes* probe) {'),
                     ('if (ABS(breakable->position.y - probe->pos.y) >',
                      'if (AbsF(breakable->position.y - probe->pos.y) >'),
                     ('if (ABS(dist) > half)', 'if (AbsF(dist) > half)'),
                     ('if (ABS(dx * breakable->quat.z + dz * breakable->quat.w) >',
                      'if (AbsF(dx * breakable->quat.z + dz * breakable->quat.w) >'),
                     ('if (ABS(breakable->position.y - p->pos.y) >', 'if (AbsF(breakable->position.y - p->pos.y) >'),
                     ('    f32 dx;\n    f32 dy;\n    f32 dz;\n', ''),
                     ('    f32 x;\n', '    f32 dx;\n    f32 dy;\n    f32 dz;\n    f32 x;\n'),
                     ('    BreakableDefinition* def;\n', '    BreakableDefinition* def = NULL;\n')],
 'def = table before loop': [('void CheckCollisionWithBreakables(JetSki* jetSki, JetSkiCollisionProbes* probe) {',
                              'static inline f32 AbsF(f32 x) {\n'
                              '    if (x >= 0.0f) {\n'
                              '        return x;\n'
                              '    }\n'
                              '    return -x;\n'
                              '}\n'
                              '\n'
                              'void CheckCollisionWithBreakables(JetSki* jetSki, JetSkiCollisionProbes* probe) {'),
                             ('if (ABS(breakable->position.y - probe->pos.y) >',
                              'if (AbsF(breakable->position.y - probe->pos.y) >'),
                             ('if (ABS(dist) > half)', 'if (AbsF(dist) > half)'),
                             ('if (ABS(dx * breakable->quat.z + dz * breakable->quat.w) >',
                              'if (AbsF(dx * breakable->quat.z + dz * breakable->quat.w) >'),
                             ('if (ABS(breakable->position.y - p->pos.y) >',
                              'if (AbsF(breakable->position.y - p->pos.y) >'),
                             ('    f32 dx;\n    f32 dy;\n    f32 dz;\n', ''),
                             ('    f32 x;\n', '    f32 dx;\n    f32 dy;\n    f32 dz;\n    f32 x;\n'),
                             ('    right = probe->rightBottomPoint;\n',
                              '    right = probe->rightBottomPoint;\n    def = BreakableDefinitions;\n')],
 'def = table, += type': [('void CheckCollisionWithBreakables(JetSki* jetSki, JetSkiCollisionProbes* probe) {',
                           'static inline f32 AbsF(f32 x) {\n'
                           '    if (x >= 0.0f) {\n'
                           '        return x;\n'
                           '    }\n'
                           '    return -x;\n'
                           '}\n'
                           '\n'
                           'void CheckCollisionWithBreakables(JetSki* jetSki, JetSkiCollisionProbes* probe) {'),
                          ('if (ABS(breakable->position.y - probe->pos.y) >',
                           'if (AbsF(breakable->position.y - probe->pos.y) >'),
                          ('if (ABS(dist) > half)', 'if (AbsF(dist) > half)'),
                          ('if (ABS(dx * breakable->quat.z + dz * breakable->quat.w) >',
                           'if (AbsF(dx * breakable->quat.z + dz * breakable->quat.w) >'),
                          ('if (ABS(breakable->position.y - p->pos.y) >',
                           'if (AbsF(breakable->position.y - p->pos.y) >'),
                          ('    f32 dx;\n    f32 dy;\n    f32 dz;\n', ''),
                          ('    f32 x;\n', '    f32 dx;\n    f32 dy;\n    f32 dz;\n    f32 x;\n'),
                          ('        def = &BreakableDefinitions[type];\n',
                           '        def = BreakableDefinitions;\n        def += type;\n')],
 'def = table, = &def[type]': [('void CheckCollisionWithBreakables(JetSki* jetSki, JetSkiCollisionProbes* probe) {',
                                'static inline f32 AbsF(f32 x) {\n'
                                '    if (x >= 0.0f) {\n'
                                '        return x;\n'
                                '    }\n'
                                '    return -x;\n'
                                '}\n'
                                '\n'
                                'void CheckCollisionWithBreakables(JetSki* jetSki, JetSkiCollisionProbes* probe) {'),
                               ('if (ABS(breakable->position.y - probe->pos.y) >',
                                'if (AbsF(breakable->position.y - probe->pos.y) >'),
                               ('if (ABS(dist) > half)', 'if (AbsF(dist) > half)'),
                               ('if (ABS(dx * breakable->quat.z + dz * breakable->quat.w) >',
                                'if (AbsF(dx * breakable->quat.z + dz * breakable->quat.w) >'),
                               ('if (ABS(breakable->position.y - p->pos.y) >',
                                'if (AbsF(breakable->position.y - p->pos.y) >'),
                               ('    f32 dx;\n    f32 dy;\n    f32 dz;\n', ''),
                               ('    f32 x;\n', '    f32 dx;\n    f32 dy;\n    f32 dz;\n    f32 x;\n'),
                               ('        def = &BreakableDefinitions[type];\n',
                                '        def = BreakableDefinitions;\n        def = &def[type];\n')],
 'chained before loop': [('void CheckCollisionWithBreakables(JetSki* jetSki, JetSkiCollisionProbes* probe) {',
                          'static inline f32 AbsF(f32 x) {\n'
                          '    if (x >= 0.0f) {\n'
                          '        return x;\n'
                          '    }\n'
                          '    return -x;\n'
                          '}\n'
                          '\n'
                          'void CheckCollisionWithBreakables(JetSki* jetSki, JetSkiCollisionProbes* probe) {'),
                         ('if (ABS(breakable->position.y - probe->pos.y) >',
                          'if (AbsF(breakable->position.y - probe->pos.y) >'),
                         ('if (ABS(dist) > half)', 'if (AbsF(dist) > half)'),
                         ('if (ABS(dx * breakable->quat.z + dz * breakable->quat.w) >',
                          'if (AbsF(dx * breakable->quat.z + dz * breakable->quat.w) >'),
                         ('if (ABS(breakable->position.y - p->pos.y) >',
                          'if (AbsF(breakable->position.y - p->pos.y) >'),
                         ('    f32 dx;\n    f32 dy;\n    f32 dz;\n', ''),
                         ('    f32 x;\n', '    f32 dx;\n    f32 dy;\n    f32 dz;\n    f32 x;\n'),
                         ('    right = probe->rightBottomPoint;\n',
                          '    right = probe->rightBottomPoint;\n'
                          '    breakable = BreakableArray;\n'
                          '    def = BreakableDefinitions;\n')],
 'for init def': [('void CheckCollisionWithBreakables(JetSki* jetSki, JetSkiCollisionProbes* probe) {',
                   'static inline f32 AbsF(f32 x) {\n'
                   '    if (x >= 0.0f) {\n'
                   '        return x;\n'
                   '    }\n'
                   '    return -x;\n'
                   '}\n'
                   '\n'
                   'void CheckCollisionWithBreakables(JetSki* jetSki, JetSkiCollisionProbes* probe) {'),
                  ('if (ABS(breakable->position.y - probe->pos.y) >',
                   'if (AbsF(breakable->position.y - probe->pos.y) >'),
                  ('if (ABS(dist) > half)', 'if (AbsF(dist) > half)'),
                  ('if (ABS(dx * breakable->quat.z + dz * breakable->quat.w) >',
                   'if (AbsF(dx * breakable->quat.z + dz * breakable->quat.w) >'),
                  ('if (ABS(breakable->position.y - p->pos.y) >', 'if (AbsF(breakable->position.y - p->pos.y) >'),
                  ('    f32 dx;\n    f32 dy;\n    f32 dz;\n', ''),
                  ('    f32 x;\n', '    f32 dx;\n    f32 dy;\n    f32 dz;\n    f32 x;\n'),
                  ('    for (i = 0; i < NumBreakables; i++) {',
                   '    for (i = 0, def = BreakableDefinitions; i < NumBreakables; i++) {')],
 'def in kind tests': [('void CheckCollisionWithBreakables(JetSki* jetSki, JetSkiCollisionProbes* probe) {',
                        'static inline f32 AbsF(f32 x) {\n'
                        '    if (x >= 0.0f) {\n'
                        '        return x;\n'
                        '    }\n'
                        '    return -x;\n'
                        '}\n'
                        '\n'
                        'void CheckCollisionWithBreakables(JetSki* jetSki, JetSkiCollisionProbes* probe) {'),
                       ('if (ABS(breakable->position.y - probe->pos.y) >',
                        'if (AbsF(breakable->position.y - probe->pos.y) >'),
                       ('if (ABS(dist) > half)', 'if (AbsF(dist) > half)'),
                       ('if (ABS(dx * breakable->quat.z + dz * breakable->quat.w) >',
                        'if (AbsF(dx * breakable->quat.z + dz * breakable->quat.w) >'),
                       ('if (ABS(breakable->position.y - p->pos.y) >', 'if (AbsF(breakable->position.y - p->pos.y) >'),
                       ('    f32 dx;\n    f32 dy;\n    f32 dz;\n', ''),
                       ('    f32 x;\n', '    f32 dx;\n    f32 dy;\n    f32 dz;\n    f32 x;\n'),
                       ('        def = &BreakableDefinitions[type];\n', ''),
                       ('        if (breakable->field14_0x54 == 2) {',
                        '        if ((def = &BreakableDefinitions[type], breakable->field14_0x54 == 2)) {')],
 'defs local': [('void CheckCollisionWithBreakables(JetSki* jetSki, JetSkiCollisionProbes* probe) {',
                 'static inline f32 AbsF(f32 x) {\n'
                 '    if (x >= 0.0f) {\n'
                 '        return x;\n'
                 '    }\n'
                 '    return -x;\n'
                 '}\n'
                 '\n'
                 'void CheckCollisionWithBreakables(JetSki* jetSki, JetSkiCollisionProbes* probe) {'),
                ('if (ABS(breakable->position.y - probe->pos.y) >', 'if (AbsF(breakable->position.y - probe->pos.y) >'),
                ('if (ABS(dist) > half)', 'if (AbsF(dist) > half)'),
                ('if (ABS(dx * breakable->quat.z + dz * breakable->quat.w) >',
                 'if (AbsF(dx * breakable->quat.z + dz * breakable->quat.w) >'),
                ('if (ABS(breakable->position.y - p->pos.y) >', 'if (AbsF(breakable->position.y - p->pos.y) >'),
                ('    f32 dx;\n    f32 dy;\n    f32 dz;\n', ''),
                ('    f32 x;\n', '    f32 dx;\n    f32 dy;\n    f32 dz;\n    f32 x;\n'),
                ('    BreakableDefinition* def;\n', '    BreakableDefinition* def;\n    BreakableDefinition* defs;\n'),
                ('    right = probe->rightBottomPoint;\n',
                 '    right = probe->rightBottomPoint;\n    defs = BreakableDefinitions;\n'),
                ('        def = &BreakableDefinitions[type];\n', '        def = &defs[type];\n')],
 'defs local first': [('void CheckCollisionWithBreakables(JetSki* jetSki, JetSkiCollisionProbes* probe) {',
                       'static inline f32 AbsF(f32 x) {\n'
                       '    if (x >= 0.0f) {\n'
                       '        return x;\n'
                       '    }\n'
                       '    return -x;\n'
                       '}\n'
                       '\n'
                       'void CheckCollisionWithBreakables(JetSki* jetSki, JetSkiCollisionProbes* probe) {'),
                      ('if (ABS(breakable->position.y - probe->pos.y) >',
                       'if (AbsF(breakable->position.y - probe->pos.y) >'),
                      ('if (ABS(dist) > half)', 'if (AbsF(dist) > half)'),
                      ('if (ABS(dx * breakable->quat.z + dz * breakable->quat.w) >',
                       'if (AbsF(dx * breakable->quat.z + dz * breakable->quat.w) >'),
                      ('if (ABS(breakable->position.y - p->pos.y) >', 'if (AbsF(breakable->position.y - p->pos.y) >'),
                      ('    f32 dx;\n    f32 dy;\n    f32 dz;\n', ''),
                      ('    f32 x;\n', '    f32 dx;\n    f32 dy;\n    f32 dz;\n    f32 x;\n'),
                      ('    Breakable* breakable;\n', '    BreakableDefinition* defs;\n    Breakable* breakable;\n'),
                      ('    right = probe->rightBottomPoint;\n',
                       '    right = probe->rightBottomPoint;\n    defs = BreakableDefinitions;\n'),
                      ('        def = &BreakableDefinitions[type];\n', '        def = &defs[type];\n')],
 'defs init': [('void CheckCollisionWithBreakables(JetSki* jetSki, JetSkiCollisionProbes* probe) {',
                'static inline f32 AbsF(f32 x) {\n'
                '    if (x >= 0.0f) {\n'
                '        return x;\n'
                '    }\n'
                '    return -x;\n'
                '}\n'
                '\n'
                'void CheckCollisionWithBreakables(JetSki* jetSki, JetSkiCollisionProbes* probe) {'),
               ('if (ABS(breakable->position.y - probe->pos.y) >', 'if (AbsF(breakable->position.y - probe->pos.y) >'),
               ('if (ABS(dist) > half)', 'if (AbsF(dist) > half)'),
               ('if (ABS(dx * breakable->quat.z + dz * breakable->quat.w) >',
                'if (AbsF(dx * breakable->quat.z + dz * breakable->quat.w) >'),
               ('if (ABS(breakable->position.y - p->pos.y) >', 'if (AbsF(breakable->position.y - p->pos.y) >'),
               ('    f32 dx;\n    f32 dy;\n    f32 dz;\n', ''),
               ('    f32 x;\n', '    f32 dx;\n    f32 dy;\n    f32 dz;\n    f32 x;\n'),
               ('    Breakable* breakable;\n',
                '    BreakableDefinition* defs = BreakableDefinitions;\n    Breakable* breakable;\n'),
               ('        def = &BreakableDefinitions[type];\n', '        def = &defs[type];\n')],
 'absf': [('void CheckCollisionWithBreakables(JetSki* jetSki, JetSkiCollisionProbes* probe) {',
           'static inline f32 AbsF(f32 x) {\n'
           '    if (x >= 0.0f) {\n'
           '        return x;\n'
           '    }\n'
           '    return -x;\n'
           '}\n'
           '\n'
           'void CheckCollisionWithBreakables(JetSki* jetSki, JetSkiCollisionProbes* probe) {'),
          ('if (ABS(breakable->position.y - probe->pos.y) >', 'if (AbsF(breakable->position.y - probe->pos.y) >'),
          ('if (ABS(dist) > half)', 'if (AbsF(dist) > half)'),
          ('if (ABS(dx * breakable->quat.z + dz * breakable->quat.w) >',
           'if (AbsF(dx * breakable->quat.z + dz * breakable->quat.w) >'),
          ('if (ABS(breakable->position.y - p->pos.y) >', 'if (AbsF(breakable->position.y - p->pos.y) >'),
          ('if (ABS(y - breakable->position.y) > def->unk4)', 'if (AbsF(y - breakable->position.y) > def->unk4)'),
          ('    f32 dx;\n    f32 dy;\n    f32 dz;\n', ''),
          ('    f32 x;\n', '    f32 dx;\n    f32 dy;\n    f32 dz;\n    f32 x;\n')],
 'absf def2': [('void CheckCollisionWithBreakables(JetSki* jetSki, JetSkiCollisionProbes* probe) {',
                'static inline f32 AbsF(f32 x) {\n'
                '    if (x >= 0.0f) {\n'
                '        return x;\n'
                '    }\n'
                '    return -x;\n'
                '}\n'
                '\n'
                'void CheckCollisionWithBreakables(JetSki* jetSki, JetSkiCollisionProbes* probe) {'),
               ('if (ABS(breakable->position.y - probe->pos.y) >', 'if (AbsF(breakable->position.y - probe->pos.y) >'),
               ('if (ABS(dist) > half)', 'if (AbsF(dist) > half)'),
               ('if (ABS(dx * breakable->quat.z + dz * breakable->quat.w) >',
                'if (AbsF(dx * breakable->quat.z + dz * breakable->quat.w) >'),
               ('if (ABS(breakable->position.y - p->pos.y) >', 'if (AbsF(breakable->position.y - p->pos.y) >'),
               ('if (ABS(y - breakable->position.y) > def->unk4)', 'if (AbsF(y - breakable->position.y) > def->unk4)'),
               ('    f32 dx;\n    f32 dy;\n    f32 dz;\n', ''),
               ('    f32 x;\n', '    f32 dx;\n    f32 dy;\n    f32 dz;\n    f32 x;\n'),
               ('    BreakableDefinition* def;\n', ''),
               ('    Breakable* breakable;\n', '    Breakable* breakable;\n    BreakableDefinition* def;\n')]}

TRIED = {'def2': "2026-12-19: 71/0 against the source's 0/0",
 'dxfirst': "2026-12-19: 0/0 against the source's 0/0",
 'pxfirst': "2026-12-19: 0/0 against the source's 0/0",
 'rr2step': "2026-12-19: 0/0 against the source's 0/0",
 'xyz_last': "2026-12-19: 0/0 against the source's 0/0",
 'k3 dist->dy': "2026-12-19: 0/0 against the source's 0/0",
 'k3 impact->dist': "2026-12-19: 31/15 against the source's 0/0",
 'k3 along->dist': "2026-12-19: 0/0 against the source's 0/0",
 'k3 px->dx': "2026-12-19: 0/0 against the source's 0/0",
 'k3 half->rr': "2026-12-19: 27/15 against the source's 0/0",
 'k3 xz via px': "2026-12-19: 13/0 against the source's 0/0",
 'k2 dist->impact sqrt': "2026-12-19: 0/0 against the source's 0/0",
 'k2 inv->rr': "2026-12-19: 0/0 against the source's 0/0",
 'k2 pen->rr': "2026-12-19: 0/0 against the source's 0/0",
 'cpu dxdz': "2026-12-19: 113/2 against the source's 0/0",
 'k3 if front': "2026-12-19: 55/55 against the source's 0/0",
 'absf only': "2026-12-19: 0/0 against the source's 0/0",
 'def = NULL init': "2026-12-19: 0/0 against the source's 0/0",
 'def = table before loop': "2026-12-19: 0/0 against the source's 0/0",
 'def = table, += type': "2026-12-19: 0/0 against the source's 0/0",
 'def = table, = &def[type]': "2026-12-19: 0/0 against the source's 0/0",
 'chained before loop': "2026-12-19: 0/0 against the source's 0/0",
 'for init def': "2026-12-19: 0/0 against the source's 0/0",
 'def in kind tests': "2026-12-19: 0/0 against the source's 0/0",
 'defs local': "2026-12-19: 0/0 against the source's 0/0",
 'defs local first': "2026-12-19: 0/0 against the source's 0/0",
 'defs init': "2026-12-19: 0/0 against the source's 0/0",
 'absf': "2026-12-19: 0/0 against the source's 0/0",
 'absf def2': "2026-12-19: 71/0 against the source's 0/0"}
