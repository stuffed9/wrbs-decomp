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
                  '     jetSki->dir.z * ((p + i)->pos.z - z))')]}

TRIED = {'Vec pos copy': "2026-12-04: 216/35 against the source's 4/4",
 'Vec d local diff': "2026-12-04: 4/4 against the source's 4/4",
 'sub of neg': "2026-12-04: 98/26 against the source's 4/4",
 'x minus neg': "2026-12-04: 26/20 against the source's 4/4",
 'double cast z': "2026-12-04: 4/4 against the source's 4/4",
 'dot via pos ptr': "2026-12-05: 4/4 against the source's 4/4",
 'dir via ptr expr': "2026-12-05: 4/4 against the source's 4/4",
 'p indexed from jetSki': "2026-12-05: 51/31 against the source's 4/4",
 'p ptr arith': "2026-12-05: 4/4 against the source's 4/4"}
