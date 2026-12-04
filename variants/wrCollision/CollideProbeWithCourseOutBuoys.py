# Spellings tried on wrCollision:CollideProbeWithCourseOutBuoys, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'expr': [('        dist = dx * dx + dz * dz;\n'
           '        if (dist > JetSkiCourseOutBuoyCollisionDistSqr) {\n'
           '            continue;\n'
           '        }\n'
           '        dy = y - buoy->position.y;',
           '        if (dx * dx + dz * dz > JetSkiCourseOutBuoyCollisionDistSqr) {\n'
           '            continue;\n'
           '        }\n'
           '        dy = y - buoy->position.y;'),
          ('            dist = sqrtf(dist);\n            inv = 1.0f / dist;\n            dy = 0.0f;',
           '            dist = sqrtf(dx * dx + dz * dz);\n            inv = 1.0f / dist;\n            dy = 0.0f;'),
          ('            dist += dy * dy;\n            if (dist > JetSkiCourseOutBuoyCollisionDistSqr) {',
           '            dist = dx * dx + dz * dz + dy * dy;\n'
           '            if (dist > JetSkiCourseOutBuoyCollisionDistSqr) {')],
 'expr_keepdist_b': [('            dist = sqrtf(dist);\n            inv = 1.0f / dist;\n            dy = 0.0f;',
                      '            dist = sqrtf(dx * dx + dz * dz);\n'
                      '            inv = 1.0f / dist;\n'
                      '            dy = 0.0f;')],
 'courseout': [('        dist = dx * dx + dz * dz;\n        if (dist > JetSkiCourseOutBuoyCollisionDistSqr) {\n',
                '        if ((dist = dx * dx + dz * dz) > JetSkiCourseOutBuoyCollisionDistSqr) {\n')],
 'sph distSq': [('    HullPoint* right;\n    f32 dist;\n    f32 dx;\n    f32 dy;\n    f32 dz;\n    f32 inv;\n',
                 '    HullPoint* right;\n'
                 '    f32 dist;\n'
                 '    f32 distSq;\n'
                 '    f32 dx;\n'
                 '    f32 dy;\n'
                 '    f32 dz;\n'
                 '    f32 inv;\n'),
                ('            dist += dy * dy;\n'
                 '            if (dist > JetSkiCourseOutBuoyCollisionDistSqr) {\n'
                 '                continue;\n'
                 '            }\n'
                 '            dist = sqrtf(dist);\n',
                 '            distSq = dist + dy * dy;\n'
                 '            if (distSq > JetSkiCourseOutBuoyCollisionDistSqr) {\n'
                 '                continue;\n'
                 '            }\n'
                 '            dist = sqrtf(distSq);\n')],
 'sph distSq first': [('    HullPoint* right;\n    f32 dist;\n    f32 dx;\n    f32 dy;\n    f32 dz;\n    f32 inv;\n',
                       '    HullPoint* right;\n'
                       '    f32 distSq;\n'
                       '    f32 dist;\n'
                       '    f32 dx;\n'
                       '    f32 dy;\n'
                       '    f32 dz;\n'
                       '    f32 inv;\n'),
                      ('            dist += dy * dy;\n'
                       '            if (dist > JetSkiCourseOutBuoyCollisionDistSqr) {\n'
                       '                continue;\n'
                       '            }\n'
                       '            dist = sqrtf(dist);\n',
                       '            distSq = dist + dy * dy;\n'
                       '            if (distSq > JetSkiCourseOutBuoyCollisionDistSqr) {\n'
                       '                continue;\n'
                       '            }\n'
                       '            dist = sqrtf(distSq);\n')],
 'first named / sq4 named / sph named': [('            dist += dy * dy;\n'
                                          '            if (dist > JetSkiCourseOutBuoyCollisionDistSqr) {\n'
                                          '                continue;\n'
                                          '            }\n'
                                          '            dist = sqrtf(dist);\n',
                                          '            dist = dx * dx + dz * dz + dy * dy;\n'
                                          '            if (dist > JetSkiCourseOutBuoyCollisionDistSqr) {\n'
                                          '                continue;\n'
                                          '            }\n'
                                          '            dist = sqrtf(dist);\n')],
 'first named / sq4 named / sph expr': [('            dist += dy * dy;\n'
                                         '            if (dist > JetSkiCourseOutBuoyCollisionDistSqr) {\n'
                                         '                continue;\n'
                                         '            }\n'
                                         '            dist = sqrtf(dist);\n',
                                         '            if (dx * dx + dz * dz + dy * dy > '
                                         'JetSkiCourseOutBuoyCollisionDistSqr) {\n'
                                         '                continue;\n'
                                         '            }\n'
                                         '            dist = sqrtf(dx * dx + dz * dz + dy * dy);\n')],
 'first named / sq4 expr / sph named': [('            dist = sqrtf(dist);\n'
                                         '            inv = 1.0f / dist;\n'
                                         '            dy = 0.0f;\n',
                                         '            dist = sqrtf(dx * dx + dz * dz);\n'
                                         '            inv = 1.0f / dist;\n'
                                         '            dy = 0.0f;\n'),
                                        ('            dist += dy * dy;\n'
                                         '            if (dist > JetSkiCourseOutBuoyCollisionDistSqr) {\n'
                                         '                continue;\n'
                                         '            }\n'
                                         '            dist = sqrtf(dist);\n',
                                         '            dist = dx * dx + dz * dz + dy * dy;\n'
                                         '            if (dist > JetSkiCourseOutBuoyCollisionDistSqr) {\n'
                                         '                continue;\n'
                                         '            }\n'
                                         '            dist = sqrtf(dist);\n')],
 'first named / sq4 expr / sph expr': [('            dist = sqrtf(dist);\n'
                                        '            inv = 1.0f / dist;\n'
                                        '            dy = 0.0f;\n',
                                        '            dist = sqrtf(dx * dx + dz * dz);\n'
                                        '            inv = 1.0f / dist;\n'
                                        '            dy = 0.0f;\n'),
                                       ('            dist += dy * dy;\n'
                                        '            if (dist > JetSkiCourseOutBuoyCollisionDistSqr) {\n'
                                        '                continue;\n'
                                        '            }\n'
                                        '            dist = sqrtf(dist);\n',
                                        '            if (dx * dx + dz * dz + dy * dy > '
                                        'JetSkiCourseOutBuoyCollisionDistSqr) {\n'
                                        '                continue;\n'
                                        '            }\n'
                                        '            dist = sqrtf(dx * dx + dz * dz + dy * dy);\n')],
 'first expr / sq4 named / sph +=': [('        dist = dx * dx + dz * dz;\n'
                                      '        if (dist > JetSkiCourseOutBuoyCollisionDistSqr) {\n',
                                      '        if (dx * dx + dz * dz > JetSkiCourseOutBuoyCollisionDistSqr) {\n')],
 'first expr / sq4 named / sph named': [('        dist = dx * dx + dz * dz;\n'
                                         '        if (dist > JetSkiCourseOutBuoyCollisionDistSqr) {\n',
                                         '        if (dx * dx + dz * dz > JetSkiCourseOutBuoyCollisionDistSqr) {\n'),
                                        ('            dist += dy * dy;\n'
                                         '            if (dist > JetSkiCourseOutBuoyCollisionDistSqr) {\n'
                                         '                continue;\n'
                                         '            }\n'
                                         '            dist = sqrtf(dist);\n',
                                         '            dist = dx * dx + dz * dz + dy * dy;\n'
                                         '            if (dist > JetSkiCourseOutBuoyCollisionDistSqr) {\n'
                                         '                continue;\n'
                                         '            }\n'
                                         '            dist = sqrtf(dist);\n')],
 'first expr / sq4 named / sph expr': [('        dist = dx * dx + dz * dz;\n'
                                        '        if (dist > JetSkiCourseOutBuoyCollisionDistSqr) {\n',
                                        '        if (dx * dx + dz * dz > JetSkiCourseOutBuoyCollisionDistSqr) {\n'),
                                       ('            dist += dy * dy;\n'
                                        '            if (dist > JetSkiCourseOutBuoyCollisionDistSqr) {\n'
                                        '                continue;\n'
                                        '            }\n'
                                        '            dist = sqrtf(dist);\n',
                                        '            if (dx * dx + dz * dz + dy * dy > '
                                        'JetSkiCourseOutBuoyCollisionDistSqr) {\n'
                                        '                continue;\n'
                                        '            }\n'
                                        '            dist = sqrtf(dx * dx + dz * dz + dy * dy);\n')],
 'first expr / sq4 expr / sph +=': [('        dist = dx * dx + dz * dz;\n'
                                     '        if (dist > JetSkiCourseOutBuoyCollisionDistSqr) {\n',
                                     '        if (dx * dx + dz * dz > JetSkiCourseOutBuoyCollisionDistSqr) {\n'),
                                    ('            dist = sqrtf(dist);\n'
                                     '            inv = 1.0f / dist;\n'
                                     '            dy = 0.0f;\n',
                                     '            dist = sqrtf(dx * dx + dz * dz);\n'
                                     '            inv = 1.0f / dist;\n'
                                     '            dy = 0.0f;\n')],
 'first expr / sq4 expr / sph expr': [('        dist = dx * dx + dz * dz;\n'
                                       '        if (dist > JetSkiCourseOutBuoyCollisionDistSqr) {\n',
                                       '        if (dx * dx + dz * dz > JetSkiCourseOutBuoyCollisionDistSqr) {\n'),
                                      ('            dist = sqrtf(dist);\n'
                                       '            inv = 1.0f / dist;\n'
                                       '            dy = 0.0f;\n',
                                       '            dist = sqrtf(dx * dx + dz * dz);\n'
                                       '            inv = 1.0f / dist;\n'
                                       '            dy = 0.0f;\n'),
                                      ('            dist += dy * dy;\n'
                                       '            if (dist > JetSkiCourseOutBuoyCollisionDistSqr) {\n'
                                       '                continue;\n'
                                       '            }\n'
                                       '            dist = sqrtf(dist);\n',
                                       '            if (dx * dx + dz * dz + dy * dy > '
                                       'JetSkiCourseOutBuoyCollisionDistSqr) {\n'
                                       '                continue;\n'
                                       '            }\n'
                                       '            dist = sqrtf(dx * dx + dz * dz + dy * dy);\n')],
 'A pen->dist': [('            pen = (JETSKI_SPHERE_RADIUS + CourseOutBuoyRadius) - dist;\n        } else {\n',
                  '            dist = (JETSKI_SPHERE_RADIUS + CourseOutBuoyRadius) - dist;\n        } else {\n'),
                 ('            pen = (JETSKI_SPHERE_RADIUS + CourseOutBuoyRadius) - dist;\n            dz *= inv;\n',
                  '            dist = (JETSKI_SPHERE_RADIUS + CourseOutBuoyRadius) - dist;\n            dz *= inv;\n'),
                 ('        px = pen * dx;\n        py = pen * dy;\n        pz = pen * dz;\n',
                  '        px = dist * dx;\n        py = dist * dy;\n        pz = dist * dz;\n')],
 'B impact': [('        dist = -dx * apex->vel.x - dy * apex->vel.y - dz * apex->vel.z;\n'
               '        if (dist > jetSki->impactMagWithCourseOutBuoys) {\n'
               '            jetSki->impactMagWithCourseOutBuoys = dist;\n',
               '        impact = -dx * apex->vel.x - dy * apex->vel.y - dz * apex->vel.z;\n'
               '        if (impact > jetSki->impactMagWithCourseOutBuoys) {\n'
               '            jetSki->impactMagWithCourseOutBuoys = impact;\n'),
              ('    f32 inv;\n    f32 pen;\n    f32 px;\n    f32 py;\n    f32 pz;\n    f32 x = probe->pos.x;\n',
               '    f32 inv;\n'
               '    f32 pen;\n'
               '    f32 px;\n'
               '    f32 py;\n'
               '    f32 pz;\n'
               '    f32 impact;\n'
               '    f32 x = probe->pos.x;\n')],
 'D': [('        dist = -dx * apex->vel.x - dy * apex->vel.y - dz * apex->vel.z;\n'
        '        if (dist > jetSki->impactMagWithCourseOutBuoys) {\n'
        '            jetSki->impactMagWithCourseOutBuoys = dist;\n',
        '        if (-dx * apex->vel.x - dy * apex->vel.y - dz * apex->vel.z > jetSki->impactMagWithCourseOutBuoys) {\n'
        '            jetSki->impactMagWithCourseOutBuoys = -dx * apex->vel.x - dy * apex->vel.y - dz * '
        'apex->vel.z;\n')],
 'impact in pen': [('        dist = -dx * apex->vel.x - dy * apex->vel.y - dz * apex->vel.z;\n'
                    '        if (dist > jetSki->impactMagWithCourseOutBuoys) {\n'
                    '            jetSki->impactMagWithCourseOutBuoys = dist;\n',
                    '        pen = -dx * apex->vel.x - dy * apex->vel.y - dz * apex->vel.z;\n'
                    '        if (pen > jetSki->impactMagWithCourseOutBuoys) {\n'
                    '            jetSki->impactMagWithCourseOutBuoys = pen;\n')],
 'impact in inv': [('        dist = -dx * apex->vel.x - dy * apex->vel.y - dz * apex->vel.z;\n'
                    '        if (dist > jetSki->impactMagWithCourseOutBuoys) {\n'
                    '            jetSki->impactMagWithCourseOutBuoys = dist;\n',
                    '        inv = -dx * apex->vel.x - dy * apex->vel.y - dz * apex->vel.z;\n'
                    '        if (inv > jetSki->impactMagWithCourseOutBuoys) {\n'
                    '            jetSki->impactMagWithCourseOutBuoys = inv;\n')],
 'sum2_plain': [('            dist += dy * dy;\n            if (dist > JetSkiCourseOutBuoyCollisionDistSqr) {',
                 '            dist = dist + dy * dy;\n            if (dist > JetSkiCourseOutBuoyCollisionDistSqr) {')],
 'sum_two_steps': [('        dist = dx * dx + dz * dz;\n        if (dist > JetSkiCourseOutBuoyCollisionDistSqr) {',
                    '        dist = dx * dx;\n'
                    '        dist += dz * dz;\n'
                    '        if (dist > JetSkiCourseOutBuoyCollisionDistSqr) {')],
 'sum_two_steps_dz': [('        dist = dx * dx + dz * dz;\n        if (dist > JetSkiCourseOutBuoyCollisionDistSqr) {',
                       '        dist = dz * dz;\n'
                       '        dist += dx * dx;\n'
                       '        if (dist > JetSkiCourseOutBuoyCollisionDistSqr) {')]}

