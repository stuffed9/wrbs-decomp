# Spellings tried on wrjetski:ReseedHullIfMisoriented, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'Vec pos copy': [('    f32 x = jetSki->position.x;\n'
                   '    f32 y = jetSki->position.y;\n'
                   '    f32 z = jetSki->position.z;\n',
                   '    Vec pos = jetSki->position;\n'),
                  ('    (jetSki->dir.x * (p[i].pos.x - x) + jetSki->dir.y * (p[i].pos.y - y) '
                   '+                            \\\n'
                   '     jetSki->dir.z * (p[i].pos.z - z))',
                   '    (jetSki->dir.x * (p[i].pos.x - pos.x) + jetSki->dir.y * (p[i].pos.y - pos.y) + \\\n'
                   '     jetSki->dir.z * (p[i].pos.z - pos.z))'),
                  ('q[i].pos.x = x +', 'q[i].pos.x = pos.x +'),
                  ('q[i].pos.y = y +', 'q[i].pos.y = pos.y +'),
                  ('q[i].pos.z = z +', 'q[i].pos.z = pos.z +')],
 'Vec d local diff': [('    (jetSki->dir.x * (p[i].pos.x - x) + jetSki->dir.y * (p[i].pos.y - y) '
                       '+                            \\\n'
                       '     jetSki->dir.z * (p[i].pos.z - z))',
                       '    (jetSki->dir.x * (p[i].pos.x - x) + jetSki->dir.y * (p[i].pos.y - y) + \\\n'
                       '     jetSki->dir.z * (p[i].pos.z - z) + 0.0f)')],
 'sub of neg': [('    (jetSki->dir.x * (p[i].pos.x - x) + jetSki->dir.y * (p[i].pos.y - y) '
                 '+                            \\\n'
                 '     jetSki->dir.z * (p[i].pos.z - z))',
                 '    (jetSki->dir.x * (p[i].pos.x - x) + jetSki->dir.y * (p[i].pos.y - y) - \\\n'
                 '     jetSki->dir.z * (z - p[i].pos.z))')],
 'x minus neg': [('    (jetSki->dir.x * (p[i].pos.x - x) + jetSki->dir.y * (p[i].pos.y - y) '
                  '+                            \\\n'
                  '     jetSki->dir.z * (p[i].pos.z - z))',
                  '    (jetSki->dir.x * (p[i].pos.x - x) - jetSki->dir.y * (y - p[i].pos.y) + \\\n'
                  '     jetSki->dir.z * (p[i].pos.z - z))')],
 'double cast z': [('    (jetSki->dir.x * (p[i].pos.x - x) + jetSki->dir.y * (p[i].pos.y - y) '
                    '+                            \\\n'
                    '     jetSki->dir.z * (p[i].pos.z - z))',
                    '    (jetSki->dir.x * (p[i].pos.x - x) + jetSki->dir.y * (p[i].pos.y - y) + \\\n'
                    '     (f32)(jetSki->dir.z * (p[i].pos.z - z)))')],
 'dot via pos ptr': [('#define HULL_DOT(dir, '
                      'i)                                                                                                                 '
                      '\\\n'
                      '    (jetSki->dir.x * (p[i].pos.x - x) + jetSki->dir.y * (p[i].pos.y - y) '
                      '+                            \\\n'
                      '     jetSki->dir.z * (p[i].pos.z - z))',
                      '#define HULL_DOT(dir, '
                      'i)                                                                                                                 '
                      '\\\n'
                      '    (jetSki->dir.x * ((&p[i].pos)->x - x) + jetSki->dir.y * ((&p[i].pos)->y - y) '
                      '+                            \\\n'
                      '     jetSki->dir.z * ((&p[i].pos)->z - z))')],
 'dir via ptr expr': [('#define HULL_DOT(dir, '
                       'i)                                                                                                                 '
                       '\\\n'
                       '    (jetSki->dir.x * (p[i].pos.x - x) + jetSki->dir.y * (p[i].pos.y - y) '
                       '+                            \\\n'
                       '     jetSki->dir.z * (p[i].pos.z - z))',
                       '#define HULL_DOT(dir, '
                       'i)                                                                                                                 '
                       '\\\n'
                       '    ((&jetSki->dir)->x * (p[i].pos.x - x) + (&jetSki->dir)->y * (p[i].pos.y - y) '
                       '+                            \\\n'
                       '     (&jetSki->dir)->z * (p[i].pos.z - z))')],
 'p indexed from jetSki': [('#define HULL_DOT(dir, '
                            'i)                                                                                                                 '
                            '\\\n'
                            '    (jetSki->dir.x * (p[i].pos.x - x) + jetSki->dir.y * (p[i].pos.y - y) '
                            '+                            \\\n'
                            '     jetSki->dir.z * (p[i].pos.z - z))',
                            '#define HULL_DOT(dir, '
                            'i)                                                                                                                 '
                            '\\\n'
                            '    (jetSki->dir.x * (jetSki->hullPoints[i].pos.x - x) + jetSki->dir.y * '
                            '(jetSki->hullPoints[i].pos.y - y) +                            \\\n'
                            '     jetSki->dir.z * (jetSki->hullPoints[i].pos.z - z))')],
 'p ptr arith': [('#define HULL_DOT(dir, '
                  'i)                                                                                                                 '
                  '\\\n'
                  '    (jetSki->dir.x * (p[i].pos.x - x) + jetSki->dir.y * (p[i].pos.y - y) '
                  '+                            \\\n'
                  '     jetSki->dir.z * (p[i].pos.z - z))',
                  '#define HULL_DOT(dir, '
                  'i)                                                                                                                 '
                  '\\\n'
                  '    (jetSki->dir.x * ((p + i)->pos.x - x) + jetSki->dir.y * ((p + i)->pos.y - y) '
                  '+                            \\\n'
                  '     jetSki->dir.z * ((p + i)->pos.z - z))')],
 'dot3 by value': [('    (jetSki->dir.x * (p[i].pos.x - x) + jetSki->dir.y * (p[i].pos.y - y) '
                    '+                            \\\n'
                    '     jetSki->dir.z * (p[i].pos.z - z))',
                    '    Dot3(jetSki->dir.x, jetSki->dir.y, jetSki->dir.z, p[i].pos.x - x, p[i].pos.y - y, p[i].pos.z '
                    '- z)'),
                   ('void ReseedHullIfMisoriented(s32 racer) {',
                    'static inline f32 Dot3(f32 ax, f32 ay, f32 az, f32 bx, f32 by, f32 bz) {\n'
                    '    return ax * bx + ay * by + az * bz;\n'
                    '}\n'
                    '\n'
                    'void ReseedHullIfMisoriented(s32 racer) {')],
 'dot3 diff first': [('    (jetSki->dir.x * (p[i].pos.x - x) + jetSki->dir.y * (p[i].pos.y - y) '
                      '+                            \\\n'
                      '     jetSki->dir.z * (p[i].pos.z - z))',
                      '    Dot3(p[i].pos.x - x, p[i].pos.y - y, p[i].pos.z - z, jetSki->dir.x, jetSki->dir.y, '
                      'jetSki->dir.z)'),
                     ('void ReseedHullIfMisoriented(s32 racer) {',
                      'static inline f32 Dot3(f32 ax, f32 ay, f32 az, f32 bx, f32 by, f32 bz) {\n'
                      '    return ax * bx + ay * by + az * bz;\n'
                      '}\n'
                      '\n'
                      'void ReseedHullIfMisoriented(s32 racer) {')],
 'dotvec ptr diffs': [('    (jetSki->dir.x * (p[i].pos.x - x) + jetSki->dir.y * (p[i].pos.y - y) '
                       '+                            \\\n'
                       '     jetSki->dir.z * (p[i].pos.z - z))',
                       '    DotVec(&jetSki->dir, p[i].pos.x - x, p[i].pos.y - y, p[i].pos.z - z)'),
                      ('void ReseedHullIfMisoriented(s32 racer) {',
                       'static inline f32 DotVec(Vec* a, f32 bx, f32 by, f32 bz) {\n'
                       '    return a->x * bx + a->y * by + a->z * bz;\n'
                       '}\n'
                       '\n'
                       'void ReseedHullIfMisoriented(s32 racer) {')],
 'dotvecs': [('    (jetSki->dir.x * (p[i].pos.x - x) + jetSki->dir.y * (p[i].pos.y - y) +                            '
              '\\\n'
              '     jetSki->dir.z * (p[i].pos.z - z))',
              '    DotVecs(&jetSki->dir, &p[i].pos, x, y, z)'),
             ('void ReseedHullIfMisoriented(s32 racer) {',
              'static inline f32 DotVecs(Vec* a, Vec* b, f32 x, f32 y, f32 z) {\n'
              '    return a->x * (b->x - x) + a->y * (b->y - y) + a->z * (b->z - z);\n'
              '}\n'
              '\n'
              'void ReseedHullIfMisoriented(s32 racer) {')],
 'dotcomp': [('    (jetSki->dir.x * (p[i].pos.x - x) + jetSki->dir.y * (p[i].pos.y - y) +                            '
              '\\\n'
              '     jetSki->dir.z * (p[i].pos.z - z))',
              '    DotComp(jetSki->dir.x, jetSki->dir.y, jetSki->dir.z, &p[i].pos, x, y, z)'),
             ('void ReseedHullIfMisoriented(s32 racer) {',
              'static inline f32 DotComp(f32 ax, f32 ay, f32 az, Vec* b, f32 x, f32 y, f32 z) {\n'
              '    return ax * (b->x - x) + ay * (b->y - y) + az * (b->z - z);\n'
              '}\n'
              '\n'
              'void ReseedHullIfMisoriented(s32 racer) {')],
 'probe comma': [('    s32 i;\n\n    if (', '    s32 i;\n    f32 lx;\n\n    if ('),
                 ('0.0f > HULL_DOT(leftDir, 2)', '0.0f > (lx = jetSki->leftDir.x, HULL_DOT(leftDir, 2))'),
                 ('0.0f > HULL_DOT(upDir, 1)', '0.0f > (lx = jetSki->upDir.x, HULL_DOT(upDir, 1))')],
 'probe comma left only': [('    s32 i;\n\n    if (', '    s32 i;\n    f32 lx;\n\n    if ('),
                           ('0.0f > HULL_DOT(leftDir, 2)', '0.0f > (lx = jetSki->leftDir.x, HULL_DOT(leftDir, 2))')],
 'probe twice': [('0.0f > HULL_DOT(leftDir, 2)', '0.0f > HULL_DOT(leftDir, 2) + 0.0f * jetSki->leftDir.x')],
 'probe lx used': [('    s32 i;\n\n    if (', '    s32 i;\n    f32 lx;\n\n    if ('),
                   ('0.0f > HULL_DOT(leftDir, 2)',
                    '0.0f > (lx = jetSki->leftDir.x, lx * (p[2].pos.x - x) + jetSki->leftDir.y * (p[2].pos.y - y) + '
                    'jetSki->leftDir.z * (p[2].pos.z - z))')]}

