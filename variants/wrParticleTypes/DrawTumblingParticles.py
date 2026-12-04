# Spellings tried on wrParticleTypes:DrawTumblingParticles, for tools/variant_ledger.py (see its docstring).
# Old texts are as the source read when each entry was added; replay skips an entry that no longer applies.

VARIANTS = {'probe: p assigned in call, if after top': [('        p = &particles[i];\n'
                                              '        if (i % n == 0) {\n'
                                              '            p = &particles[i]; // fabricated: a stand-in for a body '
                                              'that the backend removes, see the TODO\n'
                                              '        }\n'
                                              "        MTXRotRad(rotX, 'x', (f32)(M_PI / 180.0) * p->velocity.x);\n",
                                              '        if (i % n == 0) {\n'
                                              '            p = &particles[i]; // fabricated: a stand-in for a body '
                                              'that the backend removes, see the TODO\n'
                                              '        }\n'
                                              "        MTXRotRad(rotX, 'x', (f32)(M_PI / 180.0) * (p = "
                                              '&particles[i])->velocity.x);\n')],
 'probe: p assigned in call, no if': [('        p = &particles[i];\n'
                                       '        if (i % n == 0) {\n'
                                       '            p = &particles[i]; // fabricated: a stand-in for a body that the '
                                       'backend removes, see the TODO\n'
                                       '        }\n'
                                       "        MTXRotRad(rotX, 'x', (f32)(M_PI / 180.0) * p->velocity.x);\n",
                                       "        MTXRotRad(rotX, 'x', (f32)(M_PI / 180.0) * (p = "
                                       '&particles[i])->velocity.x);\n')]}

TRIED = {'probe: p assigned in call, if after top': "2026-12-04: 56/19 against the source's 26/11; seeded from an earlier "
                                            "agent's scratch file",
 'probe: p assigned in call, no if': "2026-12-04: 56/19 against the source's 26/11; seeded from an earlier agent's "
                                     'scratch file'}