TRIED = {'expr': "2026-12-04: 76/10 against the source's 30/16; seeded from an earlier agent's scratch file",
 'expr_keepdist_b': "2026-12-04: 75/9 against the source's 30/16; seeded from an earlier agent's scratch file",
 'courseout': "2026-12-04: 30/16 against the source's 30/16; seeded from an earlier agent's scratch file",
 'sph distSq': "2026-12-04: 84/18 against the source's 30/16; seeded from an earlier agent's scratch file",
 'sph distSq first': "2026-12-04: 84/18 against the source's 30/16; seeded from an earlier agent's scratch file",
 'first named / sq4 named / sph named': "2026-12-04: 80/14 against the source's 30/16; seeded from an earlier agent's "
                                        'scratch file',
 'first named / sq4 named / sph expr': "2026-12-04: 80/14 against the source's 30/16; seeded from an earlier agent's "
                                       'scratch file',
 'first named / sq4 expr / sph named': "2026-12-04: 76/10 against the source's 30/16; seeded from an earlier agent's "
                                       'scratch file',
 'first named / sq4 expr / sph expr': "2026-12-04: 66/0 against the source's 30/16; seeded from an earlier agent's "
                                      'scratch file',
 'first expr / sq4 named / sph +=': "2026-12-04: 44/16 against the source's 30/16; seeded from an earlier agent's "
                                    'scratch file',
 'first expr / sq4 named / sph named': "2026-12-04: 50/16 against the source's 30/16; seeded from an earlier agent's "
                                       'scratch file',
 'first expr / sq4 named / sph expr': "2026-12-04: 79/13 against the source's 30/16; seeded from an earlier agent's "
                                      'scratch file',
 'first expr / sq4 expr / sph +=': "2026-12-04: 75/9 against the source's 30/16; seeded from an earlier agent's "
                                   'scratch file',
 'first expr / sq4 expr / sph expr': "2026-12-04: 66/0 against the source's 30/16; seeded from an earlier agent's "
                                     'scratch file',
 'A pen->dist': "2026-12-04: 33/19 against the source's 30/16; seeded from an earlier agent's scratch file",
 'B impact': "2026-12-04: 30/16 against the source's 30/16; seeded from an earlier agent's scratch file",
 'D': "2026-12-04: 30/16 against the source's 30/16; seeded from an earlier agent's scratch file",
 'impact in pen': "2026-12-04: 30/16 against the source's 30/16; seeded from an earlier agent's scratch file",
 'impact in inv': "2026-12-04: 30/16 against the source's 30/16; seeded from an earlier agent's scratch file",
 'sum2_plain': "2026-12-04: 30/16 against the source's 30/16; sum as product then +=; sum2 without += (IR keeps sum "
               'and sum2 one web either way)',
 'sum_two_steps': "2026-12-04: 33/16 against the source's 30/16; sum as product then +=; sum2 without += (IR keeps sum "
                  'and sum2 one web either way)',
 'sum_two_steps_dz': "2026-12-04: 31/16 against the source's 30/16; sum as product then +=; sum2 without += (IR keeps "
                     'sum and sum2 one web either way)'}
