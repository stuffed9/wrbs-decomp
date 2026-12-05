# Spellings tried on wrCollision:CheckCollisionWithBreakables, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'ex': [('                    dx = p->pos.x - breakable->position.x;\n'
         '                    dz = p->pos.z - breakable->position.z;\n'
         '                    dist = dx * breakable->quat.x + dz * breakable->quat.y;\n',
         '                    ex = p->pos.x - breakable->position.x;\n'
         '                    ez = p->pos.z - breakable->position.z;\n'
         '                    dist = ex * breakable->quat.x + ez * breakable->quat.y;\n')],
 'ex_swap': [('                    dx = p->pos.x - breakable->position.x;\n'
              '                    dz = p->pos.z - breakable->position.z;\n'
              '                    dist = dx * breakable->quat.x + dz * breakable->quat.y;\n',
              '                    ez = p->pos.x - breakable->position.x;\n'
              '                    ex = p->pos.z - breakable->position.z;\n'
              '                    dist = ez * breakable->quat.x + ex * breakable->quat.y;\n')],
 'mix': [('                    dx = p->pos.x - breakable->position.x;\n'
          '                    dz = p->pos.z - breakable->position.z;\n'
          '                    dist = dx * breakable->quat.x + dz * breakable->quat.y;\n',
          '                    ex = p->pos.x - breakable->position.x;\n'
          '                    dz = p->pos.z - breakable->position.z;\n'
          '                    dist = ex * breakable->quat.x + dz * breakable->quat.y;\n')],
 'mix2': [('                    dx = p->pos.x - breakable->position.x;\n'
           '                    dz = p->pos.z - breakable->position.z;\n'
           '                    dist = dx * breakable->quat.x + dz * breakable->quat.y;\n',
           '                    dx = p->pos.x - breakable->position.x;\n'
           '                    ez = p->pos.z - breakable->position.z;\n'
           '                    dist = dx * breakable->quat.x + ez * breakable->quat.y;\n')],
 'k4_xyz': [('            pen = (JETSKI_SPHERE_RADIUS + def->unk0) - dist;\n'
             '            px = pen * dx;\n'
             '            py = pen * dy;\n'
             '            pz = pen * dz;\n',
             '            pen = (JETSKI_SPHERE_RADIUS + def->unk0) - dist;\n'
             '            x = pen * dx;\n'
             '            y = pen * dy;\n'
             '            z = pen * dz;\n'),
            ('            apex->vel.x += px;\n'
             '            apex->vel.y += py;\n'
             '            apex->vel.z += pz;\n'
             '            left->vel.x += px;\n'
             '            left->vel.y += py;\n'
             '            left->vel.z += pz;\n'
             '            right->vel.x += px;\n'
             '            right->vel.y += py;\n'
             '            right->vel.z += pz;\n'
             '            TranslateHullPoints(px, py, pz, jetSki);\n'
             '            return;\n'
             '        }\n'
             '    }\n'
             '}\n',
             '            apex->vel.x += x;\n'
             '            apex->vel.y += y;\n'
             '            apex->vel.z += z;\n'
             '            left->vel.x += x;\n'
             '            left->vel.y += y;\n'
             '            left->vel.z += z;\n'
             '            right->vel.x += x;\n'
             '            right->vel.y += y;\n'
             '            right->vel.z += z;\n'
             '            TranslateHullPoints(x, y, z, jetSki);\n'
             '            return;\n'
             '        }\n'
             '    }\n'
             '}\n')]}

TRIED = {'ex': "2026-12-04: 19/0 against the source's 19/0; seeded from an earlier agent's scratch file",
 'ex_swap': "2026-12-04: 19/0 against the source's 19/0; seeded from an earlier agent's scratch file",
 'mix': "2026-12-04: 19/0 against the source's 19/0; seeded from an earlier agent's scratch file",
 'mix2': "2026-12-04: 19/0 against the source's 19/0; seeded from an earlier agent's scratch file",
 'k4_xyz': "2026-12-05: 29/0 against the source's 19/0"}
