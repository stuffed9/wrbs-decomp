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
           '                    dist = dx * breakable->quat.x + ez * breakable->quat.y;\n')]}

TRIED = {'ex': "2026-12-04: 19/0 against the source's 19/0; seeded from an earlier agent's scratch file",
 'ex_swap': "2026-12-04: 19/0 against the source's 19/0; seeded from an earlier agent's scratch file",
 'mix': "2026-12-04: 19/0 against the source's 19/0; seeded from an earlier agent's scratch file",
 'mix2': "2026-12-04: 19/0 against the source's 19/0; seeded from an earlier agent's scratch file"}