TRIED = {'Vec pos copy': "2026-12-04: 216/35 against the source's 4/4",
 'Vec d local diff': "2026-12-04: 4/4 against the source's 4/4",
 'sub of neg': "2026-12-04: 98/26 against the source's 4/4",
 'x minus neg': "2026-12-04: 26/20 against the source's 4/4",
 'double cast z': "2026-12-04: 4/4 against the source's 4/4",
 'dot via pos ptr': "2026-12-05: 4/4 against the source's 4/4",
 'dir via ptr expr': "2026-12-05: 4/4 against the source's 4/4",
 'p indexed from jetSki': "2026-12-05: 51/31 against the source's 4/4",
 'p ptr arith': "2026-12-05: 4/4 against the source's 4/4",
 'dot3 by value': "2026-12-06: 318/232 against the source's 4/4",
 'dot3 diff first': "2026-12-06: 318/232 against the source's 4/4",
 'dotvec ptr diffs': "2026-12-06: 294/214 against the source's 4/4",
 'dotvecs': "2026-12-06: 271/175 against the source's 4/4",
 'dotcomp': "2026-12-06: 294/187 against the source's 4/4",
 'probe comma': "2026-12-06: 34/18 against the source's 4/4; fakematch",
 'probe comma left only': "2026-12-06: 34/16 against the source's 4/4; fakematch",
 'probe twice': "2026-12-06: 35/17 against the source's 4/4; fakematch",
 'probe lx used': "2026-12-06: 34/16 against the source's 4/4; fakematch"}
